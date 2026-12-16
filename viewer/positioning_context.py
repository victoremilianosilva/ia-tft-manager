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



def find_combat_snapshot_for_decision(
    combat_snapshots: Any,
    *,
    match_id: Any,
    player_id: Any,
    round_number: Any,
    decision_sequence: Any,
    player_decision_sequence: Any,
) -> tuple[Mapping[str, Any] | None, str]:
    """Select only the combat evidence emitted for this exact native decision.

    Combat events are delivered in the StepResult that advances the Viewer to
    the next observation. Match/player identity alone is insufficient: stale
    events from an earlier round or decision must never be attached to a new
    PPO movement action.
    """
    expected = {
        "match_id": match_id,
        "player_id": player_id,
        "round": round_number,
        "decision_sequence": decision_sequence,
        "player_decision_sequence": player_decision_sequence,
    }
    if (
        not isinstance(combat_snapshots, list)
        or any(type(value) is not int or value < 0 for value in expected.values())
        or expected["decision_sequence"] <= 0
        or expected["player_decision_sequence"] <= 0
        or expected["round"] <= 0
    ):
        return None, "combat_decision_identity_unavailable"

    matching = [
        item for item in combat_snapshots
        if isinstance(item, Mapping)
        and all(
            type(item.get(key)) is int and item.get(key) == value
            for key, value in expected.items()
        )
    ]
    if len(matching) == 1:
        return matching[0], "exact_native_decision_match"
    if not matching:
        return None, "combat_snapshot_decision_identity_mismatch"
    return None, "ambiguous_combat_snapshots_for_decision"

