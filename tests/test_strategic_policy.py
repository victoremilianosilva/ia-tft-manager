"""Regression tests for candidate-aware purchase/sale policy heads."""
import inspect

import pytest
import torch

from policy import TFTPolicy
from semantic_fixtures import semantic_policy_state

ACTION_DIMS = [9, 5, 9, 28, 28, 28]


def _complete_mask_bundle(masks, batch_size, device="cpu"):
    shapes = {
        "type_mask": (9,), "shop_mask": (5,), "bench_source_mask": (9,),
        "board_target_mask": (28,), "board_source_mask": (28,),
        "board_move_target_masks": (28, 28), "bench_move_source_mask": (9,),
        "bench_to_board_target_masks": (9, 28), "item_inventory_mask": (9,),
        "item_component_first_mask": (10,), "item_component_pair_masks": (10, 10),
        "item_target_mask": (37,),
    }
    result = {
        key: torch.zeros((batch_size, *shape), dtype=torch.bool, device=device)
        for key, shape in shapes.items()
    }
    result["type_mask"][:, 6] = True
    result.update(masks)
    return result


def _make_candidate_scorer_prefer_feature(head, hidden_size, feature_index, sign=1.0):
    """Configure a tiny deterministic scorer for controlled candidate-ranking tests."""
    first, second = head[0], head[2]
    with torch.no_grad():
        first.weight.zero_()
        first.bias.zero_()
        second.weight.zero_()
        second.bias.zero_()
        first.weight[0, hidden_size + ACTION_DIMS[0] + feature_index] = 1.0
        second.weight[0, 0] = sign


def _policy_and_semantic(batch_size=2, hidden_size=16):
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=hidden_size)
    obs = torch.zeros(batch_size, 1, dtype=torch.float32)
    semantic = semantic_policy_state(batch_size)
    entities = semantic["numeric"][:, 72:72 + 42 * 45].view(batch_size, 42, 45)
    return policy, obs, semantic, entities



def test_composition_candidate_policy_is_masked_and_strategy_conditioned():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=3)
    hidden = torch.randn(3, policy.recurrent_hidden_size)
    features = torch.randn(3, 4, 16)
    masks = torch.tensor([
        [True, True, False, False],
        [False, True, True, False],
        [True, False, False, False],
    ], dtype=torch.bool)
    strategies = torch.tensor([0, 2, 4], dtype=torch.long)

    sampled = policy._sample_composition_actions(
        hidden, features, masks, strategies, deterministic=False,
        compute_entropy=True,
    )

    assert sampled["actions"].shape == (3,)
    assert masks.gather(1, sampled["actions"].unsqueeze(-1)).all()
    assert torch.allclose(sampled["probabilities"].sum(dim=-1), torch.ones(3))
    assert torch.equal(sampled["probabilities"].masked_select(~masks), torch.zeros(7))
    assert torch.isfinite(sampled["logprobs"]).all()
    assert torch.isfinite(sampled["entropy"]).all()

    objective = sampled["logprobs"].sum() + sampled["entropy"].sum()
    objective.backward()
    assert policy.composition_candidate_encoder[0].weight.grad is not None
    assert policy.composition_candidate_scorer[0].weight.grad is not None


def test_ppo_target_level_policy_masks_unreachable_levels_and_conditions_actions():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=2, hidden_size=16)
    semantic["numeric"][:, 5] = 0.5  # 100 current gold
    semantic["numeric"][:, 6] = 0.6
    semantic["numeric"][:, 7] = 0.4  # 4 current XP
    semantic["numeric"][:, 70] = 1.0
    semantic["numeric"][:, 71] = 0.8
    candidates, candidate_mask = policy._target_level_candidate_features(semantic)

    assert candidates.shape == (2, 10, 16)
    assert candidate_mask.shape == (2, 10)
    assert candidate_mask[:, :5].sum().item() == 0
    assert candidate_mask[:, 5:].all()
    assert candidates[0, 7, 0].item() == pytest.approx(0.8)
    assert candidates[0, 7, 2].item() == pytest.approx(0.8)
    # From level 6 to 8 requires 92 XP; existing 4 XP leaves 88 XP,
    # i.e. 22 native 4-XP purchases at 4 gold each.
    assert candidates[0, 7, 13].item() == pytest.approx(88.0 / 200.0)
    assert candidates[0, 7, 14].item() == pytest.approx(12.0 / 200.0)
    # Level 10 is a valid long-term target even though its projected XP
    # investment exceeds the current reserve.
    assert candidates[0, 9, 13].item() == pytest.approx(224.0 / 200.0)
    assert candidates[0, 9, 14].item() == pytest.approx(-124.0 / 200.0)

    sampled = policy._sample_target_level_actions(
        torch.randn(2, policy.recurrent_hidden_size),
        semantic,
        torch.tensor([0, 3], dtype=torch.long),
        deterministic=False,
        compute_entropy=True,
    )
    assert ((sampled["actions"] >= 6) & (sampled["actions"] <= 10)).all()
    assert torch.allclose(sampled["probabilities"].sum(dim=-1), torch.ones(2))
    assert torch.equal(
        sampled["probabilities"].masked_select(~candidate_mask), torch.zeros(10)
    )
    assert torch.isfinite(sampled["logprobs"]).all()

    masks = _complete_mask_bundle({}, batch_size=2)
    masks["type_mask"][:, 2] = True
    masks["shop_mask"][:] = True
    actions = torch.tensor([[6, 0, 0, 0, 0, 0], [6, 0, 0, 0, 0, 0]], dtype=torch.long)
    recurrent = torch.zeros(2, policy.recurrent_hidden_size)
    with torch.no_grad():
        policy.type_head.weight.zero_()
        policy.type_head.bias.zero_()
        policy.type_head.weight[2, 0] = 1.0
        policy.composition_candidate_encoder[0].weight.zero_()
        policy.composition_candidate_encoder[0].bias.zero_()
        policy.composition_candidate_encoder[0].weight[0, 0] = 1.0
    without_target = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic, recurrent_state=recurrent,
    )[0]
    with_target = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic, recurrent_state=recurrent,
        active_target_levels=torch.tensor([8, 10], dtype=torch.long),
    )[0]
    assert not torch.allclose(without_target, with_target)


