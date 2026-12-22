import pytest

from reward_signal_calibration import (
    analyze_action_lifecycles,
    audit_reward_hacking_patterns,
    build_attribution_candidates,
    extract_native_outcome_events,
    validate_calibration_manifest,
    analyze_counterfactual_valuation_reports,
    summarize_native_opportunity_reward_scale,
)


def _action(seq, family="purchase", *, applied=True):
    return {
        "contract_id": "tft.reward-action-outcome.v1",
        "event_id": f"action-{seq}",
        "engine_instance_id": "engine",
        "episode_id": 1,
        "player_id": 0,
        "action": {"family": family, "handler_applied": applied},
        "source_decision": {"player_decision_sequence": seq},
        "outcome_snapshot": {"player_decision_sequence": seq + 1},
        "causal_attribution": "not_established",
        "reward_eligible": False,
    }


def _outcome(seq=3):
    return {
        "event_id": "combat-1",
        "engine_instance_id": "engine",
        "episode_id": 1,
        "player_id": 0,
        "player_decision_sequence": seq,
        "source": "native_pvp_resolution",
        "reward": 1.0,
    }


def test_exclusive_candidate_never_moves_native_reward():
    result = build_attribution_candidates(
        action_events=[_action(1)], outcome_events=[_outcome(3)]
    )[0]
    assert result["attribution"] == "exclusive_candidate"
    assert result["causal_attribution"] == "candidate_not_proven"
    assert result["reward"] is None
    assert result["reward_moved"] is False


def test_intervening_action_blocks_delayed_credit():
    result = build_attribution_candidates(
        action_events=[_action(1), _action(2, "xp_purchase")],
        outcome_events=[_outcome(3)],
    )[0]
    assert result["attribution"] == "ambiguous"
    assert result["action_event_id"] is None


def test_multiple_candidate_actions_are_ambiguous():
    result = build_attribution_candidates(
        action_events=[_action(1), _action(2, "purchase")],
        outcome_events=[_outcome(3)],
    )[0]
    assert result["attribution"] == "ambiguous"


def test_failed_handler_does_not_receive_attribution():
    result = build_attribution_candidates(
        action_events=[_action(1, applied=False)], outcome_events=[_outcome(2)]
    )[0]
    assert result["attribution"] == "unattributed"


def test_calibration_manifest_rejects_missing_evidence_and_split_overlap():
    with pytest.raises(ValueError, match="evidência obrigatória"):
        validate_calibration_manifest({})
    manifest = {
        "dataset_hash": "d", "code_revision": "c", "engine_revision": "e",
        "catalog_hash": "k", "train_episode_ids": ["a"],
        "validation_episode_ids": ["b"], "test_episode_ids": ["c"],
        "seed_manifest_hash": "s", "pre_registered_hypothesis": "h",
        "baseline_report_hash": "b", "candidate_report_hash": "c",
        "ablation_report_hash": "a",
    }
    assert validate_calibration_manifest(manifest)["reward_activation_allowed"] is False
    manifest["test_episode_ids"] = ["a"]
    with pytest.raises(ValueError, match="se sobrepõem"):
        validate_calibration_manifest(manifest)



def test_extracts_native_outcomes_from_reward_audit_identity():
    audit = {
        "contract_id": "tft.ppo.reward-audit.v5",
        "contract_version": 5,
        "engine_instance_id": "engine",
        "episode_id": 1,
        "player_rewards": [
            {
                "player_id": player_id,
                "outcome_player_decision_sequence": 12,
                "combat_outcome": ({
                    "event_id": f"combat-{player_id}",
                    "source": "native_pvp_resolution",
                    "reward": 0.5,
                    "combat_sequence": 4,
                } if player_id == 0 else None),
                "terminal_placement": None,
            }
            for player_id in range(8)
        ],
    }
    outcomes = extract_native_outcome_events(audit)
    assert len(outcomes) == 1
    assert outcomes[0]["event_id"] == "combat-0"
    assert outcomes[0]["player_decision_sequence"] == 12
    assert outcomes[0]["engine_instance_id"] == "engine"



def test_duplicate_native_outcome_event_id_is_rejected():
    duplicate = _outcome(3)
    with pytest.raises(ValueError, match="duplicado"):
        build_attribution_candidates(
            action_events=[_action(1)],
            outcome_events=[duplicate, dict(duplicate)],
        )



