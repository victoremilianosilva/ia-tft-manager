from scripts.audit_viewer_match import _audit_role, audit_positioning_and_composition, markdown_report
from viewer.positioning_context import assess_positioning_context


def _state_with_units(units, *, include_geometry=True):
    board = [None] * 28
    for slot, champion, role in units:
        board[slot] = {
            "occupied": True,
            "champion_id": champion,
            "role": role,
            "uuid": f"uuid-{champion}",
        }
    state = {"alive": True, "board": board}
    if include_geometry:
        state.update({
            "board_geometry_id": "tft.board-grid.rectangular-4x7",
            "board_geometry_version": 1,
            "board_rows": 4,
            "board_columns": 7,
            "board_position_formula": "row=slot/7;column=slot%7",
        })
    return state


def _threat_state(*, phase="combat", threatened_slots=(24,), complete=True):
    identity = {
        "match_id": 91,
        "player_id": 2,
        "round": 7,
        "sequence": 144,
        "composition_id": "comp-threat",
        "composition_version": 5,
    }
    geometry = {
        "board_geometry_id": "tft.board-grid.rectangular-4x7",
        "board_geometry_version": 1,
        "board_rows": 4,
        "board_columns": 7,
        "board_position_formula": "row=slot/7;column=slot%7",
    }
    context = {
        "schema_version": 1,
        "phase": phase,
        "threat_coverage_complete": complete,
        "threatened_board_slots": list(threatened_slots),
        "evidence_source": "native-combat-threat-fixture",
        **geometry,
        "identity": identity,
    }
    return {
        **geometry,
        "engine_match_id": identity["match_id"],
        "player_id": identity["player_id"],
        "round": identity["round"],
        "strategic_state": {
            "strategic_context_sequence": identity["sequence"],
            "active_composition_id": identity["composition_id"],
            "active_composition_version": identity["composition_version"],
        },
        "positioning_context": context,
    }


def _audit(units, *, include_geometry=True):
    report = {"issues": []}
    entry = {
        "event_type": "action",
        "step": 1,
        "stage": 2,
        "round_in_stage": 1,
        "payload": {
            "state_after": _state_with_units(units, include_geometry=include_geometry)
        },
    }
    audit_positioning_and_composition([entry], "0", report)
    return report


def test_adjacent_melee_frontliner_protects_backline_ranged_carry():
    # row 2, col 3 melee; row 3, col 3 ranged carry
    report = _audit([(17, "melee-unit", "melee"), (24, "ranged-carry", "marksman")])
    codes = {issue["code"] for issue in report["issues"]}
    assert "CARRY_WITHOUT_ADJACENT_FRONTLINE_REVIEW" not in codes


def test_unprotected_carry_is_only_a_structural_review_without_threat_evidence():
    # A remote tank exists, but it cannot provide adjacent frontline support.
    report = _audit([(0, "remote-tank", "tank"), (24, "ranged-carry", "marksman")])
    issue = next(
        item for item in report["issues"]
        if item["code"] == "CARRY_WITHOUT_ADJACENT_FRONTLINE_REVIEW"
    )
    assert issue["severity"] == "LOW"
    assert issue["evidence"]["classification"] == "structural_review_only"
    assert issue["evidence"]["placement_verdict"] == "inconclusive"
    assert issue["evidence"]["adjacent_frontline_protectors"] == []
    assert issue["evidence"]["range_evidence"] == "unavailable_in_snapshot"
    assert issue["evidence"]["enemy_threat_evidence"] == "positioning_threat_context_unavailable"
    assert issue["evidence"]["tactical_assessment"]["status"] == "inconclusive"
    assert report["positioning_audit_metrics"]["0"]["tactical_inconclusive_units"] == 2


