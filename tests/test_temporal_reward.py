import pytest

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
    def resolve_temporal_source(self, event_id):
        return self.sources.get(event_id)

    def resolve_strategy_decision_source(self, step, agent):
        return (step, agent)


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



def test_acquisition_progression_and_opportunity_rewards_remain_immediate_action_owned():
    ledger = TemporalAttributionLedger()
    rollout = _Rollout()
    context = _context()
    action = context["action_outcome_events"][0]
    action.update({
        "action_type": 0,
        "acquisition_reward": 0.005,
        "unit_progression_reward": 0.0,
        "opportunity_cost_reward": -0.002,
        "strategic_coherence_reward": 0.0,
        "strategic_coherence_evidence_available": False,
        "economic_reward": 0.0,
        "economic_reward_evidence_available": False,
    })

    ledger.observe_rollout_transition(
        rollout, step_index=3, update=4, action_contexts=[context]
    )

    source = next(
        row for row in ledger.state_dict()["sources"]
        if row["event_id"] == "action-10"
    )
    assert source["deferred_coherence_reward"] == 0.0
    assert source["deferred_economic_reward"] == 0.0
    assert source["action"]["acquisition_reward"] == pytest.approx(0.005)
    assert source["action"]["unit_progression_reward"] == pytest.approx(0.0)
    assert source["action"]["opportunity_cost_reward"] == pytest.approx(-0.002)


