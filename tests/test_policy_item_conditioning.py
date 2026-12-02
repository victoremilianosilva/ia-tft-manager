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


def _policy_with_native_item_state():
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=64)
    obs = torch.zeros(1, 1, dtype=torch.float32)
    semantic = semantic_policy_state(1)
    return policy, obs, semantic


def test_native_item_state_exposes_components_inventory_recipes_and_all_targets():
    policy, obs, semantic = _policy_with_native_item_state()
    item_state = semantic["items"]
    entities = semantic["numeric"][:, 70:70 + 42 * 45].view(1, 42, 45)

    item_state["components"][0, 0] = 0.5
    item_state["anvil_options"][0, 0, 0] = 0.3
    item_state["inventory"][0, 0, 0] = 0.75
    item_state["recipes"][0, 4, 2] = 0.6
    entities[0, 28, 12 + 5] = 1.0
    item_state["inventory_target_fit"][0, 2, 4] = 0.7
    item_state["recipe_target_fit"][0, 5, 6] = 0.8

    (
        components, inventory, recipes, targets,
        inventory_target_fit, recipe_target_fit, anvil_options, pending_anvil, anvil_kind_features,
    ) = policy._item_state_features(obs, semantic_state=semantic)

    assert components.shape == (1, 10)
    assert inventory.shape == (1, 9, 17)
    assert recipes.shape == (1, 100, 17)
    assert targets.shape == (1, 37, 17)
    assert inventory_target_fit.shape == (1, 9, 37)
    assert recipe_target_fit.shape == (1, 100, 37)
    assert anvil_options.shape == (1, 9, 11)
    assert anvil_kind_features.shape == (1, 2)
    assert components[0, 0].item() == 0.5
    assert inventory[0, 0, 0].item() == 0.75
    assert torch.isclose(recipes[0, 4, 2], torch.tensor(0.6), atol=1e-6)
    assert targets[0, 28, 5].item() == 1.0
    assert torch.isclose(inventory_target_fit[0, 2, 4], torch.tensor(0.7), atol=1e-6)
    assert torch.isclose(recipe_target_fit[0, 5, 6], torch.tensor(0.8), atol=1e-6)
    assert torch.isclose(anvil_options[0, 0, 0], torch.tensor(0.3), atol=1e-6)
    assert pending_anvil.tolist() == [False]
    assert policy.encode(obs, semantic_state=semantic).shape == (1, 64)


def test_item_target_scorer_uses_each_candidates_role_and_position_features():
    policy, _, _ = _policy_with_native_item_state()
    conditioned = torch.zeros(1, 64 + ACTION_DIMS[0])
    target_context = torch.zeros(1, 20)
    item_features = torch.zeros(1, 17)
    target_features = torch.zeros(1, 37, 17)

    first = policy.item_target_candidate_head[0]
    last = policy.item_target_candidate_head[-1]
    with torch.no_grad():
        policy.item_target_head.weight.zero_()
        policy.item_target_head.bias.zero_()
        first.weight.zero_()
        first.bias.zero_()
        target_feature_start = conditioned.shape[-1] + target_context.shape[-1] + item_features.shape[-1]
        first.weight[0, target_feature_start + 1] = 0.2
        first.weight[0, target_feature_start + 5] = 1.0
        last.weight.zero_()
        last.bias.zero_()
        last.weight[0, 0] = 1.0
        target_features[0, 0, 1] = 1.0
        target_features[0, 0, 5] = 0.1
        target_features[0, 1, 2] = 1.0
        target_features[0, 1, 5] = 0.9

    logits = policy._item_target_logits(
        conditioned, target_context, item_features, target_features,
        torch.zeros(1, 37), torch.tensor([False]),
    )
    assert logits[0, 1] > logits[0, 0]


