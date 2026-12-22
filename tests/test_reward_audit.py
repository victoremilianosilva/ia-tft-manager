import numpy as np
import pytest

from reward_audit import RewardAuditLedger, _reward_component_status


def _inputs(*, action=None, combat=None, placement=None, combat_sequence=4,
           decision_sequence=10, episode_id=2, placements=None):
    action = np.zeros(8, dtype=np.float32) if action is None else np.asarray(action, dtype=np.float32)
    combat = np.zeros(8, dtype=np.float32) if combat is None else np.asarray(combat, dtype=np.float32)
    placement = np.zeros(8, dtype=np.float32) if placement is None else np.asarray(placement, dtype=np.float32)
    traces = [
        {
            "player_id": player_id,
            "requested_action": [6, 0, 0, 0, 0, 0],
            "effective_action": [6, 0, 0, 0, 0, 0],
            "handler_applied": True,
            "status_reason": "applied",
        }
        for player_id in range(8)
    ]
    source_sequence = decision_sequence - 1
    action_events = [
        {
            "contract_id": "tft.engine.action-outcome-event",
            "contract_version": 1,
            "event_id": f"engine-test/episode/{episode_id}/decision/{source_sequence}/player/{player_id}/action",
            "engine_instance_id": "engine-test",
            "episode_id": episode_id,
            "player_id": player_id,
            "action_type": 6,
            "source_player_decision_sequence": source_sequence,
            "outcome_player_decision_sequence": decision_sequence,
            "requested_action": [6, 0, 0, 0, 0, 0],
            "normalized_action": [6, 0, 0, 0, 0, 0],
            "effective_action": [6, 0, 0, 0, 0, 0],
            "mask_permitted": True,
            "preflight_accepted": True,
            "handler_applied": True,
            "decision_advanced": True,
            "execution_status": "applied",
            "affected_unit_uuids": [],
            "status_reason": "applied",
            "strategic_coherence_contract_id": "tft.ppo.strategic-coherence",
            "strategic_coherence_contract_version": 1,
            "strategic_coherence_evidence_available": False,
            "strategic_traits_before": [], "strategic_traits_after": [],
            "strategic_board_changed": False, "strategic_unproductive_pivot_confirmed": False,
            "strategic_nonviable_persistence_confirmed": False,
            "strategic_gold_before": 10, "strategic_gold_after": 10,
            "strategic_level_before": 2, "strategic_level_after": 2,
            "strategic_hp_before": 100.0, "strategic_hp_after": 100.0,
            "strategic_stage": 1, "strategic_equipped_item_count": 0,
            "strategic_upgraded_unit_count": 0,
            "strategic_actionable_trait_alternatives_before": 0,
            "strategic_actionable_trait_alternatives_after": 0,
            "strategic_coherence_continuity": 0.0, "strategic_coherence_justified_pivot": 0.0,
            "strategic_coherence_unproductive_pivot": 0.0, "strategic_coherence_nonviable_persistence": 0.0,
            "strategic_coherence_reward": 0.0,
            "opportunity_cost_contract_id": "tft.ppo.opportunity-cost-native",
            "opportunity_cost_contract_version": 1,
            "opportunity_cost_evidence_available": False,
            "opportunity_cost_selected_champion_id": -1,
            "opportunity_cost_selected_shop_slot": -1,
            "opportunity_cost_forgone_champion_id": -1,
            "opportunity_cost_forgone_shop_slot": -1,
            "opportunity_cost_alternatives_considered": 0,
            "opportunity_cost_selected_value": 0.0,
            "opportunity_cost_forgone_value": 0.0,
            "opportunity_cost_margin": 0.0,
            "opportunity_cost_reward": 0.0,
            "acquisition_reward_contract_id": "tft.ppo.acquisition-native",
            "acquisition_reward_contract_version": 1,
            "acquisition_reward_evidence_available": False,
            "acquisition_reward_champion_id": -1,
            "acquisition_reward_shop_slot": -1,
            "acquisition_reward_selected_copy_value": 0.0,
            "acquisition_reward_composition_fit": 0.0,
            "acquisition_reward_intent_fit": 0.0,
            "acquisition_reward_board_contribution": 0.0,
            "acquisition_reward_synergy_contribution": 0.0,
            "acquisition_reward_effective_value": 0.0,
            "acquisition_reward": 0.0,
            "unit_progression_contract_id": "tft.ppo.unit-progression-native",
            "unit_progression_contract_version": 1,
            "unit_progression_evidence_available": False,
            "unit_progression_champion_id": -1,
            "unit_progression_copies_before_by_star": [0, 0, 0, 0],
            "unit_progression_copies_after_by_star": [0, 0, 0, 0],
            "unit_progression_progress_before": 0.0,
            "unit_progression_progress_after": 0.0,
            "unit_progression_progress_delta": 0.0,
            "unit_progression_pair_formed": False,
            "unit_progression_pair_broken": False,
            "unit_progression_upgrade_completed": False,
            "unit_progression_upgraded_unit_removed": False,
            "unit_progression_sale_restricted": False,
            "unit_progression_bench_capacity_relieved": False,
            "unit_progression_sale_context_multiplier": 1.0,
            "unit_progression_reward": 0.0,
            "action_efficiency_contract_id": "tft.ppo.action-efficiency",
            "action_efficiency_contract_version": 1,
            "action_efficiency_evidence_available": False,
            "action_efficiency_prior_repeats": 0,
            "action_efficiency_reward": 0.0,
            "item_assignment_contract_id": "tft.ppo.item-assignment",
            "item_assignment_contract_version": 1,
            "item_assignment_evidence_available": False,
            "item_assignment_reward": 0.0,
            "item_assignment_immediate_strength": 0.0,
            "item_assignment_composition_fit": 0.0,
            "item_assignment_role_alignment": 0.0,
            "item_assignment_stage": 1,
        }
        for player_id in range(8)
    ]
    players = [
        {
            "player_id": player_id,
            "placement": None if placements is None else placements[player_id],
        }
        for player_id in range(8)
    ]
    source_player_sequences = [source_sequence] * 8
    source_metadata = {
        "engine_instance_id": "engine-test",
        "episode_id": episode_id,
        "decision_sequence": source_sequence,
        "player_decision_sequences": source_player_sequences,
        "round": 6,
        "native_state_snapshot": {
            "engine_instance_id": "engine-test",
            "episode_id": episode_id,
            "snapshot_sequence": source_sequence,
            "player_decision_sequences": source_player_sequences,
            "combat_sequence": combat_sequence,
            "round": 6,
        },
    }
    metadata = {
        "engine_instance_id": "engine-test",
        "episode_id": episode_id,
        "decision_sequence": decision_sequence,
        "player_decision_sequences": [decision_sequence] * 8,
        "round": 7,
        "native_state_snapshot": {
            "engine_instance_id": "engine-test",
            "episode_id": episode_id,
            "snapshot_sequence": decision_sequence,
            "player_decision_sequences": [decision_sequence] * 8,
            "combat_sequence": combat_sequence,
            "round": 7,
        },
    }
    return {
        "rewards": action + combat + placement,
        "action_rewards": action,
        "combat_rewards": combat,
        "placement_rewards": placement,
        "action_traces": traces,
        "action_outcome_events": action_events,
        "players": players,
        "decision_snapshot": metadata,
        "source_decision_snapshot": source_metadata,
    }


