"""Compact, bounded Markdown export for human/assistant review of a TFT audit."""
from __future__ import annotations

import heapq
import json
import re
from collections import Counter, defaultdict
from typing import Any

MAX_PLAYER_MARKDOWN_BYTES = 64 * 1024
MAX_DETAILED_DECISIONS = 96
_DAMAGE_TOKENS = ("unit_damage", "damage_dealt", "damage_taken", "damage_share", "team_damage", "raw_damage", "final_damage", "combat_damage_events")
_COST_TOKENS = ("cost", "gold", "interest", "opportunity", "spent", "recovered")


def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _iter(value: Any):
    if value is None or isinstance(value, (str, bytes, dict)):
        return
    try:
        yield from value
    except (TypeError, RuntimeError):
        return


def _items(value: Any) -> list:
    if isinstance(value, (list, tuple)):
        return list(value)
    return list(_iter(value) or [])


def _cell(value: Any, limit: int = 180) -> str:
    if value is None:
        return "—"
    if isinstance(value, (dict, list, tuple)):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str)
    text = str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ")
    return text if len(text) <= limit else text[:limit - 1] + "…"


def _player(value: Any) -> int | None:
    match = re.search(r"(\d+)", str(value or ""))
    return int(match.group(1)) if match else None


def _round(value: Any) -> int | None:
    parts = re.findall(r"\d+", str(value or ""))
    if not parts:
        return None
    return int(parts[0]) * 10 + int(parts[1]) if len(parts) > 1 else int(parts[0])


def _collect(value: Any, tokens: tuple[str, ...], prefix: str = "", depth: int = 0, limit: int = 20) -> list[tuple[str, Any]]:
    result: list[tuple[str, Any]] = []
    if depth > 5:
        return result
    if isinstance(value, dict):
        for key, item in value.items():
            name = str(key)
            path = f"{prefix}.{name}" if prefix else name
            if any(token in name.casefold() for token in tokens):
                if item is None or isinstance(item, (str, int, float, bool)):
                    result.append((path, item))
                elif isinstance(item, (list, tuple)) and len(item) <= 8:
                    result.append((path, item))
            if isinstance(item, dict) and len(result) < limit:
                result.extend(_collect(item, tokens, path, depth + 1, limit - len(result)))
            elif isinstance(item, (list, tuple)) and len(item) <= 16 and len(result) < limit:
                result.extend(_collect(item, tokens, path, depth + 1, limit - len(result)))
            if len(result) >= limit:
                break
    elif isinstance(value, (list, tuple)):
        for index, item in enumerate(value[:10]):
            if isinstance(item, dict) and len(result) < limit:
                result.extend(_collect(item, tokens, f"{prefix}[{index}]", depth + 1, limit - len(result)))
            if len(result) >= limit:
                break
    return result[:limit]


def _units(state: dict) -> list[dict]:
    result = []
    for location in ("board", "bench", "shop"):
        slots = state.get(location) or []
        if not isinstance(slots, list):
            continue
        flat = 0
        for row_index, entry in enumerate(slots):
            candidates = entry if isinstance(entry, list) else [entry]
            for column, unit in enumerate(candidates):
                if not isinstance(unit, dict) or unit.get("occupied") is False:
                    flat += 1
                    continue
                name = unit.get("champion_id") or unit.get("apiName") or unit.get("name") or unit.get("unit_name")
                if name:
                    result.append({
                        "location": location, "champion": name, "uuid": unit.get("uuid"),
                        "star": unit.get("star"), "items": unit.get("items", unit.get("item_ids", unit.get("equipped_items"))),
                        "position": unit.get("position", {"row": row_index, "column": column} if location == "board" else None),
                        "damage": _collect(unit, _DAMAGE_TOKENS, limit=6),
                    })
                flat += 1
    return result


def _vector_summaries(value: Any, prefix: str = "", depth: int = 0, limit: int = 6) -> list[tuple[str, dict]]:
    result = []
    if depth > 5:
        return result
    if isinstance(value, (list, tuple)) and value and all(
        isinstance(item, (int, float)) and not isinstance(item, bool) for item in value
    ):
        numbers = [float(item) for item in value]
        result.append((prefix or "vector", {
            "length": len(numbers),
            "min": round(min(numbers), 5),
            "max": round(max(numbers), 5),
            "mean": round(sum(numbers) / len(numbers), 5),
            "nonzero": sum(1 for item in numbers if item != 0.0),
        }))
    elif isinstance(value, dict):
        for key, item in value.items():
            if isinstance(item, (dict, list, tuple)) and len(result) < limit:
                path = f"{prefix}.{key}" if prefix else str(key)
                result.extend(_vector_summaries(item, path, depth + 1, limit - len(result)))
            if len(result) >= limit:
                break
    elif isinstance(value, (list, tuple)):
        for index, item in enumerate(value[:12]):
            if isinstance(item, (dict, list, tuple)) and len(result) < limit:
                result.extend(_vector_summaries(item, f"{prefix}[{index}]", depth + 1, limit - len(result)))
            if len(result) >= limit:
                break
    return result[:limit]


