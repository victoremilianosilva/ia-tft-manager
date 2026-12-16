import pytest

from viewer.positioning_context import assess_positioning_context

from viewer.board_geometry import (
    BOARD_GEOMETRY_ID, BOARD_GEOMETRY_VERSION, BOARD_POSITION_FORMULA,
)


def _positioning_state(context=None):
    state = {
        "board_geometry_id": BOARD_GEOMETRY_ID,
        "board_geometry_version": BOARD_GEOMETRY_VERSION,
        "board_rows": 4,
        "board_columns": 7,
        "board_position_formula": BOARD_POSITION_FORMULA,
    }
    state.update({
        "engine_match_id": 91,
        "player_id": 2,
        "round": 8,
        "strategic_state": {
            "strategic_context_sequence": 31,
            "active_composition_id": "test-comp",
            "active_composition_version": 1,
        },
    })
    if context is not None:
        context = dict(context)
        context.update({
            "board_geometry_id": BOARD_GEOMETRY_ID,
            "board_geometry_version": BOARD_GEOMETRY_VERSION,
            "board_rows": 4,
            "board_columns": 7,
            "board_position_formula": BOARD_POSITION_FORMULA,
            "identity": {
                "match_id": 91, "player_id": 2, "round": 8,
                "sequence": 31, "composition_id": "test-comp",
                "composition_version": 1,
            },
        })
        state["positioning_context"] = context
    return state



@pytest.mark.parametrize("role", ["tank", "carry", "melee", "ranged"])
def test_complete_phase_and_threat_evidence_classifies_the_exact_slot(role):
    unit = {"role": role, "attack_range": 4 if role == "ranged" else 1}
    state = _positioning_state({
        "schema_version": 1,
        "phase": "planning",
        "threat_coverage_complete": True,
        "threatened_board_slots": [17],
        "evidence_source": "native_threat_projection",
    })
    result = assess_positioning_context(unit, 17, state)
    assert result["status"] == "threatened"
    assert result["threatened"] is True
    assert result["phase"] == "planning"
    assert result["attack_range"] == unit["attack_range"]


def test_complete_threat_map_can_confirm_slot_is_not_directly_threatened():
    result = assess_positioning_context(
        {"attack_range": 4},
        24,
        _positioning_state({
            "schema_version": 1, "phase": "combat",
            "threat_coverage_complete": True, "threatened_board_slots": [],
            "evidence_source": "native_threat_projection",
        }),
    )
    assert result["status"] == "clear"
    assert result["threatened"] is False


@pytest.mark.parametrize(
    "context,reason",
    [
        (None, "positioning_threat_context_unavailable"),
        ({"schema_version": 1, "phase": "combat", "threat_coverage_complete": False,
          "threatened_board_slots": [17]}, "threat_coverage_incomplete"),
        ({"schema_version": 1, "phase": "combat", "threat_coverage_complete": True,
          "evidence_source": "native_threat_projection"}, "threatened_slots_unavailable"),
        ({"schema_version": 1, "phase": "combat", "threat_coverage_complete": True,
          "evidence_source": "native_threat_projection",
          "threatened_board_slots": [28]}, "threatened_slots_invalid"),
    ],
)
def test_missing_or_invalid_threat_evidence_is_inconclusive(context, reason):
    state = _positioning_state(context)
    result = assess_positioning_context({"attack_range": 3}, 17, state)
    assert result["status"] == "inconclusive"
    assert result["reason"] == reason


def test_phase_and_attack_range_are_required_even_with_threat_map():
    context = {
        "schema_version": 1, "phase": "planning",
        "threat_coverage_complete": True, "threatened_board_slots": [17],
    }
    assert assess_positioning_context({}, 17, _positioning_state(context))["status"] == "inconclusive"
    context.pop("phase")
    assert assess_positioning_context({"attack_range": 3}, 17, _positioning_state(context))["status"] == "inconclusive"


