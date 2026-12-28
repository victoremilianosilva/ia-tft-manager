"""JSONL ingestion and decision-level audit helpers for Composition Intelligence."""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

from viewer.partitioned_artifacts import iter_partitioned_raw_jsonl_lines
from typing import Any, Iterable, Iterator
try:
    from viewer.composition_pivot_audit import audit_composition_pivots
except ImportError:
    from composition_pivot_audit import audit_composition_pivots


def iter_diagnostic_jsonl(
    path: str | Path, errors: list[str] | None = None
) -> Iterator[dict[str, Any]]:
    """Yield validated diagnostic records one physical JSONL line at a time."""
    collected_errors = errors if errors is not None else []
    decoder = json.JSONDecoder()
    for line_number, raw_line in enumerate(iter_partitioned_raw_jsonl_lines(path), 1):
        try:
            source = raw_line.decode("utf-8-sig" if line_number == 1 else "utf-8")
        except UnicodeDecodeError as exc:
            collected_errors.append(f"Linha {line_number}: UTF-8 inválido ({exc}).")
            continue
        position = 0
        while position < len(source):
            while position < len(source):
                if source[position].isspace():
                    position += 1
                    continue
                if source.startswith("\\n", position):
                    position += 2
                    continue
                if source.startswith("\\r", position):
                    position += 2
                    continue
                break
            if position >= len(source):
                break
            try:
                value, end = decoder.raw_decode(source, position)
            except json.JSONDecodeError as exc:
                collected_errors.append(f"Linha {line_number}: JSON inválido ({exc.msg}).")
                break
            position = end
            if not isinstance(value, dict):
                collected_errors.append(f"Linha {line_number}: registro precisa ser um objeto JSON.")
                continue
            if not isinstance(value.get("diagnostics"), dict):
                collected_errors.append(
                    f"Linha {line_number}: campo 'diagnostics' ausente ou inválido; registro ignorado."
                )
                continue
            yield value


def load_diagnostic_jsonl(path: str | Path) -> tuple[list[dict[str, Any]], list[str]]:
    """Compatibility wrapper; prefer iter_diagnostic_jsonl for streaming consumers."""
    errors: list[str] = []
    records = list(iter_diagnostic_jsonl(path, errors))
    return records, errors

def _snapshot_review_key(record: dict[str, Any]) -> tuple:
    payload = record.get("diagnostics") or {}
    decision = payload.get("composition_decision") or {}
    transition = payload.get("transition_plan") or {}
    return (
        record.get("player_id", -1),
        record.get("round"),
        record.get("composition_version"),
        decision.get("decision"),
        transition.get("to"),
    )


def _intent_identity_status(record: dict[str, Any]) -> str:
    required = {
        "match_id": record.get("match_id"), "player_id": record.get("player_id"),
        "round": record.get("round"), "sequence": record.get("sequence"),
        "composition_id": record.get("composition_id"),
        "composition_version": record.get("composition_version"),
    }
    missing = [name for name, value in required.items() if value is None]
    if missing:
        return "identity_incomplete:" + ",".join(missing)
    if (
        type(required["player_id"]) is not int or required["player_id"] < 0
        or type(required["round"]) is not int or required["round"] <= 0
        or type(required["sequence"]) is not int or required["sequence"] <= 0
        or type(required["composition_version"]) is not int or required["composition_version"] < 0
    ):
        return "identity_invalid"
    return "identity_complete"


def _intent_key(record: dict[str, Any], unit: dict[str, Any], fallback_index: int | None = None) -> tuple:
    reasons = unit.get("reasons") or []
    reason_codes = tuple(sorted(
        str(reason.get("code", "")) for reason in reasons if isinstance(reason, dict)
    ))
    return (
        record.get("match_id"), record.get("engine_match_id"), record.get("player_id", -1),
        record.get("round"), record.get("sequence"), record.get("player_sequence"),
        record.get("composition_id"), record.get("composition_version"),
        unit.get("champion_id"), unit.get("intent"), unit.get("relation"),
        unit.get("target_star"), reason_codes,
        fallback_index if _intent_identity_status(record) != "identity_complete" else None,
    )