def _trace_index(report: dict) -> dict[tuple, dict]:
    # Keep only fields needed for the Markdown handoff; discard full semantic
    # states and bulky evaluator/composition payloads as soon as they are read.
    result = {}
    trace = _dict(report.get("end_to_end_decision_trace"))
    for record in _iter(trace.get("records")):
        if not isinstance(record, dict):
            continue
        identity = _dict(record.get("identity"))
        player_id, sequence = identity.get("player_id"), identity.get("player_decision_sequence")
        if player_id is None or sequence is None:
            continue
        key = (int(player_id), int(sequence))
        if key in result:
            result[key] = {}
            continue
        evaluator_source = _dict(record.get("evaluator"))
        baseline = _dict(evaluator_source.get("baseline"))
        contextual = _dict(evaluator_source.get("contextual"))
        evaluator = {
            "status": evaluator_source.get("status"),
            "reason": evaluator_source.get("reason"),
            "comparisons": _dict(evaluator_source.get("comparisons")),
            "baseline": {name: baseline.get(name) for name in ("recommended_action", "opportunity_cost", "lost_interest_cost", "direct_gold_cost", "reason") if baseline.get(name) is not None},
            "contextual": {name: contextual.get(name) for name in ("recommended_action", "opportunity_cost", "lost_interest_cost", "direct_gold_cost", "reason") if contextual.get(name) is not None},
        }
        delivery = _dict(record.get("evaluator_evidence_delivery"))
        domains = {name: {"status": _dict(value).get("status")} for name, value in _dict(delivery.get("domains")).items()}
        composition_fields = dict(_collect(record.get("composition_evidence"), ("opportunity", "cost", "damage", "unit_intentions", "lineup_plan"), limit=24))
        ppo = _dict(record.get("ppo"))
        policy_input = ppo.get("policy_input")
        policy_output = ppo.get("policy_output")
        policy_input_fields = dict(_collect(
            policy_input,
            ("gold", "hp", "health", "level", "xp", "interest", "roll", "shop_odds", "synergy", "trait", "item", "streak"),
            limit=24,
        ))
        policy_output_fields = dict(_collect(
            policy_output, ("action", "value", "prob", "logit", "mask", "entropy"), limit=12
        ))
        outcome_fields = dict(_collect(record.get("outcomes"), ("placement", "rank", "win", "damage", "hp", "reward", "outcome"), limit=18))
        result[key] = {
            "identity": identity,
            "evaluator": evaluator,
            "evaluator_evidence_delivery": {"status": delivery.get("status"), "domains": domains},
            "composition_evidence": composition_fields,
            "policy_input_fields": policy_input_fields,
            "policy_input_vectors": _vector_summaries(policy_input),
            "policy_output_fields": policy_output_fields,
            "outcome_fields": outcome_fields,
        }
    return result


def _trace_for(decision: dict, index: dict[tuple, dict]) -> dict:
    player_id = _player(decision.get("player"))
    sequence = decision.get("player_decision_sequence")
    if player_id is None or sequence is None:
        return {}
    for candidate in (player_id - 1, player_id):
        found = index.get((candidate, int(sequence)))
        if found:
            return found
    return {}


def _priority(decision: dict, trace: dict) -> int:
    action = str(decision.get("action_name") or "").upper()
    score = 2 if any(token in action for token in ("BUY", "SELL", "REROLL", "XP", "MOVE")) else 0
    econ = _dict(decision.get("economic_diagnostics"))
    for key in ("potential_interest_delta", "gold_delta", "action_cost"):
        try:
            if float(econ.get(key) or 0) != 0:
                score += 3
                break
        except (TypeError, ValueError):
            continue
    evaluator = _dict(trace.get("evaluator"))
    if any(value in ("divergence", "stale") for value in _dict(evaluator.get("comparisons")).values()):
        score += 5
    changes = _dict(decision.get("unit_changes"))
    if changes.get("added") or changes.get("removed"):
        score += 3
    if _collect(trace.get("composition_evidence"), ("damage", "damage_share"), limit=1):
        score += 4
    return score


