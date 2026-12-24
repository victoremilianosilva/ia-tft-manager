from unit_upgrade_opportunity_audit import audit_upgrade_opportunities


def unit(name="Briar", *, uuid="u1", star=1, cost=2):
    return {"occupied": True, "champion_id": name, "name": name, "uuid": uuid, "star": star, "cost": cost}


def state(*, shop=None, bench=None, board=None, gold=10, level=4, xp=0):
    return {"shop": list(shop or []), "bench": list(bench or []), "board": list(board or []),
            "gold": gold, "xp": xp, "board_capacity": 4, "bench_capacity": 9}


def event(seq, action, before, after, **metadata):
    return {"event_type": "action", "step": seq, "payload": {
        "action": action, "state_before": before, "state_after": after,
        "player_decision_sequence": seq, **metadata,
    }}


def test_three_owned_same_tier_is_reported_as_real_upgrade_opportunity():
    s = state(bench=[unit(uuid="a"), unit(uuid="b"), unit(uuid="c")])
    result = audit_upgrade_opportunities([event(1, [0, 0, 0, 0, 0, 0], s, s, champion_id="Briar")])
    assert result["events"][0]["upgrade_opportunity"]["upgrade_available"] is True
    assert result["events"][0]["upgrade_opportunity"]["upgrade_reason"] == "three_same_tier_owned"


def test_shop_copy_is_context_not_counted_as_owned_copy():
    s = state(bench=[unit(uuid="a"), unit(uuid="b")], shop=[unit(uuid="offer")])
    result = audit_upgrade_opportunities([event(1, [0, 0, 0, 0, 0, 0], s, s, champion_id="Briar")])
    assert result["events"][0]["upgrade_opportunity"]["owned_copies"] == 2
    assert result["events"][0]["upgrade_opportunity"]["shop_copies"] == 1


def test_max_star_unit_is_not_reported_upgradeable():
    s = state(board=[unit(star=3)])
    result = audit_upgrade_opportunities([event(1, [0, 0, 0, 0, 0, 0], s, s, champion_id="Briar")])
    assert result["events"][0]["upgrade_opportunity"]["upgrade_available"] is False


def test_star_change_requires_stable_identity_and_before_after_snapshots():
    before = state(bench=[unit(uuid="persist", star=1)])
    after = state(board=[unit(uuid="persist", star=2)])
    result = audit_upgrade_opportunities([event(1, [3, 0, 0, 0, 0, 0], before, after)])
    assert result["transactions"][0]["status"] == "upgrade_observed"
    assert result["events"][0]["observed_star_changes"][0]["from_star"] == 1
    assert result["events"][0]["observed_star_changes"][0]["to_star"] == 2


def test_same_name_without_stable_uuid_is_fallback_identity():
    before = state(bench=[unit(uuid="", star=1)])
    after = state(board=[unit(uuid="", star=2)])
    result = audit_upgrade_opportunities([event(1, [3, 0, 0, 0, 0, 0], before, after)])
    assert result["transactions"][0]["status"] == "upgrade_observed"
    assert result["events"][0]["observed_star_changes"][0]["identity"][0] == "fallback"


def test_missing_snapshots_remain_inconclusive_not_zero():
    result = audit_upgrade_opportunities([{"payload": {"action": [0, 0]}}])
    assert result["events"][0]["status"] == "inconclusive"
    assert result["quality"]["inconclusive_count"] == 1


def test_policy_identity_requires_explicit_source_and_decision_sequence():
    s = state(bench=[unit()])
    result = audit_upgrade_opportunities([
        event(1, [0, 0, 0, 0, 0, 0], s, s, action_source="policy"),
        event(2, [0, 0, 0, 0, 0, 0], s, s, action_source="fallback"),
    ])
    assert result["quality"]["exact_policy_decisions"] == 1
    assert result["events"][1]["action_source"] == "fallback"


def test_repeated_actions_are_not_automatically_flagged_as_bad_churn():
    s = state(bench=[unit()])
    result = audit_upgrade_opportunities([
        event(1, [0, 0, 0, 0, 0, 0], s, s, champion_id="Briar"),
        event(2, [5, 0, 0, 0, 0, 0], s, s, champion_id="Briar"),
        event(3, [0, 0, 0, 0, 0, 0], s, s, champion_id="Briar"),
    ])
    assert result["anomalies"] == []
    assert all(row["status"] == "no_upgrade_observed" for row in result["transactions"])
    assert "not labeled harmful" in result["interpretation"]
