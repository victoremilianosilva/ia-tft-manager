import inspect
from pathlib import Path

from reward_audit import (
    _economic_reward_components,
    _strategic_coherence_components,
)


def _reward_path():
    source = (
        Path(__file__).resolve().parents[1]
        / "cpp"
        / "src"
        / "lobby"
        / "TftEngine.cpp"
    ).read_text(encoding="utf-8")
    start = source.index("// The action carrier is assembled after execution")
    end = source.index(
        "// Refresh the native strategic owners independently",
        start,
    )
    return source, source[start:end]


def test_action_reward_does_not_consume_legacy_or_shadow_scores():
    _, reward_path = _reward_path()
    forbidden = (
        "StrategyInfo",
        "this->strategy",
        "strategy_id",
        "unit_composition_score",
        "composition_quality_delta",
        "reroll_quality_reward(",
        "sale_quality(",
        "pass_opportunity_penalty(",
        "gold_change_reward(",
        "movement_sequence_reward(",
        "item_assignment_reward",
        "core_displacement_penalty(",
        "xp_level_transition_value(",
        "spending_timing_reward(",
    )
    present = [token for token in forbidden if token in reward_path]
    assert not present, (
        "PPO action rewards must not use legacy composition, Shadow scores, "
        f"or uncalibrated heuristic shaping; found: {present}"
    )


def test_action_reward_is_neutral_but_execution_success_is_still_traced():
    _, reward_path = _reward_path()
    assert "double action_reward = 0.0;" in reward_path
    assert "success = bought_unit_successfully;" in reward_path
    assert "success = economy.gold == old_gold - EconomyEngine::REROLL_COST;" in reward_path
    assert "success = economy.gold == old_gold - EconomyEngine::BUY_XP_COST;" in reward_path
    assert "success = board_layout_changed && !board_capacity_violation" in reward_path
    assert "success = economy.gold > old_gold;" in reward_path



def test_native_strategic_reward_uses_only_deployed_board_facts_and_enters_action_carrier():
    source = _reward_path()[0]
    step = source[source.index("StepResult TFTEngine::step("):]
    profile_start = step.index("struct NativeStrategicProfile")
    profile_end = step.index("std::array<float, kPlayersPerLobby> round_rewards", profile_start)
    profile = step[profile_start:profile_end]
    assert "impl_->catalog->find_by_id" in profile
    assert "definition->traits" in profile
    assert "strategy::count_unique_champion_traits" in profile
    assert "impl_->trait_milestones" in profile
    assert "item.grants_trait" in profile
    assert "player.shop->get_unit" in profile
    assert "profile.gold >= definition->cost" in profile
    assert "player.info.hp" in profile
    assert "impl_->stage" in profile
    assert "strategic_actionable_trait_alternatives_after" in step
    assert "strategy::count_unique_champion_traits" in profile
    assert "composition_intelligence" not in profile
    assert "Evaluator" not in profile
    assert "StrategicCommitment" not in profile
    assert "transition.action_reward += static_cast<float>(strategic_coherence.total);" in step
    assert "outcome.strategic_coherence_contract_id = \"tft.ppo.strategic-coherence\";" in step
    assert "strategic_coherence_episode_id != impl_->episode_id" in step
    assert "strategic_nonviable_persistence_confirmed" in step
    assert "action_rewards[i] = transition.action_reward;" in step


def test_native_combat_and_one_time_terminal_placement_rewards_remain():
    source, _ = _reward_path()
    assert "impl_->resolve_combats(" in source
    assert "round_events, round_rewards, combat_rewards, capture_audit_snapshot" in source
    assert "round_rewards[i] - rewards_before_combat[i]" in source
    assert "placement_reward_given" in source
    assert "const double placement_reward =" in source
    assert "reward_model::placement(" in source
    assert "placement, static_cast<int>(kPlayersPerLobby)" in source



def test_contextual_economic_reward_is_factual_and_not_conditioned_on_strategy_id():
    parameters = inspect.signature(_economic_reward_components).parameters
    assert not any("strategy" in name.casefold() for name in parameters)

    source = inspect.getsource(_economic_reward_components).casefold()
    assert "strategy_id" not in source
    assert "evaluator" not in source



def test_existing_strategic_coherence_reward_measures_board_traits_not_economic_strategy():
    parameters = inspect.signature(_strategic_coherence_components).parameters
    assert not any("strategy" in name.casefold() for name in parameters)
    source = inspect.getsource(_strategic_coherence_components).casefold()
    assert "strategy_id" not in source