def test_ledger_refuses_retroactive_credit_after_source_rollout_was_optimized():
    ledger = TemporalAttributionLedger()
    rollout = _Rollout()
    source_context = _context()
    source_action = source_context["action_outcome_events"][0]
    source_action.update({
        "action_type": 0,
        "acquisition_reward": 0.005,
        "unit_progression_reward": 0.0,
        "opportunity_cost_reward": -0.002,
        "strategic_coherence_reward": 0.0,
        "strategic_coherence_evidence_available": False,
        "economic_reward": 0.0,
        "economic_reward_evidence_available": False,
    })
    ledger.observe_rollout_transition(
        rollout, step_index=0, update=1, action_contexts=[{
            **source_context,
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
    source = next(
        row for row in ledger.state_dict()["sources"]
        if row["event_id"] == "action-10"
    )
    assert source["action"]["acquisition_reward"] == pytest.approx(0.005)
    assert source["action"]["unit_progression_reward"] == pytest.approx(0.0)
    assert source["action"]["opportunity_cost_reward"] == pytest.approx(-0.002)
    assert source["deferred_coherence_reward"] == 0.0
    assert source["deferred_economic_reward"] == 0.0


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



def test_competing_native_temporal_event_makes_consequence_shared():
    event = _event()
    result = classify_native_temporal_event(
        event, _source(), _source_temporal(), history_complete=True,
        competing_consequences=1,
    )
    assert result.status == SHARED
    assert result.reason == "competing_temporal_event"
    assert result.competing_consequences == 1


def test_invalid_competing_consequence_count_is_inconclusive():
    result = classify_native_temporal_event(
        _event(), _source(), _source_temporal(), history_complete=True,
        competing_consequences=-1,
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "invalid_competing_consequence_count"


def test_ledger_detects_intervening_native_event_from_global_sequence():
    context = _context()
    source = context["temporal_events"][0]
    consequence = context["temporal_events"][1]
    source["global_sequence"] = 10
    competitor = {
        "event_id": "environment-event-11",
        "event_type": "environment_transition",
        "engine_instance_id": "engine-1",
        "episode_id": 7,
        "player_id": 2,
        "global_sequence": 11,
        "delayed": False,
    }
    consequence["global_sequence"] = 12
    context["temporal_events"] = [source, competitor, consequence]
    ledger = TemporalAttributionLedger()
    results = ledger.observe_rollout_transition(
        _Rollout(), step_index=0, update=1, action_contexts=[context]
    )
    assert len(results) == 1
    assert results[0].status == SHARED
    assert results[0].reason == "competing_temporal_event"
    assert results[0].competing_consequences == 1



class _RewardRollout(_Rollout):
    def __init__(self):
        self.sources = {}
        self.ptr = 1
        self.rewards = [[0.02] * 8]
        self.strategy_rewards = [[0.0] * 8]

    def adjust_reward(self, step, agent, delta):
        self.rewards[step][agent] += float(delta)

    def adjust_strategy_reward(self, step, agent, delta):
        self.strategy_rewards[step][agent] += float(delta)

    def resolve_temporal_source(self, event_id):
        return self.sources.get(event_id)


def _coherent_context():
    context = _context()
    action = context["action_outcome_events"][0]
    action["strategic_coherence_evidence_available"] = True
    action["strategic_coherence_reward"] = 0.006
    return context


def test_temporal_coherence_transfer_credits_original_row_exactly_once():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    before = rollout.rewards[0][2]
    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=3, action_contexts=[_coherent_context()]
    )
    assert rollout.rewards[0][2] == before - 0.006
    assert len(results) == 1
    assert results[0].status == ATTRIBUTABLE
    assert results[0].credit_applied is True
    assert results[0].temporal_reward == 0.006
    assert rollout.strategy_rewards[0][2] == 0.006
    assert rollout.rewards[0][2] + rollout.strategy_rewards[0][2] == pytest.approx(before)
    assert ledger.finalize_rollout(rollout, 3)["fallback_restored_count"] == 0


class _NoStrategyRewardRollout(_RewardRollout):
    def resolve_strategy_decision_source(self, step, agent):
        return None


def test_temporal_coherence_without_current_strategy_boundary_stays_action_owned():
    ledger = TemporalAttributionLedger()
    rollout = _NoStrategyRewardRollout()
    before = rollout.rewards[0][2]

    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=31, action_contexts=[_coherent_context()]
    )

    assert results[0].status == ATTRIBUTABLE
    assert results[0].credit_applied is False
    assert rollout.rewards[0][2] == before
    assert rollout.strategy_rewards[0][2] == 0.0


def test_temporal_coherence_without_consequence_falls_back_before_gae():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    before = rollout.rewards[0][2]
    context = _coherent_context()
    context["temporal_events"] = [_source_temporal()]
    ledger.observe_rollout_transition(rollout, step_index=0, update=4, action_contexts=[context])
    assert rollout.rewards[0][2] == before - 0.006
    finalized = ledger.finalize_rollout(rollout, 4)
    assert finalized["fallback_restored_count"] == 1
    assert finalized["fallback_restored_total"] == 0.006
    assert rollout.rewards[0][2] == before
    assert rollout.strategy_rewards[0][2] == 0.0


def test_shared_temporal_consequence_restores_immediate_reward():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    before = rollout.rewards[0][2]
    context = _coherent_context()
    context["temporal_events"][0]["global_sequence"] = 1
    context["temporal_events"][1]["global_sequence"] = 3
    context["temporal_events"].insert(1, {
        "event_id": "intervening-action",
        "event_type": "action_outcome",
        "engine_instance_id": "engine-1",
        "episode_id": 7,
        "player_id": 2,
        "global_sequence": 2,
    })
    context["temporal_events"][-1]["observed_player_decision_sequence"] = 12
    results = ledger.observe_rollout_transition(rollout, step_index=0, update=5, action_contexts=[context])
    assert results[0].status == SHARED
    assert results[0].credit_applied is False
    ledger.finalize_rollout(rollout, 5)
    assert rollout.rewards[0][2] == before


def test_temporal_consequence_after_optimization_never_changes_current_reward_row():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    context = _coherent_context()
    context["temporal_events"] = [_source_temporal()]
    ledger.observe_rollout_transition(rollout, step_index=0, update=6, action_contexts=[context])
    ledger.finalize_rollout(rollout, 6)
    original = rollout.rewards[0][2]
    ledger.mark_rollout_optimized(6)
    next_context = _context()
    next_context["action_outcome_events"] = []
    results = ledger.observe_rollout_transition(rollout, step_index=0, update=7, action_contexts=[next_context])
    assert results[0].status == INCONCLUSIVE
    assert results[0].reason == "source_transition_already_optimized"
    assert rollout.rewards[0][2] == original



def test_source_action_effect_events_do_not_count_as_competing_consequences():
    context = _context()
    source = context["temporal_events"][0]
    consequence = context["temporal_events"][1]
    source["global_sequence"] = 10
    consequence["global_sequence"] = 12
    direct_effect = {
        "event_id": "unit-effect-11",
        "event_type": "unit_transition",
        "engine_instance_id": "engine-1",
        "episode_id": 7,
        "player_id": 2,
        "causal_event_id": "action-10",
        "global_sequence": 11,
    }
    context["temporal_events"] = [source, direct_effect, consequence]
    ledger = TemporalAttributionLedger()
    results = ledger.observe_rollout_transition(
        _Rollout(), step_index=0, update=8, action_contexts=[context]
    )
    assert len(results) == 1
    assert results[0].status == ATTRIBUTABLE
    assert results[0].competing_consequences == 0



def test_negative_native_coherence_value_is_transferred_without_sign_change():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    context = _coherent_context()
    context["action_outcome_events"][0]["strategic_coherence_reward"] = -0.006
    before = rollout.rewards[0][2]
    results = ledger.observe_rollout_transition(rollout, step_index=0, update=9, action_contexts=[context])
    assert rollout.rewards[0][2] == before + 0.006
    assert results[0].credit_applied is True
    assert results[0].temporal_reward == -0.006
    assert rollout.strategy_rewards[0][2] == -0.006
    assert rollout.rewards[0][2] + rollout.strategy_rewards[0][2] == pytest.approx(before)


def test_missing_or_zero_coherence_evidence_stays_neutral():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    context = _coherent_context()
    context["action_outcome_events"][0]["strategic_coherence_reward"] = 0.0
    before = rollout.rewards[0][2]
    results = ledger.observe_rollout_transition(rollout, step_index=0, update=10, action_contexts=[context])
    assert results[0].status == ATTRIBUTABLE
    assert results[0].credit_applied is False
    assert results[0].temporal_reward == 0.0
    assert rollout.rewards[0][2] == before


def test_temporal_transfer_is_present_in_gae_returns_before_ppo():
    import torch
    from rollout import RolloutBuffer

    rollout = RolloutBuffer(num_steps=1, num_envs=8, obs_dim=1, action_dim=1, device="cpu")
    rollout.ptr = 1
    rollout.rewards[0, 2] = 0.02
    rollout.dones[0].fill_(1.0)
    rollout.values[0].zero_()
    rollout.trajectory_valid[0].fill_(True)
    rollout.optimization_valid[0].fill_(True)
    rollout.strategy_decision_valid[0, 2] = True
    rollout._strategy_source_indices[(0, 2)] = (0, 2)
    rollout._has_strategic_decisions = True
    ledger = TemporalAttributionLedger()
    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=11, action_contexts=[_coherent_context()]
    )
    assert results[0].credit_applied is True
    ledger.finalize_rollout(rollout, 11)
    rollout.compute_returns_and_advantages(
        torch.zeros(8), torch.ones(8), gamma=0.99, gae_lambda=0.95,
        next_state_valid=torch.ones(8, dtype=torch.bool),
    )
    assert float(rollout.returns[0, 2]) == pytest.approx(0.014)
    assert float(rollout.strategy_rewards[0, 2]) == pytest.approx(0.006)
    assert float(rollout.strategy_returns[0, 2]) == pytest.approx(0.02)



def _economic_context(reward=0.012):
    context = _context()
    action = context["action_outcome_events"][0]
    action.update({
        "action_type": 2,
        "economic_reward_contract_id": "tft.ppo.economic-contextual",
        "economic_reward_contract_version": 1,
        "economic_reward_evidence_available": True,
        "economic_reward": reward,
    })
    consequence = _event("economy_resolution")
    consequence["resource"] = "gold"
    consequence["global_sequence"] = 2
    context["temporal_events"] = [context["temporal_events"][0], consequence]
    return context


def test_economy_resolution_can_transfer_existing_native_economic_reward():
    context = _economic_context()
    result = classify_native_temporal_event(
        context["temporal_events"][1],
        context["action_outcome_events"][0],
        context["temporal_events"][0],
        history_complete=True,
    )
    assert result.status == ATTRIBUTABLE
    assert result.reward_owner == "economy"


def test_economic_temporal_event_without_native_reward_evidence_stays_owned():
    context = _economic_context()
    action = context["action_outcome_events"][0]
    action["economic_reward_evidence_available"] = False
    result = classify_native_temporal_event(
        context["temporal_events"][1], action, context["temporal_events"][0],
        history_complete=True,
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "owned_by_existing_reward"


def test_economic_reward_moves_to_strategy_row_without_creating_or_losing_reward():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    before = rollout.rewards[0][2]
    context = _economic_context(0.012)
    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=41, action_contexts=[context]
    )
    assert rollout.rewards[0][2] == pytest.approx(before - 0.012)
    assert rollout.strategy_rewards[0][2] == pytest.approx(0.012)
    assert rollout.rewards[0][2] + rollout.strategy_rewards[0][2] == pytest.approx(before)
    assert results[0].status == ATTRIBUTABLE
    assert results[0].credit_applied is True
    assert results[0].temporal_reward == pytest.approx(0.012)
    assert ledger.finalize_rollout(rollout, 41)["fallback_restored_count"] == 0


def test_economic_reward_is_credited_once_when_economy_and_level_events_share_source():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    context = _economic_context(0.01)
    level_event = _event("level_transition")
    level_event.update({"resource": "level", "global_sequence": 3})
    context["temporal_events"].append(level_event)
    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=42, action_contexts=[context]
    )
    assert len(results) == 2
    assert results[0].credit_applied is True
    assert results[1].status == INCONCLUSIVE
    assert results[1].reason == "duplicate_credit"
    assert rollout.strategy_rewards[0][2] == pytest.approx(0.01)
    assert rollout.rewards[0][2] + rollout.strategy_rewards[0][2] == pytest.approx(0.02)