def test_target_level_choice_is_replayed_as_a_separate_ppo_decision():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=1, hidden_size=16)
    semantic["numeric"][:, 6] = 0.6
    semantic["numeric"][:, 70] = 1.0
    semantic["numeric"][:, 71] = 0.8
    _, target_level_masks = policy._target_level_candidate_features(semantic)
    decision = policy.evaluate_strategy_actions(
        obs,
        torch.tensor([0], dtype=torch.long),
        torch.ones(1, 5, dtype=torch.bool),
        decision_valid=torch.tensor([True]),
        previous_strategies=torch.tensor([-1], dtype=torch.long),
        composition_plan_versions=torch.tensor([1], dtype=torch.long),
        target_levels=torch.tensor([8], dtype=torch.long),
        composition_plan_identities=["a" * 64],
        semantic_state=semantic,
        recurrent_state=torch.zeros(1, policy.recurrent_hidden_size),
        episode_start=torch.zeros(1, dtype=torch.bool),
        target_level_actions=torch.tensor([8], dtype=torch.long),
        target_level_decision_valid=torch.tensor([True]),
        target_level_masks=target_level_masks,
        active_composition_features=torch.ones(1, 16),
    )
    assert torch.isfinite(decision["logprobs"]).all()
    decision["logprobs"].sum().backward()
    assert policy.composition_candidate_scorer[0].weight.grad is not None


def test_composition_candidate_policy_rejects_rows_without_legal_options():
    policy, _, _, _ = _policy_and_semantic(batch_size=2)
    hidden = torch.randn(2, policy.recurrent_hidden_size)
    features = torch.zeros(2, 3, 16)
    masks = torch.tensor([[True, False, False], [False, False, False]])
    strategies = torch.tensor([0, 1], dtype=torch.long)

    with pytest.raises(ValueError, match="at least one legal candidate"):
        policy._sample_composition_actions(hidden, features, masks, strategies)


def test_candidate_features_are_aligned_with_bench_and_shop_slots():
    policy, obs, semantic, entities = _policy_and_semantic()
    entities[:, 28:37, 0] = 1.0
    entities[:, 28:37, 2] = 1.0
    entities[:, 28:37, 1] = 1.0
    entities[:, 28:37, 4] = 1.0
    entities[:, 28:37, 39] = 0.1
    entities[:, 28:37, 40] = 0.2
    entities[:, 28:37, 43] = 0.3
    entities[:, 37:42, 0] = 2.0
    entities[:, 37:42, 2] = 2.0
    entities[:, 37:42, 1] = 2.0
    entities[:, 37:42, 39] = 0.4
    entities[:, 37:42, 40] = 0.5
    entities[:, 37:42, 43] = 0.6

    bench, shop = policy._candidate_features(obs, semantic_state=semantic)

    assert bench.shape == (2, 9, 6)
    assert shop.shape == (2, 5, 6)
    torch.testing.assert_close(bench[0, 0], torch.tensor([1.0, 1.0, 1.0, 0.1, 0.2, 0.3]))
    torch.testing.assert_close(shop[0, 0], torch.tensor([2.0, 2.0, 2.0, 0.4, 0.5, 0.6]))


def test_purchase_head_can_rank_the_best_offer_by_slot_local_fit():
    hidden_size = 16
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=hidden_size)
    _make_candidate_scorer_prefer_feature(policy.shop_head, hidden_size, feature_index=0)

    context = torch.zeros(1, hidden_size + ACTION_DIMS[0])
    candidates = torch.zeros(1, 5, 6)
    candidates[0, :, 0] = torch.tensor([0.1, 0.9, 0.2, 0.4, 0.3])

    logits = policy._candidate_logits(policy.shop_head, context, candidates)

    assert int(logits.argmax(dim=-1).item()) == 1
    assert logits[0, 1] > logits[0, 0]


def test_purchase_head_can_rank_high_priority_composition_units():
    hidden_size = 16
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=hidden_size)
    _make_candidate_scorer_prefer_feature(policy.shop_head, hidden_size, feature_index=3)

    context = torch.zeros(1, hidden_size + ACTION_DIMS[0])
    candidates = torch.zeros(1, 5, 6)
    candidates[0, :, 3] = torch.tensor([0.1, 0.9, 0.2, 0.4, 0.3])
    logits = policy._candidate_logits(policy.shop_head, context, candidates)

    assert int(logits.argmax(dim=-1).item()) == 1


