from viewer.purchase_unit_lifecycle_audit import audit_purchase_unit_lifecycle


def unit(name="Briar", *, uuid="u-1", star=1, cost=2, occupied=True):
    return {
        "occupied": occupied, "champion_id": name, "name": name,
        "uuid": uuid, "star": star, "cost": cost,
    }


def state(gold, *, shop=None, bench=None, board=None, xp=0, level=2, interest=None):
    return {
        "gold": gold, "xp": xp, "level": level,
        "interest_if_resolved_now": interest,
        "shop": list(shop or []), "bench": list(bench or []), "board": list(board or []),
    }


def entry(step, action, before, after, *, name=""):
    return {
        "event_type": "action", "step": step, "sequence_id": step,
        "round": "1-1", "payload": {
            "action": action, "action_name": name,
            "state_before": before, "state_after": after,
        },
    }


def audit(entries):
    report = {"issues": []}
    audit_purchase_unit_lifecycle(entries, "Jogador 1", report)
    return report["purchase_unit_lifecycle"]["Jogador 1"]


def test_buy_reconciles_execution_and_actual_gold_cost():
    offer = unit(uuid="shop-offer", cost=2)
    acquired = unit(uuid="owned-copy", cost=2)
    result = audit([entry(
        1, [0, 0, 0, 0, 0, 0],
        state(10, shop=[offer]), state(8, bench=[acquired]),
    )])
    transaction = result["transactions"][0]
    assert transaction["status"] == "executed"
    assert transaction["economic_reconciliation"] == "matched"
    assert transaction["target"]["uuid"] == "owned-copy"
    assert transaction["target"]["identity_quality"] == "stable_uuid"


def test_buy_without_unit_delta_or_gold_charge_is_not_a_completed_purchase():
    offer = unit(uuid="shop-offer", cost=2)
    result = audit([entry(
        1, [0, 0, 0, 0, 0, 0],
        state(10, shop=[offer]), state(10, shop=[offer]),
    )])
    assert result["transactions"][0]["status"] == "failed_or_rolled_back"
    assert result["transaction_counts"]["buy_failed_or_rolled_back"] == 1


def test_sell_reconciles_observed_proceeds_and_unit_disappearance():
    owned = unit(uuid="owned-copy")
    result = audit([entry(
        1, [5, 0, 0, 0, 0, 0],
        state(4, bench=[owned]), state(6, bench=[]),
    )])
    transaction = result["transactions"][0]
    assert transaction["status"] == "executed"
    assert transaction["economic_reconciliation"] == "observed_proceeds"
    assert any(item["event"] == "sold" for item in result["unit_timeline"])


def test_move_and_star_upgrade_are_traced_by_stable_uuid():
    before = unit(uuid="persistent-uuid", star=1)
    after = unit(uuid="persistent-uuid", star=2)
    result = audit([entry(
        1, [3, 0, 0, 0, 0, 0],
        state(5, bench=[before]), state(5, board=[after]),
    )])
    events = [item["event"] for item in result["unit_timeline"]]
    assert "moved" in events
    assert "star_changed" in events
    assert result["transactions"][0]["status"] == "executed"
    assert result["opportunity_cost"][0]["bench_occupied_before"] == 1
    assert result["opportunity_cost"][0]["bench_occupied_after"] == 0


def test_missing_uuid_is_explicitly_fallback_identity_not_stable():
    before = unit(uuid="")
    after = unit(uuid="")
    result = audit([entry(
        1, [3, 0, 0, 0, 0, 0],
        state(5, bench=[before]), state(5, bench=[after]),
    )])
    assert result["quality"]["fallback_identity_records"] >= 1
    assert result["quality"]["uuid_identity_records"] == 0


def test_gold_mismatch_is_reported_and_opportunity_cost_is_evidence_bounded():
    offer = unit(uuid="shop-offer", cost=2)
    acquired = unit(uuid="owned-copy", cost=2)
    result = audit([entry(
        1, [0, 0, 0, 0, 0, 0],
        state(10, shop=[offer], interest=1), state(7, bench=[acquired], interest=0),
    )])
    assert result["transactions"][0]["economic_reconciliation"] == "mismatch"
    assert any(item["code"] == "GOLD_RECONCILIATION_MISMATCH" for item in result["anomalies"])
    opportunity = result["opportunity_cost"][0]
    assert opportunity["realized_gold_spent"] == 3
    assert opportunity["observed_interest_loss"] == 1
    assert opportunity["potential_cost"] is None


def test_missing_snapshot_is_inconclusive_not_zero():
    result = audit([{
        "event_type": "action", "step": 1, "round": "1-1",
        "payload": {"action_name": "BUY", "action": [0, 0]},
    }])
    assert result["transactions"][0]["status"] == "inconclusive"
    assert result["transactions"][0]["economic_reconciliation"] == "unavailable"


def test_explicit_engine_rollback_is_not_counted_as_completed_purchase():
    offer = unit(uuid="shop-offer", cost=2)
    event = {"event_type": "purchase_rollback", "reason": "inventory_rejected"}
    item = entry(
        1, [0, 0, 0, 0, 0, 0],
        state(10, shop=[offer]), state(10, shop=[offer]),
    )
    item["payload"]["engine_events"] = [event]
    result = audit([item])
    transaction = result["transactions"][0]
    assert transaction["status"] == "rolled_back"
    assert transaction["executed"] is False
    assert transaction["economic_reconciliation"] == "rolled_back_no_net_charge"
    assert result["transaction_counts"]["buy_rolled_back"] == 1
    assert result["transaction_counts"].get("buy_executed", 0) == 0


def test_sell_reconciles_engine_reported_proceeds_against_gold_delta():
    owned = unit(uuid="owned-copy")
    item = entry(
        1, [5, 0, 0, 0, 0, 0],
        state(4, bench=[owned]), state(6, bench=[]),
    )
    item["payload"]["economic_diagnostics"] = {"sale_proceeds": 2}
    result = audit([item])
    transaction = result["transactions"][0]
    assert transaction["expected_recovery"] == 2
    assert transaction["observed_gold_recovery"] == 2
    assert transaction["economic_reconciliation"] == "matched"