def _decision_lines(decision: dict, trace: dict) -> list[str]:
    context = _dict(decision.get("decision_context"))
    econ = _dict(decision.get("economic_diagnostics"))
    rewards = _dict(decision.get("reward_components"))
    evaluator = _dict(trace.get("evaluator"))
    comparisons = _dict(evaluator.get("comparisons"))
    identity = _dict(trace.get("identity"))
    before, after = _dict(decision.get("state_before")), _dict(decision.get("state_after"))
    before_units = _units(before or context)
    after_units = _units(after)
    lines = [
        f"#### {decision.get('action_name') or 'AÇÃO'} · round {decision.get('round', '—')} · step {decision.get('step', '—')} · player_seq {decision.get('player_decision_sequence', '—')}",
        "",
        f"- Identidade: engine_match_id={_cell(decision.get('engine_match_id') or identity.get('engine_match_id'))}; decision_sequence={_cell(decision.get('decision_sequence') or identity.get('decision_sequence'))}; composition={_cell(decision.get('composition_id') or identity.get('composition_id'))}@{_cell(decision.get('composition_version') or identity.get('composition_version'))}.",
        f"- Contexto pré-ação: HP={_cell(context.get('hp', before.get('hp')))}; nível={_cell(context.get('level', before.get('level')))}; XP={_cell(context.get('xp', before.get('xp')))}; ouro={_cell(context.get('gold', before.get('gold')))}; juros agora={_cell(context.get('interest_if_resolved_now', before.get('interest_if_resolved_now')))}; board_power={_cell(context.get('board_power', before.get('board_power')))}.",
        f"- Estratégia: {_cell(decision.get('strategy') or context.get('strategy'))}; motivo={_cell(decision.get('strategy_reason') or context.get('strategy_reason'))}; direção/foco={_cell(context.get('composition_direction', before.get('comp_direction')))}/{_cell(context.get('composition_focus', before.get('comp_focus')))}.",
        f"- Economia realizada: ouro {_cell(econ.get('gold_before', context.get('gold')))} → {_cell(econ.get('gold_after', after.get('gold')))}; custo={_cell(econ.get('action_cost'))}; Δ ouro={_cell(econ.get('gold_delta'))}; juros antes/depois={_cell(econ.get('interest_if_resolved_before'))}/{_cell(econ.get('interest_if_resolved_after'))}; Δ juros potencial={_cell(econ.get('potential_interest_delta'))}; reason={_cell(econ.get('reason_code'))}.",
        f"- PPO × Evaluator: baseline={_cell(comparisons.get('baseline'))}; contextual={_cell(comparisons.get('contextual'))}; ações baseline/contextual={_cell(_dict(evaluator.get('baseline')).get('recommended_action'))}/{_cell(_dict(evaluator.get('contextual')).get('recommended_action'))}. Recomendação é diagnóstico independente, não alvo do PPO.",
        f"- Rewards: ação={_cell(rewards.get('action'))}; combate={_cell(rewards.get('combat'))}; colocação={_cell(rewards.get('placement'))}; retornada={_cell(rewards.get('returned_reward', decision.get('reward')))}.",
    ]
    if trace.get("policy_input_fields") or trace.get("policy_input_vectors"):
        lines.append(
            f"- PPO input observado: campos={_cell(trace.get('policy_input_fields'), 360)}; "
            f"vetores={_cell(trace.get('policy_input_vectors'), 320)}."
        )
    if trace.get("policy_output_fields"):
        lines.append(f"- PPO output observado: {_cell(trace.get('policy_output_fields'), 320)}.")
    if trace.get("outcome_fields"):
        lines.append(f"- Resultado temporal correlacionado: {_cell(trace.get('outcome_fields'), 420)}.")
    changes = _dict(decision.get("unit_changes"))
    added = [f"{_dict(unit).get('champion_id') or _dict(unit).get('name') or _dict(unit).get('uuid')}" for unit in changes.get("added", [])]
    removed = [f"{_dict(unit).get('champion_id') or _dict(unit).get('name') or _dict(unit).get('uuid')}" for unit in changes.get("removed", [])]
    lines.append(f"- Mudanças de unidade por identidade: adicionadas={_cell(added)}; removidas={_cell(removed)}.")
    item_audit = _dict(decision.get("item_audit"))
    item_decision = _dict(item_audit.get("decision"))
    if item_audit:
        lines.append(
            f"- Itens: operação={_cell(item_decision.get('operation'))}; selecionado={_cell(item_decision.get('selected_id'))}; "
            f"alvo={_cell(item_decision.get('target'))}; fit={_cell(item_decision.get('item_fit'))}; "
            f"força estimada={_cell(item_decision.get('estimated_immediate_strength'))}; "
            f"reward atribuição={_cell(item_decision.get('assignment_reward'))}."
        )
    costs = _collect({"economic": econ, "evaluator": evaluator, "composition": decision.get("composition_diagnostics")}, _COST_TOKENS, limit=18)
    if costs:
        lines.append("- Campos de custo/oportunidade: " + "; ".join(f"{_cell(k)}={_cell(v, 100)}" for k, v in costs) + ".")
    if before_units or after_units:
        lines += ["", "| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |", "|---|---|---|---|---:|---|---|---|"]
        for label, units in (("antes", before_units), ("depois", after_units)):
            for unit in units[:14]:
                damage = "; ".join(f"{k}={_cell(v, 70)}" for k, v in unit["damage"]) or "não registrado"
                lines.append("| " + " | ".join(_cell(v, 100) for v in (
                    label, unit["location"], unit["champion"], unit["uuid"], unit["star"],
                    unit["items"], unit["position"], damage,
                )) + " |")
    damage = _collect({
        "trace_before": _dict(_dict(trace.get("ppo")).get("state_before")),
        "trace_after": _dict(_dict(trace.get("ppo")).get("state_after")),
        "composition_evidence": trace.get("composition_evidence"),
        "source_payload": decision.get("source_payload"),
    }, _DAMAGE_TOKENS, limit=24)
    if damage:
        lines.append("- Evidência de combate/dano: " + "; ".join(f"{_cell(k)}={_cell(v, 120)}" for k, v in damage) + ".")
    else:
        lines.append("- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.")
    delivery = _dict(trace.get("evaluator_evidence_delivery"))
    if delivery:
        domains = {k: _dict(v).get("status") for k, v in _dict(delivery.get("domains")).items()}
        lines.append(f"- Contexto entregue ao Evaluator: {_cell(delivery.get('status'))}; domínios={_cell(domains, 260)}.")
    lines.append("")
    return lines