def _combat_snapshot(threatened_slots=(17,), *, complete=True):
    return {
        "contract_id": "tft.combat-snapshot.v2",
        "match_id": 91,
        "player_id": 2,
        "opponent_id": 5,
        "round": 8,
        "phase": "combat",
        "phase_source": "TFTEngine::resolve_combats",
        "decision_sequence": 31,
        "player_decision_sequence": 31,
        "opponent_decision_sequence": 32,
        "strategic_context_sequence": 31,
        "opponent_strategic_context_sequence": 32,
        "player_units": [{
            "unit_uuid": "ally-uuid", "source_board_position": 17,
            "combat_x": 3, "combat_y": 2,
        }],
        "opponent_units": [{
            "unit_uuid": "enemy-uuid", "source_board_position": 3,
            "combat_x": 3, "combat_y": 0,
        }],
        "combat_sequence": 12,
        "matchup": {
            "contract_id": "tft.matchup-board-orientation",
            "contract_version": 1,
            "matchup_id": "91:8:31:2:5",
            "match_id": 91,
            "player_id": 2,
            "opponent_id": 5,
            "round": 8,
            "decision_sequence": 31,
            "combat_sequence": 12,
            "player_side": 0,
            "opponent_side": 1,
            "player_transform_id": "identity",
            "opponent_transform_id": "mirror_columns",
            "threat_coverage_contract_id": "tft.basic-attack-threat-coverage",
            "threat_coverage_contract_version": 1,
            "threat_coverage_scope": "combat_start_basic_attacks_only",
            "distance_metric": "manhattan",
            "threat_coverage_complete": complete,
            "player_threat_coverage": {
                "attacker_side": 1,
                "attacker_transform_id": "mirror_columns",
                "distance_metric": "manhattan",
                "range_comparison": "distance <= attack_range",
                "complete": complete,
                "threatened_target_slots": list(threatened_slots),
                "threats": [{
                    "origin": {
                        "engine_unit_id": 41,
                        "unit_uuid": "enemy-uuid",
                        "source_board_slot": 3,
                        "combat_x": 3,
                        "combat_y": 0,
                        "side": 1,
                        "transform_id": "mirror_columns",
                    },
                    "attack_range": 2.0,
                    "can_attack": True,
                    "selected_target": {
                        "unit_uuid": "ally-uuid",
                        "source_board_slot": 17,
                        "combat_x": 3,
                        "combat_y": 2,
                        "distance": 2,
                        "in_attack_range": True,
                    },
                }],
            },
        },
    }


def test_combat_start_threat_is_traced_to_enemy_uuid_origin_and_range():
    from viewer.positioning_context import assess_combat_start_threat

    result = assess_combat_start_threat(17, _combat_snapshot())
    assert result["status"] == "threatened"
    assert result["combat_sequence"] == 12
    assert result["threat_sources"] == [{
        "attacker_unit_uuid": "enemy-uuid",
        "attacker_engine_unit_id": 41,
        "attacker_board_slot": 3,
        "attacker_combat_position": {"x": 3, "y": 0},
        "attacker_transform_id": "mirror_columns",
        "attack_range": 2.0,
        "distance": 2,
        "target_unit_uuid": "ally-uuid",
        "target_board_slot": 17,
    }]


@pytest.mark.parametrize(
    "mutate,reason",
    [
        (lambda s: s["matchup"]["player_threat_coverage"]["threats"][0]["selected_target"].update(distance=1),
         "threat_manhattan_distance_mismatch"),
        (lambda s: s["matchup"]["player_threat_coverage"]["threats"][0]["selected_target"].update(combat_x=2),
         "threat_target_identity_or_position_invalid"),
    ],
)
def test_combat_start_threat_rejects_forged_target_geometry(mutate, reason):
    from copy import deepcopy
    from viewer.positioning_context import assess_combat_start_threat

    snapshot = deepcopy(_combat_snapshot())
    mutate(snapshot)
    result = assess_combat_start_threat(17, snapshot)
    assert result["status"] == "inconclusive"
    assert result["reason"] == reason


def test_combat_start_threat_supports_reciprocal_matchup_side():
    from copy import deepcopy
    from viewer.positioning_context import assess_combat_start_threat

    snapshot = deepcopy(_combat_snapshot())
    snapshot["player_id"], snapshot["opponent_id"] = snapshot["opponent_id"], snapshot["player_id"]
    snapshot["player_units"], snapshot["opponent_units"] = snapshot["opponent_units"], snapshot["player_units"]
    matchup = snapshot["matchup"]
    matchup["player_id"], matchup["opponent_id"] = matchup["opponent_id"], matchup["player_id"]
    matchup["player_side"], matchup["opponent_side"] = 1, 0
    matchup["player_transform_id"], matchup["opponent_transform_id"] = "mirror_columns", "identity"
    matchup["player_threat_coverage"] = {
        "attacker_side": 0,
        "attacker_transform_id": "identity",
        "distance_metric": "manhattan",
        "range_comparison": "distance <= attack_range",
        "complete": True,
        "threatened_target_slots": [3],
        "threats": [{
            "origin": {
                "engine_unit_id": 42,
                "unit_uuid": "ally-uuid",
                "source_board_slot": 17,
                "combat_x": 3,
                "combat_y": 2,
                "side": 0,
                "transform_id": "identity",
            },
            "attack_range": 2.0,
            "can_attack": True,
            "selected_target": {
                "unit_uuid": "enemy-uuid",
                "source_board_slot": 3,
                "combat_x": 3,
                "combat_y": 0,
                "distance": 2,
                "in_attack_range": True,
            },
        }],
    }
    result = assess_combat_start_threat(3, snapshot)
    assert result["status"] == "threatened"
    assert result["evidence_source"] == "native_combat_snapshot"


