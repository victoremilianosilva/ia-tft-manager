from viewer.economic_alternatives_audit import audit_economic_alternatives


def _masks(*, buy=True, reroll=True, xp=True, sell=True, pass_=True, shop=(1, 1), bench=(1,)):
    return {"type_mask": [int(buy), int(reroll), int(xp), 0, 0, int(sell), int(pass_), 0, 0],
            "shop_mask": list(shop), "bench_source_mask": list(bench)}


def _audit(**overrides):
    values = dict(
        gold=120, hp=18, level=6, target_level=7, xp=20, stage="4-2",
        action_masks=_masks(), shop_candidates=[
            {"unit_id": "frontline_upgrade", "cost": 3, "priority": "frontline_fit",
             "expected_strength_gain": 2.5, "risk": "low", "reason": "pair_completion",
             "opportunity_cost": 0.4},
            {"unit_id": "irrelevant_unit", "cost": 4},
        ],
        selected_action="PASS", action_source="policy", execution_status="executed",
        strategy="EMERGENCY_INVESTMENT",
        economic_context={"streak": {"type": "loss", "count": 4},
                          "round_transition": False,
                          "future_estimate": {"target_level": 7, "rounds": 3},
                          "expected_gain": 2.5, "investment_risk": "low",
                          "decision_reason": "critical_board"},
    )
    values.update(overrides)
    return audit_economic_alternatives(**values)


def test_canonical_action_ids_include_sell_and_pass():
    result = _audit()
    assert {"BUY", "REROLL", "BUY_XP", "SELL", "PASS"} <= set(result["legal_action_types"])
    assert any(x["action"] == "SELL" and x["legal_bench_slots"] == [0] for x in result["alternatives"])
    assert any(x["action"] == "PASS" for x in result["alternatives"])
    assert result["legal_mask_contract"] == "tft.ppo-action.v1"


def test_critical_hp_and_contextual_buy_option_explain_retained_gold():
    result = _audit()
    assert result["policy_action_confirmed"] is True
    assert result["hp_urgency"] == "critical"
    assert result["gold_above_interest_cap"] == 70
    buy = next(x for x in result["alternatives"] if x["action"] == "BUY" and x["unit_id"] == "frontline_upgrade")
    assert buy["expected_gain"] == 2.5 and buy["risk"] == "low"
    assert result["retained_gold_with_alternatives"] is True
    assert result["streak_posture"] == "loss_streak"
    assert result["evaluator_used_as_target"] is False


def test_win_streak_and_stage_transition_are_preserved_without_fixed_spend_rule():
    result = _audit(
        hp=85, strategy="PRESERVE_WIN_STREAK",
        economic_context={"streak": {"type": "win", "count": 5},
                          "round_transition": True,
                          "future_estimate": {"target_level": 8},
                          "expected_gain": None, "investment_risk": None,
                          "decision_reason": "protect_interest"},
        selected_action="PASS",
    )
    assert result["streak_posture"] == "win_streak"
    assert result["round_transition"] is True
    assert result["gold_above_interest_cap"] == 70
    assert result["retained_gold_with_alternatives"] is False
    assert "decision_expected_gain_unavailable" in result["evidence_gaps"]


def test_loss_streak_and_critical_hp_are_independent_evidence():
    result = _audit(
        economic_context={"streak": "LOSS_STREAK", "round_transition": False,
                          "future_projection": {"level": 7}, "expected_gain": 1.0,
                          "investment_risk": "medium", "decision_reason": "stabilize"},
        strategy="STABILIZE_BOARD",
    )
    assert result["streak_posture"] == "loss_streak"
    assert result["hp_urgency"] == "critical"
    assert result["risk"] == "medium"


def test_target_level_reached_is_not_misrepresented_as_xp_value():
    result = _audit(level=7, target_level=7, xp=0)
    xp = next(x for x in result["alternatives"] if x["action"] == "BUY_XP")
    assert xp["target_reached"] is True
    assert xp["cost"] == 4


