import torch
import pytest

from action_contract import ACTION_DIMS, MASK_SHAPES
from policy import TFTPolicy
from semantic_fixtures import semantic_policy_state


@pytest.mark.parametrize("deterministic", [True, False])
def test_inference_does_not_build_autograd_or_mutate_policy_or_optimizer(deterministic):
    torch.manual_seed(798)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    optimizer = torch.optim.Adam(policy.parameters(), lr=1e-3)
    semantic = semantic_policy_state(1)
    observations = torch.zeros((1, 1), dtype=torch.float32)
    masks = {
        name: torch.ones((1, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    parameters_before = {
        name: parameter.detach().clone()
        for name, parameter in policy.named_parameters()
    }

    policy.eval()
    with torch.inference_mode():
        result = policy._get_action_and_value_impl(
            observations,
            masks=masks,
            deterministic=deterministic,
            semantic_state=semantic,
            return_recurrent_state=True,
        )

    assert all(not parameter.requires_grad for parameter in [])  # no frozen-weight requirement
    assert all(parameter.grad is None for parameter in policy.parameters())
    assert optimizer.state == {}
    for name, parameter in policy.named_parameters():
        torch.testing.assert_close(parameter, parameters_before[name])

    for value in result:
        if isinstance(value, torch.Tensor):
            assert not value.requires_grad
            assert value.grad_fn is None


def test_training_mode_still_computes_gradients_and_updates_policy_weights():
    torch.manual_seed(799)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    optimizer = torch.optim.Adam(policy.parameters(), lr=1e-3)
    semantic = semantic_policy_state(1)
    observations = torch.zeros((1, 1), dtype=torch.float32)
    masks = {
        name: torch.ones((1, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    parameters_before = [
        parameter.detach().clone() for parameter in policy.parameters()
    ]

    policy.train()
    result = policy._get_action_and_value_impl(
        observations,
        masks=masks,
        deterministic=True,
        semantic_state=semantic,
        return_recurrent_state=True,
    )
    loss = result[1].sum() + result[3].sum()
    assert loss.requires_grad
    loss.backward()
    assert any(parameter.grad is not None for parameter in policy.parameters())

    optimizer.step()
    assert any(
        not torch.equal(parameter, before)
        for parameter, before in zip(policy.parameters(), parameters_before)
    )