def _build(ledger, values):
    return ledger.build_record(**values)


def test_reward_audit_records_action_trace_and_authoritative_delayed_outcomes():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs(
        combat=[2.25, -2.25, 0, 0, 0, 0, 0, 0],
        placement=[0, 0, 0, 0, 0, 0, 0, -1],
        placements=[None, None, None, None, None, None, None, 8],
    )

    record = _build(ledger, values)

    assert record["contract_id"] == "tft.ppo.reward-audit.v6"
    assert record["temporal_credit_owner"] == "per_player_gae"
    assert record["source_decision_sequence"] == 9
    first = record["player_rewards"][0]
    assert first["player_decision_sequence"] == 9
    assert first["outcome_player_decision_sequence"] == 10
    assert first["action_decision"]["source_snapshot_sequence"] == 9
    assert first["action_decision"]["reward"] == 0.0
    assert first["action_decision"]["source"] == "native_action_outcome_event"
    assert first["action_decision"]["event"]["contract_id"] == "tft.engine.action-outcome-event"
    assert first["combat_outcome"]["source"] == "native_pvp_resolution"
    assert first["combat_outcome"]["combat_sequence"] == 4
    assert first["terminal_placement"] is None
    last = record["player_rewards"][7]
    assert last["terminal_placement"]["source"] == "validated_terminal_placement"
    assert last["terminal_placement"]["placement"] == 8
    assert last["components"]["total"] == -1.0


def test_reward_audit_rejects_action_reward_without_native_provenance():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs(action=[0.1, 0, 0, 0, 0, 0, 0, 0])

    with pytest.raises(RuntimeError, match="Action reward sem componente nativo validado"):
        _build(ledger, values)



def _attach_economic_reward(values, *, action_type=1,
                            interest_before=5, interest_after=4,
                            xp_progress_before=0.0, xp_progress_after=0.0,
                            xp_before=0, xp_after=0, level_before=2, level_after=2,
                            xp_to_next_before=2, xp_to_next_after=2,
                            shop_before=0.25, shop_after=0.75,
                            capacity_pressure=0.0,
                            board_count_before=0, board_level_before=2,
                            bench_reserve_available=False,
                            hp_before=50.0, board_quality_before=0.0,
                            win_streak=0, loss_streak=0,
                            health_pressure=1.25, stage=3, total=None):
    event = values["action_outcome_events"][0]
    action = [action_type, 0, 0, 0, 0, 0]
    values["action_traces"][0]["requested_action"] = action
    values["action_traces"][0]["effective_action"] = action
    event["requested_action"] = action
    event["normalized_action"] = action
    event["effective_action"] = action
    event["action_type"] = action_type
    event["gold_before"] = interest_before * 10
    event["gold_after"] = interest_after * 10
    event.update({
        "economic_reward_contract_id": "tft.ppo.economic-contextual",
        "economic_reward_contract_version": 1,
        "economic_reward_evidence_available": True,
        "economic_interest_before": interest_before,
        "economic_interest_after": interest_after,
        "economic_xp_progress_before": xp_progress_before,
        "economic_xp_progress_after": xp_progress_after,
        "xp_before": xp_before,
        "xp_after": xp_after,
        "level_before": level_before,
        "level_after": level_after,
        "economic_xp_to_next_before": xp_to_next_before,
        "economic_xp_to_next_after": xp_to_next_after,
        "economic_shop_opportunity_before": shop_before,
        "economic_shop_opportunity_after": shop_after,
        "economic_capacity_pressure": capacity_pressure,
        "economic_board_count_before": board_count_before,
        "economic_level_before": board_level_before,
        "economic_bench_reserve_available": bench_reserve_available,
        "economic_hp_before": hp_before,
        "board_quality_score_before": board_quality_before,
        "economic_win_streak_before": win_streak,
        "economic_loss_streak_before": loss_streak,
        "economic_health_pressure": health_pressure,
        "economic_stage": stage,
    })
    stage_factor = min(1.20, max(0.90, 0.90 + 0.04 * (stage - 1)))
    interest_context = (
        action_type in (0, 5)
        or (action_type == 1 and (shop_before > 0.0 or shop_after > 0.0))
        or action_type == 2
    )
    interest = min(0.025, max(-0.025, 0.01 * (interest_after - interest_before))) if interest_context else 0.0
    xp = (
        0.015 * np.tanh((xp_progress_after - xp_progress_before)
                        * capacity_pressure * health_pressure * stage_factor)
        if action_type == 2 and capacity_pressure > 0.0 else 0.0
    )
    shop = (
        0.02 * np.tanh((shop_after - shop_before) * health_pressure * stage_factor)
        if action_type == 1 and (shop_before > 0.0 or shop_after > 0.0) else (
            -0.01 * np.tanh(shop_before * health_pressure * stage_factor)
            if action_type == 6 and shop_before > 0.0 else 0.0
        )
    )
    computed = float(interest + xp + shop)
    if total is not None:
        computed = total
    event["economic_interest_reward"] = float(interest)
    event["economic_xp_reward"] = float(xp)
    event["economic_shop_opportunity_reward"] = float(shop)
    event["economic_reward"] = float(computed)
    values["action_rewards"][0] = computed
    values["rewards"] = (
        values["action_rewards"] + values["combat_rewards"] + values["placement_rewards"]
    )


def test_reward_audit_validates_contextual_economic_reward_and_composite_action_carrier():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _attach_economic_reward(values)

    record = _build(ledger, values)
    economic = record["player_rewards"][0]["economic_contextual_reward"]
    assert economic["contract_id"] == "tft.ppo.economic-contextual"
    assert economic["ppo_reward_applied"] is True
    assert economic["interest"] == pytest.approx(-0.01)
    assert economic["shop_opportunity"] > 0.0
    assert economic["total"] == pytest.approx(values["action_rewards"][0])



def test_reward_audit_validates_productive_xp_investment_with_capacity_pressure():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _attach_economic_reward(
        values, action_type=2, interest_before=2, interest_after=2,
        xp_progress_before=0.8, xp_progress_after=1.2,
        xp_before=4, xp_after=1, level_before=2, level_after=3,
        xp_to_next_before=5, xp_to_next_after=5,
        shop_before=0.0, shop_after=0.0,
        capacity_pressure=1.0, board_count_before=2, board_level_before=2,
        bench_reserve_available=True,
    )

    record = _build(ledger, values)
    economic = record["player_rewards"][0]["economic_contextual_reward"]
    assert economic["capacity_pressure"] == 1.0
    assert economic["xp"] > 0.0
    assert economic["total"] == pytest.approx(values["action_rewards"][0])