def test_sell_head_can_protect_high_priority_composition_units():
    hidden_size = 16
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=hidden_size)
    _make_candidate_scorer_prefer_feature(policy.sell_head, hidden_size, feature_index=3, sign=-1.0)

    context = torch.zeros(1, hidden_size + ACTION_DIMS[0])
    candidates = torch.zeros(1, 9, 6)
    candidates[0, :, 3] = torch.tensor([0.9, 0.1, 0.8, 0.2, 0.7, 0.3, 0.6, 0.4, 0.5])
    logits = policy._candidate_logits(policy.sell_head, context, candidates)
    valid_candidates = torch.tensor([[True, True, True, False, False, False, False, False, False]])
    logits = policy._mask_logits(logits, valid_candidates)

    assert int(logits.argmax(dim=-1).item()) == 1


def test_sale_head_can_prefer_the_least_compatible_unit():
    hidden_size = 16
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=hidden_size)
    _make_candidate_scorer_prefer_feature(policy.sell_head, hidden_size, feature_index=0, sign=-1.0)

    context = torch.zeros(1, hidden_size + ACTION_DIMS[0])
    candidates = torch.zeros(1, 9, 6)
    candidates[0, :, 0] = torch.tensor([0.9, 0.1, 0.8, 0.2, 0.7, 0.3, 0.6, 0.4, 0.5])
    logits = policy._candidate_logits(policy.sell_head, context, candidates)
    valid_candidates = torch.tensor([[True, True, True, False, False, False, False, False, False]])
    logits = policy._mask_logits(logits, valid_candidates)

    assert int(logits.argmax(dim=-1).item()) == 1
    assert logits[0, 1] > logits[0, 0]


def test_sale_head_can_rank_unit_intent_and_lineup_target():
    hidden_size = 16
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=hidden_size)
    first, second = policy.sell_head[0], policy.sell_head[2]
    with torch.no_grad():
        first.weight.zero_()
        first.bias.zero_()
        second.weight.zero_()
        second.bias.zero_()
        first.weight[0, hidden_size + ACTION_DIMS[0] + 4] = 1.0
        first.weight[1, hidden_size + ACTION_DIMS[0] + 5] = 1.0
        second.weight[0, 0] = -1.0
        second.weight[0, 1] = -1.0

    context = torch.zeros(1, hidden_size + ACTION_DIMS[0])
    candidates = torch.zeros(1, 9, 6)
    candidates[0, 0, 4:6] = torch.tensor([1.0, 0.9])
    candidates[0, 1, 4:6] = torch.tensor([0.0, 0.1])
    candidates[0, 2, 4:6] = torch.tensor([0.0, 0.2])

    logits = policy._candidate_logits(policy.sell_head, context, candidates)
    valid_candidates = torch.tensor([[True, True, True, False, False, False, False, False, False]])
    logits = policy._mask_logits(logits, valid_candidates)

    assert int(logits.argmax(dim=-1).item()) == 1


def test_policy_forward_consumes_native_candidate_features():
    policy, obs, semantic, entities = _policy_and_semantic(batch_size=2, hidden_size=32)
    entities[:, 37:42, 0] = 1.0
    masks = _complete_mask_bundle({
        "type_mask": torch.tensor([[True, False, False, False, False, False, False, False, False]] * 2),
        "shop_mask": torch.ones(2, 5, dtype=torch.bool),
        "bench_source_mask": torch.ones(2, 9, dtype=torch.bool),
        "board_target_mask": torch.ones(2, 28, dtype=torch.bool),
        "board_source_mask": torch.ones(2, 28, dtype=torch.bool),
        "board_move_target_masks": torch.ones(2, 28, 28, dtype=torch.bool),
        "bench_move_source_mask": torch.ones(2, 9, dtype=torch.bool),
        "bench_to_board_target_masks": torch.ones(2, 9, 28, dtype=torch.bool),
    }, obs.shape[0])

    actions, logprob, entropy, value, diagnostics = policy.get_action_and_value_with_diagnostics(
        obs, masks=masks, deterministic=True, semantic_state=semantic
    )

    assert actions.shape == (2, 6)
    assert torch.isfinite(logprob).all()
    assert torch.isfinite(entropy).all()
    assert torch.isfinite(value).all()
    assert all(any(item["head"] == "shop_slot" for item in row) for row in diagnostics)



