import copy

import pytest

from reward_contract import (
    REWARD_CONTRACT_HASH,
    build_reward_checkpoint_contract,
    validate_reward_checkpoint_contract,
)


def test_reward_checkpoint_contract_is_stable_and_versioned():
    contract = build_reward_checkpoint_contract()
    assert contract["contract_id"] == "tft.ppo.outcome-reward.v9"
    assert contract["version"] == 9
    assert contract["sha256"] == REWARD_CONTRACT_HASH
    validate_reward_checkpoint_contract(contract)


def test_action_efficiency_reward_contract_accepts_only_exact_bounded_repetition():
    from reward_contract import validate_native_action_event_contexts

    context = _native_action_context("engine-a")
    event = context["action_outcome_events"][0]
    action = [3, 0, 0, 4, 0, 0]
    event.update({
        "action_type": 3,
        "requested_action": action,
        "normalized_action": action,
        "effective_action": action,
        "execution_status": "no_effect",
        "handler_applied": False,
        "status_reason": "deployment_not_applied",
        "action_efficiency_evidence_available": True,
        "action_efficiency_prior_repeats": 2,
        "action_efficiency_reward": -0.002,
    })
    trace = context["action_traces"][0]
    trace["requested_action"] = action
    trace["effective_action"] = action
    trace["handler_applied"] = False
    validate_native_action_event_contexts([context], expected_lobbies=1)


def test_action_efficiency_reward_contract_rejects_penalty_without_no_effect():
    from reward_contract import validate_native_action_event_contexts

    context = _native_action_context("engine-a")
    event = context["action_outcome_events"][0]
    event.update({
        "action_type": 3,
        "action_efficiency_evidence_available": True,
        "action_efficiency_prior_repeats": 2,
        "action_efficiency_reward": -0.002,
    })
    with pytest.raises(ValueError, match="action-efficiency evidence"):
        validate_native_action_event_contexts([context], expected_lobbies=1)


def test_item_assignment_reward_is_integrated_into_the_effective_ppo_action_reward():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    engine = (root / "cpp" / "src" / "lobby" / "TftEngine.cpp").read_text(encoding="utf-8")
    manager = (root / "cpp" / "include" / "reward" / "RewardManager.hpp").read_text(encoding="utf-8")
    contract = (root / "reward_contract.py").read_text(encoding="utf-8")

    assert "RewardManager::calculate_item_assignment_reward(" in engine
    assert "opportunity_cost.total + item_assignment_reward" in engine
    assert "transition.action_reward += static_cast<float>(action_efficiency.total);" in engine
    assert "calculate_item_assignment_reward" in manager
    assert '"tft.ppo.item-assignment"' in contract
    assert '"bounds": [-0.188, 0.182]' in contract


def test_action_efficiency_reward_is_in_the_effective_step_and_ppo_path():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    engine = (root / "cpp" / "src" / "lobby" / "TftEngine.cpp").read_text(encoding="utf-8")
    trainer = (root / "trainer.py").read_text(encoding="utf-8")
    rollout = (root / "rollout.py").read_text(encoding="utf-8")
    ppo = (root / "ppo.py").read_text(encoding="utf-8")

    assert "transition.action_reward += static_cast<float>(action_efficiency.total);" in engine
    assert "action_rewards[i] = transition.action_reward;" in engine
    assert "round_rewards[i] += transition.action_reward;" in engine
    assert "result.rewards = round_rewards;" in engine
    assert "rewards_raw" in trainer and "rollout.add(" in trainer
    assert "self.rewards[self.ptr].copy_(rewards)" in rollout
    assert "self.rewards[t]" in rollout
    assert 'batch["advantages"]' in ppo


def test_reward_checkpoint_contract_rejects_unknown_version_or_hash():
    contract = build_reward_checkpoint_contract()
    changed = copy.deepcopy(contract)
    changed["version"] = 9
    with pytest.raises(ValueError, match="reward_contract incompatível"):
        validate_reward_checkpoint_contract(changed)

    changed = copy.deepcopy(contract)
    changed["version"] = 2
    with pytest.raises(ValueError, match="reward_contract incompatível"):
        validate_reward_checkpoint_contract(changed)

    changed = copy.deepcopy(contract)
    changed["sha256"] = "0" * 64
    with pytest.raises(ValueError, match="reward_contract incompatível"):
        validate_reward_checkpoint_contract(changed)


