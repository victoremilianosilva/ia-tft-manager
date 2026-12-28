from viewer.economic_alternatives_audit import audit_economic_alternatives


def test_critical_hp_retained_gold_reports_affordable_buy_and_xp_options():
    result = audit_economic_alternatives(
        gold=120, hp=18, level=6, target_level=7, xp=20, stage=4,
        action_masks={"type_mask": [1, 1, 1], "shop_mask": [1, 1]},
        shop_candidates=[
            {"unit_id": "frontline_upgrade", "cost": 3, "priority": 1, "opportunity_cost": 0.4},
            {"unit_id": "irrelevant_unit", "cost": 4},
        ],
        selected_action="PASS", action_source="policy", execution_status="executed",
        strategy="EMERGENCY_INVESTMENT", measured_strength_delta=None,
    )
    assert result["status"] == "audited"
    assert result["policy_action_confirmed"]
    assert result["hp_urgency"] == "critical"
    assert result["gold_above_interest_cap"] == 70
    assert any(x["action"] == "BUY" and x["unit_id"] == "frontline_upgrade" for x in result["alternatives"])
    assert any(x["action"] == "BUY_XP" and x["affordable"] for x in result["alternatives"])
    assert result["retained_gold_with_alternatives"]
    assert result["evaluator_used_as_target"] is False


def test_missing_shop_and_target_level_evidence_is_not_zero_or_false():
    result = audit_economic_alternatives(
        gold=65, hp=None, level=6, target_level=None, xp=12, stage=None,
        action_masks={"type_mask": [1, 0, 1]},
        shop_candidates=None, selected_action="PASS", action_source="policy",
        execution_status="executed", strategy="ACCUMULATE_RESOURCES",
    )
    assert result["status"] == "partial_evidence"
    assert "shop_candidates_unavailable" in result["evidence_gaps"]
    xp = next(x for x in result["alternatives"] if x["action"] == "BUY_XP")
    assert xp["status"] == "target_level_evidence_missing"
    assert result["hp_urgency"] == "not_evidenced"


def test_forced_action_is_not_counted_as_policy_decision():
    result = audit_economic_alternatives(
        gold=90, hp=30, level=5, target_level=6, xp=0, stage=3,
        action_masks={"type_mask": [1, 1, 1], "shop_mask": [1]},
        shop_candidates=[{"unit_id": "upgrade", "cost": 2, "priority": 1}],
        selected_action="BUY", action_source="forced", execution_status="executed",
        strategy="STABILIZE_BOARD",
    )
    assert result["policy_action_confirmed"] is False
    assert result["interpretation"] == "diagnostic_only_no_reward_or_policy_change"