def test_active_strategy_changes_action_distribution_without_changing_legality():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=1, hidden_size=16)
    masks = _complete_mask_bundle({}, batch_size=1)
    masks["type_mask"][:] = False
    masks["type_mask"][:, :2] = True
    masks["shop_mask"][:] = True
    with torch.no_grad():
        policy.strategy_head.weight.zero_()
        policy.strategy_head.weight[0, 0] = 2.0
        policy.strategy_head.weight[1, 0] = -2.0
        policy.type_head.weight.zero_()
        policy.type_head.bias.zero_()
        policy.type_head.weight[0, 0] = 1.0

    def distribution(strategy):
        result = policy.get_action_and_value_with_diagnostics(
            obs, masks=masks, deterministic=True, semantic_state=semantic,
            active_strategies=torch.tensor([strategy], dtype=torch.long),
        )
        type_record = next(item for item in result[4][0] if item["head"] == "type")
        return torch.tensor(type_record["probabilities"]), type_record["mask"]

    first, first_mask = distribution(0)
    second, second_mask = distribution(1)
    assert not torch.allclose(first, second)
    assert first_mask == second_mask == [True, True, False, False, False, False, False, False, False]
    assert torch.equal(first[2:], torch.zeros(7))
    assert torch.equal(second[2:], torch.zeros(7))


def test_precomputed_recurrent_features_match_standard_action_inference():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=2, hidden_size=16)
    masks = _complete_mask_bundle({}, batch_size=2)
    recurrent = torch.randn(2, policy.recurrent_hidden_size)
    episode_start = torch.tensor([True, False])
    strategies = torch.tensor([0, 3], dtype=torch.long)
    with torch.no_grad():
        encoded = policy.encode(obs, semantic_state=semantic)
        recurrent_input = recurrent * (~episode_start).to(encoded.dtype).unsqueeze(-1)
        features = policy.recurrent_cell(encoded, recurrent_input)
        standard = policy._get_action_and_value_impl(
            obs, masks=masks, semantic_state=semantic, deterministic=True,
            recurrent_state=recurrent, episode_start=episode_start,
            active_strategies=strategies, return_recurrent_state=True,
        )
        cached = policy._get_action_and_value_impl(
            obs, masks=masks, semantic_state=semantic, deterministic=True,
            recurrent_state=recurrent, episode_start=episode_start,
            active_strategies=strategies, recurrent_features=features,
            return_recurrent_state=True,
        )
    for left, right in zip(standard[:4], cached[:4]):
        torch.testing.assert_close(left, right)
    torch.testing.assert_close(standard[-1], cached[-1])


def test_evaluate_actions_replays_the_exact_active_strategy_context():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=1, hidden_size=16)
    masks = _complete_mask_bundle({}, batch_size=1)
    masks["type_mask"][:] = True
    actions = torch.tensor([[6, 0, 0, 0, 0, 0]], dtype=torch.long)
    recurrent = torch.zeros(1, policy.recurrent_hidden_size)
    with torch.no_grad():
        policy.strategy_head.weight.zero_()
        policy.strategy_head.weight[0, 0] = 2.0
        policy.strategy_head.weight[1, 0] = -2.0
        policy.type_head.weight.zero_()
        policy.type_head.bias.zero_()
        policy.type_head.weight[0, 0] = 1.0

    first = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic, recurrent_state=recurrent,
        active_strategies=torch.tensor([0], dtype=torch.long),
    )[0]
    second = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic, recurrent_state=recurrent,
        active_strategies=torch.tensor([1], dtype=torch.long),
    )[0]
    assert not torch.allclose(first, second)


def test_target_level_changes_xp_action_probability_without_forcing_it():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=1, hidden_size=16)
    target_column = torch.nonzero(
        policy._semantic_numeric_keep_indices == 71, as_tuple=False
    ).item()
    with torch.no_grad():
        policy.semantic_encoder[0].weight.zero_()
        policy.semantic_encoder[0].bias.zero_()
        policy.semantic_encoder[0].weight[0, target_column] = 1.0
        policy.semantic_encoder[2].weight.zero_()
        policy.semantic_encoder[2].bias.zero_()
        policy.semantic_encoder[2].weight[0, 0] = 1.0
        policy.fusion[0].weight.zero_()
        policy.fusion[0].bias.zero_()
        policy.fusion[2].weight.zero_()
        policy.fusion[2].bias.zero_()

    target_semantic = dict(semantic)
    target_semantic["numeric"] = semantic["numeric"].clone()
    target_semantic["numeric"][:, 70] = 1.0
    target_semantic["numeric"][:, 71] = 0.8
    first = policy.encode(obs, semantic_state=semantic)
    second = policy.encode(obs, semantic_state=target_semantic)
    assert not torch.allclose(first, second)

    masks = _complete_mask_bundle({}, batch_size=1)
    masks["type_mask"][:] = False
    masks["type_mask"][:, :3] = True
    masks["shop_mask"][:] = True
    with torch.no_grad():
        policy.type_head.weight.zero_()
        policy.type_head.bias.zero_()
        policy.type_head.weight[0, 0] = 1.0
        policy.type_head.weight[2, 0] = 1.0

    def action_type_probabilities(state, features):
        result = policy._get_action_and_value_impl(
            obs, masks=masks, semantic_state=state, deterministic=True,
            recurrent_features=features, collect_diagnostics=True,
        )
        record = next(item for item in result[4][0] if item["head"] == "type")
        return torch.tensor(record["probabilities"])

    first_distribution = action_type_probabilities(semantic, first)
    second_distribution = action_type_probabilities(target_semantic, second)
    # BUY_XP is action type 2. A different target level changes its probability
    # but the policy remains free to choose any currently legal action type.
    assert not torch.allclose(first_distribution, second_distribution)
    assert not torch.allclose(first_distribution[2], second_distribution[2])