def test_reward_checkpoint_contract_rejects_missing_manifest():
    with pytest.raises(TypeError, match="mapping"):
        validate_reward_checkpoint_contract(None)



def test_trainer_requires_exact_versioned_reward_contract_without_legacy_opt_in():
    from pathlib import Path

    source = (
        Path(__file__).resolve().parents[1] / "trainer.py"
    ).read_text(encoding="utf-8")
    assert 'validate_reward_checkpoint_contract(checkpoint["reward_contract"])' in source
    assert "TFT_ALLOW_UNVERSIONED_REWARD_CHECKPOINT" not in source
    assert "legacy_reward_checkpoint" not in source
    assert source.count("reward_contract = build_reward_checkpoint_contract()") == 1
    assert source.count('"reward_contract": reward_contract') == 1



def test_active_engine_action_reward_routes_board_quality_to_ppo():
    from pathlib import Path

    source = (
        Path(__file__).resolve().parents[1] / "cpp" / "src" / "lobby" / "TftEngine.cpp"
    ).read_text(encoding="utf-8")
    reward_start = source.index("double action_reward = 0.0;")
    reward_end = source.index("return PlayerTransition{", reward_start)
    active_reward_path = source[reward_start:source.index("bool success = false;", reward_start)]
    assert "reward_model::" not in active_reward_path
    assert "strategy_action_reward" not in active_reward_path
    assert "shadow_score" not in active_reward_path.lower()
    assert "strategic_confidence" not in active_reward_path.lower()
    # The native board-quality formula is consumed by the effective PPO reward.
    assert "board_quality_shadow_reward" in source
    assert "action_reward = board_quality_shadow + economic_reward.total +" in source
    assert "opportunity_cost.total + acquisition.total + item_assignment_reward +" in source
    assert "unit_progression.total;" in source
    assert "RewardManager::calculate_native_unit_progression_reward(" in source
    assert '"tft.ppo.unit-progression-native"' in source
    assert "RewardManager::calculate_native_opportunity_cost_reward" in source
    assert "marginal_one_star_copy_opportunity_value" in source
    opportunity_path = source[source.index("const auto opportunity_cost ="):source.index("std::string status_reason =")]
    assert "ContextualActionEvaluator" not in opportunity_path
    assert "RewardManager::calculate_economic_reward" in source
    # The retired broad state_reward helper is absent from the production Engine.
    assert source.count("state_reward(") == 0
    assert "const double old_synergy_score = lobby.synergy_score(player_id);" not in source
    assert "const double old_positioning_score = lobby.positioning_score(player_id);" not in source



def test_unit_progression_reward_is_integrated_into_the_effective_ppo_path():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    engine = (root / "cpp" / "src" / "lobby" / "TftEngine.cpp").read_text(encoding="utf-8")
    manager = (root / "cpp" / "include" / "reward" / "RewardManager.hpp").read_text(encoding="utf-8")
    bindings = (root / "cpp" / "bindings" / "tft_engine_bindings.cpp").read_text(encoding="utf-8")
    audit = (root / "reward_audit.py").read_text(encoding="utf-8")
    trainer = (root / "trainer.py").read_text(encoding="utf-8")
    rollout = (root / "rollout.py").read_text(encoding="utf-8")
    ppo = (root / "ppo.py").read_text(encoding="utf-8")

    assert "calculate_native_unit_progression_reward" in manager
    assert "unit_progression.total" in engine
    assert "progression_champion_id = offer->champion_internal_id;" in engine
    assert "if (type == 0 && opportunity_selected_candidate_available)" not in engine
    assert "unit_progression_reward" in engine
    assert "unit_progression_copies_before_by_star" in bindings
    assert "_native_unit_progression_components" in audit
    assert "unit_progression_reward_value" in audit
    assert "rollout.add(" in trainer
    assert "self.rewards[self.ptr].copy_(rewards)" in rollout
    assert 'batch["advantages"]' in ppo


