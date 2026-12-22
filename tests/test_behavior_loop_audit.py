"""Regression tests for the retrospective behavior-loop audit."""
from viewer.behavior_loop_audit import audit_behavior_loops


def unit(name="Aatrox", uuid="u-1", star=1):
    return {"occupied": True, "champion_id": name, "uuid": uuid, "star": star, "impact": 1}


def state(*, gold=10, xp=0, level=4, board=None, bench=None, shop=None, direction="A"):
    return {
        "gold": gold, "xp": xp, "level": level,
        "board": list(board or []), "bench": list(bench or []),
        "shop": list(shop or []), "comp_direction": direction,
        "board_strength": sum(float(x.get("impact", 0)) for x in (board or [])),
    }


def event(step, action, before, after, *, payload_extra=None):
    payload = {
        "action_name": action, "state_before": before, "state_after": after,
        "action_mask_before": {"type_mask": [1, 1]},
        "decision_context": {"hp": 70, "gold": before.get("gold"), "level": before.get("level")},
        "reward_components": {"action": 0.0, "combat": 0.0},
    }
    payload.update(payload_extra or {})
    return {
        "event_type": "action", "step": step, "sequence_id": step,
        "round": "2-1", "payload": payload,
    }


def audit(entries):
    report = {}
    metrics = audit_behavior_loops(entries, "Jogador 1", report, window=8)
    assert report["behavior_loop_audit"]["Jogador 1"] is metrics
    return metrics


def codes(metrics):
    return {item["code"] for item in metrics["alerts"]}


def test_repeated_noop_is_observed_and_keeps_source_correlations():
    snapshot = state()
    metrics = audit([
        event(1, "BUY", snapshot, snapshot, payload_extra={"action_evaluator": {"reason": "no offer"}}),
        event(2, "BUY", snapshot, snapshot, payload_extra={"strategic_planner": {"plan": "hold"}}),
    ])
    alert = next(x for x in metrics["alerts"] if x["code"] == "REPEATED_NO_STATE_CHANGE")
    assert alert["classification"] == "observation"
    assert alert["confidence"] == "high"
    assert alert["evidence"][0]["correlation"]["evaluator"] == {"reason": "no offer"}
    assert alert["evidence"][1]["correlation"]["planner"] == {"plan": "hold"}


def test_recurring_tactical_state_is_a_hypothesis_not_a_verdict():
    a = state(board=[unit(uuid="one")])
    b = state(board=[unit(uuid="two")])
    metrics = audit([
        event(1, "MOVE", a, b),
        event(2, "BUY_XP", b, a),
    ])
    assert "RECURRING_TACTICAL_STATE" in codes(metrics)
    alert = next(x for x in metrics["alerts"] if x["code"] == "RECURRING_TACTICAL_STATE")
    assert alert["classification"] == "hypothesis"
    assert alert["conclusion"] is False


def test_three_rerolls_without_measurable_board_gain_are_flagged():
    s0 = state(shop=[unit("ShopA", "shop-a")])
    s1 = state(gold=8, shop=[unit("ShopB", "shop-b")])
    s2 = state(gold=6, shop=[unit("ShopC", "shop-c")])
    s3 = state(gold=4, shop=[unit("ShopD", "shop-d")])
    metrics = audit([
        event(1, "REROLL", s0, s1),
        event(2, "REROLL", s1, s2),
        event(3, "REROLL", s2, s3),
    ])
    alert = next(x for x in metrics["alerts"] if x["code"] == "REROLL_WITHOUT_BOARD_PROGRESS")
    assert alert["classification"] == "hypothesis"
    assert alert["realized_cost"] == 6


def test_buy_sell_rebuy_same_champion_is_detected():
    empty = state()
    owned = state(board=[unit(uuid="owned")])
    metrics = audit([
        event(1, "BUY", empty, owned),
        event(2, "SELL", owned, empty),
        event(3, "BUY", empty, owned),
    ])
    assert "BUY_SELL_REBUY" in codes(metrics)


def test_xp_reroll_alternation_is_detected_without_claiming_bad_decision():
    s0 = state(gold=20, xp=0, shop=[unit("ShopA", "s-a")])
    s1 = state(gold=16, xp=4, shop=[unit("ShopA", "s-a")])
    s2 = state(gold=14, xp=4, shop=[unit("ShopB", "s-b")])
    s3 = state(gold=10, xp=8, shop=[unit("ShopB", "s-b")])
    s4 = state(gold=8, xp=8, shop=[unit("ShopC", "s-c")])
    metrics = audit([
        event(1, "BUY_XP", s0, s1),
        event(2, "REROLL", s1, s2),
        event(3, "BUY_XP", s2, s3),
        event(4, "REROLL", s3, s4),
    ])
    assert "XP_REROLL_ALTERNATION" in codes(metrics)
    assert next(x for x in metrics["alerts"] if x["code"] == "XP_REROLL_ALTERNATION")["classification"] == "hypothesis"


