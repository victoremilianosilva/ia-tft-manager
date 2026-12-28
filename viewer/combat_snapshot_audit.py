"""Strict, read-only combat snapshot correlation for Viewer audits.

Snapshots are joined only by explicit native identity. There is deliberately no
timestamp/proximity fallback and this module is not imported by PPO inference.
"""
from __future__ import annotations

from collections import Counter
import math
from typing import Any, Iterable


def _first(mapping: dict, *keys: str) -> Any:
    for key in keys:
        value = mapping.get(key)
        if value is not None:
            return value
    return None


def _identity(snapshot: dict) -> dict:
    return {
        "engine_match_id": _first(snapshot, "engine_match_id", "match_id"),
        "player_id": snapshot.get("player_id"),
        "round": snapshot.get("round"),
        "decision_sequence": _first(snapshot, "engine_decision_sequence", "decision_sequence"),
        "strategic_context_sequence": _first(snapshot, "strategic_context_sequence", "sequence"),
        "lobby_id": snapshot.get("lobby_id"),
        "engine_instance_id": snapshot.get("engine_instance_id"),
        "episode_id": snapshot.get("episode_id"),
        "schema_version": _first(snapshot, "schema_version", "contract_version"),
        "source": _first(snapshot, "source", "source_namespace", "producer"),
        "snapshot_sequence": snapshot.get("snapshot_sequence"),
        "timestamp_unix_ms": snapshot.get("timestamp_unix_ms"),
    }


def classify_combat_snapshot(snapshot: Any, expected: dict) -> tuple[str, str, dict | None]:
    """Return (status, reason, identity); never infer identity from event timing."""
    if snapshot is None:
        return "missing", "combat_snapshot_not_recorded", None
    if not isinstance(snapshot, dict):
        return "invalid", "combat_snapshot_not_an_object", None

    validation = snapshot.get("validation")
    if snapshot.get("valid") is False or (
        isinstance(validation, dict) and validation.get("valid") is False
    ):
        reason = (
            validation.get("reason") if isinstance(validation, dict) else None
        ) or snapshot.get("invalid_reason") or "combat_snapshot_validation_failed"
        return "invalid", str(reason), _identity(snapshot)

    if snapshot.get("stale") is True:
        return "stale", str(snapshot.get("stale_reason") or "combat_snapshot_marked_stale"), _identity(snapshot)

    identity = _identity(snapshot)
    required = {
        "engine_match_id": expected.get("engine_match_id"),
        "player_id": expected.get("player_id"),
        "round": expected.get("round"),
        "decision_sequence": expected.get("decision_sequence"),
    }
    missing = [key for key, value in required.items() if value is None or identity.get(key) is None]
    if missing:
        return "missing", "identity_fields_missing:" + ",".join(missing), identity

    # Reject malformed identity values instead of coercing strings/numbers.
    for key in ("player_id", "round", "decision_sequence"):
        if type(identity[key]) is not int or identity[key] < 0:
            return "invalid", f"invalid_identity_field:{key}", identity
    if isinstance(identity["engine_match_id"], bool) or not isinstance(identity["engine_match_id"], (str, int)):
        return "invalid", "invalid_identity_field:engine_match_id", identity
    if isinstance(identity["engine_match_id"], str) and not identity["engine_match_id"].strip():
        return "invalid", "invalid_identity_field:engine_match_id", identity

    # A provided lobby/engine-instance/episode is part of the identity contract.
    optional_identity = (
        "lobby_id", "engine_instance_id", "episode_id",
        "strategic_context_sequence", "snapshot_sequence",
    )
    for key in optional_identity:
        expected_value = expected.get(key)
        actual_value = identity.get(key)
        if expected_value is not None and actual_value is None:
            return "missing", f"identity_fields_missing:{key}", identity
        if expected_value is not None and actual_value != expected_value:
            return "identity_incompatible", f"identity_mismatch:{key}", identity

    for key in ("engine_match_id", "player_id", "round", "decision_sequence"):
        if identity[key] != expected[key]:
            return "identity_incompatible", f"identity_mismatch:{key}", identity

    # A snapshot with an explicit incomplete roster or absent validity evidence is
    # not upgraded to a valid tactical snapshot merely because its IDs match.
    if type(identity["player_id"]) is not int or identity["player_id"] < 0:
        return "invalid", "invalid_identity_field:player_id", identity
    if type(identity["round"]) is not int or identity["round"] <= 0:
        return "invalid", "invalid_identity_field:round", identity
    if type(identity["decision_sequence"]) is not int or identity["decision_sequence"] <= 0:
        return "invalid", "invalid_identity_field:decision_sequence", identity
    if isinstance(identity["engine_match_id"], int) and identity["engine_match_id"] <= 0:
        return "invalid", "invalid_identity_field:engine_match_id", identity

    opponent_id = snapshot.get("opponent_id")
    if type(opponent_id) is not int or opponent_id < 0 or opponent_id == identity["player_id"]:
        return "invalid", "opponent_identity_missing_or_invalid", identity
    player_hp, opponent_hp = snapshot.get("player_hp"), snapshot.get("opponent_hp")
    if (
        isinstance(player_hp, bool) or not isinstance(player_hp, (int, float))
        or isinstance(opponent_hp, bool) or not isinstance(opponent_hp, (int, float))
        or not math.isfinite(player_hp) or not math.isfinite(opponent_hp)
        or player_hp < 0 or opponent_hp < 0
    ):
        return "invalid", "combat_hp_missing_or_invalid", identity
    player_units = snapshot.get("player_unit_ids")
    opponent_units = snapshot.get("opponent_unit_ids")
    if (
        snapshot.get("player_roster_complete") is not True
        or snapshot.get("opponent_roster_complete") is not True
        or not isinstance(player_units, list) or not player_units
        or not isinstance(opponent_units, list) or not opponent_units
    ):
        return "invalid", "combat_roster_incomplete", identity
    if (
        any(not isinstance(unit_id, str) or not unit_id.strip() for unit_id in player_units + opponent_units)
        or len(set(player_units)) != len(player_units)
        or len(set(opponent_units)) != len(opponent_units)
        or set(player_units).intersection(opponent_units)
    ):
        return "invalid", "combat_unit_identity_missing_duplicate_or_shared", identity
    return "matched", "exact_native_combat_identity", identity