def test_unconfirmed_economic_reward_returns_to_action_row_before_gae():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    before = rollout.rewards[0][2]
    context = _economic_context(-0.014)
    context["temporal_events"] = [context["temporal_events"][0]]
    ledger.observe_rollout_transition(
        rollout, step_index=0, update=43, action_contexts=[context]
    )
    assert rollout.rewards[0][2] == pytest.approx(before + 0.014)
    finalized = ledger.finalize_rollout(rollout, 43)
    assert finalized["fallback_restored_count"] == 1
    assert finalized["fallback_restored_total"] == pytest.approx(-0.014)
    assert rollout.rewards[0][2] == pytest.approx(before)
    assert rollout.strategy_rewards[0][2] == 0.0


def test_shared_economic_consequence_restores_original_action_reward():
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    before = rollout.rewards[0][2]
    context = _economic_context(0.008)
    source, consequence = context["temporal_events"]
    source["global_sequence"] = 10
    consequence["global_sequence"] = 12
    consequence["observed_player_decision_sequence"] = 12
    context["temporal_events"].insert(1, {
        "event_id": "intervening-economy-action",
        "event_type": "action_outcome",
        "engine_instance_id": "engine-1",
        "episode_id": 7,
        "player_id": 2,
        "global_sequence": 11,
    })
    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=44, action_contexts=[context]
    )
    assert results[0].status == SHARED
    ledger.finalize_rollout(rollout, 44)
    assert rollout.rewards[0][2] == pytest.approx(before)
    assert rollout.strategy_rewards[0][2] == 0.0