class ReplayableDiagnosticRecords:
    """Re-open the source JSONL for each consumer instead of retaining every record."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.errors: list[str] = []
        self._first_pass = True

    def __bool__(self) -> bool:
        return self.path.is_file()

    def __iter__(self) -> Iterator[dict[str, Any]]:
        errors = self.errors if self._first_pass else []
        self._first_pass = False
        yield from iter_diagnostic_jsonl(self.path, errors)


def audit_diagnostic_records(
    records: Iterable[dict[str, Any]], errors: list[str] | None = None
) -> dict[str, Any]:
    """Aggregate one pass over diagnostic records without retaining source envelopes."""
    # CompositionDiagnostics.sequence is stream-global. It must never be
    # grouped by player: interleaved records from other players are not gaps.
    # Validate player_sequence within each player's own namespace instead.
    player_sequence_counts: dict[Any, Counter[int]] = defaultdict(Counter)
    player_last_sequence: dict[Any, int] = {}
    player_out_of_order = 0
    global_sequence_counts: Counter[int] = Counter()
    global_last_sequence: int | None = None
    global_out_of_order = 0
    version_last_by_player: dict[Any, int] = {}
    version_regressions = 0
    stale_count = 0
    stale_reasons: Counter[str] = Counter()
    availability_status_counts: Counter[str] = Counter()
    availability_reason_counts: Counter[str] = Counter()
    schema_version_counts: Counter[str] = Counter()
    intents: Counter[str] = Counter()
    observed_intents: Counter[str] = Counter()
    intent_field_coverage: dict[str, Counter[str]] = defaultdict(Counter)
    candidates: Counter[str] = Counter()
    evidence_quality: Counter[str] = Counter()
    transitions: list[dict[str, Any]] = []
    pivot_records: list[dict[str, Any]] = []
    correlations: list[dict[str, Any]] = []
    recommendation_count = 0
    reviews: dict[tuple, dict[str, Any]] = {}
    unique_intents: dict[tuple, dict[str, Any]] = {}
    record_count = 0
    has_player_sequences = False

    for record in records:
        if not isinstance(record, dict):
            continue
        record_count += 1
        schema_version = record.get("schema_version")
        schema_version_counts["legacy" if schema_version is None else str(schema_version)] += 1
        player_id = record.get("player_id", -1)
        sequence = record.get("sequence")
        if type(sequence) is int:
            global_sequence_counts[sequence] += 1
            if global_last_sequence is not None and sequence < global_last_sequence:
                global_out_of_order += 1
            global_last_sequence = sequence

        player_sequence = record.get("player_sequence")
        if type(player_sequence) is int:
            has_player_sequences = True
            player_sequence_counts[player_id][player_sequence] += 1
            previous = player_last_sequence.get(player_id)
            if previous is not None and player_sequence < previous:
                player_out_of_order += 1
            player_last_sequence[player_id] = player_sequence

        version = record.get("composition_version")
        previous_version = version_last_by_player.get(player_id)
        if type(version) is int and type(previous_version) is int and version < previous_version:
            version_regressions += 1
        # Preserve adjacency semantics: a missing version breaks the comparison chain.
        version_last_by_player[player_id] = version

        stale = bool(record.get("stale"))
        stale_reason = str(record.get("stale_reason") or "").strip()
        availability_status = str(record.get("availability_status") or "").strip().lower()
        availability_reason = str(record.get("availability_reason") or "").strip()
        legacy_no_active = stale and stale_reason.casefold() in {
            "no active composition", "no_active_composition", "waiting for active composition"
        }
        if availability_status not in {"available", "stale", "not_evaluated"}:
            if legacy_no_active:
                availability_status = "not_evaluated"
                availability_reason = "no_active_composition"
            else:
                availability_status = "stale" if stale else "available"
        if not availability_reason:
            availability_reason = stale_reason if availability_status == "stale" else ""
        availability_status_counts[availability_status] += 1
        if availability_status == "stale":
            stale_count += 1
            stale_reasons[stale_reason or "sem motivo informado"] += 1
        elif availability_status == "not_evaluated":
            availability_reason_counts[availability_reason or "sem motivo informado"] += 1

        payload = record.get("diagnostics") or {}
        pivot_records.append({
            "match_id": record.get("match_id"), "player_id": player_id,
            "sequence": sequence, "round": record.get("round"),
            "composition_version": record.get("composition_version"),
            "stale": stale, "stale_reason": stale_reason,
            "availability_status": availability_status,
            "availability_reason": availability_reason,
            "diagnostics": {
                "published_transition": payload.get("published_transition"),
                "transition_plan": payload.get("transition_plan"),
                "composition_decision": payload.get("composition_decision"),
                "lineup_plan": payload.get("lineup_plan"),
                "evidence": payload.get("evidence"),
            },
        })
        review_key = _snapshot_review_key(record)
        review = reviews.setdefault(review_key, {
            "player_id": player_id,
            "round": record.get("round"),
            "composition_version": record.get("composition_version"),
            "decision": (payload.get("composition_decision") or {}).get("decision", "UNKNOWN"),
            "target": (payload.get("transition_plan") or {}).get("to"),
            "first_sequence": sequence,
            "last_sequence": sequence,
            "observations": 0,
        })
        review["observations"] += 1
        if isinstance(sequence, int):
            if not isinstance(review.get("first_sequence"), int) or sequence < review["first_sequence"]:
                review["first_sequence"] = sequence
            if not isinstance(review.get("last_sequence"), int) or sequence > review["last_sequence"]:
                review["last_sequence"] = sequence

        for unit in payload.get("unit_intentions", []) or []:
            if not isinstance(unit, dict):
                continue
            intent = str(unit.get("intent") or "UNKNOWN")
            observed_intents[intent] += 1
            identity_status = _intent_identity_status(record)
            snapshot_status = (
                "stale" if availability_status == "stale"
                else "not_evaluated" if availability_status == "not_evaluated"
                else "available"
            )
            position = unit.get("position", unit.get("board_position"))
            if position is None:
                positions = unit.get("board_positions")
                position = positions if isinstance(positions, list) and positions else None
            position_status = (
                "available" if position is not None
                else "unavailable" if unit.get("on_board") is True
                else "not_applicable"
            )
            field_values = {
                "champion_id": unit.get("champion_id"), "intent": unit.get("intent"),
                "copies_owned": unit.get("copies_owned"), "copies_by_star": unit.get("copies_by_star"),
                "highest_star": unit.get("highest_star"), "target_star": unit.get("target_star"),
                "position": position,
            }
            for field, value in field_values.items():
                intent_field_coverage[field]["present" if value is not None else "missing"] += 1
            intent_field_coverage["identity"][identity_status] += 1
            intent_field_coverage["snapshot"][snapshot_status] += 1
            intent_field_coverage["position"][position_status] += 1
            key = _intent_key(record, unit, record_count)
            item = unique_intents.setdefault(key, {
                "match_id": record.get("match_id"), "player_id": player_id,
                "round": record.get("round"), "sequence": sequence,
                "composition_id": record.get("composition_id"),
                "composition_version": record.get("composition_version"),
                "identity_status": identity_status, "snapshot_status": snapshot_status,
                "champion_id": unit.get("champion_id"), "intent": intent,
                "relation": unit.get("relation", "UNKNOWN"), "priority": unit.get("priority"),
                "confidence_not_probability": unit.get("confidence_not_probability"),
                "copies_owned": unit.get("copies_owned"), "copies_by_star": unit.get("copies_by_star"),
                "copies_in_shop": unit.get("copies_in_shop"),
                "affordable_shop_copies": unit.get("affordable_shop_copies"),
                "copies_toward_next_star": unit.get("copies_toward_next_star"),
                "copies_needed_for_next_star": unit.get("copies_needed_for_next_star"),
                "highest_star": unit.get("highest_star"), "target_star": unit.get("target_star"),
                "on_board": unit.get("on_board"), "position": position,
                "position_status": position_status, "sale_restricted": unit.get("sale_restricted"),
                "reasons": unit.get("reasons") or [],
                "first_sequence": sequence, "last_sequence": sequence, "observations": 0,
            })
            item["observations"] += 1
            for field in (
                "relation", "priority", "confidence_not_probability", "copies_owned",
                "copies_by_star", "copies_in_shop", "affordable_shop_copies",
                "copies_toward_next_star", "copies_needed_for_next_star",
                "highest_star", "target_star", "on_board", "sale_restricted", "reasons",
            ):
                item[field] = unit.get(field)
            if position is not None:
                item["position"], item["position_status"] = position, "available"
            if isinstance(sequence, int):
                if not isinstance(item.get("first_sequence"), int) or sequence < item["first_sequence"]:
                    item["first_sequence"] = sequence
                if not isinstance(item.get("last_sequence"), int) or sequence > item["last_sequence"]:
                    item["last_sequence"] = sequence

        action = payload.get("action_recommendation") or {}
        if action.get("recommended_action") is not None:
            recommendation_count += 1
        for candidate in action.get("candidates", []) or []:
            if isinstance(candidate, dict):
                candidates[str(candidate.get("disposition") or "unknown")] += 1
                if candidate.get("selected"):
                    candidates["selected"] += 1
        evidence = payload.get("evidence") or {}
        for section in ("economy", "board", "items"):
            metadata = (evidence.get(section) or {}).get("metadata") or {}
            if metadata.get("quality") is not None:
                evidence_quality[str(metadata["quality"])] += 1
        transition = payload.get("published_transition")
        if isinstance(transition, dict):
            transitions.append({
                "from": transition.get("previous_composition_id"),
                "to": transition.get("new_composition_id"),
                "previous_version": transition.get("previous_version"),
                "new_version": transition.get("new_version"),
                "round": record.get("round"),
                "player_id": player_id,
            })
        correlation = payload.get("recommendation_to_later_outcome")
        if isinstance(correlation, dict):
            correlations.append(correlation)

    duplicate_sequences = sorted(
        (
            (player, sequence)
            for player, counts in player_sequence_counts.items()
            for sequence, count in counts.items()
            if count > 1
        ),
        key=lambda item: (str(item[0]), item[1]),
    )
    global_duplicate_sequences = sorted(
        sequence for sequence, count in global_sequence_counts.items() if count > 1
    )
    for item in unique_intents.values():
        intents[item["intent"]] += 1
    return {
        "record_count": record_count,
        "parse_errors": list(errors or []),
        "stale_count": stale_count,
        "stale_reasons": stale_reasons,
        "availability_status_counts": availability_status_counts,
        "availability_reason_counts": availability_reason_counts,
        "schema_version_counts": schema_version_counts,
        "duplicate_sequences": duplicate_sequences,
        "out_of_order_sequences": player_out_of_order,
        "sequence_validation_scope": "per_player" if has_player_sequences else "global_stream_only",
        "global_duplicate_sequences": global_duplicate_sequences,
        "global_out_of_order_sequences": global_out_of_order,
        "version_regressions": version_regressions,
        "transitions": transitions,
        "pivot_audit": audit_composition_pivots(pivot_records),
        "intent_counts": intents,
        "observed_intent_counts": observed_intents,
        "intent_field_coverage": {field: dict(sorted(counts.items())) for field, counts in sorted(intent_field_coverage.items())},
        "unique_intent_count": len(unique_intents),
        "unique_intents": list(unique_intents.values()),
        "unique_review_count": len(reviews),
        "reviews": list(reviews.values()),
        "candidate_counts": candidates,
        "evidence_quality": evidence_quality,
        "recommendation_count": recommendation_count,
        "correlation_count": len(correlations),
        "correlations": correlations,
    }

def format_diagnostic_audit(records: list[dict[str, Any]], report: dict[str, Any]) -> str:
    lines = [
        "# Composition Intelligence — auditoria shadow",
        "",
        f"- Snapshots válidos: **{report['record_count']}**",
        f"- Revisões estratégicas únicas (jogador/round/versão/decisão/alvo): **{report['unique_review_count']}**",
        f"- Recomendações registradas: **{report['recommendation_count']}**",
        f"- Snapshots stale: **{report['stale_count']}**",
        f"- Snapshots disponíveis: **{report.get('availability_status_counts', {}).get('available', 0)}**",
        f"- Snapshots não avaliados: **{report.get('availability_status_counts', {}).get('not_evaluated', 0)}**",
        f"- Schemas observados: **{dict(report.get('schema_version_counts', {}))}**",
        f"- Correlações posteriores: **{report['correlation_count']}**",
        f"- Escopo da validação de sequência: **{report.get('sequence_validation_scope', 'global_stream_only')}**",
        f"- Duplicações por jogador (player_sequence): **{report['duplicate_sequences'] or 'nenhuma'}**",
        f"- Inversões por jogador (player_sequence): **{report['out_of_order_sequences']}**",
        f"- Duplicações no contador global: **{report.get('global_duplicate_sequences') or 'nenhuma'}**",
        f"- Inversões no stream global: **{report.get('global_out_of_order_sequences', 0)}**",
        f"- Regressões de versão por jogador: **{report['version_regressions']}**",
        "",
        "## Intenções por unidade — decisões únicas",
        "",
        "As contagens abaixo deduplicam observações repetidas da mesma unidade dentro da mesma revisão estratégica. A contagem de snapshots permanece disponível para comparação.",
        "",
        "| Intenção | Decisões únicas | Observações nos snapshots |",
        "|---|---:|---:|",
    ]
    for name in sorted(set(report["intent_counts"]) | set(report["observed_intent_counts"])):
        lines.append(f"| {name} | {report['intent_counts'][name]} | {report['observed_intent_counts'][name]} |")
    if not report["intent_counts"]:
        lines.append("| sem dados | 0 | 0 |")
    lines.extend([
        "",
        "## Cobertura das intenções por unidade",
        "",
        *[
            f"- {field}: " + ", ".join(f"{status}={count}" for status, count in sorted(counts.items()))
            for field, counts in sorted((report.get("intent_field_coverage") or {}).items())
        ],
        "",
        "## Detalhamento das intenções",
        "",
        "| Jogador | Round | Seq. | Versão | Unidade (ID) | Intenção | Relação | Prioridade | Confiança* | Cópias / estrelas | Posição | Snapshot / identidade | Evidências / justificativas | Snapshots |",
        "|---|---|---:|---:|---:|---|---|---:|---:|---|---|---|---|---:|",
    ])
    for item in sorted(report["unique_intents"], key=lambda x: (
        int(x.get("player_id", -1) or -1), str(x.get("round")), int(x.get("champion_id", -1) or -1)
    )):
        reasons = "; ".join(
            str(reason.get("message") or reason.get("code") or "")
            for reason in (item.get("reasons") or []) if isinstance(reason, dict)
        ) or "sem justificativa registrada"
        lines.append("| " + " | ".join(str(value if value is not None else "—").replace("|", "\\|") for value in (
            f"Jogador {int(item['player_id']) + 1}" if isinstance(item.get("player_id"), int) else item.get("player_id"),
            item.get("round"), item.get("sequence"), item.get("composition_version"), item.get("champion_id"),
            item.get("intent"), item.get("relation"), item.get("priority"),
            item.get("confidence_not_probability"),
            f"{item.get('copies_owned')} / {item.get('copies_by_star')} → {item.get('target_star')}★",
            f"{item.get('position')} ({item.get('position_status')})",
            f"{item.get('snapshot_status')} / {item.get('identity_status')}", reasons, item.get("observations"),
        )) + " |")
    if not report["unique_intents"]:
        lines.append("| — | — | — | — | — | — | — | — | — | — | — | — | Sem intenções disponíveis | 0 |")
    lines.extend([
        "",
        "* Confiança é um score não calibrado, não uma probabilidade.",
        "",
        "## Candidatos de ação",
        "",
    ])
    lines.extend(f"- {k}: {v}" for k, v in sorted(report["candidate_counts"].items()) or [("sem dados", 0)])
    lines.extend(["", "## Qualidade das evidências (enumeração emitida pela fonte)", ""])
    lines.extend(f"- quality={k}: {v}" for k, v in sorted(report["evidence_quality"].items()) or [("sem dados", 0)])
    lines.extend(["", "## Transições publicadas", ""])
    for item in report["transitions"]:
        player = f"Jogador {int(item['player_id']) + 1}" if isinstance(item.get("player_id"), int) else item.get("player_id")
        lines.append(f"- {player}, round {item['round']}: {item['from']} v{item['previous_version']} → {item['to']} v{item['new_version']}")
    if not report["transitions"]:
        lines.append("- Nenhuma transição publicada no arquivo.")
    pivot_audit = report.get("pivot_audit") or {}
    lines.extend(["", "## Trilha de pivots de composição", ""])
    lines.append(f"- Classificações: **{dict(pivot_audit.get('counts', {}))}**")
    lines.append(f"- Pivots confirmados sem origem/destino: **{pivot_audit.get('confirmed_without_endpoints', 0)}**")
    lines.append("- Reversões são sinalizadas como transições observadas, não como erro automático.")
    lines.extend(["", "| Estado | Jogador | Round | Seq. | Origem (versão) | Destino (versão) | Motivo | Custo | Unidades removidas/adicionadas | Reversão |",
                   "|---|---:|---:|---:|---|---|---|---:|---|---|"])
    for pivot in pivot_audit.get("pivots", []):
        identity = pivot.get("identity") or {}
        source = f"{pivot.get('source')} (v{pivot.get('source_version')})"
        target = f"{pivot.get('destination')} (v{pivot.get('destination_version')})"
        units = f"-{pivot.get('source_unit_ids') or []} / +{pivot.get('destination_unit_ids') or []}"
        lines.append("| " + " | ".join(str(value if value is not None else "—").replace("|", "\\|") for value in (
            pivot.get("status"),
            f"Jogador {identity.get('player_id') + 1}" if type(identity.get("player_id")) is int else "—",
            identity.get("round"), identity.get("sequence"), source, target, pivot.get("reason"),
            pivot.get("transition_cost") if pivot.get("transition_cost") is not None else pivot.get("estimated_gold_cost"),
            units, f"sim (seq. {pivot.get('reversal_of_sequence')})" if pivot.get("reversal") else "não",
        )) + " |")
    if not pivot_audit.get("pivots"):
        lines.append("| — | — | — | — | — | — | Sem evidência de pivot | — | — | — |")
    lines.extend(["", "## Correlação com resultados posteriores", ""])
    for item in report["correlations"]:
        lines.append(f"- round {item.get('recommendation_round')} → round {item.get('outcome_round')} (composition v{item.get('composition_version')})")
    if not report["correlations"]:
        lines.append("- Nenhum resultado posterior associado.")
    lines.extend(["", "## Integridade / parsing", ""])
    lines.extend(f"- {e}" for e in report["parse_errors"])
    if not report["parse_errors"]:
        lines.append("- Sem erros de parsing.")
    if report["stale_reasons"]:
        lines.extend(["", "### Motivos de stale", ""])
        lines.extend(f"- {reason}: {count}" for reason, count in sorted(report["stale_reasons"].items()))
    lines.extend([
        "",
        "Resultados posteriores são correlações observacionais, não prova de causalidade.",
        "Este relatório é somente leitura: nenhuma recomendação é executada e nenhuma ação do PPO é alterada.",
        "",
    ])
    return "\n".join(lines)


def format_composition_vs_ppo(
    records: list[dict[str, Any]],
    decision_timeline: list[dict[str, Any]],
    text_log_metrics: dict[str, Any] | None = None,
) -> str:
    ppo_actions: Counter[str] = Counter()
    for decision in decision_timeline:
        name = str(decision.get("action_name") or "").strip()
        if name:
            ppo_actions[name] += 1
    ppo_source = "sem fonte disponível"
    if ppo_actions:
        ppo_source = "timeline estruturada"
    elif text_log_metrics:
        ppo_source = "reconstrução dos logs textuais"
        for metrics in text_log_metrics.values():
            ppo_actions.update(metrics.get("action_counts") or {})
    ci_names = {
        0: "NONE", 1: "BUY_UNIT", 2: "BUY_XP", 3: "REROLL",
        4: "SELL_UNIT", 5: "DEPLOY_OR_MOVE", 6: "HOLD",
    }
    composition_actions: Counter[str] = Counter()
    for record in records:
        action = (record.get("diagnostics") or {}).get("action_recommendation") or {}
        if action.get("recommended_action") is not None:
            try:
                value = int(action["recommended_action"])
            except (TypeError, ValueError):
                continue
            composition_actions[ci_names.get(value, f"UNKNOWN_{value}")] += 1
    unique_reviews = audit_diagnostic_records(records)["unique_review_count"]
    lines = [
        "# Composition Intelligence × PPO — comparação descritiva",
        "",
        f"- Snapshots válidos da Composition Intelligence: **{len(records)}**",
        f"- Revisões estratégicas únicas: **{unique_reviews}**",
        f"- Decisões PPO encontradas na auditoria: **{sum(ppo_actions.values())}** ({ppo_source})",
        "",
        "As recomendações são contadas por snapshot; snapshots repetidos não são decisões independentes. As distribuições não representam correspondência ação-a-ação.",
        "",
        "## Ações executadas pelo PPO",
        "",
    ]
    lines.extend(f"- {name}: {count}" for name, count in sorted(ppo_actions.items()) or [("sem dados", 0)])
    lines.extend(["", "## Recomendações da Composition Intelligence", ""])
    lines.extend(f"- {name}: {count}" for name, count in sorted(composition_actions.items()) or [("sem dados", 0)])
    lines.extend([
        "",
        "## Interpretação",
        "",
        "O PPO é a única fonte das ações executadas; recomendações shadow não são executadas.",
        "Diferenças entre as distribuições não demonstram erro nem causalidade. Considere round, jogador, estado e evidência.",
        "",
    ])
    return "\n".join(lines)