def _round_damage_lines(report: dict, player: str) -> list[str]:
    player_number = _player(player)
    if player_number is None:
        return []
    output = ["## Dano e contribuição por unidade observados", ""]
    found = 0
    for outcome in _iter(report.get("round_outcome_timeline")):
        if found >= 8:
            break
        if not isinstance(outcome, dict) or _player(outcome.get("player")) != player_number:
            continue
        payload = _dict(outcome.get("source_payload"))
        evidence = _dict(payload.get("combat_evidence"))
        if not evidence:
            continue
        found += 1
        output.append(
            f"- Round {outcome.get('round', '—')} · combat_sequence={_cell(evidence.get('combat_sequence'))} · "
            f"eventos de dano={_cell(evidence.get('damage_event_count', 0))} · "
            f"truncado={_cell(evidence.get('damage_events_truncated', False))}."
        )
        unit_labels = _dict(evidence.get("unit_labels"))
        for unit in _items(evidence.get("unit_damage_summary"))[:16]:
            if not isinstance(unit, dict):
                continue
            unit_uuid = str(unit.get("unit_uuid") or "")
            label = _dict(unit_labels.get(unit_uuid))
            output.append(
                f"  - {_cell(label.get('champion') or 'unidade não identificada')} "
                f"(UUID {_cell(unit_uuid)}, {_cell(label.get('location') or 'local não registrado')}, {_cell(label.get('star'))}★): "
                f"dano causado={_cell(round(float(unit.get('damage_dealt') or 0), 2))}; "
                f"dano recebido={_cell(round(float(unit.get('damage_taken') or 0), 2))}; "
                f"eventos={_cell(unit.get('damage_events'))}; críticos={_cell(unit.get('critical_hits'))}; "
                f"habilidades={_cell(unit.get('ability_hits'))}."
            )
        events = _items(evidence.get("damage_events"))
        if events:
            output.append("  - Eventos mais relevantes (origem → alvo; dano final):")
            ranked = sorted(
                (event for event in events if isinstance(event, dict)),
                key=lambda event: float(event.get("final_damage") or event.get("raw_damage") or 0),
                reverse=True,
            )
            for event in ranked[:8]:
                output.append(
                    f"    - {_cell(_dict(unit_labels.get(str(event.get('source_unit_uuid') or ''))).get('champion') or event.get('source_unit_uuid') or event.get('source_unit_id'))} → "
                    f"{_cell(_dict(unit_labels.get(str(event.get('target_unit_uuid') or ''))).get('champion') or event.get('target_unit_uuid') or event.get('target_unit_id'))}: "
                    f"{_cell(event.get('final_damage', event.get('raw_damage')))} "
                    f"(crit={_cell(event.get('critical'))}, ability={_cell(event.get('ability_damage'))})."
                )
    if not found:
        output += ["Nenhum evento de dano por unidade foi persistido/correlacionado nos logs desta sessão.", ""]
    else:
        output += ["", "Dano é atribuído por UUID persistente da unidade; eventos truncados são sinalizados e não devem ser tratados como totais completos.", ""]
    return output