def test_economic_investment_transfer_reaches_strategy_gae_before_ppo():
    import torch
    from rollout import RolloutBuffer

    rollout = RolloutBuffer(num_steps=1, num_envs=8, obs_dim=1, action_dim=1, device="cpu")
    rollout.ptr = 1
    rollout.rewards[0, 2] = 0.02
    rollout.dones[0].fill_(1.0)
    rollout.values[0].zero_()
    rollout.trajectory_valid[0].fill_(True)
    rollout.optimization_valid[0].fill_(True)
    rollout.strategy_decision_valid[0, 2] = True
    rollout._strategy_source_indices[(0, 2)] = (0, 2)
    rollout._has_strategic_decisions = True

    ledger = TemporalAttributionLedger()
    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=45, action_contexts=[_economic_context(0.012)]
    )
    assert results[0].credit_applied is True
    ledger.finalize_rollout(rollout, 45)
    rollout.compute_returns_and_advantages(
        torch.zeros(8), torch.ones(8), gamma=0.99, gae_lambda=0.95,
        next_state_valid=torch.ones(8, dtype=torch.bool),
    )

    assert float(rollout.returns[0, 2]) == pytest.approx(0.008)
    assert float(rollout.strategy_rewards[0, 2]) == pytest.approx(0.012)
    assert float(rollout.strategy_returns[0, 2]) == pytest.approx(0.02)