def test_economic_reward_uses_only_native_economy_and_shop_facts():
    from pathlib import Path

    source = (
        Path(__file__).resolve().parents[1] / "cpp" / "src" / "lobby" / "TftEngine.cpp"
    ).read_text(encoding="utf-8")
    start = source.index("double economic_shop_opportunity_score(std::size_t player_index) const")
    end = source.index("double economic_capacity_pressure(", start)
    shop_potential = source[start:end]
    assert "copies_toward_next_star" in shop_potential
    assert "catalog->find_by_id" in shop_potential
    assert "Evaluator" not in shop_potential
    assert "strategic_fit" not in shop_potential
    assert "composition_id" not in shop_potential
    assert "get_interest(old_gold)" in source
    assert "economic_xp_progress(economy)" in source
    assert "economic_reward.total" in source


def test_board_quality_shadow_is_independent_of_planner_and_evaluator_context():
    from pathlib import Path

    source = (
        Path(__file__).resolve().parents[1] / "cpp" / "src" / "lobby" / "TftEngine.cpp"
    ).read_text(encoding="utf-8")
    start = source.index("double board_quality_score(std::size_t player_index) const")
    end = source.index("double positioning_score(std::size_t player_index) const", start)
    board_quality = source[start:end]
    assert "board_evaluation_impl(player_index, nullptr, false)" in board_quality
    assert "synergy_score(player_index)" in board_quality
    assert "Evaluator" not in board_quality
    assert "composition_id" not in board_quality
    assert "strategic_fit_score" not in board_quality


def test_native_reward_batch_components_validate_production_carriers():
    import numpy as np

    from reward_contract import validate_reward_batch_components

    action = np.zeros((2, 8), dtype=np.float32)
    combat = np.zeros((2, 8), dtype=np.float32)
    placement = np.zeros((2, 8), dtype=np.float32)
    combat[0, 0] = 1.25
    placement[1, 7] = -1.0
    total = action + combat + placement

    validate_reward_batch_components(
        total, action, combat, placement, expected_shape=(2, 8)
    )

    invalid_total = total.copy()
    invalid_total[0, 0] += 0.1
    with pytest.raises(ValueError, match="Reward total diverge"):
        validate_reward_batch_components(
            invalid_total, action, combat, placement, expected_shape=(2, 8)
        )

    shaped_action = action.copy()
    shaped_action[0, 1] = 0.01
    validate_reward_batch_components(
        total + shaped_action, shaped_action, combat, placement,
        expected_shape=(2, 8),
    )


def test_native_reward_batch_components_reject_invalid_native_carriers():
    import numpy as np

    from reward_contract import validate_reward_batch_components

    valid = np.zeros((1, 8), dtype=np.float32)
    with pytest.raises(TypeError, match="carrier NumPy nativo"):
        validate_reward_batch_components(
            valid.tolist(), valid, valid, valid, expected_shape=(1, 8)
        )

    invalid = valid.astype(np.float64)
    with pytest.raises(ValueError, match="float32"):
        validate_reward_batch_components(
            invalid, valid, valid, valid, expected_shape=(1, 8)
        )


def test_native_action_context_validates_unit_progression_milestones():
    from reward_contract import validate_native_action_event_contexts

    context = _native_action_context("engine-progression")
    event = context["action_outcome_events"][0]
    action = [0, 0, 0, 0, 0, 0]
    context["action_traces"][0]["requested_action"] = action
    context["action_traces"][0]["effective_action"] = action
    event.update({
        "action_type": 0,
        "requested_action": action,
        "normalized_action": action,
        "effective_action": action,
        "unit_progression_evidence_available": True,
        "unit_progression_champion_id": 42,
        "unit_progression_copies_before_by_star": [0, 1, 0, 0],
        "unit_progression_copies_after_by_star": [0, 2, 0, 0],
        "unit_progression_progress_before": 1 / 9,
        "unit_progression_progress_after": 2 / 9,
        "unit_progression_progress_delta": 1 / 9,
        "unit_progression_pair_formed": True,
    })
    validate_native_action_event_contexts([context], expected_lobbies=1)

    event["unit_progression_pair_formed"] = False
    with pytest.raises(ValueError, match="unit-progression evidence"):
        validate_native_action_event_contexts([context], expected_lobbies=1)


