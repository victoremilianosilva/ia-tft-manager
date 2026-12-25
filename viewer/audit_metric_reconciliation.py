"""Reconcile audit metrics while preserving each source's sequence scope."""
from __future__ import annotations

from typing import Any


def _count(mapping: dict[str, Any] | None, key: str) -> int | None:
    value = mapping.get(key) if isinstance(mapping, dict) else None
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def build_metric_reconciliation(
    *,
    decision_context: dict[str, Any] | None = None,
    integrated: dict[str, Any] | None = None,
    session_events: dict[str, Any] | None = None,
    evaluator_decisions: dict[str, Any] | None = None,
    contextual_evaluator: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Expose source-scoped counts; never compare unrelated sequence domains."""
    decision_context = decision_context or {}
    integrated = integrated or {}
    session_events = session_events or {}
    evaluator_decisions = evaluator_decisions or {}
    contextual_evaluator = contextual_evaluator or {}

    sequence_scopes = [
        {
            "scope": "player_decision_sequence",
            "source": "decision_context_metrics",
            "count": _count(decision_context, "player_sequence_gap_count"),
            "unit": "gaps within each player's PPO decision sequence",
            "comparable": False,
        },
        {
            "scope": "engine_global_sequence",
            "source": "integrated_audit_metrics",
            "count": _count(integrated, "sequence_gap_count"),
            "unit": "missing values in the global Engine event sequence",
            "comparable": False,
        },
        {
            "scope": "session_event_sequence",
            "source": "session_event_metrics",
            "count": _count(session_events, "sequence_gap_count"),
            "unit": "missing values in the persisted Viewer session-event sequence",
            "comparable": False,
        },
    ]
    available_scopes = [item for item in sequence_scopes if item["count"] is not None]
    sequence_status = (
        "distinct_scopes_not_expected_to_match"
        if len(available_scopes) > 1
        else "partial_evidence"
    )

    context_stream_records = _count(decision_context, "record_count")
    contexts = _count(evaluator_decisions, "decision_context_count")
    actions = _count(evaluator_decisions, "ppo_action_count")
    matched = _count(evaluator_decisions, "matched_action_count")
    context_stream_delta = (
        context_stream_records - contexts
        if context_stream_records is not None and contexts is not None else None
    )
    reconciliation = evaluator_decisions.get("reconciliation")
    if not isinstance(reconciliation, dict):
        reconciliation = {}
    action_match_delta = actions - matched if actions is not None and matched is not None else None
    unmatched = max(0, action_match_delta) if action_match_delta is not None else None
    overmatched = max(0, -action_match_delta) if action_match_delta is not None else None

    status_counts = evaluator_decisions.get("evaluator_status_counts")
    if not isinstance(status_counts, dict):
        status_counts = {}
    contextual_status_counts = contextual_evaluator.get("evaluator_status_counts")
    if not isinstance(contextual_status_counts, dict):
        contextual_status_counts = {}
    coverage = evaluator_decisions.get("coverage")
    if not isinstance(coverage, dict):
        coverage = {}
    action_origin_counts = coverage.get("actions_by_source")
    action_origin_counts_available = isinstance(action_origin_counts, dict)
    if not action_origin_counts_available:
        action_origin_counts = {}
    action_origin_counts = {
        str(source): int(count)
        for source, count in action_origin_counts.items()
        if isinstance(count, (int, float))
    }

    return {
        "schema_version": 2,
        "sequence_scopes": sequence_scopes,
        "sequence_reconciliation_status": sequence_status,
        "decision_matching": {
            "context_stream_record_count": context_stream_records,
            "policy_decision_context_count": contexts,
            "context_stream_minus_policy_context_delta": context_stream_delta,
            "ppo_action_count": actions,
            "unverified_action_source_event_count": _count(evaluator_decisions, "unverified_action_source_event_count"),
            "total_action_event_count": _count(evaluator_decisions, "total_action_event_count"),
            "execution_event_context_match_count": _count(evaluator_decisions, "execution_event_context_match_count"),
            "forced_or_fallback_context_match_count": _count(evaluator_decisions, "forced_or_fallback_context_match_count"),
            "action_source_unavailable_context_match_count": _count(evaluator_decisions, "action_source_unavailable_context_match_count"),
            "action_origin_counts": dict(sorted(action_origin_counts.items())),
            "forced_or_fallback_action_count": action_origin_counts.get("forced_or_fallback") if action_origin_counts_available else None,
            "action_source_unavailable_count": action_origin_counts.get("unavailable") if action_origin_counts_available else None,
            "matched_action_count": matched,
            "native_v2_matched_action_count": _count(evaluator_decisions, "native_v2_matched_action_count"),
            "legacy_matched_action_count": _count(evaluator_decisions, "legacy_matched_action_count"),
            "action_minus_matched_delta": action_match_delta,
            "unmatched_action_count": unmatched,
            "overmatched_action_count": overmatched,
            "identity_mismatch_count": _count(evaluator_decisions, "identity_mismatch_count"),
            "evaluator_reason_counts": dict(sorted(
                (evaluator_decisions.get("evaluator_reason_counts") or {}).items()
            )),
            "reconciliation_categories": dict(sorted(reconciliation.items())),
            "inference_without_action_reason_counts": dict(sorted(
                (evaluator_decisions.get("inference_without_action_reason_counts") or {}).items()
            )),
            "action_without_context_reason_counts": dict(sorted(
                (evaluator_decisions.get("action_without_context_reason_counts") or {}).items()
            )),
        },
        "evaluator_availability": {
            "source_status_counts": dict(sorted(status_counts.items())),
            "source_reason_counts": dict(sorted(
                (evaluator_decisions.get("evaluator_reason_counts") or {}).items()
            )),
            "contextual_status_counts": dict(sorted(contextual_status_counts.items())),
            "stale_context_count": _count(contextual_evaluator, "stale_evaluator_context_count"),
            "alignment_reason_counts": dict(sorted(
                (contextual_evaluator.get("alignment_reason_counts") or {}).items()
            )),
        },
        "scope_notes": [
            "Lacunas de player_decision_sequence são calculadas separadamente por jogador e contam apenas sequências PPO observadas.",
            "Lacunas de engine_global_sequence pertencem ao contador global de eventos do Engine; não são o mesmo domínio da sequência local do jogador.",
            "Lacunas de session_event_sequence pertencem ao contador de persistência do Viewer.",
            "Esses contadores não devem ser somados nem comparados como se compartilhassem a mesma origem, início ou granularidade.",
            "O contador do stream de contexto e o número de policy_decision_context são exibidos separadamente; qualquer delta permanece visível para investigação.",
            "Decisões sem pareamento são detalhadas pelas categorias do reconciliation do correlator, além da diferença entre ações PPO e pares exatos; não são promovidas a pareamentos por proximidade temporal.",
            "ppo_action_count e matched_action_count incluem somente eventos com action_source=policy; eventos forçados/fallback e de origem desconhecida permanecem em contadores de execução separados.",
            "execution_event_context_match_count mede eventos de execução correlacionados por identidade exata, independentemente da origem; não equivale a decisões PPO pareadas.",
            "Contagens de identidade native-v2 e legacy permanecem separadas; identidade legacy nunca é promovida a pareamento exato.",
            "Contextos stale permanecem indisponíveis para comparação ex-ante e nunca são tratados como dados válidos ou como zero.",
        ],
    }


def format_metric_reconciliation(audit: dict[str, Any]) -> str:
    lines = [
        "# Reconciliação de métricas da auditoria",
        "",
        f"- Estado da reconciliação de sequências: `{audit.get('sequence_reconciliation_status', 'unknown')}`.",
        "",
        "## Sequências por domínio",
        "",
        "| Domínio | Origem | Lacunas | O que mede |",
        "|---|---|---:|---|",
    ]
    for item in audit.get("sequence_scopes", []):
        count = item.get("count")
        lines.append(
            f"| {item.get('scope')} | {item.get('source')} | "
            f"{count if count is not None else 'indisponível'} | {item.get('unit')} |"
        )
    lines.extend(["", "## Pareamento de decisões", "", "| Métrica | Registros |", "|---|---:|"])
    matching = audit.get("decision_matching") or {}
    for key in (
        "context_stream_record_count", "policy_decision_context_count",
        "context_stream_minus_policy_context_delta", "ppo_action_count",
        "unverified_action_source_event_count", "total_action_event_count",
        "execution_event_context_match_count", "forced_or_fallback_context_match_count",
        "action_source_unavailable_context_match_count", "forced_or_fallback_action_count",
        "action_source_unavailable_count", "matched_action_count", "native_v2_matched_action_count",
        "legacy_matched_action_count", "action_minus_matched_delta",
        "unmatched_action_count", "overmatched_action_count",
        "identity_mismatch_count",
    ):
        value = matching.get(key)
        lines.append(f"| {key} | {value if value is not None else 'indisponível'} |")
    for source, count in sorted((matching.get("action_origin_counts") or {}).items()):
        lines.append(f"| origem da ação: {source} | {count} |")
    for category, count in sorted((matching.get("reconciliation_categories") or {}).items()):
        lines.append(f"| reconciliação: {category} | {count} |")
    for category, count in sorted((matching.get("inference_without_action_reason_counts") or {}).items()):
        lines.append(f"| inferência sem ação: {category} | {count} |")
    for category, count in sorted((matching.get("action_without_context_reason_counts") or {}).items()):
        lines.append(f"| ação sem contexto: {category} | {count} |")
    availability = audit.get("evaluator_availability") or {}
    stale_count = availability.get("stale_context_count")
    stale_label = stale_count if stale_count is not None else "indisponível"
    lines.extend([
        "",
        "## Disponibilidade do Evaluator",
        "",
        f"- Contextos stale explicitamente identificados: {stale_label}.",
        "",
        "| Status do contexto | Quantidade |",
        "|---|---:|",
    ])
    for status, count in sorted((availability.get("contextual_status_counts") or {}).items()):
        lines.append(f"| {status} | {count} |")
    lines.extend([
        "",
        "### Status no correlator de decisão exata",
        "",
        "| Status | Decisões |",
        "|---|---:|",
    ])
    for status, count in sorted((availability.get("source_status_counts") or {}).items()):
        lines.append(f"| {status} | {count} |")
    lines.extend(["", "### Motivos reportados pelo correlator", ""])
    for reason, count in sorted((availability.get("source_reason_counts") or {}).items()):
        lines.append(f"- {reason}: {count}")
    lines.extend(["", "### Motivos de desalinhamento", ""])
    for reason, count in sorted((availability.get("alignment_reason_counts") or {}).items()):
        lines.append(f"- {reason}: {count}")
    lines.extend(["", "## Escopo e interpretação", ""])
    lines.extend(f"- {note}" for note in audit.get("scope_notes", []))
    return "\n".join(lines) + "\n"