def build_context_markdown_documents(report: dict) -> dict[str, str]:
    """Create small Markdown handoff files without copying full JSON payloads."""
    trace_index = _trace_index(report)
    grouped: dict[str, dict] = {}
    decision_count = 0
    for decision in _iter(report.get("decision_timeline")):
        if not isinstance(decision, dict):
            continue
        decision_count += 1
        player = str(decision.get("player") or "unknown")
        bucket = grouped.setdefault(player, {
            "count": 0, "actions": Counter(), "selected": [], "serial": 0,
        })
        bucket["count"] += 1
        bucket["actions"][str(decision.get("action_name") or "UNKNOWN")] += 1
        trace = _trace_for(decision, trace_index)
        priority = _priority(decision, trace)
        round_value = _round(decision.get("round")) or 0
        try:
            step_value = int(decision.get("step") or 0)
        except (TypeError, ValueError):
            step_value = 0
        bucket["serial"] += 1
        item = (priority, round_value, step_value, bucket["serial"], decision, trace)
        if len(bucket["selected"]) < MAX_DETAILED_DECISIONS:
            heapq.heappush(bucket["selected"], item)
        elif item[:4] > bucket["selected"][0][:4]:
            heapq.heapreplace(bucket["selected"], item)

    docs: dict[str, str] = {}
    index = [
        "# Pacote compacto de contexto para auditoria externa", "",
        "Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.", "",
        f"- Decisões estruturadas: **{decision_count}**.",
        f"- Jogadores com decisões: **{len(grouped)}**.",
        "- Limite de cada arquivo por jogador: 64 KiB.",
        "- Dados ausentes permanecem ausentes; não são convertidos em zero.",
        "- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.", "",
        "## Cobertura da trilha", "",
    ]
    trace_metrics = _dict(report.get("end_to_end_decision_trace_metrics"))
    index.append(f"- Trilha PPO→evidência→resultado: {_cell(trace_metrics.get('decision_count', 0))}; status={_cell(trace_metrics.get('status_counts'), 500)}.")
    index.append(f"- Cobertura de domínios: {_cell(trace_metrics.get('evidence_domain_counts'), 500)}.")
    for key in ("action_evaluator_decision_metrics", "economic_controller_decision_metrics", "strategic_planner_decision_metrics", "integrated_audit_metrics"):
        metrics = _dict(report.get(key))
        if metrics:
            index.append(f"- {key}: {_cell(metrics, 600)}.")
    index += ["", "## Arquivos por jogador", ""]

    for player, bucket in sorted(grouped.items(), key=lambda item: (_player(item[0]) or 999, item[0])):
        action_counts = bucket["actions"]
        filename = f"audit_contexto_player_{_player(player) or 'unknown'}.md"
        selected = sorted(bucket["selected"], key=lambda item: (item[1], item[2]))
        body = [
            f"# Contexto de decisões — {player}", "",
            f"- Decisões registradas: **{bucket['count']}**.",
            f"- Ações: {_cell(dict(action_counts), 500)}.",
            f"- Limite de decisões detalhadas: **{MAX_DETAILED_DECISIONS}**.", "",
            "## Evidências por decisão", "",
        ]
        included = 0
        for _priority_score, _round_value, _step_value, _serial, decision, trace in selected:
            block = _decision_lines(decision, trace)
            candidate = "\n".join(body + block)
            if len(candidate.encode("utf-8")) > MAX_PLAYER_MARKDOWN_BYTES - 12 * 1024:
                break
            body.extend(block)
            included += 1
        omitted = max(0, bucket["count"] - included)
        body += ["", *_round_damage_lines(report, player)]
        body += [
            "## Limitações", "",
            f"- Decisões não detalhadas por limite/prioridade: **{omitted}**.",
            "- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.",
            "- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.",
            "- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.", "",
        ]
        rendered = "\n".join(body)
        lines = rendered.splitlines()
        while len("\n".join(lines).encode("utf-8")) > MAX_PLAYER_MARKDOWN_BYTES - 256 and len(lines) > 12:
            lines.pop()
        rendered = "\n".join(lines) + "\n\n[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]\n"
        docs[filename] = rendered
        index.append(f"- [{player}]({filename}) — {bucket['count']} decisões; {included} detalhadas; {omitted} omitidas; ações={_cell(dict(action_counts), 260)}.")

    index += [
        "", "## Como interpretar", "",
        "- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.",
        "- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.",
        "- Ausência de dano por unidade não significa dano zero.",
        "- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.", "",
    ]
    docs["audit_contexto_compacto_index.md"] = "\n".join(index)
    economic_audit = build_economic_decision_audit(report)
    docs["audit_economia_investimento_por_decisao.md"] = format_economic_decision_audit_markdown(economic_audit)
    report["economic_investment_audit"] = economic_audit
    report["economic_investment_audit_metrics"] = {
        "schema_version": economic_audit["schema_version"],
        "status": economic_audit["status"],
        "decision_count": economic_audit["decision_count"],
        "policy_action_count": economic_audit["policy_action_count"],
        "forced_or_fallback_count": economic_audit["forced_or_fallback_count"],
        "status_counts": economic_audit["status_counts"],
    }
    return docs