def _action_event(seq, family="purchase", *, units_added=(), units_removed=(), applied=True):
    return {"contract_id":"tft.reward-action-outcome.v1","event_id":f"action-{seq}",
        "engine_instance_id":"engine","episode_id":1,"player_id":0,
        "action":{"family":family,"handler_applied":applied},
        "source_decision":{"player_decision_sequence":seq},
        "outcome_snapshot":{"player_decision_sequence":seq+1},
        "facts":{"units_added":list(units_added),"units_removed":list(units_removed)},
        "causal_attribution":"not_established","reward_eligible":False}


def test_lifecycle_records_delayed_outcome_without_moving_reward():
    result=analyze_action_lifecycles(action_events=[_action_event(1)],outcome_events=[_outcome(3)])
    assert result["delayed_outcome_candidates"][0]["decision_gap"]==2
    assert result["delayed_outcome_candidates"][0]["status"]=="temporal_candidate_only"
    assert result["reward"] is None and result["reward_moved"] is False


def test_lifecycle_marks_later_sale_as_reversal_not_negative_reward():
    unit={"uuid":"u1","champion_id":"A"}
    result=analyze_action_lifecycles(action_events=[
        _action_event(1,"purchase",units_added=[unit]),_action_event(3,"sale",units_removed=[unit])])
    assert result["reversals"][0]["kind"]=="purchase_reversed_by_sale"
    assert result["reversals"][0]["unit_uuid"]=="u1"
    assert result["reversals"][0]["reward"] is None


def test_lifecycle_marks_composition_change_as_unproven_pivot_candidate():
    result=analyze_action_lifecycles(action_events=[
        _action_event(1,"sale",units_removed=[{"uuid":"u1","champion_id":"A"}]),
        _action_event(3,"purchase",units_added=[{"uuid":"u2","champion_id":"B"}])])
    assert result["pivot_candidates"][0]["kind"]=="pivot_candidate"
    assert result["pivot_candidates"][0]["causal_attribution"]=="not_established"


def test_reward_hacking_audit_flags_repeated_reroll_without_assigning_reward():
    findings=audit_reward_hacking_patterns([_action_event(seq,"reroll") for seq in (1,2,3)])
    assert findings[0]["pattern"]=="repeated_reroll_farming_candidate"
    assert findings[0]["reward"] is None and findings[0]["reward_moved"] is False


def test_reward_hacking_audit_flags_pass_streak_and_positioning_loop():
    pass_findings=audit_reward_hacking_patterns([_action_event(seq,"pass") for seq in (1,2,3,4)])
    position_findings=audit_reward_hacking_patterns([_action_event(seq,"positioning") for seq in (1,2,3)])
    assert pass_findings[-1]["pattern"]=="pass_streak_candidate"
    assert position_findings[-1]["pattern"]=="repeated_positioning_farming_candidate"


def test_lifecycle_rejects_duplicate_delivery_and_never_links_other_player():
    duplicate=_action_event(1)
    with pytest.raises(ValueError,match="duplicado"):
        analyze_action_lifecycles(action_events=[duplicate,dict(duplicate)])
    outcome=_outcome(3); outcome["player_id"]=1
    result=analyze_action_lifecycles(action_events=[_action_event(1)],outcome_events=[outcome])
    assert result["delayed_outcome_candidates"]==[]



def test_reward_hacking_audit_flags_buy_sell_churn_by_physical_uuid():
    unit={"uuid":"u1","champion_id":"A"}
    findings=audit_reward_hacking_patterns([
        _action_event(1,"purchase",units_added=[unit]),
        _action_event(2,"sale",units_removed=[unit]),
    ])
    assert findings[-1]["pattern"]=="purchase_sale_churn_candidate"
    assert findings[-1]["reward"] is None



def test_failed_action_still_requires_valid_identity_and_monotonic_snapshot():
    malformed = _action(1, applied=False)
    malformed["engine_instance_id"] = ""
    with pytest.raises(ValueError, match="Identidade Engine"):
        build_attribution_candidates(action_events=[malformed], outcome_events=[])
    malformed = _action(1, applied=False)
    malformed["outcome_snapshot"]["player_decision_sequence"] = 1
    with pytest.raises(ValueError, match="não sucede"):
        build_attribution_candidates(action_events=[malformed], outcome_events=[])