def test_composition_pivots_without_observed_gain_are_hypotheses():
    directions = ["A", "B", "C", "D"]
    entries = []
    for index in range(3):
        before = state(direction=directions[index])
        after = state(direction=directions[index + 1])
        entries.append(event(index + 1, "HOLD", before, after))
    metrics = audit(entries)
    assert "COMPOSITION_PIVOT_WITHOUT_GAIN" in codes(metrics)
    alert = next(x for x in metrics["alerts"] if x["code"] == "COMPOSITION_PIVOT_WITHOUT_GAIN")
    assert alert["confidence"] == "low"
    assert "não prova" in alert["explanation"]


def test_missing_snapshots_are_reported_as_missing_not_zero():
    metrics = audit([{"event_type": "action", "step": 1, "payload": {"action_name": "BUY"}}])
    assert metrics["quality"]["missing_before_after"] == 1
    assert metrics["actions"] == 0


def test_round_action_metrics_are_reported_per_round():
    first = state()
    metrics = audit([
        event(1, "BUY", first, state(gold=7)),
        {**event(2, "REROLL", first, state(gold=8)), "round": "2-2"},
        {**event(3, "BUY_XP", first, state(gold=6)), "round": "2-2"},
    ])
    assert metrics["round_action_counts"] == {
        "2-1": {"BUY": 1},
        "2-2": {"BUY_XP": 1, "REROLL": 1},
    }


def test_unit_location_oscillation_uses_uuid_and_is_only_a_hypothesis():
    on_board = state(board=[unit(uuid="same")])
    on_bench = state(bench=[unit(uuid="same")])
    metrics = audit([
        event(1, "MOVE", on_board, on_bench),
        event(2, "MOVE", on_bench, on_board),
        event(3, "MOVE", on_board, on_bench),
    ])
    alert = next(x for x in metrics["alerts"] if x["code"] == "UNIT_LOCATION_OSCILLATION")
    assert alert["classification"] == "hypothesis"
    assert alert["confidence"] == "medium"
    assert len(alert["evidence"]) == 3


def test_low_viability_plan_persistence_requires_explicit_false_and_same_plan():
    entries = []
    for step in range(1, 4):
        snapshot = state(direction="A")
        entries.append(event(
            step, "HOLD", snapshot, snapshot,
            payload_extra={"strategic_planner": {
                "current_direction_viable": False,
                "current_direction": "A",
            }},
        ))
    metrics = audit(entries)
    alert = next(x for x in metrics["alerts"] if x["code"] == "LOW_VIABILITY_PLAN_PERSISTENCE")
    assert alert["classification"] == "hypothesis"
    assert len(alert["evidence"]) == 3


def test_missing_viability_is_not_treated_as_low_viability():
    snapshot = state(direction="A")
    metrics = audit([event(step, "HOLD", snapshot, snapshot) for step in range(1, 5)])
    assert "LOW_VIABILITY_PLAN_PERSISTENCE" not in codes(metrics)


def test_legitimate_single_pivot_is_not_flagged_as_persistent_loop():
    directions = ["A", "A", "B"]
    entries = [
        event(1, "HOLD", state(direction=directions[0]), state(direction=directions[1])),
        event(2, "HOLD", state(direction=directions[1]), state(direction=directions[2])),
    ]
    assert "COMPOSITION_PIVOT_WITHOUT_GAIN" not in codes(audit(entries))


def test_severity_uses_frequency_duration_realized_cost_and_confidence():
    expensive = state(gold=20)
    entries = []
    current = expensive
    for step in range(1, 4):
        following = state(gold=20 - step * 5)
        entries.append(event(step, "REROLL", current, following))
        current = following
    metrics = audit(entries)
    alert = next(x for x in metrics["alerts"] if x["code"] == "REROLL_WITHOUT_BOARD_PROGRESS")
    assert alert["severity"] == "HIGH"
    assert alert["severity_factors"]["frequency"] == 3
    assert alert["severity_factors"]["realized_cost"] == 15
    assert alert["severity_factors"]["confidence"] == "medium"