def test_reward_audit_counts_realized_interest_cost_for_xp_without_capacity_pressure():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _attach_economic_reward(
        values, action_type=2, interest_before=3, interest_after=2,
        xp_progress_before=0.8, xp_progress_after=0.8,
        xp_before=4, xp_after=4, level_before=2, level_after=2,
        xp_to_next_before=5, xp_to_next_after=5,
        shop_before=0.0, shop_after=0.0,
        capacity_pressure=0.0, board_count_before=1, board_level_before=2,
        bench_reserve_available=False,
    )

    record = _build(ledger, values)
    economic = record["player_rewards"][0]["economic_contextual_reward"]
    assert economic["interest"] == pytest.approx(-0.01)
    assert economic["xp"] == pytest.approx(0.0)
    assert economic["total"] == pytest.approx(-0.01)


def test_reward_audit_keeps_reroll_without_useful_candidates_neutral():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _attach_economic_reward(
        values, interest_before=5, interest_after=4,
        shop_before=0.0, shop_after=0.0,
    )

    record = _build(ledger, values)
    economic = record["player_rewards"][0]["economic_contextual_reward"]
    assert economic["interest"] == 0.0
    assert economic["shop_opportunity"] == 0.0
    assert economic["total"] == 0.0
    assert values["action_rewards"][0] == 0.0



def test_reward_audit_validates_urgent_stabilization_from_hp_and_board_strength():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _attach_economic_reward(
        values, hp_before=25.0, board_quality_before=-1.0,
        health_pressure=1.475,
    )

    record = _build(ledger, values)
    economic = record["player_rewards"][0]["economic_contextual_reward"]
    assert economic["hp_before"] == 25.0
    assert economic["board_quality_score_before"] == -1.0
    assert economic["health_pressure"] == pytest.approx(1.475)



def test_reward_audit_uses_loss_streak_as_stabilization_context_not_reward():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _attach_economic_reward(
        values, hp_before=50.0, board_quality_before=0.0,
        loss_streak=2, health_pressure=1.29,
    )

    record = _build(ledger, values)
    economic = record["player_rewards"][0]["economic_contextual_reward"]
    assert economic["loss_streak_before"] == 2
    assert economic["health_pressure"] == pytest.approx(1.29)
    assert economic["total"] == pytest.approx(values["action_rewards"][0])



def test_reward_audit_validates_pass_with_native_actionable_shop_opportunity():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _attach_economic_reward(
        values, action_type=6, interest_before=2, interest_after=2,
        shop_before=0.75, shop_after=0.75, hp_before=100.0, health_pressure=1.0, stage=3,
    )

    record = _build(ledger, values)
    economic = record["player_rewards"][0]["economic_contextual_reward"]
    assert economic["interest"] == 0.0
    assert economic["shop_opportunity"] < 0.0
    assert economic["total"] == pytest.approx(values["action_rewards"][0])


def test_reward_audit_keeps_pass_neutral_without_native_shop_opportunity():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _attach_economic_reward(
        values, action_type=6, interest_before=2, interest_after=2,
        shop_before=0.0, shop_after=0.0, hp_before=100.0, health_pressure=1.0, stage=3,
    )

    record = _build(ledger, values)
    economic = record["player_rewards"][0]["economic_contextual_reward"]
    assert economic["shop_opportunity"] == 0.0
    assert economic["total"] == 0.0


def test_reward_audit_rejects_tampered_economic_reward_component():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _attach_economic_reward(values)
    values["action_outcome_events"][0]["economic_reward"] += 0.01
    values["action_rewards"][0] += 0.01
    values["rewards"][0] += 0.01

    with pytest.raises(RuntimeError, match="Economic reward diverge"):
        _build(ledger, values)


def test_reward_audit_rejects_total_that_does_not_match_components():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs(combat=[1, 0, 0, 0, 0, 0, 0, 0])
    values["rewards"][0] = 0.5

    with pytest.raises(ValueError, match="soma action"):
        _build(ledger, values)


def test_reward_audit_rejects_combat_reward_without_native_event_identity():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs(combat=[1, 0, 0, 0, 0, 0, 0, 0], combat_sequence=0)

    with pytest.raises(RuntimeError, match="combat_sequence"):
        _build(ledger, values)


def test_reward_audit_rejects_placement_reward_without_validated_placement():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs(placement=[0, 0, 0, 0, 0, 0, 0, -1])

    with pytest.raises(RuntimeError, match="colocação validada"):
        _build(ledger, values)


def test_reward_audit_deduplicates_combat_and_terminal_events_across_steps():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    first = _inputs(combat=[1, 0, 0, 0, 0, 0, 0, 0])
    _build(ledger, first)

    repeated = _inputs(
        combat=[1, 0, 0, 0, 0, 0, 0, 0],
        decision_sequence=11,
    )
    repeated["decision_snapshot"]["player_decision_sequences"] = [11] * 8
    with pytest.raises(RuntimeError, match="crédito repetido"):
        _build(ledger, repeated)


def test_reward_audit_rejects_cross_episode_or_snapshot_misalignment():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    values["decision_snapshot"]["native_state_snapshot"]["snapshot_sequence"] = 9

    with pytest.raises(RuntimeError, match="desalinhados"):
        _build(ledger, values)



def test_reward_audit_deduplicates_terminal_placement_across_steps():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    first = _inputs(
        placement=[0, 0, 0, 0, 0, 0, 0, -1],
        placements=[None, None, None, None, None, None, None, 8],
    )
    _build(ledger, first)

    repeated = _inputs(
        placement=[0, 0, 0, 0, 0, 0, 0, -1],
        placements=[None, None, None, None, None, None, None, 8],
        decision_sequence=11,
    )
    with pytest.raises(RuntimeError, match="crédito repetido"):
        _build(ledger, repeated)


def test_reward_audit_rejects_misaligned_source_decision_snapshot():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    values["source_decision_snapshot"]["native_state_snapshot"]["snapshot_sequence"] = 8

    with pytest.raises(RuntimeError, match="pré-ação sem identidade nativa"):
        _build(ledger, values)


def test_reward_audit_rejects_action_event_with_misaligned_sequence():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    values["action_outcome_events"][4]["source_player_decision_sequence"] = 99

    with pytest.raises(RuntimeError, match="desalinhado ou incompleto"):
        _build(ledger, values)


def test_reward_audit_deduplicates_native_action_events():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    _build(ledger, values)
    repeated = _inputs()

    with pytest.raises(RuntimeError, match="ActionOutcomeEvent repetido"):
        _build(ledger, repeated)