def test_no_useful_options_and_unavailable_masks_remain_explicit():
    result = _audit(
        action_masks=_masks(buy=True, reroll=False, xp=False, sell=False, pass_=True, shop=(1,)),
        shop_candidates=[{"unit_id": "unknown", "cost": 3}],
        economic_context={"streak": None, "round_transition": None,
                          "future_estimate": None, "expected_gain": None,
                          "investment_risk": None, "decision_reason": None},
    )
    assert result["legal_action_types"] == ["BUY", "PASS"]
    assert result["retained_gold_with_alternatives"] is False
    assert "no_useful_buy_option_evidenced" in result["evidence_gaps"]
    assert "round_transition_context_missing" in result["evidence_gaps"]


def test_forced_fallback_is_never_eligible_for_ppo_learning():
    result = _audit(action_source="fallback", execution_status="executed", selected_action="BUY")
    assert result["policy_action_confirmed"] is False
    assert result["learning_eligibility"] == "excluded_forced_or_unconfirmed"


def test_non_executed_policy_action_is_not_confirmed_learning_evidence():
    result = _audit(action_source="policy", execution_status="rejected")
    assert result["policy_action_confirmed"] is False


def test_missing_gold_and_shop_context_are_not_zero_or_inferred():
    result = _audit(gold=None, shop_candidates=None, action_masks=None)
    assert result["status"] == "economic_state_unavailable"
    assert "gold" in result["evidence_gaps"]
    assert result["alternatives"] == []


def test_viewer_export_integrates_context_and_keeps_forced_separate():
    from viewer.audit_context_export import build_economic_decision_audit, format_economic_decision_audit_markdown

    report = {"decision_timeline": [
        {"player": "player_1", "round": "4-2", "step": 3, "player_decision_sequence": 9,
         "action_name": "PASS", "action_source": "policy", "execution_status": "executed",
         "strategy": "EMERGENCY_INVESTMENT",
         "decision_context": {"gold": 85, "hp": 12, "level": 6, "target_level": 7, "xp": 16,
                              "action_masks": _masks(), "shop_candidates": [
                                  {"unit_id": "upgrade", "cost": 3, "priority": "frontline_fit"}],
                              "streak": {"type": "loss"}, "round_transition": False,
                              "future_estimate": {"target_level": 7},
                              "expected_gain": 1.5, "investment_risk": "low",
                              "decision_reason": "stabilize"}},
        {"player": "player_1", "round": "4-2", "step": 4, "action_name": "BUY_XP",
         "action_source": "forced", "execution_status": "executed",
         "decision_context": {"gold": 30, "hp": 10, "level": 6, "target_level": 7, "xp": 16}},
    ]}
    audit = build_economic_decision_audit(report)
    markdown = format_economic_decision_audit_markdown(audit)
    assert audit["decision_count"] == 2
    assert audit["policy_action_count"] == 1
    assert audit["forced_or_fallback_count"] == 1
    assert audit["records"][0]["streak_posture"] == "loss_streak"
    assert audit["records"][1]["learning_eligibility"] == "excluded_forced_or_unconfirmed"
    assert "Ganho esperado=" in markdown
    assert "Evaluator/Controller permanecem fora" in markdown


def test_evaluator_recommendations_are_not_used_as_economic_evidence():
    from viewer.audit_context_export import build_economic_decision_audit

    audit = build_economic_decision_audit({"decision_timeline": [{
        "action_name": "PASS", "evaluator": {"recommended_action": "BUY_XP"},
        "decision_context": {},
    }]})
    record = audit["records"][0]
    assert record["alternatives"] == []
    assert record["policy_action_confirmed"] is False
    assert "gold" in record["evidence_gaps"]



def test_composition_pairs_lives_and_interest_are_captured_as_decision_time_evidence():
    result = _audit(economic_context={
        "streak": {"type": "win", "count": 3},
        "round_transition": False,
        "future_estimate": {"target_level": 8},
        "expected_gain": 1.0,
        "investment_risk": "low",
        "decision_reason": "preserve_streak",
        "composition": {"traits": ["frontline", "backline"]},
        "pairs": {"unit_a": 1, "unit_b": 2},
        "remaining_lives": 34,
        "interest": 5,
    })
    assert result["composition_evidence"]["traits"] == ["frontline", "backline"]
    assert result["pair_evidence"]["unit_b"] == 2
    assert result["remaining_lives"] == 34
    assert result["interest_evidence"] == 5