def test_combat_start_complete_map_confirms_unthreatened_slot():
    from viewer.positioning_context import assess_combat_start_threat

    snapshot = _combat_snapshot(threatened_slots=[])
    snapshot["matchup"]["player_threat_coverage"]["threats"][0]["selected_target"][
        "in_attack_range"
    ] = False
    result = assess_combat_start_threat(24, snapshot)
    assert result["status"] == "clear"
    assert result["threatened"] is False


@pytest.mark.parametrize(
    "mutate,reason",
    [
        (lambda s: s.update(phase="planning"), "combat_phase_unavailable"),
        (lambda s: s.update(combat_sequence=0), "combat_phase_sequence_incomplete"),
        (lambda s: s["matchup"].update(opponent_transform_id="identity"),
         "matchup_orientation_invalid"),
        (lambda s: s["matchup"].update(combat_sequence=11),
         "matchup_identity_sequence_mismatch"),
        (lambda s: s["matchup"].update(threat_coverage_complete=False),
         "threat_coverage_incomplete"),
        (lambda s: s["matchup"]["player_threat_coverage"].update(complete=False),
         "player_threat_coverage_incomplete"),
    ],
)
def test_combat_start_threat_fails_closed_for_invalid_phase_identity_or_coverage(mutate, reason):
    from copy import deepcopy
    from viewer.positioning_context import assess_combat_start_threat

    snapshot = deepcopy(_combat_snapshot())
    mutate(snapshot)
    result = assess_combat_start_threat(17, snapshot)
    assert result["status"] == "inconclusive"
    assert result["reason"] == reason


def test_combat_snapshot_selection_requires_exact_decision_identity():
    from copy import deepcopy
    from viewer.positioning_context import find_combat_snapshot_for_decision

    snapshot = _combat_snapshot()
    selected, reason = find_combat_snapshot_for_decision(
        [snapshot],
        match_id=91,
        player_id=2,
        round_number=8,
        decision_sequence=31,
        player_decision_sequence=31,
    )
    assert selected is snapshot
    assert reason == "exact_native_decision_match"


@pytest.mark.parametrize(
    "field,value",
    [
        ("match_id", 92),
        ("player_id", 3),
        ("round", 9),
        ("decision_sequence", 30),
        ("player_decision_sequence", 30),
    ],
)
def test_combat_snapshot_selection_rejects_stale_or_foreign_decision(field, value):
    from copy import deepcopy
    from viewer.positioning_context import find_combat_snapshot_for_decision

    stale = deepcopy(_combat_snapshot())
    stale[field] = value
    selected, reason = find_combat_snapshot_for_decision(
        [stale],
        match_id=91,
        player_id=2,
        round_number=8,
        decision_sequence=31,
        player_decision_sequence=31,
    )
    assert selected is None
    assert reason == "combat_snapshot_decision_identity_mismatch"


def test_combat_snapshot_selection_rejects_ambiguous_duplicate_evidence():
    from copy import deepcopy
    from viewer.positioning_context import find_combat_snapshot_for_decision

    snapshot = _combat_snapshot()
    duplicate = deepcopy(snapshot)
    selected, reason = find_combat_snapshot_for_decision(
        [snapshot, duplicate],
        match_id=91,
        player_id=2,
        round_number=8,
        decision_sequence=31,
        player_decision_sequence=31,
    )
    assert selected is None
    assert reason == "ambiguous_combat_snapshots_for_decision"


def test_combat_snapshot_selection_fails_closed_without_decision_identity():
    from viewer.positioning_context import find_combat_snapshot_for_decision

    selected, reason = find_combat_snapshot_for_decision(
        [_combat_snapshot()],
        match_id=91,
        player_id=2,
        round_number=8,
        decision_sequence=None,
        player_decision_sequence=31,
    )
    assert selected is None
    assert reason == "combat_decision_identity_unavailable"


def test_combat_snapshot_selection_rejects_boolean_sequence_identity():
    from copy import deepcopy
    from viewer.positioning_context import find_combat_snapshot_for_decision

    malformed = deepcopy(_combat_snapshot())
    malformed["decision_sequence"] = True
    selected, reason = find_combat_snapshot_for_decision(
        [malformed],
        match_id=91,
        player_id=2,
        round_number=8,
        decision_sequence=1,
        player_decision_sequence=31,
    )
    assert selected is None
    assert reason == "combat_snapshot_decision_identity_mismatch"