def audit_combat_snapshot_records(records: Iterable[dict]) -> dict:
    """Audit snapshots embedded in decision records; absence stays a first-class result."""
    counts: Counter[str] = Counter()
    reasons: Counter[str] = Counter()
    examples = []
    for record in records or ():
        if not isinstance(record, dict):
            continue
        diagnostic = record.get("diagnostic_identity")
        diagnostic = diagnostic if isinstance(diagnostic, dict) else {}
        evaluator = record.get("evaluator_identity")
        evaluator = evaluator if isinstance(evaluator, dict) else {}
        expected = {
            "engine_match_id": _first(diagnostic, "engine_match_id", "match_id"),
            "player_id": record.get("player_id", diagnostic.get("player_id")),
            "round": record.get("round", diagnostic.get("round")),
            "decision_sequence": _first(diagnostic, "decision_sequence", "sequence"),
            "strategic_context_sequence": record.get("strategic_context_sequence"),
            "lobby_id": record.get("lobby_id"),
            "engine_instance_id": (
                _first(diagnostic, "engine_instance_id", "engine_instance")
                if _first(diagnostic, "engine_instance_id", "engine_instance") is not None
                else record.get("engine_instance_id")
            ),
            "episode_id": diagnostic.get("episode_id"),
        }
        snapshot = record.get("combat_snapshot")
        if snapshot is None:
            assessment = record.get("combat_start_threat_assessment")
            if isinstance(assessment, dict):
                snapshot = assessment.get("combat_snapshot", assessment.get("snapshot"))
        status, reason, identity = classify_combat_snapshot(snapshot, expected)
        counts[status] += 1
        reasons[reason] += 1
        if len(examples) < 100:
            examples.append({
                "player_id": expected["player_id"],
                "round": expected["round"],
                "decision_sequence": expected["decision_sequence"],
                "status": status,
                "reason": reason,
                "expected_identity": expected,
                "snapshot_identity": identity,
                "snapshot_metadata": ({
                    "source": identity.get("source"),
                    "schema_version": identity.get("schema_version"),
                    "snapshot_sequence": identity.get("snapshot_sequence"),
                    "timestamp_unix_ms": identity.get("timestamp_unix_ms"),
                    "metadata_status": (
                        "complete" if identity.get("source") is not None and identity.get("schema_version") is not None
                        else "partial_or_unavailable"
                    ),
                } if identity is not None else None),
            })
    total = sum(counts.values())
    return {
        "schema_version": 1,
        "decision_count": total,
        "status_counts": dict(sorted(counts.items())),
        "reason_counts": dict(sorted(reasons.items())),
        "matched_count": counts["matched"],
        "inconclusive_count": total - counts["matched"],
        "records": examples,
        "correlation_policy": "exact_native_identity_only_no_temporal_proximity_fallback",
        "limitations": [
            "A matched snapshot proves identity correlation, not tactical-model accuracy.",
            "Snapshot source, schema version and logical timestamp are reported as metadata; absent metadata is not synthesized.",
            "Missing lobby/engine/decision identity remains missing; no identity is synthesized.",
            "Combat evidence and Evaluator recommendations remain diagnostic-only and are not PPO inputs or training labels.",
        ],
    }
