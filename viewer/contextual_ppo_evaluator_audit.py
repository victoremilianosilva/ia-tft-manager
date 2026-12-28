"""Contextual PPO × Evaluator comparison; diagnostic only, never a training target."""
from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any

from viewer.combat_snapshot_audit import audit_combat_snapshot_records

_ACTION_NAMES = {
    1: "BUY_UNIT", 2: "BUY_XP", 3: "REROLL",
    4: "SELL_UNIT", 5: "DEPLOY_OR_MOVE", 6: "HOLD",
}


def _action_name(value: Any) -> str | None:
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, int):
        return _ACTION_NAMES.get(value)
    raw = str(value).strip().upper()
    aliases = {
        "BUY": "BUY_UNIT", "BUY_UNIT": "BUY_UNIT",
        "SELL": "SELL_UNIT", "SELL_UNIT": "SELL_UNIT",
        "BUY_EXPERIENCE": "BUY_XP", "BUY_XP": "BUY_XP",
        "REROLL_SHOP": "REROLL", "REROLL": "REROLL",
        "MOVE": "DEPLOY_OR_MOVE", "MOVE_BOARD": "DEPLOY_OR_MOVE",
        "MOVE_BENCH": "DEPLOY_OR_MOVE", "DEPLOY_OR_MOVE": "DEPLOY_OR_MOVE",
        "PASS": "HOLD", "HOLD": "HOLD",
    }
    return aliases.get(raw)


def _ppo_legality(record: dict) -> tuple[bool | None, str]:
    audit = record.get("legal_action_audit")
    audit = audit if isinstance(audit, dict) else {}
    full = audit.get("chosen_action_fully_validated")
    if isinstance(full, bool):
        return full, "full_action_validation"
    enabled = audit.get("chosen_type_enabled")
    if isinstance(enabled, bool) and enabled is False:
        return False, "action_type_mask"
    if isinstance(enabled, bool) and enabled is True:
        return None, "type_enabled_parameters_unverified"
    legal = audit.get("legal_action_types")
    action = _action_name(record.get("action_name"))
    if isinstance(legal, list) and action:
        names = {
            _action_name(item.get("name", item.get("id"))) if isinstance(item, dict)
            else _action_name(item)
            for item in legal
        }
        names.discard(None)
        return (action in names), "legal_action_types"
    return None, "mask_unavailable"


def _evaluator_legality(record: dict) -> tuple[bool | None, str]:
    evaluator = record.get("contextual")
    evaluator = evaluator if isinstance(evaluator, dict) else {}
    recommendation = _action_name(evaluator.get("recommended_action"))
    candidates = evaluator.get("candidates")
    if not recommendation or not isinstance(candidates, list):
        return None, "evaluator_candidate_set_unavailable"
    matches = []
    for candidate in candidates:
        if not isinstance(candidate, dict):
            continue
        if _action_name(candidate.get("kind")) != recommendation:
            continue
        matches.append(candidate)
    recommended_champion = evaluator.get("recommended_champion_id")
    if recommended_champion is not None:
        matches = [
            item for item in matches
            if item.get("champion_id") == recommended_champion
        ]
    elif len(matches) > 1:
        return None, "recommended_candidate_identity_ambiguous"
    if not matches:
        return None, "recommended_candidate_not_materialized"
    eligible = [item.get("eligible") for item in matches if isinstance(item.get("eligible"), bool)]
    if not eligible:
        return None, "candidate_eligibility_unavailable"
    return (any(eligible), "evaluator_candidate_eligibility")