def test_target_scorer_uses_exact_item_to_unit_compatibility():
    policy, _, _ = _policy_with_native_item_state()
    conditioned = torch.zeros(1, 64 + ACTION_DIMS[0])
    target_context = torch.zeros(1, 20)
    item_features = torch.zeros(1, 17)
    target_features = torch.zeros(1, 37, 17)
    compatibility = torch.zeros(1, 37)
    compatibility[0, 3] = 0.2
    compatibility[0, 4] = 0.9
    first = policy.item_target_candidate_head[0]
    last = policy.item_target_candidate_head[-1]
    with torch.no_grad():
        policy.item_target_head.weight.zero_()
        policy.item_target_head.bias.zero_()
        first.weight.zero_()
        first.bias.zero_()
        first.weight[0, -1] = 1.0
        last.weight.zero_()
        last.bias.zero_()
        last.weight[0, 0] = 1.0

    logits = policy._item_target_logits(
        conditioned, target_context, item_features, target_features,
        compatibility, torch.tensor([False]),
    )
    assert logits[0, 4] > logits[0, 3]


def test_inventory_candidate_scorer_uses_item_semantics():
    policy, _, _ = _policy_with_native_item_state()
    conditioned = torch.zeros(1, 64 + ACTION_DIMS[0])
    inventory_features = torch.zeros(1, 9, 17)
    inventory_features[0, 0, 0] = 0.1
    inventory_features[0, 1, 0] = 0.9
    first = policy.item_inventory_candidate_head[0]
    last = policy.item_inventory_candidate_head[-1]
    with torch.no_grad():
        policy.item_inventory_head.weight.zero_()
        policy.item_inventory_head.bias.zero_()
        first.weight.zero_()
        first.bias.zero_()
        first.weight[0, -19] = 1.0
        last.weight.zero_()
        last.bias.zero_()
        last.weight[0, 0] = 1.0

    logits = policy._item_inventory_logits(
        conditioned, inventory_features, torch.zeros(1, 9, 37),
        torch.zeros(1, 9, 11), torch.tensor([False]), torch.zeros(1, 2)
    )
    assert logits[0, 1] > logits[0, 0]


def test_inventory_choice_uses_best_available_item_target_fit():
    policy, _, _ = _policy_with_native_item_state()
    conditioned = torch.zeros(1, 64 + ACTION_DIMS[0])
    inventory_features = torch.zeros(1, 9, 17)
    target_fit = torch.zeros(1, 9, 37)
    target_fit[0, 0, 0] = 0.1
    target_fit[0, 1, 0] = 0.9
    first = policy.item_inventory_candidate_head[0]
    last = policy.item_inventory_candidate_head[-1]
    with torch.no_grad():
        policy.item_inventory_head.weight.zero_()
        policy.item_inventory_head.bias.zero_()
        first.weight.zero_()
        first.bias.zero_()
        first.weight[0, -2] = 1.0
        last.weight.zero_()
        last.bias.zero_()
        last.weight[0, 0] = 1.0

    logits = policy._item_inventory_logits(
        conditioned, inventory_features, target_fit,
        torch.zeros(1, 9, 11), torch.tensor([False]), torch.zeros(1, 2)
    )
    assert logits[0, 1] > logits[0, 0]


def test_anvil_candidate_scorer_uses_anvil_option_features():
    policy, _, _ = _policy_with_native_item_state()
    conditioned = torch.zeros(1, 64 + ACTION_DIMS[0])
    inventory_features = torch.zeros(1, 9, 17)
    inventory_features[0, 0, 0] = 1.0
    anvil_features = torch.zeros(1, 9, 11)
    anvil_features[0, 1, 0] = 0.2
    anvil_features[0, 2, 0] = 0.9
    first = policy.item_anvil_candidate_head[0]
    last = policy.item_anvil_candidate_head[-1]
    with torch.no_grad():
        policy.item_inventory_head.weight.zero_()
        policy.item_inventory_head.bias.zero_()
        policy.item_inventory_candidate_head[-1].weight.zero_()
        policy.item_inventory_candidate_head[-1].bias.zero_()
        first.weight.zero_()
        first.bias.zero_()
        first.weight[0, -13] = 1.0
        last.weight.zero_()
        last.bias.zero_()
        last.weight[0, 0] = 1.0

    logits = policy._item_inventory_logits(
        conditioned, inventory_features, torch.zeros(1, 9, 37),
        anvil_features, torch.tensor([True]), torch.zeros(1, 2)
    )
    assert logits[0, 2] > logits[0, 1]
    assert logits[0, 2] > logits[0, 0]