def test_missing_geometry_keeps_positioning_inconclusive():
    report = _audit(
        [(0, "front-tank", "tank"), (24, "ranged-carry", "marksman")],
        include_geometry=False,
    )
    positioning_codes = {
        issue["code"] for issue in report["issues"]
        if "POSITION" in issue["code"] or "FRONTLINE" in issue["code"]
    }
    assert positioning_codes == set()
    assert report["positioning_audit_metrics"]["0"]["orientation_inconclusive_snapshots"] == 1



def test_explicit_same_snapshot_threat_map_is_preserved_in_positioning_evidence():
    state = _state_with_units([(24, "ranged-carry", "marksman")])
    state["board"][24]["attack_range"] = 4
    state.update({
        "engine_match_id": 91,
        "player_id": 2,
        "round": 7,
        "strategic_state": {
            "strategic_context_sequence": 144,
            "active_composition_id": "comp-threat",
            "active_composition_version": 5,
        },
    })
    state["positioning_context"] = _threat_state(
        phase="planning", threatened_slots=(24,)
    )["positioning_context"]
    report = {"issues": []}
    audit_positioning_and_composition([{
        "event_type": "action", "step": 2, "stage": 4, "round_in_stage": 1,
        "payload": {"state_after": state},
    }], "0", report)
    metrics = report["positioning_audit_metrics"]["0"]
    assert metrics["tactical_threatened_units"] == 1
    assert metrics["tactical_inconclusive_units"] == 0



def test_complete_phase_aware_threat_map_marks_exact_target_slot():
    state = _threat_state(phase="combat", threatened_slots=(24,))
    unit = {"attack_range": 4}
    result = assess_positioning_context(unit, 24, state)
    assert result["status"] == "threatened"
    assert result["phase"] == "combat"
    assert result["attack_range"] == 4.0
    assert result["evidence_source"] == "native-combat-threat-fixture"
    assert result["assessment_scope"] == "observed"


def test_complete_threat_map_marks_unlisted_slot_clear():
    state = _threat_state(phase="planning", threatened_slots=(24,))
    result = assess_positioning_context({"attack_range": 3}, 25, state)
    assert result["status"] == "clear"
    assert result["threatened"] is False
    assert result["assessment_scope"] == "predicted"


def test_partial_threat_coverage_and_missing_range_remain_inconclusive():
    partial = _threat_state(phase="combat", threatened_slots=(24,), complete=False)
    assert assess_positioning_context({"attack_range": 4}, 24, partial)["status"] == "inconclusive"
    complete_without_range = _threat_state(phase="combat", threatened_slots=(24,))
    assert assess_positioning_context({}, 24, complete_without_range)["status"] == "inconclusive"


def test_structural_carry_alert_includes_explicit_threat_and_phase_evidence():
    state = _state_with_units(
        [(0, "remote-tank", "tank"), (24, "ranged-carry", "marksman")]
    )
    state["board"][24]["attack_range"] = 4
    state.update({
        "engine_match_id": 91,
        "player_id": 2,
        "round": 7,
        "strategic_state": {
            "strategic_context_sequence": 144,
            "active_composition_id": "comp-threat",
            "active_composition_version": 5,
        },
    })
    state["positioning_context"] = _threat_state()["positioning_context"]
    report = {"issues": []}
    entry = {
        "event_type": "action",
        "step": 2,
        "stage": 2,
        "round_in_stage": 2,
        "payload": {
            "action": "MOVE_BOARD",
            "reward": 0.25,
            "decision_sequence": 145,
            "player_decision_sequence": 12,
            "engine_match_id": 91,
            "state_after": state,
        },
    }
    audit_positioning_and_composition([entry], "0", report)
    issue = next(
        item for item in report["issues"]
        if item["code"] == "CARRY_WITHOUT_ADJACENT_FRONTLINE_REVIEW"
    )
    assert issue["severity"] == "LOW"
    assert issue["evidence"]["tactical_assessment"]["status"] == "threatened"
    assert issue["evidence"]["tactical_assessment"]["phase"] == "combat"
    assert issue["evidence"]["range_evidence"] == "available"
    assert issue["evidence"]["classification"] == "tactical_exposure_confirmed"
    assert issue["evidence"]["placement_verdict"] == "confirmed_exposed"
    assert issue["evidence"]["decision_evidence"] == {
        "action": "MOVE_BOARD",
        "action_reward": 0.25,
        "decision_sequence": 145,
        "player_decision_sequence": 12,
        "engine_match_id": 91,
    }