def _legal_action_set_relation(record: dict) -> str:
    audit = record.get("legal_action_audit")
    audit = audit if isinstance(audit, dict) else {}
    ppo_legal = audit.get("legal_action_types")
    evaluator = record.get("contextual")
    evaluator = evaluator if isinstance(evaluator, dict) else {}
    candidates = evaluator.get("candidates")
    if not isinstance(ppo_legal, list) or not isinstance(candidates, list):
        return "unavailable"
    ppo_set = {
        _action_name(item.get("name", item.get("id"))) if isinstance(item, dict)
        else _action_name(item)
        for item in ppo_legal
    }
    ppo_set.discard(None)
    evaluator_set = set()
    for candidate in candidates:
        if not isinstance(candidate, dict) or candidate.get("eligible") is not True:
            continue
        kind = _action_name(candidate.get("kind"))
        if kind:
            evaluator_set.add(kind)
    if not evaluator_set:
        return "unavailable"
    if ppo_set == evaluator_set:
        return "equal"
    if ppo_set > evaluator_set:
        return "ppo_superset"
    if evaluator_set > ppo_set:
        return "evaluator_superset"
    return "different"


def _state_alignment(record: dict) -> tuple[bool, str]:
    if record.get("identity_scope") != "native-v2":
        return False, "legacy_or_unverified_identity"
    if record.get("action_match_status") != "matched":
        return False, "ppo_action_not_exactly_correlated"
    if record.get("action_source") not in {"policy", "ppo"}:
        return False, "action_not_emitted_by_ppo_policy"
    if record.get("evaluator_status") != "available":
        return False, "evaluator_snapshot_unavailable_or_stale"
    diagnostic = record.get("diagnostic_identity")
    evaluator = record.get("evaluator_identity")
    if not isinstance(diagnostic, dict) or not isinstance(evaluator, dict):
        return False, "state_identity_missing"
    for left, right in (
        ("engine_match_id", "match_id"),
        ("player_id", "player_id"),
        ("round", "round"),
        ("sequence", "sequence"),
        ("composition_id", "composition_id"),
        ("composition_version", "composition_version"),
    ):
        a, b = diagnostic.get(left), evaluator.get(right)
        if a is None or b is None:
            return False, f"state_identity_incomplete:{left}"
        if a != b:
            return False, f"state_identity_mismatch:{left}"
    action_comp = record.get("action_composition_id")
    action_version = record.get("action_composition_version")
    if action_comp is None or action_version is None:
        return False, "ppo_action_composition_identity_incomplete"
    if action_comp != diagnostic.get("composition_id"):
        return False, "ppo_action_composition_mismatch"
    if action_version != diagnostic.get("composition_version"):
        return False, "ppo_action_composition_version_mismatch"
    return True, "exact_native_decision_identity"



def _candidate_coverage_status(record: dict, action_kind: str) -> tuple[str, str]:
    """Classify candidate coverage without conflating absence, illegality, or stale evidence."""
    evaluator_status = str(record.get("evaluator_status") or "unavailable").strip().lower()
    if evaluator_status == "stale":
        return "stale_context", str(record.get("evaluator_reason") or "evaluator_snapshot_stale")
    if evaluator_status != "available":
        return "comparison_inconclusive", str(record.get("evaluator_reason") or "evaluator_context_unavailable")
    aligned, alignment_reason = _state_alignment(record)
    if not aligned:
        return "comparison_inconclusive", alignment_reason

    legal_audit = record.get("legal_action_audit")
    legal_audit = legal_audit if isinstance(legal_audit, dict) else {}
    legal_types = legal_audit.get("legal_action_types")
    if not isinstance(legal_types, list):
        return "comparison_inconclusive", "ppo_legal_action_mask_unavailable"
    legal_names = {
        _action_name(item.get("name", item.get("id"))) if isinstance(item, dict)
        else _action_name(item)
        for item in legal_types
    }
    legal_names.discard(None)
    if action_kind not in legal_names:
        return "action_illegal", "action_absent_from_exact_ppo_legal_action_set"

    contextual = record.get("contextual")
    contextual = contextual if isinstance(contextual, dict) else {}
    candidates = contextual.get("candidates")
    if not isinstance(candidates, list):
        return "comparison_inconclusive", "evaluator_candidate_list_unavailable"
    matches = [candidate for candidate in candidates
               if isinstance(candidate, dict) and _action_name(candidate.get("kind")) == action_kind]
    if not matches:
        generation = record.get("candidate_generation")
        generation = generation if isinstance(generation, dict) else {}
        reason_key = "buy_xp_coverage_reason" if action_kind == "BUY_XP" else "hold_coverage_reason"
        reason = generation.get(reason_key)
        return "candidate_absent", str(reason or "candidate_not_materialized_without_generation_reason")
    eligible = [candidate for candidate in matches if candidate.get("eligible") is True]
    if eligible:
        return "candidate_eligible", "candidate_present_and_eligible"
    reasons = sorted({str(candidate.get("rejection_reason") or "eligibility_not_proven")
                      for candidate in matches})
    return "candidate_present_ineligible", ";".join(reasons)