def test_unknown_active_strategy_keeps_action_features_neutral():
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=16)
    recurrent = torch.randn(3, policy.recurrent_hidden_size)
    conditioned = policy._condition_action_features(
        recurrent, torch.full((3,), -1, dtype=torch.long)
    )
    torch.testing.assert_close(conditioned, recurrent)


def test_persistent_composition_context_conditions_concrete_action_policy():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=1, hidden_size=16)
    masks = _complete_mask_bundle({}, batch_size=1)
    masks["type_mask"][:] = True
    actions = torch.tensor([[6, 0, 0, 0, 0, 0]], dtype=torch.long)
    recurrent = torch.zeros(1, policy.recurrent_hidden_size)
    composition_context = torch.zeros(1, 16)
    composition_context[0, 0] = 1.0

    with torch.no_grad():
        policy.type_head.weight.zero_()
        policy.type_head.bias.zero_()
        policy.type_head.weight[0, 0] = 1.0
        policy.composition_candidate_encoder[0].weight.zero_()
        policy.composition_candidate_encoder[0].bias.zero_()
        policy.composition_candidate_encoder[0].weight[0, 0] = 1.0

    without_plan = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic, recurrent_state=recurrent,
    )[0]
    with_plan = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic, recurrent_state=recurrent,
        active_composition_features=composition_context,
    )[0]
    assert not torch.allclose(without_plan, with_plan)

    conditioned = policy._condition_action_features(
        recurrent, torch.full((1,), -1, dtype=torch.long), composition_context
    )
    assert not torch.allclose(conditioned, recurrent)


def test_ppo_strategy_head_is_agent_owned_masked_and_deterministic():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=2, hidden_size=16)
    masks = _complete_mask_bundle({}, batch_size=2)
    recurrent = torch.zeros(2, policy.recurrent_hidden_size)
    episode_start = torch.tensor([True, False])

    first = policy.get_action_and_value(
        obs, masks=masks, deterministic=True, semantic_state=semantic,
        recurrent_state=recurrent, episode_start=episode_start,
        return_strategy_decision=True,
    )
    second = policy.get_action_and_value(
        obs, masks=masks, deterministic=True, semantic_state=semantic,
        recurrent_state=recurrent, episode_start=episode_start,
        return_strategy_decision=True,
    )
    strategy = first[4]
    assert strategy["actions"].shape == (2,)
    assert strategy["logprobs"].shape == (2,)
    assert strategy["masks"].shape == (2, 5)
    assert strategy["masks"].all()
    assert ((strategy["actions"] >= 0) & (strategy["actions"] < 5)).all()
    torch.testing.assert_close(strategy["actions"], second[4]["actions"])
    torch.testing.assert_close(strategy["logprobs"], second[4]["logprobs"])

    # Evaluator output is deliberately not an input to this policy API. Changing
    # an external recommendation cannot alter the PPO-owned distribution.
    evaluator_output = {"recommended_strategy": "STABILIZE_BOARD"}
    assert "evaluator_output" not in inspect.signature(policy.get_action_and_value).parameters
    assert "evaluator_output" not in inspect.signature(policy.evaluate_strategy_actions).parameters
    before = policy.get_action_and_value(
        obs, masks=masks, deterministic=True, semantic_state=semantic,
        recurrent_state=recurrent, episode_start=episode_start,
        return_strategy_decision=True,
    )[4]["actions"]
    evaluator_output["recommended_strategy"] = "PRESERVE_LOSS_STREAK"
    after = policy.get_action_and_value(
        obs, masks=masks, deterministic=True, semantic_state=semantic,
        recurrent_state=recurrent, episode_start=episode_start,
        return_strategy_decision=True,
    )[4]["actions"]
    torch.testing.assert_close(before, after)


