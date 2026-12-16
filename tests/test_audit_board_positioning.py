from scripts.audit_viewer_match import audit_positioning_and_composition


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
    assert issue["evidence"]["tactical_conclusion"] == "inconclusive"
    assert issue["evidence"]["adjacent_frontline_protectors"] == []
    assert issue["evidence"]["range_evidence"] == "unavailable_in_snapshot"
    assert issue["evidence"]["enemy_threat_evidence"] == "unavailable_in_snapshot"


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