def _native_action_context(engine_id):
    actions = [6, 0, 0, 0, 0, 0]
    traces = []
    outcomes = []
    temporal = []
    for player_id in range(8):
        event_id = (
            f"{engine_id}/episode/3/decision/1/player/{player_id}/action"
        )
        traces.append({
            "player_id": player_id,
            "requested_action": actions,
            "effective_action": actions,
        })
        outcomes.append({
            "contract_id": "tft.engine.action-outcome-event",
            "contract_version": 1,
            "event_id": event_id,
            "engine_instance_id": engine_id,
            "episode_id": 3,
            "player_id": player_id,
            "source_player_decision_sequence": 1,
            "outcome_player_decision_sequence": 2,
            "mask_permitted": True,
            "preflight_accepted": True,
            "decision_advanced": True,
            "handler_applied": True,
            "status_reason": "applied",
            "execution_status": "applied",
            "action_efficiency_contract_id": "tft.ppo.action-efficiency",
            "action_efficiency_contract_version": 1,
            "action_efficiency_evidence_available": False,
            "action_efficiency_prior_repeats": 0,
            "action_efficiency_reward": 0.0,
            "action_type": actions[0],
            "requested_action": actions,
            "normalized_action": actions,
            "effective_action": actions,
            "affected_unit_uuids": [],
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
        })
        temporal.append({
            "contract_id": "tft.engine.temporal-event",
            "contract_version": 1,
            "event_id": event_id,
            "event_type": "action_outcome",
            "engine_instance_id": engine_id,
            "episode_id": 3,
            "global_sequence": player_id + 1,
            "delayed": False,
        })
    return {
        "contract_id": "tft.engine.action-context",
        "contract_version": 1,
        "engine_instance_id": engine_id,
        "episode_id": 3,
        "decision_sequence": 2,
        "player_decision_sequences": [2] * 8,
        "round": 2,
        "action_traces": traces,
        "action_outcome_events": outcomes,
        "temporal_events": temporal,
        "temporal_history_complete": True,
    }


def test_native_action_event_audit_validates_every_lobby_row():
    from reward_contract import validate_native_action_event_contexts

    contexts = [_native_action_context("engine-a"), _native_action_context("engine-b")]
    validate_native_action_event_contexts(contexts, expected_lobbies=2)

    contexts[1]["action_outcome_events"][4]["event_id"] = "wrong-event-id"
    with pytest.raises(ValueError, match="ActionOutcomeEvent 1/4"):
        validate_native_action_event_contexts(contexts, expected_lobbies=2)


def test_native_action_event_audit_rejects_missing_temporal_outcome():
    from reward_contract import validate_native_action_event_contexts

    context = _native_action_context("engine-a")
    context["temporal_events"].pop()
    with pytest.raises(ValueError, match="omits ActionOutcomeEvents"):
        validate_native_action_event_contexts([context], expected_lobbies=1)


def test_native_action_context_validates_opportunity_formula_and_evidence():
    import numpy as np
    from reward_contract import validate_native_action_event_contexts

    context = _native_action_context("engine-a")
    event = context["action_outcome_events"][0]
    action = [0, 0, 0, 0, 0, 0]
    context["action_traces"][0]["requested_action"] = action
    context["action_traces"][0]["effective_action"] = action
    event["requested_action"] = action
    event["normalized_action"] = action
    event["effective_action"] = action
    event["action_type"] = 0
    event["opportunity_cost_evidence_available"] = True
    event["opportunity_cost_selected_champion_id"] = 101
    event["opportunity_cost_selected_shop_slot"] = 0
    event["opportunity_cost_forgone_champion_id"] = 202
    event["opportunity_cost_forgone_shop_slot"] = 1
    event["opportunity_cost_alternatives_considered"] = 1
    event["opportunity_cost_selected_value"] = 1.0
    event["opportunity_cost_forgone_value"] = 1.0 / 3.0
    event["opportunity_cost_margin"] = 2.0 / 3.0
    event["opportunity_cost_reward"] = 0.01 * float(np.tanh(2.0 * (2.0 / 3.0)))

    validate_native_action_event_contexts([context], expected_lobbies=1)

    event["opportunity_cost_reward"] += 0.001
    with pytest.raises(ValueError, match="opportunity-cost evidence"):
        validate_native_action_event_contexts([context], expected_lobbies=1)


