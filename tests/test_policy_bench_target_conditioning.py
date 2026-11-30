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


def _policy_and_input(batch_size=1):
    torch.manual_seed(7)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=64)
    obs = torch.zeros(batch_size, 1, dtype=torch.float32)
    semantic = semantic_policy_state(batch_size)
    entities = semantic["numeric"][:, 70:70 + 42 * 45].view(batch_size, 42, 45)
    for slot in range(9):
        entities[:, 28 + slot, 0] = 1.0
        entities[:, 28 + slot, 2] = (slot + 1) / 10.0
        entities[:, 28 + slot, 1] = (slot % 3 + 1) / 3.0
        entities[:, 28 + slot, 4] = slot / 10.0
        entities[:, 28 + slot, 10] = (slot + 1) / 9.0
        entities[:, 28 + slot, 11] = (slot + 1) / 9.0
    return policy, obs, semantic


def _move_bench_masks(batch_size=1):
    type_mask = torch.zeros(batch_size, ACTION_DIMS[0], dtype=torch.bool)
    type_mask[:, 3] = True
    source_mask = torch.zeros(batch_size, ACTION_DIMS[2], dtype=torch.bool)
    source_mask[:, :2] = True
    target_masks = torch.zeros(batch_size, ACTION_DIMS[2], ACTION_DIMS[3], dtype=torch.bool)
    target_masks[:, :2, :3] = True
    return _complete_mask_bundle({
        "type_mask": type_mask,
        "bench_move_source_mask": source_mask,
        "bench_source_mask": source_mask.clone(),
        "bench_to_board_target_masks": target_masks,
    }, batch_size)


def test_bench_to_board_logits_include_selected_slot_and_candidate_features():
    policy, obs, semantic = _policy_and_input()
    bench_features, _ = policy._candidate_features(obs, semantic_state=semantic)
    conditioned = torch.randn(1, policy.fusion[-2].out_features + policy.num_action_types)
    selected_slots = torch.tensor([1])
    captured = {}

    def capture_input(_module, args):
        captured["input"] = args[0].detach().clone()

    hook = policy.bench_to_board_head.register_forward_pre_hook(capture_input)
    try:
        policy._bench_to_board_logits(conditioned, selected_slots, bench_features)
    finally:
        hook.remove()

    actual = captured["input"]
    expected_slot = torch.nn.functional.one_hot(selected_slots, num_classes=9).float()
    expected_features = bench_features[:, 1, :]
    assert actual.shape[-1] == conditioned.shape[-1] + 9 + 6
    assert torch.equal(actual[:, conditioned.shape[-1]:conditioned.shape[-1] + 9], expected_slot)
    assert torch.allclose(actual[:, -6:], expected_features)


def test_bench_to_board_logits_change_when_selected_unit_features_change():
    policy, obs, semantic = _policy_and_input()
    bench_features, _ = policy._candidate_features(obs, semantic_state=semantic)
    conditioned = torch.randn(1, policy.fusion[-2].out_features + policy.num_action_types)

    with torch.no_grad():
        first = policy._bench_to_board_logits(conditioned, torch.tensor([0]), bench_features)
        second = policy._bench_to_board_logits(conditioned, torch.tensor([1]), bench_features)

    assert not torch.allclose(first, second)


def test_sampling_and_evaluate_actions_use_identical_bench_target_distribution():
    policy, obs, semantic = _policy_and_input()
    masks = _move_bench_masks()

    actions, sampled_logprob, _, _ = policy.get_action_and_value(
        obs, masks=masks, deterministic=True, semantic_state=semantic
    )
    evaluated_logprob, _, _ = policy.evaluate_actions(
        obs, actions, masks, semantic_state=semantic
    )

    assert actions.shape == (1, 6)
    assert actions[0, 0].item() == 3
    assert torch.allclose(sampled_logprob, evaluated_logprob, atol=1e-6, rtol=1e-6)


def test_entropy_only_diagnostics_are_compact_and_finite():
    policy, obs, semantic = _policy_and_input()
    with torch.no_grad():
        _, _, _, _, diagnostics = policy.get_action_and_value_with_entropy_diagnostics(
            obs, masks=_complete_mask_bundle({}, obs.shape[0]), semantic_state=semantic
        )
    assert diagnostics
    for nats_sum, normalized_sum, sample_count in diagnostics.values():
        assert sample_count > 0
        assert torch.isfinite(nats_sum)
        assert torch.isfinite(normalized_sum)
        normalized_mean = float((normalized_sum / sample_count).item())
        assert 0.0 <= normalized_mean <= 1.00001
