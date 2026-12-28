from viewer.strategy_provenance_audit import classify_strategy_provenance

def _decision(**overrides):
    value = {
        "boundary": True, "decision_valid": True, "previous_strategy_id": 1,
        "sampled_strategy_id": 2, "active_strategy_id": 2,
        "boundary_reason": "entity_or_trait_change",
        "strategy_mask": [True, True, True],
        "strategy_pre_mask_logits": [0.1, 0.2, 0.3],
        "strategy_logits": [0.1, 0.2, 0.3],
        "strategy_probabilities": [0.2, 0.3, 0.5],
        "strategy_head_input": [0.4, 0.5],
        "strategy_context_evidence": {"status": "available", "source": "viewer_strategy_age_and_reward_ema"},
    }
    value.update(overrides)
    return value

def _identity():
    return {"match_id": "match-a", "player_id": 0, "round": 3,
            "player_decision_sequence": 12, "engine_instance_id": "engine-a"}

def test_selected_strategy_is_reconstructable_with_complete_head_and_identity():
    result = classify_strategy_provenance(_decision(), _identity())
    assert result["kind"] == "selected_new"
    assert result["status"] == "reconstructable"
    assert result["head_evidence_valid"] is True

def test_retained_strategy_is_distinguished_from_new_sample():
    result = classify_strategy_provenance(_decision(
        boundary=False, decision_valid=False, sampled_strategy_id=None,
        active_strategy_id=1, strategy_mask=None, strategy_logits=None,
        strategy_pre_mask_logits=None, strategy_probabilities=None,
    ), _identity())
    assert result["kind"] == "retained_previous"
    assert result["status"] == "retained_with_identity"

def test_gru_reset_without_prior_strategy_is_explicit():
    result = classify_strategy_provenance(_decision(
        previous_strategy_id=-1, sampled_strategy_id=None, active_strategy_id=-1,
        policy_memory_reset_reason="engine_or_episode_identity_changed",
    ), _identity())
    assert result["kind"] == "reset_without_prior_strategy"

def test_empty_strategy_mask_is_not_reported_as_selection():
    result = classify_strategy_provenance(_decision(strategy_mask=[False, False, False]), _identity())
    assert result["kind"] == "invalid_mask"
    assert result["status"] == "invalid_mask"

def test_forced_fallback_is_excluded_from_strategy_learning_evidence():
    result = classify_strategy_provenance(_decision(
        selection_status="fallback", fallback_reason="viewer_fallback"
    ), _identity())
    assert result["kind"] == "fallback"
    assert result["status"] == "fallback_excluded"

def test_missing_identity_or_head_payload_stays_inconclusive():
    result = classify_strategy_provenance(_decision(strategy_head_input=None), {})
    assert result["status"] == "inconclusive"
    assert result["identity_valid"] is False

def test_gru_continuation_is_distinguished_from_reset():
    result = classify_strategy_provenance(
        _decision(boundary=False, decision_valid=False, sampled_strategy_id=None,
                 active_strategy_id=1, strategy_mask=None, strategy_logits=None,
                 strategy_pre_mask_logits=None, strategy_probabilities=None),
        _identity(),
        {"status": "continued", "contract_id": "tft.ppo.gru-memory.v1",
         "hidden_size": 512, "state_scope": "engine_episode_player"},
    )
    assert result["kind"] == "retained_previous"
    assert result["recurrent_state"]["status"] == "continued"
    assert result["recurrent_state"]["hidden_size"] == 512