def test_reward_audit_records_native_opportunity_cost_reward_applied_to_ppo():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    reward = 0.01 * np.tanh(2.0 * (1.0 - 1.0 / 3.0))
    values = _inputs(action=[reward, 0, 0, 0, 0, 0, 0, 0])
    event = values["action_outcome_events"][0]
    action = [0, 0, 0, 0, 0, 0]
    values["action_traces"][0]["requested_action"] = action
    values["action_traces"][0]["effective_action"] = action
    event.update({
        "requested_action": action,
        "normalized_action": action,
        "effective_action": action,
        "action_type": 0,
        "opportunity_cost_evidence_available": True,
        "opportunity_cost_selected_champion_id": 101,
        "opportunity_cost_selected_shop_slot": 0,
        "opportunity_cost_forgone_champion_id": 202,
        "opportunity_cost_forgone_shop_slot": 1,
        "opportunity_cost_alternatives_considered": 1,
        "opportunity_cost_selected_value": 1.0,
        "opportunity_cost_forgone_value": 1.0 / 3.0,
        "opportunity_cost_margin": 2.0 / 3.0,
        "opportunity_cost_reward": reward,
    })
    record = _build(ledger, values)
    opportunity = record["player_rewards"][0]["opportunity_cost_reward"]
    assert opportunity["ppo_reward_applied"] is True
    assert opportunity["evaluator_independent"] is True
    assert opportunity["selected_value"] == 1.0
    assert opportunity["forgone_value"] == pytest.approx(1.0 / 3.0)
    assert record["player_rewards"][0]["components"]["opportunity_cost"] == pytest.approx(reward)


def test_reward_audit_rejects_tampered_opportunity_cost_formula():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    reward = 0.01 * np.tanh(2.0 * (1.0 - 1.0 / 3.0))
    values = _inputs(action=[reward, 0, 0, 0, 0, 0, 0, 0])
    event = values["action_outcome_events"][0]
    action = [0, 0, 0, 0, 0, 0]
    values["action_traces"][0]["requested_action"] = action
    values["action_traces"][0]["effective_action"] = action
    event.update({
        "requested_action": action,
        "normalized_action": action,
        "effective_action": action,
        "action_type": 0,
        "opportunity_cost_evidence_available": True,
        "opportunity_cost_selected_champion_id": 101,
        "opportunity_cost_selected_shop_slot": 0,
        "opportunity_cost_forgone_champion_id": 202,
        "opportunity_cost_forgone_shop_slot": 1,
        "opportunity_cost_alternatives_considered": 1,
        "opportunity_cost_selected_value": 1.0,
        "opportunity_cost_forgone_value": 1.0 / 3.0,
        "opportunity_cost_margin": 2.0 / 3.0,
        "opportunity_cost_reward": reward + 0.001,
    })
    with pytest.raises(RuntimeError, match="Opportunity-cost evidence inválida"):
        _build(ledger, values)


def test_unit_progression_audit_records_pair_and_upgrade_milestones():
    from reward_audit import _native_unit_progression_components

    pair = _native_unit_progression_components(
        action_type=0, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 1, 0, 0],
        copies_after_by_star=[0, 2, 0, 0],
        progress_before=1 / 9, progress_after=2 / 9,
        progress_delta=1 / 9, pair_formed=True, pair_broken=False,
        upgrade_completed=False, upgraded_unit_removed=False,
        sale_restricted=False, bench_capacity_relieved=False, sale_context_multiplier=1.0, reward=0.0,
    )
    assert pair["pair_formed"] is True
    assert pair["total"] == pytest.approx(0.0)

    upgrade = _native_unit_progression_components(
        action_type=0, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 2, 0, 0],
        copies_after_by_star=[0, 0, 1, 0],
        progress_before=2 / 9, progress_after=3 / 9,
        progress_delta=1 / 9, pair_formed=False, pair_broken=False,
        upgrade_completed=True, upgraded_unit_removed=False,
        sale_restricted=False, bench_capacity_relieved=False, sale_context_multiplier=1.0, reward=0.0,
    )
    assert upgrade["upgrade_completed"] is True
    assert upgrade["total"] == pytest.approx(0.0)


def test_unit_progression_audit_distinguishes_pair_loss_from_lone_copy_sale():
    from reward_audit import _native_unit_progression_components

    pair_loss = _native_unit_progression_components(
        action_type=5, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 2, 0, 0],
        copies_after_by_star=[0, 1, 0, 0],
        progress_before=2 / 9, progress_after=1 / 9,
        progress_delta=-1 / 9, pair_formed=False, pair_broken=True,
        upgrade_completed=False, upgraded_unit_removed=False,
        sale_restricted=True, bench_capacity_relieved=False, sale_context_multiplier=1.25, reward=-0.00375,
    )
    assert pair_loss["total"] == pytest.approx(-0.00375)

    lone_sale = _native_unit_progression_components(
        action_type=5, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 1, 0, 0],
        copies_after_by_star=[0, 0, 0, 0],
        progress_before=1 / 9, progress_after=0.0,
        progress_delta=-1 / 9, pair_formed=False, pair_broken=False,
        upgrade_completed=False, upgraded_unit_removed=False,
        sale_restricted=False, bench_capacity_relieved=False, sale_context_multiplier=1.0, reward=0.0,
    )
    assert lone_sale["total"] == 0.0


def test_unit_progression_audit_rewards_only_genuine_full_bench_relief():
    from reward_audit import _native_unit_progression_components

    result = _native_unit_progression_components(
        action_type=5, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 1, 0, 0],
        copies_after_by_star=[0, 0, 0, 0],
        progress_before=1 / 9, progress_after=0.0,
        progress_delta=-1 / 9, pair_formed=False, pair_broken=False,
        upgrade_completed=False, upgraded_unit_removed=False,
        sale_restricted=False, bench_capacity_relieved=True,
        sale_context_multiplier=1.0, reward=0.001,
    )
    assert result["bench_capacity_relieved"] is True
    assert result["total"] == pytest.approx(0.001)