def test_economic_audit_correlates_policy_source_only_by_unique_native_trace_identity():
    from viewer.audit_context_export import build_economic_decision_audit

    decision = {
        "player": "Jogador 1", "round": 12, "step": 8,
        "player_decision_sequence": 14, "decision_sequence": 90,
        "engine_match_id": "engine-match-a", "engine_instance_id": "engine-1",
        "action_name": "PASS", "strategy": "PRESERVE_WIN_STREAK",
        "source_payload": {"action_source": "policy", "execution_status": "executed"},
        "decision_context": {"gold": 80, "hp": 70, "action_masks": _masks(),
                             "shop_candidates": []},
    }
    trace = {
        "identity": {"match_id": "session-a", "player_id": 0, "round": 12,
                     "player_decision_sequence": 14, "engine_match_id": "engine-match-a",
                     "decision_sequence": 90, "engine_instance_id": "engine-1"},
        "status": {"action_context": "matched"},
        "ppo": {"action_source": "policy", "proposed_action": "PASS",
                "executed_action": "PASS", "execution_status": "executed"},
    }
    audit = build_economic_decision_audit({
        "session_metadata": {"match_id": "session-a"},
        "decision_timeline": [decision],
        "end_to_end_decision_trace": {"records": [trace]},
    })
    record = audit["records"][0]
    assert audit["policy_action_count"] == 1
    assert record["trace_correlation_status"] == "matched_exact_native_identity"
    assert record["action_source"] == "policy"
    assert record["execution_status"] == "executed"
    assert record["policy_action_confirmed"] is True
    assert record["trace_action_match"] is True


def test_economic_audit_does_not_promote_source_hints_without_exact_trace_identity():
    from viewer.audit_context_export import build_economic_decision_audit

    audit = build_economic_decision_audit({
        "session_metadata": {"match_id": "session-a"},
        "decision_timeline": [{
            "player": "Jogador 1", "round": 12, "step": 8,
            "action_name": "PASS", "action_source": "policy",
            "execution_status": "executed", "source_payload": {
                "action_source": "policy", "execution_status": "executed",
            },
            "decision_context": {"gold": 80, "action_masks": _masks()},
        }],
        "end_to_end_decision_trace": {"records": []},
    })
    record = audit["records"][0]
    assert audit["policy_action_count"] == 0
    assert record["trace_correlation_status"] == "identity_unavailable"
    assert record["policy_action_confirmed"] is False
    assert record["action_source"] is None
    assert record["source_hint_unverified"] == "policy"


def test_economic_audit_marks_duplicate_native_trace_identity_ambiguous():
    from viewer.audit_context_export import build_economic_decision_audit

    decision = {
        "player": "Jogador 1", "round": 12, "player_decision_sequence": 14,
        "decision_sequence": 90, "engine_match_id": "engine-match-a",
        "action_name": "PASS", "source_payload": {"action_source": "policy"},
        "decision_context": {"gold": 80, "action_masks": _masks()},
    }
    trace = {
        "identity": {"match_id": "session-a", "player_id": 0, "round": 12,
                     "player_decision_sequence": 14, "engine_match_id": "engine-match-a",
                     "decision_sequence": 90},
        "status": {"action_context": "matched"},
        "ppo": {"action_source": "policy", "proposed_action": "PASS",
                "executed_action": "PASS"},
    }
    audit = build_economic_decision_audit({
        "session_metadata": {"match_id": "session-a"},
        "decision_timeline": [decision],
        "end_to_end_decision_trace": {"records": [trace, dict(trace)]},
    })
    record = audit["records"][0]
    assert audit["trace_correlation"]["duplicate_trace_identity_count"] == 1
    assert record["trace_correlation_status"] == "ambiguous_trace_identity"
    assert record["policy_action_confirmed"] is False