def test_native_event_carrier_validation_and_reward_ledger_never_materialize_mappings():
    import numpy as np
    from reward_contract import (
        RewardOutcomeLedger,
        validate_native_action_event_contexts,
    )

    class NativeCarrier:
        def __len__(self):
            return 1
        def validate_for_rollout(self):
            self.validated = True
        def engine_instance_id(self, _index):
            return "engine-native"
        def episode_id(self, _index):
            return 3
        def round(self, _index):
            return 6
        def combat_reward_round(self, _index):
            return 5
        def temporal_history_complete(self, _index):
            return True
        def __getitem__(self, _index):
            raise AssertionError("Native PPO provenance must not materialize Python mappings.")

    carrier = NativeCarrier()
    validate_native_action_event_contexts(carrier, expected_lobbies=1)
    assert carrier.validated

    ledger = RewardOutcomeLedger(1)
    combat = np.zeros((1, 8), dtype=np.float32)
    placement = np.zeros((1, 8), dtype=np.float32)
    combat[0, 2] = 1.0
    ledger.validate_and_record(carrier, combat, placement)
    with pytest.raises(ValueError, match="Combat reward duplicated"):
        ledger.validate_and_record(carrier, combat, placement)


def test_trainer_audits_native_rewards_and_events_before_rollout_ingestion():
    from pathlib import Path

    source = (Path(__file__).resolve().parents[1] / "trainer.py").read_text(
        encoding="utf-8"
    )
    reward_check = source.index("validate_reward_batch_components(")
    event_check = source.index("validate_native_action_event_contexts(")
    rollout_ingestion = source.index("rollout.add(", event_check)
    assert reward_check < event_check < rollout_ingestion
    normalized_source = " ".join(source.split())
    assert "np.shares_memory(rewards_raw, native_rewards)" in normalized_source


def test_reward_outcome_ledger_rejects_duplicate_combat_and_placement_credits():
    import numpy as np
    from reward_contract import RewardOutcomeLedger

    ledger = RewardOutcomeLedger(1)
    context = _native_action_context("engine-a")
    context["round"] = 5
    contexts = [context]
    combat = np.zeros((1, 8), dtype=np.float32)
    placement = np.zeros((1, 8), dtype=np.float32)

    combat[0, 2] = 1.0
    ledger.validate_and_record(contexts, combat, placement)
    with pytest.raises(ValueError, match="Combat reward duplicated"):
        ledger.validate_and_record(contexts, combat, placement)

    context["round"] = 6
    ledger.validate_and_record(contexts, combat, placement)
    placement[0, 2] = 1.0
    ledger.validate_and_record(contexts, np.zeros_like(combat), placement)
    context["round"] = 7
    with pytest.raises(ValueError, match="Terminal placement reward duplicated"):
        ledger.validate_and_record(contexts, np.zeros_like(combat), placement)


def test_reward_outcome_ledger_resets_on_new_episode_identity():
    import numpy as np
    from reward_contract import RewardOutcomeLedger

    ledger = RewardOutcomeLedger(1)
    context = _native_action_context("engine-a")
    context["round"] = 5
    contexts = [context]
    combat = np.zeros((1, 8), dtype=np.float32)
    placement = np.zeros((1, 8), dtype=np.float32)
    placement[0, 0] = 1.0
    ledger.validate_and_record(contexts, combat, placement)

    context["episode_id"] = 4
    context["round"] = 1
    ledger.validate_and_record(contexts, combat, placement)


def test_trainer_deduplicates_combat_and_placement_credits_before_rollout():
    from pathlib import Path

    source = (Path(__file__).resolve().parents[1] / "trainer.py").read_text(
        encoding="utf-8"
    )
    audit = source.index("self.reward_outcome_ledger.validate_and_record(")
    rollout = source.index("rollout.add(", audit)
    assert audit < rollout

def test_engine_step_removes_retired_action_shaping_and_uses_shared_placement_formula():
    from pathlib import Path

    source = (
        Path(__file__).resolve().parents[1] / "cpp" / "src" / "lobby" / "TftEngine.cpp"
    ).read_text(encoding="utf-8")
    step_start = source.index(
        "TFTEngine::Impl::PlayerTransition TFTEngine::Impl::PlayerEnv::step("
    )
    step_end = source.index("// CONSTRUTOR E DESTRUTOR", step_start)
    production_step = source[step_start:step_end]

    retired = (
        "recent_purchases", "RecentPurchase", "action_serial",
        "buy_plan_evidence_approved", "candidate_board_impact",
        "reroll_old_best_fit", "reroll_new_best_fit",
        "sale_has_legitimate_context", "sold_unit_upgrade_strength",
        "composition_quality_delta", "new_board_count", "new_bench_count",
    )
    for symbol in retired:
        assert symbol not in production_step
    assert "double action_reward = 0.0;" in production_step
    assert "reward_model::placement(placement, static_cast<int>(kPlayersPerLobby))" in source


