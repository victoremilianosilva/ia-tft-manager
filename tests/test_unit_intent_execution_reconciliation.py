import pytest

from viewer.decision_trace_audit import reconcile_unit_intent_execution


def _payload(before, after, **extra):
    payload = {
        "action": "MOVE_BENCH",
        "proposed_action": "MOVE_BENCH",
        "executed_action": "MOVE_BENCH",
        "action_source": "ppo_policy",
        "execution_status": "executed",
        "state_before": before,
        "state_after": after,
    }
    payload.update(extra)
    return payload


def _state(board=None, bench=None):
    return {"board": board if board is not None else [], "bench": bench if bench is not None else []}


def _unit(champion_id=42, uuid="unit-a", star=1):
    return {"champion_id": champion_id, "uuid": uuid, "star": star, "occupied": True}


def test_reconciles_native_board_to_bench_move_by_stable_identity():
    before = _state(board=[_unit()], bench=[])
    after = _state(board=[], bench=[_unit()])
    result = reconcile_unit_intent_execution(
        {"champion_id": 42, "intent": "KEEP"}, _payload(before, after)
    )
    assert result["status"] == "delta_observed"
    assert result["delta"] == "unit_moved"
    assert result["identity_quality"] == "stable_uuid"


def test_reconciles_unit_purchase_or_acquisition_as_added_delta():
    before = _state()
    after = _state(bench=[_unit()])
    result = reconcile_unit_intent_execution(
        {"champion_id": 42}, _payload(before, after, action="BUY", proposed_action="BUY", executed_action="BUY")
    )
    assert result["delta"] == "unit_added"
    assert result["before_count"] == 0
    assert result["after_count"] == 1


def test_reconciles_sale_as_removed_delta():
    before = _state(bench=[_unit()])
    after = _state()
    result = reconcile_unit_intent_execution(
        {"champion_id": 42}, _payload(before, after, action="SELL", proposed_action="SELL", executed_action="SELL")
    )
    assert result["delta"] == "unit_removed"


def test_reconciles_star_upgrade_and_item_change():
    before = _state(bench=[_unit(star=1)])
    after = _state(bench=[_unit(star=2)])
    result = reconcile_unit_intent_execution({"champion_id": 42}, _payload(before, after))
    assert result["delta"] == "unit_star_changed"

    before = _state(bench=[{**_unit(), "items": []}])
    after = _state(bench=[{**_unit(), "items": ["item-a"]}])
    result = reconcile_unit_intent_execution({"champion_id": 42}, _payload(before, after))
    assert result["delta"] == "unit_items_changed"


def test_complete_snapshots_with_no_change_are_not_reported_as_missing():
    state = _state(bench=[_unit()])
    result = reconcile_unit_intent_execution({"champion_id": 42}, _payload(state, state))
    assert result["status"] == "no_unit_delta_observed"
    assert result["delta"] == "no_unit_delta_observed"


def test_incomplete_snapshot_is_distinguished_from_no_delta():
    result = reconcile_unit_intent_execution(
        {"champion_id": 42}, _payload({"board": []}, _state())
    )
    assert result["status"] == "snapshot_incomplete"
    assert result["delta"] == "no_matching_add_or_remove_delta_observed"


def test_missing_unit_identity_is_not_compared():
    result = reconcile_unit_intent_execution(
        {"intent": "SEEK"}, _payload(_state(), _state())
    )
    assert result["status"] == "unit_identity_unavailable"


def test_forced_fallback_execution_is_separate_from_delta():
    before = _state()
    after = _state(bench=[_unit()])
    result = reconcile_unit_intent_execution(
        {"champion_id": 42},
        _payload(before, after, action_source="viewer_fallback", execution_status="forced"),
    )
    assert result["execution"] == "forced_or_fallback"
    assert result["delta"] == "unit_added"


def test_selected_and_executed_action_mismatch_is_visible():
    result = reconcile_unit_intent_execution(
        {"champion_id": 42},
        _payload(_state(), _state(), proposed_action="BUY", executed_action="PASS"),
    )
    assert result["execution"] == "selected_executed_mismatch"


def test_explicit_unit_changes_can_ground_delta_when_snapshots_are_incomplete():
    payload = _payload({"gold": 10}, {"gold": 7}, unit_changes={
        "added": [{"champion_id": 42, "uuid": "unit-a"}],
        "removed": [],
    })
    result = reconcile_unit_intent_execution({"champion_id": 42}, payload)
    assert result["status"] == "snapshot_incomplete"
    assert result["delta"] == "unit_added"
    assert result["delta_source"] == "unit_changes"