def test_economic_temporal_event_requires_exact_native_reward_contract():
    context = _economic_context()
    action = context["action_outcome_events"][0]
    action["economic_reward_contract_version"] = 2
    result = classify_native_temporal_event(
        context["temporal_events"][1], action, context["temporal_events"][0],
        history_complete=True,
    )
    assert result.status == INCONCLUSIVE
    assert result.reason == "owned_by_existing_reward"


def test_economic_reward_without_strategy_boundary_remains_action_owned():
    ledger = TemporalAttributionLedger()
    rollout = _NoStrategyRewardRollout()
    before = rollout.rewards[0][2]
    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=46, action_contexts=[_economic_context(0.009)]
    )
    assert results[0].status == ATTRIBUTABLE
    assert results[0].credit_applied is False
    assert rollout.rewards[0][2] == pytest.approx(before)
    assert rollout.strategy_rewards[0][2] == 0.0
    assert ledger.finalize_rollout(rollout, 46)["fallback_restored_count"] == 0


def _two_step_strategy_rollout(future_reward):
    import torch
    from rollout import RolloutBuffer

    rollout = RolloutBuffer(num_steps=2, num_envs=8, obs_dim=1, action_dim=1, device="cpu")
    rollout.ptr = 2
    rollout.rewards.zero_()
    rollout.rewards[1, 2] = float(future_reward)
    rollout.dones.zero_()
    rollout.dones[1].fill_(1.0)
    rollout.values.zero_()
    rollout.trajectory_valid[:2].fill_(True)
    rollout.optimization_valid[:2].fill_(True)
    rollout.strategy_decision_valid[0, 2] = True
    rollout._strategy_source_indices[(0, 2)] = (0, 2)
    rollout._has_strategic_decisions = True
    rollout.compute_returns_and_advantages(
        torch.zeros(8), torch.ones(8), gamma=0.99, gae_lambda=0.95,
        next_state_valid=torch.ones(8, dtype=torch.bool),
    )
    return rollout