def _economic_trace_identity(decision: dict, report: dict) -> tuple | None:
    """Return a complete native identity; never join by time, row order, or proximity."""
    payload = _dict(decision.get("source_payload"))
    identity = _dict(decision.get("identity"))
    player_raw = decision.get("player_id", payload.get("player_id", identity.get("player_id")))
    if player_raw is None:
        label = str(decision.get("player") or "")
        match = re.fullmatch(r"\s*Jogador\s*(\d+)\s*", label, re.I)
        if match:
            # Viewer player labels are 1-based; trace player_id is native 0-based.
            player_raw = int(match.group(1)) - 1
    if isinstance(player_raw, bool) or not isinstance(player_raw, int):
        return None
    match_id = decision.get("match_id", payload.get("match_id"))
    if match_id is None:
        match_id = _dict(report.get("session_metadata")).get("match_id")
    round_value = decision.get("round", identity.get("round"))
    try:
        round_value = int(round_value)
    except (TypeError, ValueError):
        return None
    player_sequence = decision.get(
        "player_decision_sequence",
        payload.get("player_decision_sequence", identity.get("player_decision_sequence")),
    )
    engine_match = decision.get("engine_match_id", payload.get("engine_match_id", identity.get("engine_match_id")))
    if engine_match is None:
        engine_match = decision.get("episode_id", payload.get("episode_id", identity.get("episode_id")))
    decision_sequence = decision.get("decision_sequence", payload.get("decision_sequence", identity.get("decision_sequence")))
    if (match_id is None or type(player_sequence) is not int or player_sequence < 0
            or engine_match is None or type(decision_sequence) is not int or decision_sequence < 0):
        return None
    engine_instance = decision.get(
        "engine_instance_id",
        payload.get("engine_instance_id", identity.get("engine_instance_id")),
    )
    return (
        str(match_id), player_raw, round_value, player_sequence, str(engine_match),
        decision_sequence, str(engine_instance) if engine_instance is not None else None,
    )


def _economic_trace_index(report: dict) -> tuple[dict[tuple, dict | None], int]:
    """Index only unique, complete native-v2 trace identities; duplicates stay ambiguous."""
    index: dict[tuple, dict | None] = {}
    duplicates = 0
    trace = _dict(report.get("end_to_end_decision_trace"))
    for record in _iter(trace.get("records")):
        if not isinstance(record, dict):
            continue
        identity = _dict(record.get("identity"))
        key = (
            identity.get("match_id"), identity.get("player_id"), identity.get("round"),
            identity.get("player_decision_sequence"), identity.get("engine_match_id"),
            identity.get("decision_sequence"), identity.get("engine_instance_id"),
        )
        if (any(value is None for value in key) or type(key[1]) is not int
                or type(key[2]) is not int or type(key[3]) is not int or type(key[5]) is not int):
            continue
        normalized = (
            str(key[0]), key[1], key[2], key[3], str(key[4]), key[5],
            str(key[6]) if key[6] is not None else None,
        )
        if normalized in index:
            index[normalized] = None
            duplicates += 1
        else:
            index[normalized] = record
    return index, duplicates