def test_unit_progression_classifies_purchase_outcomes_from_physical_evidence():
    from reward_audit import _native_unit_progression_components

    first_copy = _native_unit_progression_components(
        action_type=0, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 0, 0, 0],
        copies_after_by_star=[0, 1, 0, 0],
        progress_before=0.0, progress_after=1 / 9,
        progress_delta=1 / 9, pair_formed=False, pair_broken=False,
        upgrade_completed=False, upgraded_unit_removed=False,
        sale_restricted=False, bench_capacity_relieved=False,
        sale_context_multiplier=1.0, reward=0.0,
    )
    assert first_copy["outcome_classification"] == "neutral"
    assert first_copy["outcome_reason"] == "partial_copy_progress"

    pair = _native_unit_progression_components(
        action_type=0, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 1, 0, 0],
        copies_after_by_star=[0, 2, 0, 0],
        progress_before=1 / 9, progress_after=2 / 9,
        progress_delta=1 / 9, pair_formed=True, pair_broken=False,
        upgrade_completed=False, upgraded_unit_removed=False,
        sale_restricted=False, bench_capacity_relieved=False,
        sale_context_multiplier=1.0, reward=0.0,
    )
    assert pair["outcome_classification"] == "useful"
    assert pair["outcome_reason"] == "pair_formed"

    # The third matching exemplar completes the 2-star upgrade.
    third_copy = _native_unit_progression_components(
        action_type=0, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 2, 0, 0],
        copies_after_by_star=[0, 0, 1, 0],
        progress_before=2 / 9, progress_after=3 / 9,
        progress_delta=1 / 9, pair_formed=False, pair_broken=False,
        upgrade_completed=True, upgraded_unit_removed=False,
        sale_restricted=False, bench_capacity_relieved=False,
        sale_context_multiplier=1.0, reward=0.0,
    )
    assert third_copy["outcome_classification"] == "useful"
    assert third_copy["outcome_reason"] == "upgrade_completed"
    assert third_copy["upgrade_completed"] is True

    # The same contract recognizes a completed 2-star to 3-star upgrade.
    final_upgrade = _native_unit_progression_components(
        action_type=0, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 0, 2, 0],
        copies_after_by_star=[0, 0, 0, 1],
        progress_before=6 / 9, progress_after=9 / 9,
        progress_delta=3 / 9, pair_formed=False, pair_broken=False,
        upgrade_completed=True, upgraded_unit_removed=True,
        sale_restricted=False, bench_capacity_relieved=False,
        sale_context_multiplier=1.0, reward=0.0,
    )
    assert final_upgrade["outcome_classification"] == "useful"
    assert final_upgrade["outcome_reason"] == "upgrade_completed"

    reverted = _native_unit_progression_components(
        action_type=0, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 1, 0, 0],
        copies_after_by_star=[0, 1, 0, 0],
        progress_before=1 / 9, progress_after=1 / 9,
        progress_delta=0.0, pair_formed=False, pair_broken=False,
        upgrade_completed=False, upgraded_unit_removed=False,
        sale_restricted=False, bench_capacity_relieved=False,
        sale_context_multiplier=1.0, reward=0.0,
    )
    # A successful handler with no observed copy delta does not prove a
    # rollback: it may be stale/incomplete native evidence or a non-copy effect.
    assert reverted["outcome_classification"] == "inconclusive"
    assert reverted["outcome_reason"] == "purchase_without_observed_copy_progress"


def test_unit_progression_classifies_sales_without_rewarding_harmful_removals():
    from reward_audit import _native_unit_progression_components

    harmful = _native_unit_progression_components(
        action_type=5, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 2, 0, 0],
        copies_after_by_star=[0, 1, 0, 0],
        progress_before=2 / 9, progress_after=1 / 9,
        progress_delta=-1 / 9, pair_formed=False, pair_broken=True,
        upgrade_completed=False, upgraded_unit_removed=False,
        sale_restricted=True, bench_capacity_relieved=False,
        sale_context_multiplier=1.25, reward=-0.00375,
    )
    assert harmful["outcome_classification"] == "wasted"
    assert harmful["outcome_reason"] == "pair_broken"

    capacity = _native_unit_progression_components(
        action_type=5, evidence_available=True, handler_applied=True,
        champion_id=42, copies_before_by_star=[0, 1, 0, 0],
        copies_after_by_star=[0, 0, 0, 0],
        progress_before=1 / 9, progress_after=0.0,
        progress_delta=-1 / 9, pair_formed=False, pair_broken=False,
        upgrade_completed=False, upgraded_unit_removed=False,
        sale_restricted=False, bench_capacity_relieved=True,
        sale_context_multiplier=1.0, reward=0.001,
    )
    assert capacity["outcome_classification"] == "useful"
    assert capacity["outcome_reason"] == "bench_capacity_relieved_without_strategic_loss"


def test_native_purchase_context_records_composition_bridge_and_synergy_activation():
    from reward_audit import _native_purchase_context_components

    result = _native_purchase_context_components({
        "action_type": 0, "handler_applied": True, "purchase_rolled_back": False,
        "purchase_attempted_cost": 3, "purchase_refund": 0, "action_cost": 3,
        "gold_before": 20, "gold_after": 17, "status_reason": "applied",
        "strategic_coherence_evidence_available": True,
        "strategic_board_changed": True,
        "strategic_traits_before": ["Bruiser"], "strategic_traits_after": ["Bruiser", "Invoker"],
        "acquisition_unit_relation": 4, "event_id": "episode/1/action/2",
    })
    assert result["unit_composition_role"]["classification"] == "bridge"
    assert result["unit_composition_role"]["is_composition_bridge"] is True
    assert result["composition_transition"]["traits_gained"] == ["Invoker"]
    assert result["synergy_activation"]["classification"] == "activated"
    assert result["synergy_activation"]["activated_traits"] == ["Invoker"]
    assert result["purchase_execution"]["classification"] == "applied"
    assert result["purchase_execution"]["net_gold_spent"] == 3


def test_native_deployment_records_actual_synergy_threshold_activation():
    from reward_audit import _native_purchase_context_components

    result = _native_purchase_context_components({
        "action_type": 3, "handler_applied": True, "purchase_rolled_back": False,
        "purchase_attempted_cost": 0, "purchase_refund": 0, "action_cost": 0,
        "gold_before": 12, "gold_after": 12, "status_reason": "applied",
        "strategic_coherence_evidence_available": True,
        "strategic_board_changed": True,
        "strategic_traits_before": ["Bruiser"], "strategic_traits_after": ["Bruiser", "Invoker"],
        "acquisition_unit_relation": -1, "event_id": "episode/1/action/7",
    })
    assert result["synergy_activation"]["classification"] == "activated"
    assert result["synergy_activation"]["activated_traits"] == ["Invoker"]
    assert result["purchase_synergy_potential"]["classification"] == "not_applicable"


def test_native_purchase_context_requires_explicit_rollback_and_reconciles_refund():
    from reward_audit import _native_purchase_context_components

    rolled_back = _native_purchase_context_components({
        "action_type": 0, "handler_applied": False, "purchase_rolled_back": True,
        "purchase_attempted_cost": 4, "purchase_refund": 4, "action_cost": 0,
        "gold_before": 30, "gold_after": 30, "status_reason": "purchase_rolled_back",
        "strategic_coherence_evidence_available": False,
        "strategic_traits_before": [], "strategic_traits_after": [],
        "acquisition_unit_relation": -1, "event_id": "episode/1/action/3",
    })
    assert rolled_back["purchase_execution"]["classification"] == "reverted"
    assert rolled_back["purchase_execution"]["explicit_rollback_evidence"] is True
    assert rolled_back["purchase_execution"]["attempted_cost"] == 4
    assert rolled_back["purchase_execution"]["refunded_gold"] == 4
    assert rolled_back["purchase_execution"]["net_gold_spent"] == 0

    rejected = _native_purchase_context_components({
        "action_type": 0, "handler_applied": False, "purchase_rolled_back": False,
        "purchase_attempted_cost": 0, "purchase_refund": 0, "action_cost": 0,
        "gold_before": 30, "gold_after": 30, "status_reason": "purchase_not_completed",
        "strategic_coherence_evidence_available": False,
        "strategic_traits_before": [], "strategic_traits_after": [],
        "acquisition_unit_relation": -1, "event_id": "episode/1/action/4",
    })
    assert rejected["purchase_execution"]["classification"] == "not_applied"
    assert rejected["purchase_execution"]["explicit_rollback_evidence"] is False

    import pytest
    with pytest.raises(ValueError, match="explicit native refund evidence"):
        _native_purchase_context_components({
            "action_type": 0, "handler_applied": False, "purchase_rolled_back": True,
            "purchase_attempted_cost": 4, "purchase_refund": 2, "action_cost": 0,
            "gold_before": 30, "gold_after": 30, "status_reason": "purchase_rolled_back",
            "strategic_coherence_evidence_available": False,
            "strategic_traits_before": [], "strategic_traits_after": [],
            "acquisition_unit_relation": -1, "event_id": "episode/1/action/6",
        })