def test_strategic_policy_replays_recurrent_bptt_and_masks_sparse_rows():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=2, hidden_size=16)
    time_steps, agents = 3, 2
    sequence_obs = obs.unsqueeze(0).expand(time_steps, -1, -1).contiguous()
    sequence_semantic = {
        "contract_id": semantic["contract_id"],
        "numeric": semantic["numeric"].unsqueeze(0).expand(time_steps, -1, -1).contiguous(),
        "champion_ids": semantic["champion_ids"].unsqueeze(0).expand(time_steps, -1, -1).contiguous(),
        "items": {
            name: value.unsqueeze(0).expand(time_steps, *value.shape).contiguous()
            for name, value in semantic["items"].items()
        },
    }
    decision_valid = torch.tensor(
        [[True, False], [True, True], [False, True]], dtype=torch.bool
    )
    actions = torch.tensor([[0, -1], [1, 2], [-1, 4]], dtype=torch.long)
    masks = torch.ones(time_steps, agents, 5, dtype=torch.bool)
    masks[~decision_valid] = False
    recurrent_state = torch.zeros(agents, policy.recurrent_hidden_size)
    episode_start = torch.tensor(
        [[True, True], [False, False], [False, False]], dtype=torch.bool
    )
    strategy_context = torch.tensor(
        [[[0.0, 0.0], [0.0, 0.1]],
         [[0.25, 0.2], [0.5, -0.1]],
         [[0.75, -0.2], [1.0, 0.3]]],
        dtype=torch.float32,
    )
    flat_masks = _complete_mask_bundle({}, batch_size=time_steps * agents)
    sequence_masks = {
        name: value.reshape(time_steps, agents, *value.shape[1:])
        for name, value in flat_masks.items()
    }
    action_rows = torch.zeros(time_steps, agents, 6, dtype=torch.long)
    action_rows[..., 0] = 6
    action_evaluation = policy.evaluate_actions(
        sequence_obs, action_rows, sequence_masks,
        semantic_state=sequence_semantic,
        recurrent_state=recurrent_state,
        episode_start=episode_start,
        return_recurrent_state=True,
        return_recurrent_features=True,
    )
    cached_features = action_evaluation[4]
    strategic_head_rows = []
    head_hook = policy.strategy_head.register_forward_pre_hook(
        lambda _module, inputs: strategic_head_rows.append(inputs[0].shape[0])
    )
    evaluated = policy.evaluate_strategy_actions(
        sequence_obs, actions, masks,
        decision_valid=decision_valid,
        previous_strategies=torch.full((time_steps, agents), -1, dtype=torch.long),
        composition_plan_versions=torch.full((time_steps, agents), -1, dtype=torch.long),
        target_levels=torch.full((time_steps, agents), -1, dtype=torch.long),
        composition_plan_identities=[[None] * agents for _ in range(time_steps)],
        semantic_state=sequence_semantic,
        recurrent_state=recurrent_state,
        episode_start=episode_start,
        recurrent_features=cached_features,
        strategy_context=strategy_context,
    )
    direct_evaluation = policy.evaluate_strategy_actions(
        sequence_obs, actions, masks,
        decision_valid=decision_valid,
        previous_strategies=torch.full((time_steps, agents), -1, dtype=torch.long),
        composition_plan_versions=torch.full((time_steps, agents), -1, dtype=torch.long),
        target_levels=torch.full((time_steps, agents), -1, dtype=torch.long),
        composition_plan_identities=[[None] * agents for _ in range(time_steps)],
        semantic_state=sequence_semantic,
        recurrent_state=recurrent_state,
        episode_start=episode_start,
        strategy_context=strategy_context,
    )
    head_hook.remove()
    expected_decision_rows = int(decision_valid.sum().item())
    assert strategic_head_rows == [expected_decision_rows, expected_decision_rows]
    torch.testing.assert_close(evaluated["logprobs"], direct_evaluation["logprobs"])
    torch.testing.assert_close(evaluated["entropy"], direct_evaluation["entropy"])
    assert evaluated["logprobs"].shape == (time_steps, agents)
    assert evaluated["entropy"].shape == (time_steps, agents)
    invalid_logprobs = evaluated["logprobs"][~decision_valid]
    assert torch.equal(invalid_logprobs, torch.zeros_like(invalid_logprobs))
    assert invalid_logprobs.numel() == int((~decision_valid).sum())
    loss = -evaluated["logprobs"][decision_valid].mean()
    loss.backward()
    assert policy.strategy_head.weight.grad is not None
    assert torch.isfinite(policy.strategy_head.weight.grad).all()
    assert policy.strategy_head.weight.grad.abs().sum() > 0
    assert policy.recurrent_cell.weight_hh.grad is not None
    assert torch.isfinite(policy.recurrent_cell.weight_hh.grad).all()
    assert policy.recurrent_cell.weight_hh.grad.abs().sum() > 0


def test_action_only_policy_and_adam_migrate_without_resetting_existing_state():
    import copy
    from policy import migrate_optimizer_state_dict, migrate_policy_state_dict

    policy, _, _, _ = _policy_and_semantic(batch_size=1, hidden_size=16)
    current = policy.state_dict()
    legacy = {
        name: value.detach().clone()
        for name, value in current.items()
        if not name.startswith("strategy_head.")
    }
    migrated = migrate_policy_state_dict(legacy, current)
    assert set(migrated) == set(current)
    for name, value in legacy.items():
        torch.testing.assert_close(migrated[name], value)
    for name in ("strategy_head.weight", "strategy_head.bias"):
        torch.testing.assert_close(migrated[name], current[name])

    legacy_parameters = [
        parameter for name, parameter in policy.named_parameters()
        if not name.startswith("strategy_head.")
    ]
    optimizer = torch.optim.Adam(legacy_parameters, lr=3e-4)
    sum(parameter.square().sum() for parameter in legacy_parameters).backward()
    optimizer.step()
    legacy_optimizer = copy.deepcopy(optimizer.state_dict())
    legacy_ids = list(legacy_optimizer["param_groups"][0]["params"])
    legacy_state = copy.deepcopy(legacy_optimizer["state"])

    restored = migrate_optimizer_state_dict(legacy_optimizer, policy)
    restored_ids = restored["param_groups"][0]["params"]
    assert len(restored_ids) == len(list(policy.parameters()))
    for identifier in legacy_ids:
        for state_name, old_value in legacy_state[identifier].items():
            new_value = restored["state"][identifier][state_name]
            if isinstance(old_value, torch.Tensor):
                torch.testing.assert_close(new_value, old_value)
            else:
                assert new_value == old_value
    new_ids = restored_ids[-2:]
    assert all(restored["state"][identifier] == {} for identifier in new_ids)

    # A true action-only checkpoint predates both hierarchical heads. Its
    # optimizer IDs must still map to the complete legacy parameter prefix.
    action_only_parameters = [
        parameter for name, parameter in policy.named_parameters()
        if not name.startswith((
            "strategy_head.",
            "composition_candidate_encoder.",
            "composition_candidate_scorer.",
        ))
    ]
    action_only_optimizer = torch.optim.Adam(action_only_parameters, lr=3e-4)
    sum(parameter.square().sum() for parameter in action_only_parameters).backward()
    action_only_optimizer.step()
    action_only_state = copy.deepcopy(action_only_optimizer.state_dict())
    action_only_restored = migrate_optimizer_state_dict(action_only_state, policy)
    action_only_ids = action_only_restored["param_groups"][0]["params"]
    assert len(action_only_ids) == len(list(policy.parameters()))
    new_head_ids = action_only_ids[-8:]
    assert all(action_only_restored["state"][identifier] == {} for identifier in new_head_ids)