def build_economic_decision_audit(report: dict) -> dict[str, Any]:
    """Audit economic alternatives for every persisted decision, preserving gaps."""
    try:
        from viewer.economic_alternatives_audit import audit_economic_alternatives
    except ImportError:
        from economic_alternatives_audit import audit_economic_alternatives
    records = []
    status_counts: Counter[str] = Counter()
    policy_count = forced_count = 0
    trace_index, duplicate_trace_identity_count = _economic_trace_index(report)
    correlation_counts: Counter[str] = Counter()
    for decision in _iter(report.get("decision_timeline")):
        if not isinstance(decision, dict):
            continue
        context = _dict(decision.get("decision_context"))
        before = _dict(decision.get("state_before"))
        payload = _dict(decision.get("source_payload"))
        econ = _dict(decision.get("economic_diagnostics"))
        masks = context.get("action_masks", decision.get("action_masks", payload.get("action_masks")))
        candidates = context.get("shop_candidates", decision.get("shop_candidates", payload.get("shop_candidates")))
        # Source/execution provenance is authoritative only when this event
        # matches one unique native-v2 trace identity. Local payload hints remain
        # visible but cannot promote an unmatched event to PPO-confirmed.
        identity_key = _economic_trace_identity(decision, report)
        trace_record = trace_index.get(identity_key) if identity_key is not None else None
        if identity_key is None:
            correlation_status = "identity_unavailable"
        elif identity_key not in trace_index:
            correlation_status = "no_exact_trace_match"
        elif trace_record is None:
            correlation_status = "ambiguous_trace_identity"
        else:
            correlation_status = "matched_exact_native_identity"
        correlation_counts[correlation_status] += 1
        trace_ppo = _dict(_dict(trace_record).get("ppo")) if isinstance(trace_record, dict) else {}
        trace_status = _dict(_dict(trace_record).get("status")) if isinstance(trace_record, dict) else {}
        source_hint = decision.get("action_source", payload.get("action_source"))
        execution_hint = decision.get("execution_status", payload.get("execution_status"))
        source = trace_ppo.get("action_source") if correlation_status == "matched_exact_native_identity" else None
        if source is None and correlation_status == "matched_exact_native_identity":
            source = source_hint
        proposed_action = trace_ppo.get("proposed_action") or trace_ppo.get("action")
        executed_action = trace_ppo.get("executed_action")
        selected_name = decision.get("action_name", decision.get("action"))
        action_matches_trace = (
            proposed_action is not None and executed_action is not None
            and str(proposed_action).casefold() == str(executed_action).casefold()
            and selected_name is not None
            and str(selected_name).casefold() == str(executed_action).casefold()
        )
        execution = (
            "executed" if correlation_status == "matched_exact_native_identity"
            and source is not None and str(source).casefold() in {"policy", "ppo"}
            and action_matches_trace and trace_status.get("action_context") == "matched"
            else "unconfirmed"
        )
        result = audit_economic_alternatives(
            gold=context.get("gold", before.get("gold", econ.get("gold_before"))),
            hp=context.get("hp", context.get("health", before.get("hp"))),
            level=context.get("level", before.get("level")),
            target_level=context.get("target_level", context.get("future_target_level")),
            xp=context.get("xp", before.get("xp")),
            stage=context.get("stage", decision.get("stage", decision.get("round"))),
            action_masks=masks if isinstance(masks, dict) else None,
            shop_candidates=candidates if isinstance(candidates, list) else None,
            selected_action=decision.get("action_name", decision.get("action")),
            action_source=source if isinstance(source, str) else None,
            execution_status=execution if isinstance(execution, str) else None,
            strategy=decision.get("strategy", context.get("strategy")),
            measured_strength_delta=context.get("measured_strength_delta", econ.get("strength_delta")),
            opportunity_cost_evidence=econ.get("opportunity_cost", context.get("opportunity_cost")),
            economic_context={**econ, **context},
        )
        result.update({
            "player": decision.get("player"), "round": decision.get("round"),
            "step": decision.get("step"),
            "player_decision_sequence": decision.get("player_decision_sequence"),
            "decision_sequence": decision.get("decision_sequence"),
            "engine_match_id": decision.get("engine_match_id", payload.get("engine_match_id")),
            "episode_id": decision.get("episode_id", payload.get("episode_id")),
            "engine_instance_id": decision.get("engine_instance_id", payload.get("engine_instance_id")),
            "match_id": decision.get("match_id", payload.get("match_id", _dict(report.get("session_metadata")).get("match_id"))),
            "decision_id": decision.get("decision_id", payload.get("decision_id")),
            "trace_correlation_status": correlation_status,
            "trace_action_source": source,
            "trace_proposed_action": proposed_action,
            "trace_executed_action": executed_action,
            "trace_action_match": action_matches_trace,
            "source_hint_unverified": source_hint,
            "execution_hint_unverified": execution_hint,
            "action_source": source, "execution_status": execution,
        })
        records.append(result)
        status_counts[result["status"]] += 1
        if result.get("policy_action_confirmed") is True:
            policy_count += 1
        elif str(source or "").casefold() in {"forced", "fallback", "forced_or_fallback", "heuristic", "environment"}:
            forced_count += 1
    return {
        "schema_version": 1, "status": "complete" if records else "no_decisions",
        "decision_count": len(records), "policy_action_count": policy_count,
        "forced_or_fallback_count": forced_count, "status_counts": dict(status_counts),
        "records": records,
        "trace_correlation": {
            "status_counts": dict(correlation_counts),
            "unique_native_trace_identity_count": sum(value is not None for value in trace_index.values()),
            "duplicate_trace_identity_count": duplicate_trace_identity_count,
            "source_classification_rule": "action_source/execution are trusted only after a unique complete native-v2 identity match; unmatched payload hints are preserved as unverified",
        },
        "limitations": [
            "Decision events are not correlated to trace rows by timestamp, player order, or neighboring sequence; incomplete or ambiguous native identities remain unconfirmed.",
            "The decision timeline and end-to-end trace may have different coverage; unmatched counts are reported rather than filled by inference.",
            "Gain/strength/risk are reported only when captured in decision context; no synthetic estimates are inferred.",
            "Evaluator/controller recommendations are not inputs or labels.",
        ],
    }