def test_item_sampling_and_ppo_replay_use_identical_conditioned_distributions():
    policy, obs, semantic = _policy_with_native_item_state()
    type_mask = torch.zeros(1, 9, dtype=torch.bool)
    type_mask[0, 7] = True
    inventory_mask = torch.zeros(1, 9, dtype=torch.bool)
    inventory_mask[0, 0] = True
    target_mask = torch.zeros(1, 37, dtype=torch.bool)
    target_mask[0, 0] = True
    masks = _complete_mask_bundle({
        "type_mask": type_mask,
        "item_inventory_mask": inventory_mask,
        "item_target_mask": target_mask,
    }, obs.shape[0])
    actions, sampled_logprob, _, _ = policy.get_action_and_value(
        obs, masks=masks, deterministic=True, semantic_state=semantic
    )
    replay_logprob, _, _ = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic
    )
    assert actions[0, 0].item() == 7
    assert torch.allclose(sampled_logprob, replay_logprob, atol=1e-6, rtol=1e-6)


def test_anvil_option_sampling_and_ppo_replay_use_anvil_context():
    policy, obs, semantic = _policy_with_native_item_state()
    semantic["items"]["anvil_pending"][0] = True
    semantic["items"]["anvil_kind_features"][0] = torch.tensor([1.0, 0.0])
    semantic["items"]["anvil_options"][0, 1, 0] = 0.8
    type_mask = torch.zeros(1, 9, dtype=torch.bool)
    type_mask[0, 7] = True
    inventory_mask = torch.zeros(1, 9, dtype=torch.bool)
    inventory_mask[0, 1] = True
    target_mask = torch.zeros(1, 37, dtype=torch.bool)
    target_mask[0, 0] = True
    masks = _complete_mask_bundle({
        "type_mask": type_mask,
        "item_inventory_mask": inventory_mask,
        "item_target_mask": target_mask,
    }, obs.shape[0])
    actions, sampled_logprob, _, _ = policy.get_action_and_value(
        obs, masks=masks, deterministic=True, semantic_state=semantic
    )
    replay_logprob, _, _ = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic
    )
    assert actions[0, 0].item() == 7
    assert actions[0, 1].item() == 1
    assert torch.allclose(sampled_logprob, replay_logprob, atol=1e-6, rtol=1e-6)


def test_craft_sampling_and_ppo_replay_use_same_recipe_target_context():
    policy, obs, semantic = _policy_with_native_item_state()
    type_mask = torch.zeros(1, 9, dtype=torch.bool)
    type_mask[0, 8] = True
    first_mask = torch.zeros(1, 10, dtype=torch.bool)
    first_mask[0, 0] = True
    pair_mask = torch.zeros(1, 10, 10, dtype=torch.bool)
    pair_mask[0, 0, 1] = True
    target_mask = torch.zeros(1, 37, dtype=torch.bool)
    target_mask[0, 0] = True
    masks = _complete_mask_bundle({
        "type_mask": type_mask,
        "item_component_first_mask": first_mask,
        "item_component_pair_masks": pair_mask,
        "item_target_mask": target_mask,
    }, obs.shape[0])
    actions, sampled_logprob, _, _ = policy.get_action_and_value(
        obs, masks=masks, deterministic=True, semantic_state=semantic
    )
    replay_logprob, _, _ = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic
    )
    assert actions[0, 0].item() == 8
    assert actions[0, 1].item() == 0
    assert actions[0, 2].item() == 1
    assert torch.allclose(sampled_logprob, replay_logprob, atol=1e-6, rtol=1e-6)