def test_native_purchase_context_does_not_infer_synergy_or_bridge_without_evidence():
    from reward_audit import _native_purchase_context_components

    result = _native_purchase_context_components({
        "action_type": 0, "handler_applied": True, "purchase_rolled_back": False,
        "purchase_attempted_cost": 2, "purchase_refund": 0, "action_cost": 2,
        "gold_before": 10, "gold_after": 8, "status_reason": "applied",
        "strategic_coherence_evidence_available": False,
        "strategic_traits_before": [], "strategic_traits_after": [],
        "acquisition_unit_relation": -1, "event_id": "episode/1/action/5",
    })
    assert result["synergy_activation"]["classification"] == "inconclusive"
    assert result["unit_composition_role"]["classification"] == "unknown"
    assert result["unit_composition_role"]["is_composition_bridge"] is False


def test_unit_progression_missing_evidence_is_inconclusive():
    from reward_audit import _native_unit_progression_components

    result = _native_unit_progression_components(
        action_type=0, evidence_available=False, handler_applied=False,
        champion_id=-1, copies_before_by_star=[0, 0, 0, 0],
        copies_after_by_star=[0, 0, 0, 0],
        progress_before=0.0, progress_after=0.0, progress_delta=0.0,
        pair_formed=False, pair_broken=False, upgrade_completed=False,
        upgraded_unit_removed=False, sale_restricted=False,
        bench_capacity_relieved=False, sale_context_multiplier=1.0, reward=0.0,
    )
    assert result["outcome_classification"] == "inconclusive"
    assert result["outcome_reason"] == "native_unit_progression_evidence_unavailable"


def test_unit_progression_audit_rejects_tampered_star_counts_or_reward():
    from reward_audit import _native_unit_progression_components

    with pytest.raises(ValueError, match="diverge from physical star counts"):
        _native_unit_progression_components(
            action_type=0, evidence_available=True, handler_applied=True,
            champion_id=42, copies_before_by_star=[0, 1, 0, 0],
            copies_after_by_star=[0, 2, 0, 0],
            progress_before=0.0, progress_after=2 / 9,
            progress_delta=2 / 9, pair_formed=True, pair_broken=False,
            upgrade_completed=False, upgraded_unit_removed=False,
            sale_restricted=False, bench_capacity_relieved=False, sale_context_multiplier=1.0, reward=0.001,
        )


def test_reward_audit_routes_unit_progression_sale_preservation_to_ppo_once():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs(action=[-0.002, 0, 0, 0, 0, 0, 0, 0])
    event = values["action_outcome_events"][0]
    action = [5, 0, 0, 0, 0, 0]
    values["action_traces"][0]["requested_action"] = action
    values["action_traces"][0]["effective_action"] = action
    event.update({
        "action_type": 5,
        "requested_action": action,
        "normalized_action": action,
        "effective_action": action,
        "unit_progression_evidence_available": True,
        "unit_progression_champion_id": 42,
        "unit_progression_copies_before_by_star": [0, 2, 0, 0],
        "unit_progression_copies_after_by_star": [0, 1, 0, 0],
        "unit_progression_progress_before": 2 / 9,
        "unit_progression_progress_after": 1 / 9,
        "unit_progression_progress_delta": -1 / 9,
        "unit_progression_pair_broken": True,
        "unit_progression_reward": -0.002,
    })
    record = _build(ledger, values)
    component = record["player_rewards"][0]["unit_progression_reward"]
    assert component["ppo_reward_applied"] is True
    assert component["pair_broken"] is True
    assert component["transaction_outcome"]["classification"] == "wasted"
    assert component["transaction_outcome"]["reason"] == "pair_broken"
    assert component["transaction_outcome"]["evidence_source"] == "native_physical_star_counts"
    assert component["total"] == pytest.approx(-0.002)
    assert record["player_rewards"][0]["components"]["unit_progression"] == pytest.approx(-0.002)
    assert record["player_rewards"][0]["action_decision"]["reward"] == pytest.approx(-0.002)


def test_reward_audit_records_board_quality_reward_applied_to_ppo():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    event = values["action_outcome_events"][0]
    event.update({
        "board_quality_contract_id": "tft.ppo.board-quality-shadow",
        "board_quality_contract_version": 1,
        "board_quality_evidence_available": True,
        "board_quality_score_before": 0.2,
        "board_quality_score_after": 0.8,
        "board_quality_action_cost": 0,
        "board_quality_stage": 1,
    })
    event["board_quality_shadow_reward"] = 0.10 * np.tanh(0.6 * 0.90)

    expected = event["board_quality_shadow_reward"]
    values["action_rewards"][0] = expected
    values["rewards"][0] = expected
    record = _build(ledger, values)
    shadow = record["player_rewards"][0]["board_quality_shadow"]
    assert shadow["contract_id"] == "tft.ppo.board-quality-shadow"
    assert shadow["evaluator_independent"] is True
    assert shadow["ppo_reward_applied"] is True
    assert shadow["score_delta"] == pytest.approx(0.6)
    assert shadow["shadow_reward"] == pytest.approx(expected)
    assert record["player_rewards"][0]["action_decision"]["reward"] == pytest.approx(expected)
    assert record["player_rewards"][0]["components"]["total"] == pytest.approx(expected)
    breakdown = record["player_rewards"][0]["action_component_breakdown"]
    assert breakdown["board_quality"] == pytest.approx(expected)
    assert breakdown["component_sum"] == pytest.approx(expected)
    assert breakdown["ppo_action_reward"] == pytest.approx(expected)
    assert breakdown["reconciliation_delta"] == pytest.approx(0.0, abs=1e-9)


def test_reward_audit_routes_native_strategic_coherence_into_action_reward():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    event = values["action_outcome_events"][0]
    event.update({
        "strategic_coherence_evidence_available": True,
        "strategic_traits_before": ["Bruiser", "Invoker"],
        "strategic_traits_after": ["Bruiser", "Invoker"],
        "strategic_board_changed": True,
        "strategic_coherence_continuity": 0.002,
        "strategic_coherence_reward": 0.002,
    })
    values["action_rewards"][0] = values["rewards"][0] = 0.002
    record = _build(ledger, values)
    component = record["player_rewards"][0]["strategic_coherence_reward"]
    assert component["source"] == "native_deployed_board_catalog_traits"
    assert component["evaluator_independent"] is True
    assert component["ppo_reward_applied"] is True
    assert component["components"]["continuity"] == pytest.approx(0.002)