def build_contextual_ppo_evaluator_audit(evaluator_audit: dict) -> dict:
    """Assess same-decision evidence and legality; never declares strategic superiority."""
    totals: Counter[str] = Counter()
    by_action: dict[str, Counter] = defaultdict(Counter)
    by_round: dict[str, Counter] = defaultdict(Counter)
    by_strategy: dict[str, Counter] = defaultdict(Counter)
    by_phase: dict[str, Counter] = defaultdict(Counter)
    legal_set_relations: Counter[str] = Counter()
    positioning_comparison_counts: Counter[str] = Counter()
    evaluator_status_counts: Counter[str] = Counter()
    alignment_reason_counts: Counter[str] = Counter()
    candidate_coverage_by_action: dict[str, Counter] = defaultdict(Counter)
    candidate_coverage_reason_counts: dict[str, Counter] = defaultdict(Counter)
    stale_evaluator_context_count = 0
    examples = []
    for record in evaluator_audit.get("records", ()) or ():
        if not isinstance(record, dict):
            continue
        totals["decision_contexts"] += 1
        evaluator_status = str(record.get("evaluator_status") or "not_provided").strip().lower()
        evaluator_status_counts[evaluator_status] += 1
        stale_evaluator_context_count += int("stale" in evaluator_status)
        aligned, alignment_reason = _state_alignment(record)
        alignment_reason_counts[alignment_reason] += 1
        if not aligned:
            assessment = "inconclusive_state_or_identity"
            totals[assessment] += 1
        else:
            ppo_legal, ppo_source = _ppo_legality(record)
            evaluator_legal, evaluator_source = _evaluator_legality(record)
            if ppo_legal is True and evaluator_legal is False:
                assessment = "ppo_legality_advantage"
            elif ppo_legal is False and evaluator_legal is True:
                assessment = "evaluator_legality_advantage"
            elif ppo_legal is True and evaluator_legal is True:
                ppo_action = _action_name(record.get("action_name"))
                evaluator = record.get("contextual") or {}
                evaluator_action = _action_name(evaluator.get("recommended_action"))
                assessment = (
                    "legal_action_kind_agreement" if ppo_action == evaluator_action
                    else "legal_action_kind_divergence_inconclusive"
                )
            else:
                assessment = "inconclusive_legality_evidence"
            totals[assessment] += 1
        ppo_action = _action_name(record.get("action_name")) or "UNKNOWN"
        round_key = str(record.get("round", "unknown"))
        strategy = str(record.get("strategy") or "unknown")
        state_before = record.get("state_before") or {}
        decision_context = record.get("decision_context") or {}
        phase = str(state_before.get("stage") or decision_context.get("stage") or "unknown")
        by_action[ppo_action][assessment] += 1
        by_round[round_key][assessment] += 1
        by_strategy[strategy][assessment] += 1
        by_phase[phase][assessment] += 1
        legal_set_relation = (
            _legal_action_set_relation(record) if aligned else "state_not_aligned"
        )
        legal_set_relations[legal_set_relation] += 1
        positioning = record.get("positioning_policy_comparison")
        positioning_status = "inconclusive"
        positioning_reason = "positioning_comparison_missing"
        if isinstance(positioning, dict):
            positioning_identity = positioning.get("identity")
            evaluator_identity = record.get("evaluator_identity")
            # The proposal's sequence is strategic_context_sequence. Do not
            # compare it with the composition-diagnostic stream sequence or
            # PPO player_decision_sequence; the producer helper already checked
            # it against the exact native snapshot used for this sampled action.
            positioning_identity_aligned = (
                isinstance(positioning_identity, dict)
                and isinstance(evaluator_identity, dict)
                and all(
                    positioning_identity.get(key) == evaluator_identity.get(key)
                    for key in (
                        "match_id", "player_id", "round", "sequence",
                        "composition_id", "composition_version",
                    )
                )
            )
            exact_policy_action = (
                record.get("action_match_status") == "matched"
                and record.get("action_source") in {"policy", "ppo"}
            )
            if not exact_policy_action or record.get("evaluator_status") != "available":
                positioning_reason = "ppo_action_or_evaluator_not_exactly_correlated"
            elif not positioning_identity_aligned:
                positioning_reason = "positioning_identity_not_aligned_with_evaluator"
            elif positioning.get("comparison_available") is not True:
                positioning_reason = str(positioning.get("reason") or "positioning_evidence_inconclusive")
                if positioning_reason == "no_selected_deploy_or_move_recommendation":
                    positioning_status = "not_applicable"
            else:
                candidate_status = positioning.get("status")
                if candidate_status in {"match", "divergence"}:
                    positioning_status = candidate_status
                    positioning_reason = str(positioning.get("reason") or candidate_status)
                else:
                    positioning_reason = "unknown_positioning_comparison_status"
        positioning_comparison_counts[positioning_status] += 1
        for candidate_kind in ("BUY_XP", "HOLD"):
            coverage_status, coverage_reason = _candidate_coverage_status(record, candidate_kind)
            candidate_coverage_by_action[candidate_kind][coverage_status] += 1
            candidate_coverage_reason_counts[candidate_kind][coverage_reason] += 1
        if len(examples) < 50:
            legal_audit = record.get("legal_action_audit") or {}
            rewards = record.get("reward_components") or {}
            state_after = record.get("state_after") or {}
            contextual = record.get("contextual") or {}
            examples.append({
                "player_id": record.get("player_id"),
                "round": record.get("round"),
                "player_decision_sequence": record.get("player_decision_sequence"),
                "decision_sequence": record.get("decision_sequence"),
                "ppo_action": record.get("action_name"),
                "ppo_action_parameters": record.get("action"),
                "evaluator_action": contextual.get("recommended_action"),
                "evaluator_champion_id": contextual.get("recommended_champion_id"),
                "assessment": assessment,
                "state_alignment": alignment_reason,
                "ppo_legality": _ppo_legality(record) if aligned else (None, "not_evaluated"),
                "evaluator_legality": _evaluator_legality(record) if aligned else (None, "not_evaluated"),
                "ppo_action_validation": legal_audit.get("chosen_action_fully_validated"),
                "strategy": record.get("strategy"),
                "state_before": {
                    key: state_before.get(key)
                    for key in ("hp", "gold", "level", "xp", "win_streak", "loss_streak", "board_power")
                    if state_before.get(key) is not None
                },
                "phase": phase,
                "legal_action_set_relation": legal_set_relation,
                "legal_action_types": legal_audit.get("legal_action_types") or [],
                "action_mask_before": record.get("action_mask_before"),
                "evaluator_candidates": [
                    {
                        "kind": item.get("kind"),
                        "champion_id": item.get("champion_id"),
                        "eligible": item.get("eligible"),
                        "total_score": ((item.get("components") or {}).get("total_score")
                                        if isinstance(item.get("components"), dict) else None),
                    }
                    for item in (contextual.get("candidates") or [])
                    if isinstance(item, dict)
                ],
                "observed_ppo_reward": {
                    key: rewards.get(key) for key in ("action", "combat", "placement", "returned_reward")
                    if rewards.get(key) is not None
                },
                "observed_placement_after": state_after.get("placement"),
                "observed_hp_after": state_after.get("hp"),
                "outcome_interpretation": "observed_after_ppo_action_only_not_counterfactual",
                "positioning_comparison": {
                    "status": positioning_status,
                    "reason": positioning_reason,
                    "evidence": positioning if isinstance(positioning, dict) else None,
                },
            })
    combat_snapshot_audit = audit_combat_snapshot_records(evaluator_audit.get("records", ()) or ())
    return {
        "schema_version": 1,
        "decision_context_count": totals["decision_contexts"],
        "assessment_counts": dict(sorted((key, value) for key, value in totals.items() if key != "decision_contexts")),
        "by_action": {key: dict(sorted(value.items())) for key, value in sorted(by_action.items())},
        "by_round": {key: dict(sorted(value.items())) for key, value in sorted(by_round.items())},
        "by_strategy": {key: dict(sorted(value.items())) for key, value in sorted(by_strategy.items())},
        "by_phase": {key: dict(sorted(value.items())) for key, value in sorted(by_phase.items())},
        "legal_action_set_relation_counts": dict(sorted(legal_set_relations.items())),
        "positioning_comparison_counts": dict(sorted(positioning_comparison_counts.items())),
        "evaluator_status_counts": dict(sorted(evaluator_status_counts.items())),
        "stale_evaluator_context_count": stale_evaluator_context_count,
        "alignment_reason_counts": dict(sorted(alignment_reason_counts.items())),
        "candidate_coverage_by_action": {
            action: dict(sorted(counts.items()))
            for action, counts in sorted(candidate_coverage_by_action.items())
        },
        "candidate_coverage_reason_counts": {
            action: dict(sorted(counts.items()))
            for action, counts in sorted(candidate_coverage_reason_counts.items())
        },
        "examples": examples,
        "combat_snapshot_audit": combat_snapshot_audit,
        "limitations": [
            "Vantagem PPO/Evaluator neste relatório significa somente evidência de legalidade da ação no mesmo estado, não superioridade estratégica.",
            "A reconciliação dos conjuntos compara tipos de ação; a validade de parâmetros e campeões depende das evidências específicas preservadas por decisão.",
            "Divergências entre duas ações legais são inconclusivas sem um contrafactual independente.",
            "Reward, HP e colocação são resultados observados após a ação PPO; não estimam o resultado que a recomendação do Evaluator teria produzido.",
            "A recomendação do Evaluator nunca é tratada como label, verdade de referência ou alvo de treinamento.",
        ],
    }