def _counterfactual_report(episode, sequence, effect, *, metric="owned_copy_equivalent"):
    fingerprint = f"source-{episode}-{sequence}"
    return {
        "contract_id": "tft.counterfactual-replay-report",
        "contract_version": 1,
        "engine_instance_id": f"engine-{episode}",
        "episode_id": episode,
        "player_id": 0,
        "source_player_decision_sequence": sequence,
        "horizon_decisions": 3,
        "source_audit_fingerprint": fingerprint,
        "complete": True,
        "reward_activation_allowed": False,
        "scalar_opportunity_cost": None,
        "branches": [
            {"observed": True, "status": "completed", "handler_applied": True,
             "horizon_reached": True, "source_audit_fingerprint": fingerprint},
            {"observed": False, "status": "completed", "handler_applied": True,
             "horizon_reached": True, "source_audit_fingerprint": fingerprint},
        ],
        "evidence_deltas": [
            {"evidence_id": f"{fingerprint}:residual", "metric": metric,
             "owner": "opportunity_cost_residual", "eligible_for_opportunity_cost": True,
             "valuation_status": "unvalued_raw_delta_only",
             "alternative_minus_observed": effect},
            {"evidence_id": f"{fingerprint}:board", "metric": "board_quality",
             "owner": "board_quality_reward", "eligible_for_opportunity_cost": False,
             "valuation_status": "already_owned_by_board_quality_reward",
             "alternative_minus_observed": 99.0},
        ],
    }


def test_counterfactual_valuation_reports_are_episode_clustered_and_never_activate_reward():
    reports = {
        "train": [
            _counterfactual_report(1, 1, 2.0),
            _counterfactual_report(1, 2, 4.0),
            _counterfactual_report(2, 1, 1.0),
        ],
        "validation": [
            _counterfactual_report(3, 1, 2.0),
            _counterfactual_report(4, 1, 4.0),
        ],
        "test": [
            _counterfactual_report(5, 1, -1.0),
            _counterfactual_report(6, 1, 1.0),
        ],
    }
    result = analyze_counterfactual_valuation_reports(reports_by_split=reports)
    train = result["splits"]["train"]["owned_copy_equivalent"]
    assert train["episode_count"] == 2
    assert train["comparison_count"] == 3
    assert train["mean_episode_effect"] == 2.0  # mean((2 + 4) / 2, 1)
    assert train["approx_95_percent_interval"] is not None
    assert result["coefficients_fitted"] is False
    assert result["coefficients_approved"] is False
    assert result["reward_activation_allowed"] is False
    assert result["scalar_opportunity_cost"] is None


def test_counterfactual_valuation_requires_disjoint_episode_splits():
    reports = {
        "train": [_counterfactual_report(1, 1, 1.0)],
        "validation": [_counterfactual_report(1, 2, 2.0)],
        "test": [_counterfactual_report(3, 1, 3.0)],
    }
    with pytest.raises(ValueError, match="se sobrepõem"):
        analyze_counterfactual_valuation_reports(reports_by_split=reports)


def test_counterfactual_valuation_rejects_incomplete_or_misattributed_evidence():
    reports = {
        "train": [_counterfactual_report(1, 1, 1.0)],
        "validation": [_counterfactual_report(2, 1, 2.0)],
        "test": [_counterfactual_report(3, 1, 3.0)],
    }
    reports["train"][0]["branches"][1]["horizon_reached"] = False
    with pytest.raises(ValueError, match="Branch incompleta"):
        analyze_counterfactual_valuation_reports(reports_by_split=reports)


def test_opportunity_reward_scale_uses_native_audits_without_checkpoint_or_fitting():
    rows = []
    for player_id in range(8):
        rows.append({
            "player_id": player_id,
            "opportunity_cost_reward": {
                "contract_id": "tft.ppo.opportunity-cost-native",
                "contract_version": 1,
                "evidence_available": player_id == 0,
                "total": 0.008 if player_id == 0 else 0.0,
            },
            "board_quality_shadow": {"shadow_reward": 0.02},
            "economic_contextual_reward": {"total": -0.01},
            "strategic_coherence_reward": {"components": {"total": 0.004}},
        })
    audit = {
        "contract_id": "tft.ppo.reward-audit.v5",
        "contract_version": 5,
        "engine_instance_id": "engine-native",
        "episode_id": 7,
        "player_rewards": rows,
    }
    result = summarize_native_opportunity_reward_scale([audit])
    assert result["ppo_checkpoint_required"] is False
    assert result["coefficients_fitted"] is False
    assert result["coefficients_approved"] is False
    assert result["reward_activation_decision"] == "not_performed"
    assert result["evidence_count"] == 1
    assert result["evidence_coverage"] == 1 / 8
    assert result["opportunity_reward"]["max_abs"] == pytest.approx(0.008)


def test_opportunity_reward_scale_rejects_old_audit_contract():
    audit = {
        "contract_id": "tft.ppo.reward-audit.v4",
        "contract_version": 4,
        "engine_instance_id": "engine-native",
        "episode_id": 7,
        "player_rewards": [{} for _ in range(8)],
    }
    with pytest.raises(ValueError, match="contract v5"):
        summarize_native_opportunity_reward_scale([audit])