def test_reward_audit_accepts_pivots_and_nonviable_persistence():
    for before, after, unproductive, persistent, field, expected in (
        (["Bruiser", "Invoker"], ["Bruiser", "Duelist"], False, False, "justified_pivot", 0.006),
        (["Bruiser", "Invoker"], [], True, False, "unproductive_pivot", -0.006),
        (["Bruiser"], [], False, True, "nonviable_persistence", -0.004),
    ):
        ledger = RewardAuditLedger()
        ledger.reset("engine-test", 2)
        values = _inputs()
        event = values["action_outcome_events"][0]
        event.update({
            "strategic_coherence_evidence_available": True,
            "strategic_traits_before": before, "strategic_traits_after": after,
            "strategic_board_changed": True,
            "strategic_unproductive_pivot_confirmed": unproductive,
            "strategic_nonviable_persistence_confirmed": persistent,
            "strategic_actionable_trait_alternatives_after": 1 if (unproductive or persistent) else 0,
            f"strategic_coherence_{field}": expected,
            "strategic_coherence_reward": expected,
        })
        values["action_rewards"][0] = values["rewards"][0] = expected
        record = _build(ledger, values)
        assert record["player_rewards"][0]["strategic_coherence_reward"]["components"][field] == pytest.approx(expected)


def test_reward_audit_rejects_negative_signal_without_actionable_alternative():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    event = values["action_outcome_events"][0]
    event.update({
        "strategic_coherence_evidence_available": True,
        "strategic_traits_before": ["Bruiser"],
        "strategic_traits_after": [],
        "strategic_board_changed": True,
        "strategic_unproductive_pivot_confirmed": True,
        "strategic_coherence_unproductive_pivot": -0.006,
        "strategic_coherence_reward": -0.006,
    })
    values["action_rewards"][0] = values["rewards"][0] = -0.006
    with pytest.raises(RuntimeError, match="lacks an actionable native alternative"):
        _build(ledger, values)


def test_reward_audit_rejects_tampered_strategic_coherence():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    event = values["action_outcome_events"][0]
    event.update({
        "strategic_coherence_evidence_available": True,
        "strategic_traits_before": ["Bruiser", "Invoker"],
        "strategic_traits_after": ["Bruiser", "Invoker"],
        "strategic_board_changed": True,
        "strategic_coherence_continuity": 0.01,
        "strategic_coherence_reward": 0.01,
    })
    values["action_rewards"][0] = values["rewards"][0] = 0.01
    with pytest.raises(RuntimeError, match="Strategic coherence reward diverge"):
        _build(ledger, values)


def test_reward_audit_rejects_tampered_board_quality_shadow():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    values["action_outcome_events"][0].update({
        "board_quality_contract_id": "tft.ppo.board-quality-shadow",
        "board_quality_contract_version": 1,
        "board_quality_evidence_available": True,
        "board_quality_score_before": 0.2,
        "board_quality_score_after": 0.8,
        "board_quality_shadow_reward": 0.09,
        "board_quality_action_cost": 0,
        "board_quality_stage": 1,
    })
    with pytest.raises(RuntimeError, match="fórmula versionada"):
        _build(ledger, values)



def test_acquisition_reward_requires_matching_native_physical_progression():
    from reward_audit import _validate_acquisition_progression_alignment

    valid = dict(
        action_type=0, acquisition_evidence_available=True,
        acquisition_champion_id=42, progression_evidence_available=True,
        progression_champion_id=42, copies_before_by_star=[0, 0, 0, 0],
        copies_after_by_star=[0, 1, 0, 0], upgrade_completed=False,
    )
    _validate_acquisition_progression_alignment(**valid)

    no_progress = dict(valid)
    no_progress["copies_before_by_star"] = [0, 1, 0, 0]
    no_progress["copies_after_by_star"] = [0, 1, 0, 0]
    with pytest.raises(ValueError, match="positive physical copy delta"):
        _validate_acquisition_progression_alignment(**no_progress)

    completed_merge = dict(valid)
    completed_merge["copies_before_by_star"] = [0, 2, 0, 0]
    completed_merge["copies_after_by_star"] = [0, 0, 1, 0]
    completed_merge["upgrade_completed"] = True
    _validate_acquisition_progression_alignment(**completed_merge)

    inconsistent_upgrade = dict(completed_merge)
    inconsistent_upgrade["copies_before_by_star"] = [0, 0, 1, 0]
    inconsistent_upgrade["copies_after_by_star"] = [0, 0, 1, 0]
    with pytest.raises(ValueError, match="positive physical copy delta"):
        _validate_acquisition_progression_alignment(**inconsistent_upgrade)

    wrong_identity = dict(valid)
    wrong_identity["progression_champion_id"] = 99
    with pytest.raises(ValueError, match="matching native progression identity"):
        _validate_acquisition_progression_alignment(**wrong_identity)

    missing_progression = dict(valid)
    missing_progression["progression_evidence_available"] = False
    with pytest.raises(ValueError, match="matching native progression identity"):
        _validate_acquisition_progression_alignment(**missing_progression)


def test_reward_audit_reconciles_action_combat_placement_with_ppo_total():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs(
        combat=[0.25, 0, 0, 0, 0, 0, 0, 0],
        placement=[0.5, 0, 0, 0, 0, 0, 0, 0],
        placements=[1, None, None, None, None, None, None, None],
    )
    record = _build(ledger, values)
    player = record["player_rewards"][0]
    breakdown = player["total_component_breakdown"]

    assert breakdown["action"] == pytest.approx(0.0)
    assert breakdown["combat"] == pytest.approx(0.25)
    assert breakdown["placement"] == pytest.approx(0.5)
    assert breakdown["component_sum"] == pytest.approx(0.75)
    assert breakdown["ppo_total_reward"] == pytest.approx(0.75)
    assert breakdown["reconciliation_delta"] == pytest.approx(0.0)
    assert player["components"]["total"] == pytest.approx(0.75)


def test_reward_audit_rejects_ppo_total_that_does_not_match_reward_owners():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs(
        combat=[0.25, 0, 0, 0, 0, 0, 0, 0],
        placement=[0.5, 0, 0, 0, 0, 0, 0, 0],
        placements=[1, None, None, None, None, None, None, None],
    )
    values["rewards"][0] += 0.01
    with pytest.raises(ValueError, match="Reward total diverge da soma action \\+ combat \\+ placement"):
        _build(ledger, values)


