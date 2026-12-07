from temporal_reward import (
    ATTRIBUTABLE, INCONCLUSIVE, SHARED,
    classify_native_temporal_event,
)


def _source():
    return {
        "event_id": "action-10",
        "engine_instance_id": "engine-1",
        "episode_id": 7,
        "player_id": 2,
        "handler_applied": True,
        "decision_advanced": True,
        "round": 3,
    }


def _event(event_type="composition_transition"):
    return {
        "event_id": "temporal-20",
        "event_type": event_type,
        "engine_instance_id": "engine-1",
        "episode_id": 7,
        "player_id": 2,
        "causal_event_id": "action-10",
        "source_player_decision_sequence": 10,
        "observed_player_decision_sequence": 11,
        "round": 4,
        "delayed": True,
    }


def test_native_composition_event_is_attributable_only_with_complete_causal_chain():
    result = classify_native_temporal_event(_event(), _source(), history_complete=True)
    assert result.status == ATTRIBUTABLE
    assert result.reason == "causal_link_valid"
    assert result.horizon_rounds == 2


def test_incomplete_history_never_receives_credit():
    result = classify_native_temporal_event(_event(), _source(), history_complete=False)
    assert result.status == INCONCLUSIVE
    assert result.reason == "incomplete_history"


def test_intervening_action_makes_attribution_shared():
    event = _event()
    event["observed_player_decision_sequence"] = 12
    result = classify_native_temporal_event(event, _source(), history_complete=True)
    assert result.status == SHARED
    assert result.intervening_actions == 1


def test_source_identity_mismatch_is_inconclusive():
    source = _source()
    source["episode_id"] = 8
    result = classify_native_temporal_event(_event(), source, history_complete=True)
    assert result.status == INCONCLUSIVE
    assert result.reason == "identity_mismatch"


def test_failed_source_action_is_inconclusive():
    source = _source()
    source["handler_applied"] = False
    result = classify_native_temporal_event(_event(), source, history_complete=True)
    assert result.status == INCONCLUSIVE
    assert result.reason == "source_action_not_applied"


def test_expired_horizon_is_inconclusive():
    event = _event()
    event["round"] = 6
    result = classify_native_temporal_event(event, _source(), history_complete=True)
    assert result.status == INCONCLUSIVE
    assert result.reason == "expired_horizon"


def test_existing_reward_owners_cannot_be_credited_again():
    result = classify_native_temporal_event(
        _event("combat_damage"), _source(), history_complete=True
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "owned_by_existing_reward"
    assert result.reward_owner == "combat"


def test_duplicate_credit_is_rejected():
    result = classify_native_temporal_event(
        _event(), _source(), history_complete=True, already_credited=True
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "duplicate_credit"


def test_unsupported_or_unlinked_event_is_inconclusive():
    event = _event("unknown_fact")
    result = classify_native_temporal_event(event, _source(), history_complete=True)
    assert result.status == INCONCLUSIVE
    assert result.reason == "invalid_identity_or_unsupported_type"