def test_strategic_policy_supports_stochastic_training_sampling():
    policy, _, _, _ = _policy_and_semantic(batch_size=1, hidden_size=16)
    with torch.no_grad():
        policy.strategy_head.weight.zero_()
        policy.strategy_head.bias.zero_()
    recurrent_features = torch.zeros(512, policy.recurrent_hidden_size)
    torch.manual_seed(9917)
    sampled = policy._sample_strategy_actions(
        recurrent_features, deterministic=False
    )
    assert sampled["actions"].shape == (512,)
    assert sampled["masks"].all()
    assert set(sampled["actions"].tolist()) == {0, 1, 2, 3, 4}
    assert torch.isfinite(sampled["logprobs"]).all()
    deterministic = policy._sample_strategy_actions(
        recurrent_features, deterministic=True
    )
    assert torch.equal(deterministic["actions"], torch.zeros(512, dtype=torch.long))



def test_native_and_python_ppo_strategy_catalogs_match_exactly():
    from cpp_lobby_env import PPO_STRATEGY_CHOICES, PPO_STRATEGY_CONTRACT_ID
    from hierarchical_rollout_contract import (
        STRATEGY_CHOICES,
        STRATEGY_NATIVE_CONTRACT_ID,
    )

    assert PPO_STRATEGY_CONTRACT_ID == STRATEGY_NATIVE_CONTRACT_ID
    assert tuple(PPO_STRATEGY_CHOICES) == tuple(STRATEGY_CHOICES)



def test_strategic_policy_respects_restricted_masks_and_fails_closed_on_empty_masks():
    policy, _, _, _ = _policy_and_semantic(batch_size=1, hidden_size=16)
    features = torch.zeros(4, policy.recurrent_hidden_size)
    allowed = torch.zeros(4, 5, dtype=torch.bool)
    allowed[:, 2] = True
    selected = policy._sample_strategy_actions(
        features, deterministic=False, strategy_mask=allowed
    )
    assert torch.equal(selected["actions"], torch.full((4,), 2, dtype=torch.long))

    try:
        policy._sample_strategy_actions(
            features, deterministic=False, strategy_mask=torch.zeros_like(allowed)
        )
    except ValueError as error:
        assert "Máscara sem opções válidas" in str(error)
    else:
        raise AssertionError("An empty strategic mask must fail closed.")


def test_strategy_head_receives_active_age_and_recent_outcome_context():
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=16)
    recurrent = torch.ones(2, 16)
    previous = torch.tensor([-1, 3], dtype=torch.long)
    neutral = policy._strategy_features(recurrent, previous)
    context = torch.tensor([[1.0, 0.0], [0.25, -0.5]], dtype=torch.float32)
    conditioned = policy._strategy_features(recurrent, previous, context)

    assert conditioned.shape == neutral.shape
    assert not torch.equal(conditioned, neutral)
    assert not torch.equal(conditioned[0], conditioned[1])
    with torch.no_grad():
        sampled = policy._sample_strategy_actions(
            recurrent, previous_strategies=previous, strategy_context=context,
            deterministic=True,
        )
    assert sampled["actions"].shape == (2,)
    assert sampled["logprobs"].shape == (2,)


def test_strategy_head_is_not_invoked_when_no_boundary_rows_exist():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=2, hidden_size=16)
    called = []
    hook = policy.strategy_head.register_forward_hook(
        lambda *_args: called.append(True)
    )
    result = policy.evaluate_strategy_actions(
        obs,
        torch.full((2,), -1, dtype=torch.long),
        torch.zeros(2, 5, dtype=torch.bool),
        decision_valid=torch.zeros(2, dtype=torch.bool),
        previous_strategies=torch.full((2,), 1, dtype=torch.long),
        composition_plan_versions=torch.full((2,), -1, dtype=torch.long),
        target_levels=torch.full((2,), -1, dtype=torch.long),
        composition_plan_identities=[None, None],
        semantic_state=semantic,
        recurrent_state=torch.zeros(2, policy.recurrent_hidden_size),
        episode_start=torch.zeros(2, dtype=torch.bool),
        strategy_context=torch.zeros(2, 2),
    )
    hook.remove()
    assert called == []
    assert torch.equal(result["logprobs"], torch.zeros(2))
    assert torch.equal(result["entropy"], torch.zeros(2))