def assess_combat_start_threat(
    slot: int, combat_snapshot: Mapping[str, Any]
) -> dict[str, Any]:
    """Resolve a board slot against native combat-start basic-attack evidence.

    The result is deliberately limited to the simulator's initial state. It
    validates matchup identity/orientation and retains every attacking unit's
    UUID, transformed origin, range, selected target, and Manhattan distance.
    """
    result: dict[str, Any] = {
        "status": "inconclusive",
        "reason": "combat_threat_snapshot_unavailable",
        "phase": None,
        "slot": slot if type(slot) is int and 0 <= slot < BOARD_SLOTS else None,
        "combat_sequence": None,
        "threatened": None,
        "threat_sources": [],
        "evidence_source": "unavailable",
    }
    if not isinstance(combat_snapshot, Mapping):
        result["reason"] = "invalid_combat_snapshot"
        return result
    if type(slot) is not int or not 0 <= slot < BOARD_SLOTS:
        result["reason"] = "board_slot_invalid"
        return result
    if combat_snapshot.get("contract_id") != "tft.combat-snapshot.v2":
        result["reason"] = "unsupported_combat_snapshot_contract"
        return result
    if combat_snapshot.get("phase") != "combat":
        result["reason"] = "combat_phase_unavailable"
        return result

    matchup = combat_snapshot.get("matchup")
    if not isinstance(matchup, Mapping):
        result["reason"] = "matchup_identity_unavailable"
        return result
    player_side = matchup.get("player_side")
    opponent_side = matchup.get("opponent_side")
    player_transform = matchup.get("player_transform_id")
    opponent_transform = matchup.get("opponent_transform_id")
    orientation_valid = (
        (player_side == 0 and opponent_side == 1
         and player_transform == "identity" and opponent_transform == "mirror_columns")
        or
        (player_side == 1 and opponent_side == 0
         and player_transform == "mirror_columns" and opponent_transform == "identity")
    )
    if (
        matchup.get("contract_id") != "tft.matchup-board-orientation"
        or type(matchup.get("contract_version")) is not int
        or matchup.get("contract_version") != 1
        or not isinstance(matchup.get("matchup_id"), str)
        or not matchup.get("matchup_id")
        or not orientation_valid
    ):
        result["reason"] = "matchup_orientation_invalid"
        return result
    sequence = combat_snapshot.get("combat_sequence")
    round_number = combat_snapshot.get("round")
    sequence_fields = (
        "decision_sequence", "player_decision_sequence",
        "opponent_decision_sequence", "strategic_context_sequence",
        "opponent_strategic_context_sequence",
    )
    if (
        type(sequence) is not int or sequence <= 0
        or type(round_number) is not int or round_number <= 0
        or any(
            type(combat_snapshot.get(key)) is not int or combat_snapshot.get(key) <= 0
            for key in sequence_fields
        )
    ):
        result["reason"] = "combat_phase_sequence_incomplete"
        return result
    identity_fields = ("match_id", "player_id", "opponent_id", "round",
                       "decision_sequence", "combat_sequence")
    if any(
        type(matchup.get(key)) is not int
        or matchup.get(key) != combat_snapshot.get(key)
        for key in identity_fields
    ):
        result["reason"] = "matchup_identity_sequence_mismatch"
        return result
    if combat_snapshot.get("phase_source") != "TFTEngine::resolve_combats":
        result["reason"] = "combat_phase_source_unverified"
        return result
    if matchup.get("threat_coverage_contract_id") != "tft.basic-attack-threat-coverage":
        result["reason"] = "unsupported_threat_coverage_contract"
        return result
    if type(matchup.get("threat_coverage_contract_version")) is not int or matchup.get(
        "threat_coverage_contract_version"
    ) != 1:
        result["reason"] = "unsupported_threat_coverage_version"
        return result
    if (
        matchup.get("threat_coverage_scope") != "combat_start_basic_attacks_only"
        or matchup.get("distance_metric") != "manhattan"
        or matchup.get("threat_coverage_complete") is not True
    ):
        result["reason"] = "threat_coverage_incomplete"
        return result

    coverage = matchup.get("player_threat_coverage")
    if not isinstance(coverage, Mapping) or coverage.get("complete") is not True:
        result["reason"] = "player_threat_coverage_incomplete"
        return result
    if (
        coverage.get("attacker_side") != opponent_side
        or coverage.get("attacker_transform_id") != opponent_transform
        or coverage.get("distance_metric") != "manhattan"
        or coverage.get("range_comparison") != "distance <= attack_range"
    ):
        result["reason"] = "player_threat_coverage_orientation_invalid"
        return result
    threats = coverage.get("threats")
    threatened_slots = coverage.get("threatened_target_slots")
    player_units = combat_snapshot.get("player_units")
    opponent_units = combat_snapshot.get("opponent_units")
    if (
        not isinstance(threats, list) or not threats
        or not isinstance(threatened_slots, list)
        or not isinstance(player_units, list) or not player_units
        or not isinstance(opponent_units, list) or not opponent_units
    ):
        result["reason"] = "threat_coverage_payload_missing"
        return result
    if any(type(value) is not int or not 0 <= value < BOARD_SLOTS for value in threatened_slots):
        result["reason"] = "threatened_slots_invalid"
        return result

    def _unit_index(units: list[Any]) -> dict[str, tuple[int, int, int]]:
        indexed: dict[str, tuple[int, int, int]] = {}
        for item in units:
            if not isinstance(item, Mapping):
                return {}
            uuid = item.get("unit_uuid")
            slot_value = item.get("source_board_position")
            x_value = item.get("combat_x")
            y_value = item.get("combat_y")
            if (
                not isinstance(uuid, str) or not uuid
                or type(slot_value) is not int or not 0 <= slot_value < BOARD_SLOTS
                or type(x_value) is not int or not 0 <= x_value < BOARD_COLUMNS
                or type(y_value) is not int or not 0 <= y_value < BOARD_ROWS
                or uuid in indexed
            ):
                return {}
            indexed[uuid] = (slot_value, x_value, y_value)
        return indexed

    player_unit_index = _unit_index(player_units)
    opponent_unit_index = _unit_index(opponent_units)
    if (
        len(player_unit_index) != len(player_units)
        or len(opponent_unit_index) != len(opponent_units)
    ):
        result["reason"] = "combat_roster_identity_invalid"
        return result

    sources: list[dict[str, Any]] = []
    observed_attacker_uuids: set[str] = set()
    reconstructed_threatened_slots: set[int] = set()
    for threat in threats:
        if not isinstance(threat, Mapping):
            result["reason"] = "threat_origin_invalid"
            return result
        origin = threat.get("origin")
        raw_range = threat.get("attack_range")
        combat_x = origin.get("combat_x") if isinstance(origin, Mapping) else None
        combat_y = origin.get("combat_y") if isinstance(origin, Mapping) else None
        if (
            not isinstance(origin, Mapping)
            or not isinstance(origin.get("unit_uuid"), str)
            or not origin.get("unit_uuid")
            or type(origin.get("engine_unit_id")) is not int
            or type(origin.get("source_board_slot")) is not int
            or not 0 <= origin.get("source_board_slot") < BOARD_SLOTS
            or type(combat_x) is not int or not 0 <= combat_x < BOARD_COLUMNS
            or type(combat_y) is not int or not 0 <= combat_y < BOARD_ROWS
            or origin.get("side") != opponent_side
            or origin.get("transform_id") != opponent_transform
            or origin.get("unit_uuid") not in opponent_unit_index
            or opponent_unit_index.get(origin.get("unit_uuid")) != (
                origin.get("source_board_slot"), combat_x, combat_y
            )
            or origin.get("unit_uuid") in observed_attacker_uuids
            or isinstance(raw_range, bool)
            or not isinstance(raw_range, (int, float))
            or not isfinite(float(raw_range))
            or raw_range < 0
        ):
            result["reason"] = "threat_origin_or_range_invalid"
            return result
        observed_attacker_uuids.add(origin["unit_uuid"])
        selected = threat.get("selected_target")
        selected_distance = None
        if isinstance(selected, Mapping):
            target_uuid = selected.get("unit_uuid")
            target_slot = selected.get("source_board_slot")
            target_x = selected.get("combat_x")
            target_y = selected.get("combat_y")
            target_roster = player_unit_index.get(target_uuid) if isinstance(target_uuid, str) else None
            if (
                target_roster is None
                or target_roster[0] != target_slot
                or type(target_x) is not int or not 0 <= target_x < BOARD_COLUMNS
                or type(target_y) is not int or not 0 <= target_y < BOARD_ROWS
                or target_roster[1:] != (target_x, target_y)
            ):
                result["reason"] = "threat_target_identity_or_position_invalid"
                return result
            distance = selected.get("distance")
            expected_distance = abs(combat_x - target_x) + abs(combat_y - target_y)
            if type(distance) is not int or distance < 0 or distance != expected_distance:
                result["reason"] = "threat_manhattan_distance_mismatch"
                return result
            selected_distance = distance
        if isinstance(selected, Mapping) and selected.get("in_attack_range") is True:
            target_slot = selected.get("source_board_slot")
            if (
                type(target_slot) is not int or not 0 <= target_slot < BOARD_SLOTS
                or selected_distance is None or selected_distance > raw_range
                or threat.get("can_attack") is not True
            ):
                result["reason"] = "threat_distance_or_target_invalid"
                return result
            reconstructed_threatened_slots.add(target_slot)
            if target_slot == slot:
                sources.append({
                    "attacker_unit_uuid": origin["unit_uuid"],
                    "attacker_engine_unit_id": origin["engine_unit_id"],
                    "attacker_board_slot": origin["source_board_slot"],
                    "attacker_combat_position": {"x": combat_x, "y": combat_y},
                    "attacker_transform_id": origin["transform_id"],
                    "attack_range": float(raw_range),
                    "distance": distance,
                    "target_unit_uuid": selected["unit_uuid"],
                    "target_board_slot": target_slot,
                })
        elif isinstance(selected, Mapping) and selected.get("in_attack_range") is not False:
            result["reason"] = "selected_target_range_status_invalid"
            return result

    if (
        observed_attacker_uuids != set(opponent_unit_index)
        or reconstructed_threatened_slots != set(threatened_slots)
    ):
        result["reason"] = "threat_map_and_origin_records_disagree"
        return result
    result.update({
        "status": "threatened" if slot in set(threatened_slots) else "clear",
        "reason": "slot_in_complete_combat_start_threat_map"
            if slot in set(threatened_slots)
            else "slot_absent_from_complete_combat_start_threat_map",
        "phase": "combat",
        "assessment_scope": "observed_combat_start_basic_attacks_only",
        "combat_sequence": sequence,
        "decision_sequence": combat_snapshot["decision_sequence"],
        "player_decision_sequence": combat_snapshot["player_decision_sequence"],
        "opponent_decision_sequence": combat_snapshot["opponent_decision_sequence"],
        "strategic_context_sequence": combat_snapshot["strategic_context_sequence"],
        "opponent_strategic_context_sequence": combat_snapshot["opponent_strategic_context_sequence"],
        "round": round_number,
        "threatened": slot in set(threatened_slots),
        "threat_sources": sources,
        "evidence_source": "native_combat_snapshot",
    })
    return result
