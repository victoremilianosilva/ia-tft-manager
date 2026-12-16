"""Fail-closed tactical positioning assessment from explicit native threat evidence."""
from __future__ import annotations

from collections.abc import Mapping
from math import isfinite
from typing import Any

from viewer.board_geometry import (
    BOARD_COLUMNS, BOARD_GEOMETRY_ID, BOARD_GEOMETRY_VERSION,
    BOARD_POSITION_FORMULA, BOARD_ROWS, BOARD_SLOTS, validate_geometry_contract,
)


def assess_positioning_context(
    unit: Mapping[str, Any], slot: int, state: Mapping[str, Any]
) -> dict[str, Any]:
    """Assess direct slot threat only when the snapshot supplies complete evidence.

    This intentionally does not infer attack reach, enemy intent, or phase from
    role names. The producer must publish a versioned context with complete
    threat coverage for the same decision snapshot.
    """
    result = {
        "status": "inconclusive",
        "reason": "positioning_threat_context_unavailable",
        "phase": None,
        "slot": slot if type(slot) is int and 0 <= slot < BOARD_SLOTS else None,
        "attack_range": None,
        "threatened": None,
        "evidence_source": "unavailable",
    }
    if not isinstance(unit, Mapping) or not isinstance(state, Mapping):
        result["reason"] = "invalid_unit_or_state"
        return result

    native_snapshot = state.get("native_state_snapshot")
    native_snapshot = native_snapshot if isinstance(native_snapshot, Mapping) else state
    if not validate_geometry_contract(native_snapshot):
        result["reason"] = "native_board_geometry_unverified"
        return result

    context = state.get("positioning_context")
    if not isinstance(context, Mapping):
        return result
    if type(context.get("schema_version")) is not int or context.get("schema_version") != 1:
        result["reason"] = "unsupported_positioning_context_schema"
        return result
    context_geometry = (
        context.get("board_geometry_id") == BOARD_GEOMETRY_ID
        and type(context.get("board_geometry_version")) is int
        and context.get("board_geometry_version") == BOARD_GEOMETRY_VERSION
        and type(context.get("board_rows")) is int
        and context.get("board_rows") == BOARD_ROWS
        and type(context.get("board_columns")) is int
        and context.get("board_columns") == BOARD_COLUMNS
        and context.get("board_position_formula") == BOARD_POSITION_FORMULA
    )
    if not context_geometry:
        result["reason"] = "positioning_context_geometry_mismatch"
        return result

    native_strategic = state.get("strategic_state")
    identity = context.get("identity")
    if not isinstance(native_strategic, Mapping) or not isinstance(identity, Mapping):
        result["reason"] = "positioning_snapshot_identity_incomplete"
        return result
    expected_identity = {
        "match_id": state.get("engine_match_id", state.get("episode_id")),
        "player_id": state.get("player_id"),
        "round": state.get("round"),
        "sequence": native_strategic.get("strategic_context_sequence"),
        "composition_id": native_strategic.get("active_composition_id"),
        "composition_version": native_strategic.get("active_composition_version"),
    }
    if any(value is None for value in expected_identity.values()):
        result["reason"] = "positioning_snapshot_identity_incomplete"
        return result
    if any(identity.get(key) != value for key, value in expected_identity.items()):
        result["reason"] = "positioning_snapshot_identity_mismatch"
        return result

    phase = context.get("phase")
    if not isinstance(phase, str) or not phase.strip():
        result["reason"] = "positioning_phase_unavailable"
        return result
    normalized_phase = phase.strip().casefold()
    if normalized_phase not in {"planning", "combat"}:
        result["reason"] = "unsupported_positioning_phase"
        result["phase"] = phase
        return result
    if context.get("threat_coverage_complete") is not True:
        result["reason"] = "threat_coverage_incomplete"
        result["phase"] = phase
        return result
    evidence_source = context.get("evidence_source")
    if not isinstance(evidence_source, str) or not evidence_source.strip():
        result["reason"] = "threat_evidence_source_unavailable"
        result["phase"] = phase
        return result

    threatened_slots = context.get("threatened_board_slots")
    if not isinstance(threatened_slots, list):
        result["reason"] = "threatened_slots_unavailable"
        result["phase"] = phase
        return result
    if any(type(value) is not int or not 0 <= value < BOARD_SLOTS for value in threatened_slots):
        result["reason"] = "threatened_slots_invalid"
        result["phase"] = phase
        return result
    if type(slot) is not int or not 0 <= slot < BOARD_SLOTS:
        result["reason"] = "board_slot_invalid"
        result["phase"] = phase
        return result

    raw_range = unit.get("attack_range")
    if raw_range is None:
        profile = unit.get("combat_profile")
        raw_range = profile.get("attack_range") if isinstance(profile, Mapping) else None
    if isinstance(raw_range, bool) or not isinstance(raw_range, (int, float)) or not isfinite(float(raw_range)) or raw_range <= 0:
        result["reason"] = "unit_attack_range_unavailable"
        result["phase"] = phase
        return result

    threatened = slot in set(threatened_slots)
    result.update({
        "status": "threatened" if threatened else "clear",
        "reason": "slot_in_complete_threat_map" if threatened else "slot_absent_from_complete_threat_map",
        "phase": phase,
        "assessment_scope": "predicted" if normalized_phase == "planning" else "observed",
        "attack_range": float(raw_range),
        "threatened": threatened,
        "evidence_source": str(context.get("evidence_source") or "native_positioning_context"),
    })
    return result
