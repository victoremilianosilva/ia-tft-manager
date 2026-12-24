"""Offline provenance helpers for forced/fallback action audit (issue #825).

These helpers are opt-in/offline; they add no instrumentation to the PPO hot path.
"""
from __future__ import annotations
from collections.abc import Mapping, Sequence
from typing import Any

FALLBACK_REASON_ALIASES = {
    "preparation_timeout": "timeout", "timeout": "timeout",
    "viewer_backline_fallback_at_5s": "backline_positioning_fallback",
    "backline_fallback": "backline_positioning_fallback",
    "backline_positioning_fallback": "backline_positioning_fallback",
    "eliminated_seat": "eliminated_player", "eliminated_player": "eliminated_player",
    "no_positive_movement_reward": "no_positive_action", "no_positive_action": "no_positive_action",
    "forced_pass": "forced_pass", "forced_move_bench": "forced_move_bench",
}
KNOWN_FALLBACK_REASONS = frozenset(FALLBACK_REASON_ALIASES.values())

def normalize_fallback_reason(reason: Any) -> str:
    """Canonicalize a known reason; missing/unrecognized causes remain UNKNOWN."""
    if not isinstance(reason, str) or not reason.strip():
        return "UNKNOWN"
    return FALLBACK_REASON_ALIASES.get(reason.strip().lower(), "UNKNOWN")

def _action(value: Any) -> list[int] | None:
    if isinstance(value, Sequence) and not isinstance(value, (str, bytes)):
        if all(isinstance(item, int) and not isinstance(item, bool) for item in value):
            return [int(item) for item in value]
    return None

def build_forced_action_provenance(event: Mapping[str, Any], *, policy_decision: Mapping[str, Any] | None = None, trajectory_valid: bool = False, optimization_valid: bool = False) -> dict[str, Any]:
    """Build an audit row without guessing policy identity from execution."""
    if not isinstance(event, Mapping):
        raise TypeError("execution event must be a mapping")
    if optimization_valid and not trajectory_valid:
        raise ValueError("optimization_valid must be a subset of trajectory_valid")
    source = policy_decision if isinstance(policy_decision, Mapping) else None
    source_name = str(event.get("action_source", event.get("source", ""))).strip().lower()
    is_fallback = (
        event.get("execution_status") in {"forced", "fallback", "forced_fallback"}
        or event.get("handler_applied") is False
        or event.get("fallback_reason") is not None
        or event.get("forced") is True
        or source_name in {"forced", "fallback", "heuristic", "environment"}
    )
    proposed = _action(source.get("action")) if source is not None else None
    requested = _action(event.get("requested_action"))
    executed = _action(event.get("effective_action"))
    if executed is None:
        executed = _action(event.get("executed_action"))
    reason_raw = event.get("fallback_reason", event.get("fallback_reason_code"))
    eligible = bool(optimization_valid and not is_fallback and source is not None)
    return {
        "decision_sequence": source.get("decision_sequence") if source else event.get("source_player_decision_sequence"),
        "policy_decision_sequence": source.get("decision_sequence") if source else None,
        "policy_decision_present": source is not None,
        "proposed_action": proposed, "requested_action": requested, "executed_action": executed,
        "is_fallback": bool(is_fallback), "fallback_reason_raw": reason_raw,
        "fallback_reason": normalize_fallback_reason(reason_raw) if is_fallback else None,
        "trajectory_valid": bool(trajectory_valid), "optimization_valid": bool(optimization_valid),
        "policy_loss_eligible": eligible, "policy_stats_eligible": eligible,
        "reward_source_note": "valid environment reward may remain in trajectory accounting; fallback is excluded from sampled-action policy loss and behavior statistics",
    }

def validate_forced_action_provenance(record: Mapping[str, Any]) -> None:
    """Fail closed if fallback executions are marked as sampled PPO decisions."""
    if not isinstance(record, Mapping):
        raise TypeError("forced action provenance record must be a mapping")
    if record.get("is_fallback") is True and (record.get("policy_loss_eligible") is True or record.get("policy_stats_eligible") is True):
        raise ValueError("fallback execution cannot be eligible for PPO policy loss/stats")
    if record.get("policy_loss_eligible") is True and record.get("policy_decision_present") is not True:
        raise ValueError("policy loss eligibility requires an exact sampled policy decision")
    if record.get("optimization_valid") is True and record.get("trajectory_valid") is not True:
        raise ValueError("optimization_valid must be a subset of trajectory_valid")
    if record.get("is_fallback") is True and record.get("fallback_reason") not in KNOWN_FALLBACK_REASONS | {"UNKNOWN"}:
        raise ValueError("fallback reason must be canonical or UNKNOWN")
