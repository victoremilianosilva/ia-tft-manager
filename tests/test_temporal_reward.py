from temporal_reward import (
    ATTRIBUTABLE, INCONCLUSIVE, SHARED,
    TemporalAttributionLedger,
    classify_native_temporal_event,
)


def _source():
    return {
        "event_id": "action-10",
        "engine_instance_id": "engine-1",
        "episode_id": 7,
        "player_id": 2,
        "source_player_decision_sequence": 10,
        "outcome_player_decision_sequence": 11,
        "handler_applied": True,
        "decision_advanced": True,
    }


def _source_temporal():
    return {
        "event_id": "action-10",
        "event_type": "action_outcome",
        "engine_instance_id": "engine-1",
        "episode_id": 7,
        "player_id": 2,
        "source_player_decision_sequence": 10,
        "observed_player_decision_sequence": 11,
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


def test_native_composition_event_is_attributable_with_joined_source_round():
    result = classify_native_temporal_event(
        _event(), _source(), _source_temporal(), history_complete=True
    )
    assert result.status == ATTRIBUTABLE
    assert result.reason == "causal_link_valid"
    assert result.horizon_rounds == 2


def test_missing_source_action_round_is_inconclusive():
    result = classify_native_temporal_event(
        _event(), _source(), None, history_complete=True
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "source_action_round_missing"


def test_incomplete_history_never_receives_credit():
    result = classify_native_temporal_event(
        _event(), _source(), _source_temporal(), history_complete=False
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "incomplete_history"


def test_intervening_action_makes_attribution_shared():
    event = _event()
    event["observed_player_decision_sequence"] = 12
    result = classify_native_temporal_event(
        event, _source(), _source_temporal(), history_complete=True
    )
    assert result.status == SHARED
    assert result.intervening_actions == 1


def test_source_identity_mismatch_is_inconclusive():
    source = _source()
    source["episode_id"] = 8
    source_temporal = _source_temporal()
    source_temporal["episode_id"] = 8
    result = classify_native_temporal_event(
        _event(), source, source_temporal, history_complete=True
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "identity_mismatch"


def test_failed_source_action_is_inconclusive():
    source = _source()
    source["handler_applied"] = False
    result = classify_native_temporal_event(
        _event(), source, _source_temporal(), history_complete=True
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "source_action_not_applied"


def test_expired_horizon_is_inconclusive():
    event = _event()
    event["round"] = 6
    result = classify_native_temporal_event(
        event, _source(), _source_temporal(), history_complete=True
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "expired_horizon"


def test_existing_reward_owners_cannot_be_credited_again():
    result = classify_native_temporal_event(
        _event("combat_damage"), _source(), _source_temporal(), history_complete=True
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "owned_by_existing_reward"
    assert result.reward_owner == "combat"


def test_duplicate_credit_is_rejected():
    result = classify_native_temporal_event(
        _event(), _source(), _source_temporal(),
        history_complete=True, already_credited=True
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "duplicate_credit"


def test_unsupported_or_unlinked_event_is_inconclusive():
    event = _event("unknown_fact")
    result = classify_native_temporal_event(
        event, _source(), _source_temporal(), history_complete=True
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "invalid_identity_or_unsupported_type"


class _Rollout:
    def __init__(self):
        self.sources = {}
    def register_temporal_source(self, step, agent, event_id):
        self.sources[event_id] = (step, agent)


def _context():
    action = _source()
    action.update({
        "opportunity_cost_contract_id": "tft.ppo.opportunity-cost-native",
        "opportunity_cost_contract_version": 1,
        "opportunity_cost_evidence_available": False,
    })
    source_event = _source_temporal()
    source_event["global_sequence"] = 1
    consequence = _event()
    consequence["global_sequence"] = 2
    return {
        "engine_instance_id": "engine-1",
        "episode_id": 7,
        "temporal_history_complete": True,
        "action_outcome_events": [action],
        "temporal_events": [source_event, consequence],
    }


def test_ledger_maps_delayed_fact_to_exact_original_rollout_row():
    ledger = TemporalAttributionLedger()
    rollout = _Rollout()
    results = ledger.observe_rollout_transition(
        rollout, step_index=4, update=9, action_contexts=[_context()]
    )
    assert rollout.sources["action-10"] == (4, 2)
    assert len(results) == 1
    assert results[0].status == ATTRIBUTABLE
    assert results[0].source_transition_available is True
    assert results[0].source_transition_update == 9
    assert results[0].source_transition_step == 4
    assert results[0].source_transition_agent == 2


def test_ledger_refuses_retroactive_credit_after_source_rollout_was_optimized():
    ledger = TemporalAttributionLedger()
    rollout = _Rollout()
    ledger.observe_rollout_transition(
        rollout, step_index=0, update=1, action_contexts=[{
            **_context(),
            "temporal_events": [_source_temporal()],
        }]
    )
    ledger.mark_rollout_optimized(1)
    next_context = _context()
    next_context["action_outcome_events"] = []
    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=2, action_contexts=[next_context]
    )
    assert results[0].status == INCONCLUSIVE
    assert results[0].reason == "source_transition_already_optimized"


def test_ledger_checkpoint_persists_deduplication_but_invalidates_engine_sources_on_resume():
    ledger = TemporalAttributionLedger()
    rollout = _Rollout()
    ledger.observe_rollout_transition(
        rollout, step_index=0, update=1, action_contexts=[{
            **_context(),
            "temporal_events": [_source_temporal()],
        }]
    )
    state = ledger.state_dict()
    restored = TemporalAttributionLedger()
    discarded = restored.load_state_dict(state, discard_pending_sources=True)
    assert discarded == 1
    assert restored.discarded_on_resume == 1
    assert restored.state_dict()["sources"] == []
