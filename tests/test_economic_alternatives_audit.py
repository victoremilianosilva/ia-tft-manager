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


def test_viewer_export_integrates_audit_for_every_decision_and_keeps_forced_separate():
    from viewer.audit_context_export import build_economic_decision_audit, format_economic_decision_audit_markdown

    report = {"decision_timeline": [
        {
            "player": "player_1", "round": "4-2", "step": 3, "player_decision_sequence": 9,
            "action_name": "PASS", "action_source": "policy", "execution_status": "executed",
            "strategy": "EMERGENCY_INVESTMENT",
            "decision_context": {
                "gold": 85, "hp": 12, "level": 6, "target_level": 7, "xp": 16,
                "action_masks": {"type_mask": [1, 1, 1], "shop_mask": [1]},
                "shop_candidates": [{"unit_id": "upgrade", "cost": 3, "priority": "frontline_fit"}],
            },
        },
        {
            "player": "player_1", "round": "4-2", "step": 4,
            "action_name": "BUY_XP", "action_source": "forced", "execution_status": "executed",
            "decision_context": {"gold": 30, "hp": 10, "level": 6, "target_level": 7, "xp": 16},
        },
    ]}
    audit = build_economic_decision_audit(report)
    markdown = format_economic_decision_audit_markdown(audit)
    assert audit["decision_count"] == 2
    assert audit["policy_action_count"] == 1
    assert audit["forced_or_fallback_count"] == 1
    assert audit["records"][0]["retained_gold_with_alternatives"]
    assert audit["records"][1]["policy_action_confirmed"] is False
    assert "Player player_1" in markdown
    assert "Evaluator/Controller permanecem fora" in markdown


def test_economic_audit_does_not_infer_missing_context_or_evaluator_recommendations():
    from viewer.audit_context_export import build_economic_decision_audit

    audit = build_economic_decision_audit({"decision_timeline": [{
        "action_name": "PASS", "evaluator": {"recommended_action": "BUY_XP"},
        "decision_context": {},
    }]})
    record = audit["records"][0]
    assert record["gold"] is None
    assert record["evidence_gaps"]
    assert record["alternatives"] == []
    assert audit["policy_action_count"] == 0
