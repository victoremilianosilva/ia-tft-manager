"""Reconcile audit metrics while preserving each source's sequence scope."""
from __future__ import annotations

from typing import Any


def _count(mapping: dict[str, Any] | None, key: str) -> int | None:
    value = mapping.get(key) if isinstance(mapping, dict) else None
    return int(value) if isinstance(value, (int, float)) else None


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

    contexts = _count(evaluator_decisions, "decision_context_count")
    actions = _count(evaluator_decisions, "ppo_action_count")
    matched = _count(evaluator_decisions, "matched_action_count")
    reconciliation = evaluator_decisions.get("reconciliation")
    if not isinstance(reconciliation, dict):
        reconciliation = {}
    unmatched = max(0, actions - matched) if actions is not None and matched is not None else None

    status_counts = evaluator_decisions.get("evaluator_status_counts")
    if not isinstance(status_counts, dict):
        status_counts = {}
    contextual_status_counts = contextual_evaluator.get("evaluator_status_counts")
    if not isinstance(contextual_status_counts, dict):
        contextual_status_counts = {}

    return {
        "schema_version": 1,
        "sequence_scopes": sequence_scopes,
        "sequence_reconciliation_status": sequence_status,
        "decision_matching": {
            "decision_context_count": contexts,
            "ppo_action_count": actions,
            "matched_action_count": matched,
            "unmatched_action_count": unmatched,
            "identity_mismatch_count": _count(evaluator_decisions, "identity_mismatch_count"),
            "reconciliation_categories": dict(sorted(reconciliation.items())),
        },
        "evaluator_availability": {
            "source_status_counts": dict(sorted(status_counts.items())),
            "contextual_status_counts": dict(sorted(contextual_status_counts.items())),
            "stale_context_count": _count(contextual_evaluator, "stale_evaluator_context_count") or 0,
            "alignment_reason_counts": dict(sorted(
                (contextual_evaluator.get("alignment_reason_counts") or {}).items()
            )),
        },
        "scope_notes": [
            "Lacunas de player_decision_sequence são calculadas separadamente por jogador e contam apenas sequências PPO observadas.",
            "Lacunas de engine_global_sequence pertencem ao contador global de eventos do Engine; não são o mesmo domínio da sequência local do jogador.",
            "Lacunas de session_event_sequence pertencem ao contador de persistência do Viewer.",
            "Esses contadores não devem ser somados nem comparados como se compartilhassem a mesma origem, início ou granularidade.",
            "Decisões sem pareamento são reportadas como ações PPO menos pares exatos; não são promovidas a pareamentos por proximidade temporal.",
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
        "decision_context_count", "ppo_action_count", "matched_action_count",
        "unmatched_action_count", "identity_mismatch_count",
    ):
        value = matching.get(key)
        lines.append(f"| {key} | {value if value is not None else 'indisponível'} |")
    for category, count in sorted((matching.get("reconciliation_categories") or {}).items()):
        lines.append(f"| reconciliação: {category} | {count} |")
    availability = audit.get("evaluator_availability") or {}
    lines.extend([
        "",
        "## Disponibilidade do Evaluator",
        "",
        f"- Contextos stale explicitamente identificados: {availability.get('stale_context_count', 0)}.",
        "",
        "| Status do contexto | Quantidade |",
        "|---|---:|",
    ])
    for status, count in sorted((availability.get("contextual_status_counts") or {}).items()):
        lines.append(f"| {status} | {count} |")
    lines.extend(["", "### Motivos de desalinhamento", ""])
    for reason, count in sorted((availability.get("alignment_reason_counts") or {}).items()):
        lines.append(f"- {reason}: {count}")
    lines.extend(["", "## Escopo e interpretação", ""])
    lines.extend(f"- {note}" for note in audit.get("scope_notes", []))
    return "\n".join(lines) + "\n"