def test_low_viability_can_be_read_from_persisted_strategic_snapshot():
    entries = []
    for step in range(1, 4):
        snapshot = state(direction="A")
        entries.append(event(
            step, "HOLD", snapshot, snapshot,
            payload_extra={"strategic_snapshot_after": {
                "current_direction_viable": False,
                "current_direction": "A",
            }},
        ))
    assert "LOW_VIABILITY_PLAN_PERSISTENCE" in codes(audit(entries))


def test_pivots_without_new_observed_evaluator_or_planner_evidence_are_flagged():
    directions = ["A", "B", "C", "D"]
    entries = []
    for index in range(3):
        before = state(direction=directions[index])
        after = state(direction=directions[index + 1])
        entries.append(event(
            index + 1, "HOLD", before, after,
            payload_extra={"action_evaluator": {"reason": "same evidence"}},
        ))
    alert = next(
        x for x in audit(entries)["alerts"]
        if x["code"] == "COMPOSITION_PIVOT_WITHOUT_NEW_EVIDENCE"
    )
    assert alert["classification"] == "hypothesis"
    assert alert["new_evidence_status"] == "same_observed_context"


def test_pivot_with_changed_evaluator_evidence_is_not_called_no_new_evidence():
    directions = ["A", "B", "C", "D"]
    entries = []
    for index in range(3):
        before = state(direction=directions[index])
        after = state(direction=directions[index + 1])
        entries.append(event(
            index + 1, "HOLD", before, after,
            payload_extra={"action_evaluator": {"reason": f"evidence-{index}"}},
        ))
    assert "COMPOSITION_PIVOT_WITHOUT_NEW_EVIDENCE" not in codes(audit(entries))


def test_versioned_pattern_catalog_is_embedded_in_audit_output():
    snapshot = state()
    metrics = audit([event(1, "HOLD", snapshot, snapshot)])
    assert metrics["catalog_version"] == "1.0.0"
    assert "LOW_VIABILITY_PLAN_PERSISTENCE" in metrics["pattern_catalog"]
    assert "COMPOSITION_PIVOT_WITHOUT_NEW_EVIDENCE" in metrics["pattern_catalog"]



def test_missing_board_and_bench_are_unknown_not_zero_progress():
    before = {"gold": 10, "xp": 0, "level": 4, "comp_direction": "A"}
    after = {"gold": 8, "xp": 0, "level": 4, "comp_direction": "A"}
    metrics = audit([
        event(1, "REROLL", before, after),
        event(2, "REROLL", before, after),
        event(3, "REROLL", before, after),
    ])
    assert "REROLL_WITHOUT_BOARD_PROGRESS" not in codes(metrics)
    assert metrics["alerts"] == []


def test_reroll_episode_emits_only_one_alert_and_keeps_full_window():
    entries = []
    current = state(gold=30, shop=[unit("Shop0", "shop-0")])
    for step in range(1, 7):
        following = state(gold=30 - step * 2, shop=[unit(f"Shop{step}", f"shop-{step}")])
        entries.append(event(step, "REROLL", current, following))
        current = following
    metrics = audit(entries)
    alerts = [item for item in metrics["alerts"] if item["code"] == "REROLL_WITHOUT_BOARD_PROGRESS"]
    assert len(alerts) == 1
    assert len(alerts[0]["evidence"]) == 6
    assert alerts[0]["realized_cost"] == 12


def test_missing_snapshot_breaks_consecutive_reroll_episode():
    snapshot = state()
    metrics = audit([
        event(1, "REROLL", snapshot, snapshot),
        event(2, "REROLL", snapshot, snapshot),
        {"event_type": "action", "step": 3, "payload": {"action_name": "REROLL"}},
        event(4, "REROLL", snapshot, snapshot),
    ])
    assert "REROLL_WITHOUT_BOARD_PROGRESS" not in codes(metrics)


def test_alert_severity_and_hint_are_always_consistent():
    snapshot = state()
    metrics = audit([
        event(1, "BUY", snapshot, snapshot),
        event(2, "BUY", snapshot, snapshot),
    ])
    alert = next(item for item in metrics["alerts"] if item["code"] == "REPEATED_NO_STATE_CHANGE")
    assert alert["severity"] == alert["severity_hint"]
    assert alert["severity_requested"] == "MEDIUM"


def test_decision_signature_includes_hp_and_unit_items():
    before = state(board=[unit(uuid="same")])
    after = state(board=[{**unit(uuid="same"), "items": ["ItemA"]}])
    after["hp"] = 69
    before["hp"] = 70
    metrics = audit([
        event(1, "BUY", before, after),
        event(2, "BUY", after, before),
    ])
    assert "REPEATED_NO_STATE_CHANGE" not in codes(metrics)