def test_native_strategic_component_reaches_effective_ppo_reward_and_checkpoint_contract():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    engine = (root / "cpp" / "src" / "lobby" / "TftEngine.cpp").read_text(encoding="utf-8")
    step = engine[engine.index("StepResult TFTEngine::step("):]
    assert "transition.action_reward += static_cast<float>(strategic_coherence.total);" in step
    assert "action_rewards[i] = transition.action_reward;" in step
    assert "result.action_rewards = action_rewards;" in step
    assert "result.rewards = round_rewards;" in step

    wrapper = (root / "cpp_lobby_env.py").read_text(encoding="utf-8")
    assert 'rewards = np.asarray(result["rewards"], dtype=np.float32)' in wrapper
    trainer = (root / "trainer.py").read_text(encoding="utf-8")
    assert "rollout.add(" in trainer
    assert "rewards," in trainer[trainer.index("rollout.add("):trainer.index("rollout.add(") + 500]
    assert "rollout.compute_returns_and_advantages(" in trainer
    assert "self.ppo.update(" in trainer
    contract = build_reward_checkpoint_contract()
    assert contract["version"] == 7
    assert contract["action_reward"]["components"]["strategic_coherence"]["contract_id"] == "tft.ppo.strategic-coherence"


def test_reward_model_contains_only_active_engine_helpers():
    from pathlib import Path

    header = (
        Path(__file__).resolve().parents[1]
        / "cpp" / "include" / "reward" / "RewardModel.hpp"
    ).read_text(encoding="utf-8")
    active = (
        "combat(", "placement(", "item_immediate_strength(",
        "item_assignment_quality(", "item_crafting_bonus(",
    )
    retired = (
        "strategy_action_reward(", "purchase_quality(",
        "should_penalize_reversed_purchase(", "upgrade_path_strength(",
        "movement_no_progress_penalty(", "kRecentPurchaseHistoryActions",
    )
    for symbol in active:
        assert symbol in header
    for symbol in retired:
        assert symbol not in header



def test_step_result_separates_decision_round_from_combat_reward_round():
    from pathlib import Path

    source = (
        Path(__file__).resolve().parents[1]
        / "cpp" / "src" / "lobby" / "TftEngine.cpp"
    ).read_text(encoding="utf-8")
    step = source[source.index("StepResult TFTEngine::step("):]
    capture = step.index("const auto step_round_number = impl_->round + 1;")
    resolve_round = step.index("const auto current_round_number = step_round_number;")
    advance = step.index("++impl_->round;")
    publish_decision_round = step.index("result.round = impl_->round + 1;")
    publish_reward_round = step.index("result.combat_reward_round = step_round_number;")

    assert capture < resolve_round < advance < publish_decision_round
    assert publish_decision_round < publish_reward_round

def test_legacy_reward_helpers_are_removed_and_combat_uses_native_breakdown():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    manager = (root / "cpp" / "include" / "reward" / "RewardManager.hpp").read_text(encoding="utf-8")
    model = (root / "cpp" / "include" / "reward" / "RewardModel.hpp").read_text(encoding="utf-8")
    engine = (root / "cpp" / "src" / "lobby" / "TftEngine.cpp").read_text(encoding="utf-8")
    bindings = (root / "cpp" / "bindings" / "tft_engine_bindings.cpp").read_text(encoding="utf-8")
    retired = (
        "calculate_power_reward", "calculate_synergy_reward",
        "calculate_positioning_reward", "calculate_level_reward",
        "calculate_economy_reward", "calculate_streak_reward",
        "calculate_board_reward", "calculate_action_reward",
        "calculate_total_reward", "RewardManagerState",
    )
    for symbol in retired:
        assert symbol not in manager
    assert "calculate_native_combat_reward" in manager
    assert "reward_model::combat(" not in model
    assert "RewardManager::calculate_native_combat_reward(" in engine
    assert "calculate_native_combat_reward" in bindings
    assert "calculate_power_reward" not in bindings
    assert "calculate_total_reward" not in bindings
    assert '"tft.ppo.combat-native"' in (root / "reward_contract.py").read_text(encoding="utf-8")