def test_reward_audit_routes_acquisition_pair_progress_and_opportunity_cost_once_to_ppo():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    values = _inputs()
    event = values["action_outcome_events"][0]
    buy_action = [0, 0, 0, 0, 0, 0]
    values["action_traces"][0]["requested_action"] = buy_action
    values["action_traces"][0]["effective_action"] = buy_action
    event.update({
        "action_type": 0,
        "requested_action": buy_action,
        "normalized_action": buy_action,
        "effective_action": buy_action,
        "acquisition_reward_evidence_available": True,
        "acquisition_reward_champion_id": 42,
        "acquisition_reward_shop_slot": 2,
        "acquisition_reward_selected_copy_value": 1.0 / 3.0,
        "acquisition_reward_composition_fit": 0.0,
        "acquisition_reward_intent_fit": 0.0,
        "acquisition_reward_board_contribution": 0.0,
        "acquisition_reward_synergy_contribution": 0.5,
        "acquisition_reward_effective_value": (1.0 / 3.0) * (0.35 + 0.65 * 0.1),
        "acquisition_reward": 0.01 * np.tanh(2.0 * (1.0 / 3.0) * (0.35 + 0.65 * 0.1)),
        "unit_progression_evidence_available": True,
        "unit_progression_champion_id": 42,
        "unit_progression_copies_before_by_star": [0, 0, 0, 0],
        "unit_progression_copies_after_by_star": [0, 1, 0, 0],
        "unit_progression_progress_before": 0.0,
        "unit_progression_progress_after": 1.0 / 9.0,
        "unit_progression_progress_delta": 1.0 / 9.0,
        "unit_progression_pair_formed": False,
        "unit_progression_pair_broken": False,
        "unit_progression_upgrade_completed": False,
        "unit_progression_upgraded_unit_removed": False,
        "unit_progression_sale_restricted": False,
        "unit_progression_bench_capacity_relieved": False,
        "unit_progression_sale_context_multiplier": 1.0,
        "unit_progression_reward": 0.0,
        "opportunity_cost_evidence_available": True,
        "opportunity_cost_selected_champion_id": 42,
        "opportunity_cost_selected_shop_slot": 2,
        "opportunity_cost_forgone_champion_id": 99,
        "opportunity_cost_forgone_shop_slot": 3,
        "opportunity_cost_alternatives_considered": 4,
        "opportunity_cost_selected_value": 0.8,
        "opportunity_cost_forgone_value": 0.3,
        "opportunity_cost_margin": 0.5,
        "opportunity_cost_reward": 0.01 * np.tanh(1.0),
    })
    expected_action_reward = event["acquisition_reward"] + event["opportunity_cost_reward"]
    values["action_rewards"][0] = expected_action_reward
    values["rewards"][0] = expected_action_reward

    record = _build(ledger, values)
    player = record["player_rewards"][0]
    breakdown = player["action_component_breakdown"]

    assert player["acquisition_reward"]["total"] == pytest.approx(event["acquisition_reward"])
    assert player["opportunity_cost_reward"]["total"] == pytest.approx(event["opportunity_cost_reward"])
    assert player["unit_progression_reward"]["total"] == pytest.approx(0.0)
    assert player["unit_progression_reward"]["pair_formed"] is False
    assert player["action_decision"]["reward"] == pytest.approx(expected_action_reward)
    assert breakdown["component_sum"] == pytest.approx(expected_action_reward)
    assert breakdown["ppo_action_reward"] == pytest.approx(expected_action_reward)
    assert breakdown["reconciliation_delta"] == pytest.approx(0.0, abs=1e-9)
    assert breakdown["causal_action_event_id"] == event["event_id"]
    assert player["components"]["total"] == pytest.approx(expected_action_reward)


def test_reward_audit_exposes_complete_action_component_reconciliation():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    record = _build(ledger, _inputs())
    player = record["player_rewards"][0]
    breakdown = player["action_component_breakdown"]

    assert breakdown["component_sum"] == pytest.approx(breakdown["ppo_action_reward"])
    assert breakdown["reconciliation_delta"] == pytest.approx(0.0)
    assert breakdown["causal_action_event_id"] == player["action_decision"]["event"]["event_id"]
    for component in (
        "board_quality", "economic", "strategic_coherence", "opportunity_cost",
        "acquisition", "unit_progression", "item_assignment", "action_efficiency",
    ):
        assert component in breakdown
        assert player["components"][component] == pytest.approx(breakdown[component])


def test_native_acquisition_reward_is_independent_of_opportunity_alternatives():
    from reward_audit import _native_acquisition_reward_components

    def validate(**overrides):
        values = dict(
            action_type=0, evidence_available=True, handler_applied=True,
            champion_id=42, shop_slot=2, selected_copy_value=1.0 / 3.0,
            composition_fit=0.0, intent_fit=0.0, board_contribution=0.0,
            synergy_contribution=0.0, effective_value=7.0 / 60.0,
            reward=0.01 * np.tanh(7.0 / 30.0),
        )
        values.update(overrides)
        return _native_acquisition_reward_components(**values)

    result = validate()
    assert result["effective_value"] == pytest.approx(7.0 / 60.0)
    assert result["total"] == pytest.approx(0.01 * np.tanh(7.0 / 30.0))

    composition = validate(
        composition_fit=1.0, effective_value=1.0 / 3.0,
        reward=0.01 * np.tanh(2.0 / 3.0),
    )
    assert composition["effective_value"] == pytest.approx(1.0 / 3.0)

    intent = validate(
        intent_fit=1.0, effective_value=0.16,
        reward=0.01 * np.tanh(0.32),
    )
    assert intent["effective_value"] == pytest.approx(0.16)

    neutral = _native_acquisition_reward_components(
        action_type=0, evidence_available=False, handler_applied=True,
        champion_id=-1, shop_slot=-1, selected_copy_value=0.0,
        composition_fit=0.0, intent_fit=0.0, board_contribution=0.0,
        synergy_contribution=0.0, effective_value=0.0, reward=0.0,
    )
    assert neutral["total"] == 0.0

    with pytest.raises(ValueError):
        validate(handler_applied=False)

    with pytest.raises(ValueError):
        validate(intent_fit=1.0)  # Audit must reject a mismatched effective value.


def test_reward_trace_distinguishes_zero_from_missing_and_documents_ppo_transformations():
    ledger = RewardAuditLedger()
    ledger.reset("engine-test", 2)
    record = _build(ledger, _inputs())

    assert record["reward_contract"]["contract_id"] == "tft.ppo.outcome-reward.v9"
    assert record["reward_contract_sha256"] == record["reward_contract"]["sha256"]
    trace = record["player_rewards"][0]["reward_trace"]
    assert trace["raw_aggregate_reward"] == trace["ppo_received_reward"] == 0.0
    assert trace["component_presence"]["opportunity_cost"] == "no_evidence"
    assert trace["component_presence"]["economy"] == "no_evidence"
    assert trace["component_presence"]["temporal_consequence"] == "not_separate_additive_component"
    assert trace["component_sources"]["opportunity_cost"] is None
    assert trace["component_sources"]["strategy_composition"] is None
    assert trace["component_sources"]["temporal_consequence"] is None
    assert trace["transformations"]["engine_aggregation"]["applied"] is True
    assert trace["transformations"]["reward_normalization"]["applied"] is False
    assert trace["transformations"]["reward_clipping"]["applied"] is False
    assert trace["transformations"]["discounting"]["applied_to_reward_carrier"] is False
    assert trace["transformations"]["advantage_normalization"]["applied_downstream_to_advantages"] is True


def test_reward_component_status_differentiates_evidenced_zero_and_unavailable():
    assert _reward_component_status(True, 0.0) == "zero_with_evidence"
    assert _reward_component_status(True, -0.25) == "available"
    assert _reward_component_status(False, 0.0) == "no_evidence"