def test_preserving_excess_for_a_later_valuable_investment_can_be_positive():
    import torch
    from rollout import RolloutBuffer

    # The first strategic decision preserves excess; the later BUY's existing
    # economic component is transferred to that still-active strategy boundary.
    rollout = RolloutBuffer(num_steps=2, num_envs=8, obs_dim=1, action_dim=1, device="cpu")
    rollout.ptr = 2
    rollout.rewards.zero_()
    rollout.rewards[1, 2] = 0.03
    rollout.dones.zero_()
    rollout.dones[1].fill_(1.0)
    rollout.values.zero_()
    rollout.trajectory_valid[:2].fill_(True)
    rollout.optimization_valid[:2].fill_(True)
    rollout.strategy_decision_valid[0, 2] = True
    rollout._strategy_source_indices[(0, 2)] = (0, 2)
    rollout._strategy_source_indices[(1, 2)] = (0, 2)
    rollout._has_strategic_decisions = True

    ledger = TemporalAttributionLedger()
    results = ledger.observe_rollout_transition(
        rollout, step_index=1, update=47, action_contexts=[_economic_context(0.012)]
    )
    assert results[0].credit_applied is True
    assert rollout.rewards[0, 2] == 0.0
    assert rollout.rewards[1, 2] == pytest.approx(0.018)
    assert rollout.strategy_rewards[0, 2] == pytest.approx(0.012)
    ledger.finalize_rollout(rollout, 47)
    rollout.compute_returns_and_advantages(
        torch.zeros(8), torch.ones(8), gamma=0.99, gae_lambda=0.95,
        next_state_valid=torch.ones(8, dtype=torch.bool),
    )
    assert float(rollout.strategy_returns[0, 2]) == pytest.approx(0.012 + 0.99 * 0.018)
    assert float(rollout.returns[0, 2]) > 0.0


def test_preserving_excess_then_receiving_a_combat_loss_propagates_negative_return():
    # Combat reward remains owned by combat; ordinary GAE carries the outcome
    # back to the preceding preserve/pass action without duplicating combat reward.
    rollout = _two_step_strategy_rollout(-0.05)
    assert float(rollout.rewards[0, 2]) == 0.0
    assert float(rollout.strategy_returns[0, 2]) == pytest.approx(0.99 * -0.05)
    assert float(rollout.returns[0, 2]) < 0.0


def test_preserving_excess_without_any_valid_future_investment_is_neutral():
    rollout = _two_step_strategy_rollout(0.0)
    assert float(rollout.strategy_returns[0, 2]) == 0.0
    assert float(rollout.returns[0, 2]) == 0.0


@pytest.mark.parametrize(
    ("action_type", "action_name"),
    [
        (0, "BUY"),
        (1, "REROLL"),
        (2, "BUY_XP"),
        (5, "SELL"),
    ],
)
def test_all_economic_action_families_transfer_only_their_existing_reward(action_type, action_name):
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    before = rollout.rewards[0][2]
    context = _economic_context(0.011)
    context["action_outcome_events"][0]["action_type"] = action_type

    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=60 + action_type, action_contexts=[context]
    )

    assert len(results) == 1, action_name
    assert results[0].status == ATTRIBUTABLE, action_name
    assert results[0].credit_applied is True, action_name
    assert rollout.rewards[0][2] == pytest.approx(before - 0.011), action_name
    assert rollout.strategy_rewards[0][2] == pytest.approx(0.011), action_name
    assert rollout.rewards[0][2] + rollout.strategy_rewards[0][2] == pytest.approx(before), action_name
    assert ledger.finalize_rollout(rollout, 60 + action_type)["fallback_restored_count"] == 0


@pytest.mark.parametrize("action_type", [3, 4, 6, 7, 8])
def test_non_economic_action_families_never_defer_economic_reward(action_type):
    ledger = TemporalAttributionLedger()
    rollout = _RewardRollout()
    before = rollout.rewards[0][2]
    context = _economic_context(0.011)
    context["action_outcome_events"][0]["action_type"] = action_type

    results = ledger.observe_rollout_transition(
        rollout, step_index=0, update=70 + action_type, action_contexts=[context]
    )

    assert len(results) == 1
    assert results[0].status == INCONCLUSIVE
    assert results[0].reason == "owned_by_existing_reward"
    assert results[0].credit_applied is False
    assert rollout.rewards[0][2] == pytest.approx(before)
    assert rollout.strategy_rewards[0][2] == 0.0
    assert ledger.finalize_rollout(rollout, 70 + action_type)["fallback_restored_count"] == 0
