import torch

from action_contract import MASK_SHAPES
from policy import TFTPolicy
from semantic_fixtures import semantic_policy_state


ACTION_DIMS = [9, 5, 9, 28, 28, 28]


def _mask_bundle(batch_size):
    generator = torch.Generator().manual_seed(768)
    return {
        name: torch.randint(
            0, 2, (batch_size, *shape), generator=generator, dtype=torch.int64
        ).bool()
        for name, shape in MASK_SHAPES.items()
    }


def test_critic_mask_single_cast_matches_legacy_values_and_gradients():
    torch.manual_seed(768)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    masks = _mask_bundle(batch_size=3)
    features = torch.randn(3, 32, requires_grad=True)

    actual = policy._critic_value(features, masks)
    actual.sum().backward()
    actual_feature_grad = features.grad.detach().clone()
    actual_parameter_grads = {
        name: parameter.grad.detach().clone()
        for name, parameter in policy.named_parameters()
        if parameter.grad is not None
    }

    policy.zero_grad(set_to_none=True)
    reference_features = features.detach().clone().requires_grad_(True)
    legacy_mask_features = torch.cat(
        [
            masks[name].reshape(masks[name].shape[0], -1).to(
                dtype=reference_features.dtype
            )
            for name in MASK_SHAPES
        ],
        dim=-1,
    )
    reference_embedding = torch.tanh(
        policy.critic_mask_encoder(legacy_mask_features)
    )
    expected = policy.value_head(
        torch.cat([reference_features, reference_embedding], dim=-1)
    ).squeeze(-1)
    expected.sum().backward()

    torch.testing.assert_close(actual, expected, atol=0.0, rtol=0.0)
    torch.testing.assert_close(actual_feature_grad, reference_features.grad, atol=0.0, rtol=0.0)
    for name, parameter in policy.named_parameters():
        if name in actual_parameter_grads:
            torch.testing.assert_close(
                actual_parameter_grads[name], parameter.grad, atol=0.0, rtol=0.0
            )


def test_target_level_float_features_preserve_integer_level_semantics():
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    semantic = semantic_policy_state(batch_size=4)
    numeric = semantic["numeric"]
    numeric[:, 6] = torch.tensor([0.1, 0.3, 0.7, 1.0])
    actual, candidate_mask = policy._target_level_candidate_features(semantic)

    current_levels = torch.round(numeric[:, 6] * 10.0).to(torch.long)
    integer_levels = torch.arange(1, 11, dtype=torch.long)
    expected_mask = integer_levels.unsqueeze(0) >= current_levels.unsqueeze(-1)
    expected_mask &= (
        (current_levels >= 1) & (current_levels <= 10)
    ).unsqueeze(-1)
    expected_level_feature = integer_levels.to(numeric.dtype).unsqueeze(0).expand(4, -1) / 10.0
    expected_delta_feature = (
        integer_levels.unsqueeze(0) - current_levels.unsqueeze(-1)
    ).to(numeric.dtype) / 10.0

    assert torch.equal(candidate_mask, expected_mask)
    assert torch.equal(actual[:, :, 0], expected_level_feature)
    assert torch.equal(actual[:, :, 1], expected_delta_feature)