def test_preserving_with_high_value_shop_opportunity_learns_from_later_loss_without_pass_penalty():
    # A concrete shop candidate with strong composition priority is visible to
    # the policy at the preserve decision. Merely seeing it must not fabricate
    # an immediate PASS penalty; the later combat outcome supplies the signal.
    policy, obs, semantic, entities = _policy_and_semantic(batch_size=1, hidden_size=16)
    shop_entity = entities[:, 37, :]
    shop_entity[:, 0] = 2.0
    shop_entity[:, 1] = 2.0
    shop_entity[:, 2] = 2.0
    shop_entity[:, 39] = 0.95
    _, shop_candidates = policy._candidate_features(obs, semantic_state=semantic)

    assert shop_candidates.shape == (1, 5, 6)
    assert float(shop_candidates[0, 0, 3]) == pytest.approx(0.95)

    from rollout import RolloutBuffer

    rollout = RolloutBuffer(num_steps=2, num_envs=8, obs_dim=1, action_dim=1, device="cpu")
    rollout.ptr = 2
    rollout.rewards.zero_()
    rollout.rewards[1, 0] = -0.05  # later combat-owned loss
    rollout.dones.zero_()
    rollout.dones[1, 0] = 1.0
    rollout.values.zero_()
    rollout.trajectory_valid[:2, 0] = True
    rollout.optimization_valid[:2, 0] = True
    rollout.strategy_decision_valid[0, 0] = True
    rollout._strategy_source_indices[(0, 0)] = (0, 0)
    rollout._has_strategic_decisions = True

    assert float(rollout.rewards[0, 0]) == 0.0
    rollout.compute_returns_and_advantages(
        torch.zeros(8), torch.ones(8), gamma=0.99, gae_lambda=0.95,
        next_state_valid=torch.ones(8, dtype=torch.bool),
    )

    assert float(rollout.strategy_returns[0, 0]) == pytest.approx(-0.99 * 0.05)
    assert float(rollout.returns[0, 0]) < 0.0



def test_strategy_sampling_returns_masked_decision_logits_and_probabilities():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=2, hidden_size=16)
    recurrent = torch.randn(2, policy.recurrent_hidden_size)
    previous = torch.tensor([0, 2], dtype=torch.long)
    context = torch.tensor([[0.5, 0.2], [1.0, -0.3]], dtype=torch.float32)
    mask = torch.tensor([
        [True, True, False, False, False],
        [False, True, True, True, False],
    ], dtype=torch.bool)

    result = policy._sample_strategy_actions(
        recurrent, deterministic=True, strategy_mask=mask,
        previous_strategies=previous, strategy_context=context,
        compute_entropy=False,
    )

    assert result["logits"].shape == (2, 5)
    assert result["probabilities"].shape == result["logits"].shape
    assert torch.isfinite(result["logits"]).all()
    assert torch.isfinite(result["probabilities"]).all()
    torch.testing.assert_close(
        result["probabilities"].sum(dim=-1), torch.ones(2)
    )
    assert torch.equal(result["probabilities"][~mask], torch.zeros_like(result["probabilities"][~mask]))
    assert mask.gather(1, result["actions"].unsqueeze(-1)).all()
    selected_probability = result["probabilities"].gather(1, result["actions"].unsqueeze(-1)).squeeze(-1)
    torch.testing.assert_close(result["logprobs"], selected_probability.log())



def test_strategy_head_receives_current_economy_recurrent_memory_and_future_target_level():
    policy, obs, semantic, _ = _policy_and_semantic(batch_size=1, hidden_size=16)
    masks = _complete_mask_bundle({}, batch_size=1)
    recurrent = torch.zeros(1, policy.recurrent_hidden_size)
    strategy_inputs = []
    hook = policy.strategy_head.register_forward_pre_hook(
        lambda _module, inputs: strategy_inputs.append(inputs[0].detach().clone())
    )

    def state_with(gold, target_level):
        state = {
            key: value.clone() if isinstance(value, torch.Tensor) else value
            for key, value in semantic.items()
        }
        state["numeric"][:, 5] = gold  # current gold
        state["numeric"][:, 70] = 1.0  # future target-level plan available
        state["numeric"][:, 71] = target_level  # selected target level
        return state

    current = state_with(0.25, 0.6)
    changed_economy = state_with(0.75, 0.6)
    changed_projection = state_with(0.25, 0.9)
    changed_memory = torch.ones_like(recurrent)

    with torch.no_grad():
        for state, memory in (
            (current, recurrent),
            (changed_economy, recurrent),
            (changed_projection, recurrent),
            (current, changed_memory),
        ):
            policy.get_action_and_value(
                obs, masks=masks, deterministic=True, semantic_state=state,
                recurrent_state=memory, episode_start=torch.tensor([False]),
                return_strategy_decision=True,
            )
    hook.remove()

    assert len(strategy_inputs) == 4
    assert not torch.allclose(strategy_inputs[0], strategy_inputs[1])
    assert not torch.allclose(strategy_inputs[0], strategy_inputs[2])
    assert not torch.allclose(strategy_inputs[0], strategy_inputs[3])