def format_economic_decision_audit_markdown(audit: dict[str, Any]) -> str:
    """Render a compact per-decision economic alternatives report."""
    lines = [
        "# Auditoria de alternativas de investimento econômico por decisão", "",
        f"- Decisões: **{audit.get('decision_count', 0)}**.",
        f"- Ações PPO confirmadas: **{audit.get('policy_action_count', 0)}**.",
        f"- Ações forced/fallback identificadas: **{audit.get('forced_or_fallback_count', 0)}**.",
        f"- Cobertura/status: {_cell(audit.get('status_counts'), 600)}.",
        f"- Correlação exata com trilha nativa: {_cell(_dict(audit.get('trace_correlation')).get('status_counts'), 600)}.",
        f"- Identidades duplicadas na trilha: {_cell(_dict(audit.get('trace_correlation')).get('duplicate_trace_identity_count'))}; registros de trilha únicos: {_cell(_dict(audit.get('trace_correlation')).get('unique_native_trace_identity_count'))}.",
        "- Source/execution só são confirmados após correspondência única de identidade nativa; hints sem match são exibidos como não verificados.",
        "- Diagnóstico observacional; não altera RewardManager, policy, masks ou treino.",
        "- Evaluator/Controller permanecem fora das entradas e dos alvos.", "",
    ]
    for record in audit.get("records", []):
        if not isinstance(record, dict):
            continue
        lines += [
            f"## Player {_cell(record.get('player'))} · round {_cell(record.get('round'))} · step {_cell(record.get('step'))} · seq {_cell(record.get('player_decision_sequence'))}",
            f"- Identidade nativa: match={_cell(record.get('match_id'))}; engine_match/episode={_cell(record.get('engine_match_id'))}/{_cell(record.get('episode_id'))}; engine_instance={_cell(record.get('engine_instance_id'))}; decision_sequence={_cell(record.get('decision_sequence'))}; decision_id={_cell(record.get('decision_id'))}.",
            f"- Correlação de trilha={_cell(record.get('trace_correlation_status'))}; source/execution={_cell(record.get('action_source'))}/{_cell(record.get('execution_status'))}; proposta/execução={_cell(record.get('trace_proposed_action'))}/{_cell(record.get('trace_executed_action'))}; match={_cell(record.get('trace_action_match'))}; PPO confirmada={_cell(record.get('policy_action_confirmed'))}.",
            f"- Hints não verificados da origem/evento={_cell(record.get('source_hint_unverified'))}/{_cell(record.get('execution_hint_unverified'))}.",
            f"- Estratégia={_cell(record.get('strategy'))}; ouro={_cell(record.get('gold'))}; acima do cap={_cell(record.get('gold_above_interest_cap'))}; HP={_cell(record.get('hp'))}; urgência={_cell(record.get('hp_urgency'))}; nível/XP/alvo={_cell(record.get('level'))}/{_cell(record.get('xp'))}/{_cell(record.get('target_level'))}.",
            f"- Ações legais={_cell(record.get('legal_action_types'))}; custo referência={_cell(record.get('selected_action_cost_reference'))}; força medida={_cell(record.get('measured_strength_delta'))}; custo oportunidade={_cell(record.get('opportunity_cost_evidence'))}.",
            f"- Ganho esperado={_cell(record.get('expected_gain'))}; risco={_cell(record.get('risk'))}; motivo={_cell(record.get('decision_reason'))}; streak={_cell(record.get('streak_posture'))}; transição rodada={_cell(record.get('round_transition'))}.",
            f"- Projeção futura disponível={_cell(record.get('future_estimate'), 500)}; elegibilidade de aprendizado={_cell(record.get('learning_eligibility'))}.",
            f"- Composição={_cell(record.get('composition_evidence'), 500)}; pares={_cell(record.get('pair_evidence'), 500)}; vidas restantes={_cell(record.get('remaining_lives'))}; juros={_cell(record.get('interest_evidence'))}.",
            f"- Alternativas={_cell(record.get('alternatives'), 1400)}.",
            f"- Ouro retido com alternativa contextual={_cell(record.get('retained_gold_with_alternatives'))}; status={_cell(record.get('status'))}; gaps={_cell(record.get('evidence_gaps'), 500)}.", "",
        ]
    lines += [
        "## Limitações", "",
        *[f"- {item}" for item in audit.get("limitations", [])], "",
        "Ausência de evidência não significa alternativa inútil nem ganho zero. Custo, ganho esperado, risco e motivo só são afirmados quando registrados no contexto da decisão.", "",
    ]
    return "\n".join(lines)