def format_contextual_ppo_evaluator_audit(audit: dict) -> str:
    lines = [
        "# Comparação contextual PPO × Evaluator",
        "",
        f"- Contextos analisados: {audit.get('decision_context_count', 0)}",
        "",
        "## Avaliação ex-ante no mesmo estado",
        "",
        "| Classificação | Decisões |",
        "|---|---:|",
    ]
    for status, count in sorted((audit.get("assessment_counts") or {}).items()):
        lines.append(f"| {status} | {count} |")
    lines.extend([
        "",
        f"- Contextos stale identificados pelo status de origem: {audit.get('stale_evaluator_context_count', 0)}.",
        "",
        "### Status de disponibilidade do Evaluator",
        "",
        "| Status | Contextos |",
        "|---|---:|",
    ])
    for status, count in sorted((audit.get("evaluator_status_counts") or {}).items()):
        lines.append(f"| {status} | {count} |")
    lines.extend(["", "### Motivos de alinhamento", ""])
    for reason, count in sorted((audit.get("alignment_reason_counts") or {}).items()):
        lines.append(f"- {reason}: {count}")
    lines.extend([
        "",
        "Vantagem de legalidade não significa superioridade estratégica. Quando ambas as ações são legais e divergem, a conclusão permanece inconclusiva. Contextos stale ou sem identidade exata ficam fora da comparação ex-ante.",
        "",
        "## Cobertura de BUY_XP e HOLD",
        "",
        "Classificação restrita a snapshots native-v2 com identidade exata e conjunto legal PPO disponível. Ausência não é tratada como ilegalidade; stale e comparação inconclusiva permanecem separados.",
        "",
        "| Ação | Status de cobertura | Decisões |",
        "|---|---|---:|",
    ])
    for action, counts in sorted((audit.get("candidate_coverage_by_action") or {}).items()):
        for status, count in sorted(counts.items()):
            lines.append(f"| {action} | {status} | {count} |")
    lines.extend(["", "### Motivos", ""])
    for action, reasons in sorted((audit.get("candidate_coverage_reason_counts") or {}).items()):
        for reason, count in sorted(reasons.items()):
            lines.append(f"- {action} / {reason}: {count}")
    lines.extend([
        "",
        "## Por tipo de ação PPO",
        "",
        "| Ação | Classificação | Decisões |",
        "|---|---|---:|",
    ])
    for action, counts in sorted((audit.get("by_action") or {}).items()):
        for status, count in sorted(counts.items()):
            lines.append(f"| {action} | {status} | {count} |")
    lines.extend([
        "",
        "## Por estratégia observada",
        "",
        "| Estratégia | Classificação | Decisões |",
        "|---|---|---:|",
    ])
    for strategy, counts in sorted((audit.get("by_strategy") or {}).items()):
        for status, count in sorted(counts.items()):
            lines.append(f"| {strategy} | {status} | {count} |")
    lines.extend([
        "",
        "## Por rodada",
        "",
        "| Rodada | Classificação | Decisões |",
        "|---:|---|---:|",
    ])
    for round_value, counts in sorted((audit.get("by_round") or {}).items()):
        for status, count in sorted(counts.items()):
            lines.append(f"| {round_value} | {status} | {count} |")
    lines.extend([
        "",
        "## Por fase",
        "",
        "| Fase | Classificação | Decisões |",
        "|---|---|---:|",
    ])
    for phase, counts in sorted((audit.get("by_phase") or {}).items()):
        for status, count in sorted(counts.items()):
            lines.append(f"| {phase} | {status} | {count} |")
    lines.extend([
        "",
        "## Relação entre conjuntos de tipos de ação legais",
        "",
        "| Relação | Decisões |",
        "|---|---:|",
    ])
    for relation, count in sorted((audit.get("legal_action_set_relation_counts") or {}).items()):
        lines.append(f"| {relation} | {count} |")
    lines.extend([
        "",
        "## Comparação de posicionamento PPO × proposta nativa",
        "",
        "| Resultado | Decisões |",
        "|---|---:|",
    ])
    for status, count in sorted((audit.get("positioning_comparison_counts") or {}).items()):
        lines.append(f"| {status} | {count} |")
    lines.extend([
        "",
        "A comparação usa a identidade exata do snapshot nativo e só classifica correspondência/divergência de origem e destino. Evidência ausente ou desalinhada permanece inconclusiva; a proposta não é enviada à política.",
        "",
        "## Identidade dos snapshots de combate",
        "",
        f"- Decisões avaliadas: {(audit.get('combat_snapshot_audit') or {}).get('decision_count', 0)}",
        f"- Correlacionados por identidade nativa exata: {(audit.get('combat_snapshot_audit') or {}).get('matched_count', 0)}",
        f"- Inconclusivos: {(audit.get('combat_snapshot_audit') or {}).get('inconclusive_count', 0)}",
        "",
        "| Estado | Decisões |",
        "|---|---:|",
        *[
            f"| {status} | {count} |"
            for status, count in sorted(((audit.get("combat_snapshot_audit") or {}).get("status_counts") or {}).items())
        ],
        "",
        "### Motivos",
        "",
        *[
            f"- {reason}: {count}"
            for reason, count in sorted(((audit.get("combat_snapshot_audit") or {}).get("reason_counts") or {}).items())
        ],
        "Snapshots só são associados por identidade nativa explícita; proximidade temporal nunca substitui identidade.",
        "",
        "### Proveniência e identidade observada",
        "",
        "| Jogador | Round | Seq. esperada | Estado | Engine match | Seq. snapshot | Origem | Schema | Timestamp lógico | Motivo |",
        "|---:|---:|---:|---|---|---:|---|---|---:|---|",
        *[
            "| " + " | ".join(str(value if value is not None else "—").replace("|", r"\\|").replace("\\n", " ") for value in (
                item.get("player_id"),
                item.get("round"),
                item.get("decision_sequence"),
                item.get("status"),
                (item.get("snapshot_identity") or {}).get("engine_match_id"),
                (item.get("snapshot_metadata") or {}).get("snapshot_sequence"),
                (item.get("snapshot_metadata") or {}).get("source"),
                (item.get("snapshot_metadata") or {}).get("schema_version"),
                (item.get("snapshot_metadata") or {}).get("timestamp_unix_ms"),
                item.get("reason"),
            )) + " |"
            for item in (audit.get("combat_snapshot_audit") or {}).get("records", [])
        ],
        "",
        "## Evidência contextual das decisões",
        "",
        "| Jogador | Rodada | PPO | Estado antes (HP/ouro/nível) | Ações legais PPO | Alternativas Evaluator (ação/campeão/elegível/score) | Avaliação |",
        "|---:|---:|---|---|---|---|---|",
    ])
    for row in audit.get("examples", []):
        state = row.get("state_before") or {}
        state_label = "/".join(str(state.get(key, "—")) for key in ("hp", "gold", "level"))
        legal_label = ", ".join(
            str(item.get("name") or item.get("id") or "—")
            for item in row.get("legal_action_types", []) if isinstance(item, dict)
        ) or "indisponível"
        candidates_label = "; ".join(
            f"{item.get('kind')}#{item.get('champion_id', '—')}:{item.get('eligible', '—')}:{item.get('total_score', '—')}"
            for item in row.get("evaluator_candidates", [])
        ) or "indisponíveis"
        lines.append(
            f"| {row.get('player_id', '—')} | {row.get('round', '—')} | "
            f"{row.get('ppo_action') or '—'} | {state_label} | {legal_label} | "
            f"{candidates_label} | {row.get('assessment')} |"
        )
    lines.extend([
        "",
        "## Resultados ex-post observados após a ação PPO",
        "",
        "Os campos abaixo descrevem somente o que ocorreu após a ação PPO executada; não são contrafactuais para a recomendação do Evaluator.",
        "",
        "| Jogador | Rodada | Seq. jogador | PPO | PPO params | Evaluator | Campeão evaluator | Classificação ex-ante | Reward observado | HP depois | Colocação depois |",
        "|---:|---:|---:|---|---|---|---:|---|---:|---:|---:|",
    ])
    for row in audit.get("examples", []):
        lines.append(
            f"| {row.get('player_id', '—')} | {row.get('round', '—')} | "
            f"{row.get('player_decision_sequence', '—')} | {row.get('ppo_action') or '—'} | "
            f"{row.get('ppo_action_parameters') or '—'} | {row.get('evaluator_action') or '—'} | "
            f"{row.get('evaluator_champion_id') or '—'} | {row.get('assessment')} | "
            f"{(row.get('observed_ppo_reward') or {}).get('returned_reward', '—')} | "
            f"{row.get('observed_hp_after', '—')} | {row.get('observed_placement_after', '—')} |"
        )
    lines.extend(["", "## Limitações", ""])
    lines.extend(f"- {item}" for item in audit.get("limitations", []))
    return "\n".join(lines) + "\n"