def test_markdown_reports_threat_coverage_and_inconclusive_counts():
    report = {
        "issues": [],
        "log_files": [],
        "players_seen": ["0"],
        "entries_read": 1,
        "notes": [],
        "positioning_audit_metrics": {
            "0": {
                "snapshots_with_board": 1,
                "orientation_verified_snapshots": 1,
                "orientation_inconclusive_snapshots": 0,
                "structural_review_alerts": 1,
                "carry_protection_review_alerts": 1,
                "tactical_threatened_units": 1,
                "tactical_clear_units": 2,
                "tactical_inconclusive_units": 3,
            }
        },
    }
    markdown = markdown_report(report)
    assert "Ameaçados" in markdown
    assert "| 0 | 1 | 1 | 0 | 1 | 1 | 1 | 2 | 3 |" in markdown
    assert "conclusão tática permanece inconclusiva" in markdown



def test_threat_evidence_with_wrong_native_sequence_is_inconclusive():
    state = _threat_state()
    state["positioning_context"]["identity"]["sequence"] = 145
    result = assess_positioning_context({"attack_range": 4}, 24, state)
    assert result["status"] == "inconclusive"
    assert result["reason"] == "positioning_snapshot_identity_mismatch"


def test_threat_evidence_with_ambiguous_geometry_is_inconclusive():
    state = _threat_state()
    state["positioning_context"]["board_columns"] = 6
    result = assess_positioning_context({"attack_range": 4}, 24, state)
    assert result["status"] == "inconclusive"
    assert result["reason"] == "positioning_context_geometry_mismatch"



def test_assassin_is_not_misclassified_as_a_carry():
    assert _audit_role({"role": "assassin"}) == "assassin"



def test_unknown_positioning_phase_is_inconclusive():
    state = _threat_state(phase="post_game")
    result = assess_positioning_context({"attack_range": 4}, 24, state)
    assert result["status"] == "inconclusive"
    assert result["reason"] == "unsupported_positioning_phase"



def test_threat_evidence_without_source_attribution_is_inconclusive():
    state = _threat_state()
    state["positioning_context"].pop("evidence_source")
    result = assess_positioning_context({"attack_range": 4}, 24, state)
    assert result["status"] == "inconclusive"
    assert result["reason"] == "threat_evidence_source_unavailable"


def test_complete_threat_map_can_classify_unprotected_carry_as_tactically_clear():
    state = _state_with_units(
        [(0, "remote-tank", "tank"), (24, "ranged-carry", "marksman")]
    )
    state["board"][24]["attack_range"] = 4
    state.update({
        "engine_match_id": 91,
        "player_id": 2,
        "round": 7,
        "strategic_state": {
            "strategic_context_sequence": 144,
            "active_composition_id": "comp-threat",
            "active_composition_version": 5,
        },
    })
    state["positioning_context"] = _threat_state(
        phase="planning", threatened_slots=()
    )["positioning_context"]
    report = {"issues": []}
    audit_positioning_and_composition([{
        "event_type": "action",
        "step": 3,
        "stage": 2,
        "round_in_stage": 2,
        "payload": {"state_after": state},
    }], "0", report)
    issue = next(
        item for item in report["issues"]
        if item["code"] == "CARRY_WITHOUT_ADJACENT_FRONTLINE_REVIEW"
    )
    assert issue["evidence"]["placement_verdict"] == "tactically_clear"
    assert issue["evidence"]["classification"] == "structurally_unprotected_but_threat_map_clear"
    assert issue["evidence"]["tactical_assessment"]["status"] == "clear"