def test_native_acquisition_reward_reaches_ppo_gae_and_optimizer_inputs():
    """Guard the complete scalar path: Engine -> StepResult -> Trainer -> GAE -> PPO."""
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    engine = (root / "cpp" / "src" / "lobby" / "TftEngine.cpp").read_text(encoding="utf-8")
    trainer = (root / "trainer.py").read_text(encoding="utf-8")
    rollout = (root / "rollout.py").read_text(encoding="utf-8")
    ppo = (root / "ppo.py").read_text(encoding="utf-8")
    header = (root / "cpp" / "include" / "lobby" / "TftEngine.hpp").read_text(encoding="utf-8")

    # The component is part of the scalar action reward, not merely its audit event.
    assert "opportunity_cost.total + acquisition.total + item_assignment_reward +" in engine
    assert "unit_progression.total;" in engine
    assert "transition.action_reward += static_cast<float>(strategic_coherence.total);" in engine
    assert "action_rewards[i] = transition.action_reward;" in engine
    assert "round_rewards[i] += transition.action_reward;" in engine
    assert "result.rewards = round_rewards;" in engine
    assert "double acquisition_reward{0.0};" in header

    # Trainer consumes the native total reward carrier and inserts it into rollout.
    reward_validation = trainer.index("validate_reward_batch_components(")
    flatten = trainer.index('"rewards"', trainer.index("rewards_np ="))
    rollout_add = trainer.index("rollout.add(", flatten)
    assert reward_validation < flatten < rollout_add
    assert "rewards_raw" in trainer
    assert "self.rewards[self.ptr].copy_(rewards)" in rollout

    # GAE uses the stored scalar reward to calculate advantages and returns;
    # PPO then consumes both tensors in its value/policy loss.
    gae_start = rollout.index("def compute_returns_and_advantages(")
    gae_end = rollout.index("def normalize_advantages(", gae_start)
    gae_impl = rollout[gae_start:gae_end]
    assert "self.rewards[t]" in gae_impl
    assert "delta =" in gae_impl and "self.advantages[t] = gae" in gae_impl
    assert "torch.add(self.advantages, self.values, out=self.returns)" in gae_impl
    assert 'batch["advantages"]' in ppo
    assert 'batch["returns"]' in ppo
    assert "self.compute_loss(" in ppo


def test_acquisition_reward_is_gated_by_observed_native_progress_without_disabling_opportunity_cost():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    engine = (root / "cpp" / "src" / "lobby" / "TftEngine.cpp").read_text(encoding="utf-8")
    manager = (root / "cpp" / "include" / "reward" / "RewardManager.hpp").read_text(encoding="utf-8")

    assert "RewardManager::has_observed_acquisition_progress(unit_progression)" in engine
    assert "unit_progression.champion_id == opportunity_selected_champion_id" in engine
    assert "acquisition_evidence_available" in engine
    assert "opportunity_cost.total + acquisition.total" in engine
    assert "static bool has_observed_acquisition_progress(" in manager
    assert "progression.progress_delta > 1e-9 || progression.upgrade_completed" in manager
    assert "RewardManager::calculate_native_opportunity_cost_reward(" in engine


def test_acquisition_opportunity_and_progression_rewards_reach_the_same_ppo_transition():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    engine = (root / "cpp" / "src" / "lobby" / "TftEngine.cpp").read_text(encoding="utf-8")
    bindings = (root / "cpp" / "bindings" / "tft_engine_bindings.cpp").read_text(encoding="utf-8")
    trainer = (root / "trainer.py").read_text(encoding="utf-8")
    rollout = (root / "rollout.py").read_text(encoding="utf-8")
    ppo = (root / "ppo.py").read_text(encoding="utf-8")

    reward_start = engine.index("action_reward = board_quality_shadow + economic_reward.total +")
    reward_end = engine.index("std::string status_reason", reward_start)
    action_reward_path = engine[reward_start:reward_end]
    assert "opportunity_cost.total" in action_reward_path
    assert "acquisition.total" in action_reward_path
    assert "unit_progression.total" in action_reward_path
    assert "action_rewards[i] = transition.action_reward;" in engine
    assert "round_rewards[i] += transition.action_reward;" in engine
    assert "result.rewards = round_rewards;" in engine
    assert "acquisition_reward" in bindings
    assert "unit_progression_reward" in bindings
    assert "rollout.add(" in trainer
    assert "self.rewards[self.ptr].copy_(rewards)" in rollout
    assert 'batch["advantages"]' in ppo
