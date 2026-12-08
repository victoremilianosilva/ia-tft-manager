import pytest
import torch

from rollout import RolloutBuffer


def _buffer(num_steps, num_envs):
    buffer = RolloutBuffer(
        num_steps=num_steps,
        num_envs=num_envs,
        obs_dim=1,
        action_dim=1,
        device="cpu",
    )
    buffer.ptr = num_steps
    return buffer


def test_gae_reuses_preallocated_returns_storage():
    buffer = _buffer(num_steps=2, num_envs=2)
    buffer.rewards[:] = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
    buffer.values.zero_()
    buffer.dones.zero_()
    buffer.trajectory_valid.fill_(True)
    buffer.optimization_valid.fill_(True)
    returns_storage = buffer.returns

    buffer.compute_returns_and_advantages(
        next_value=torch.zeros(2),
        next_done=torch.zeros(2),
        gamma=1.0,
        gae_lambda=1.0,
    )

    assert buffer.returns is returns_storage
    torch.testing.assert_close(
        buffer.returns,
        torch.tensor([[4.0, 6.0], [3.0, 4.0]]),
    )
    previous_returns = buffer.returns.clone()
    buffer.reset()
    assert buffer.returns is returns_storage
    torch.testing.assert_close(buffer.returns, previous_returns)


def test_invalid_transition_does_not_leak_advantage_to_previous_valid_step():
    buffer = _buffer(num_steps=2, num_envs=1)
    buffer.rewards[:, 0] = torch.tensor([0.0, 100.0])
    buffer.values.zero_()
    buffer.dones.zero_()
    buffer.trajectory_valid[:, 0] = torch.tensor([True, False])
    buffer.optimization_valid[:, 0] = torch.tensor([True, False])

    buffer.compute_returns_and_advantages(
        next_value=torch.tensor([0.0]),
        next_done=torch.tensor([0.0]),
        gamma=1.0,
        gae_lambda=1.0,
    )

    assert buffer.advantages[0, 0].item() == 0.0
    assert buffer.advantages[1, 0].item() == 0.0


def test_invalid_transition_breaks_only_its_own_agent_recurrence():
    buffer = _buffer(num_steps=2, num_envs=2)
    buffer.rewards[:] = torch.tensor([[1.0, 1.0], [50.0, 2.0]])
    buffer.values.zero_()
    buffer.dones.zero_()
    buffer.trajectory_valid[:] = torch.tensor([[True, True], [False, True]])
    buffer.optimization_valid[:] = torch.tensor([[True, True], [False, True]])

    buffer.compute_returns_and_advantages(
        next_value=torch.tensor([0.0, 0.0]),
        next_done=torch.tensor([0.0, 0.0]),
        gamma=1.0,
        gae_lambda=1.0,
    )

    assert buffer.advantages[0, 0].item() == 1.0
    assert buffer.advantages[1, 0].item() == 0.0
    assert buffer.advantages[0, 1].item() == 3.0
    assert buffer.advantages[1, 1].item() == 2.0



def test_optimizer_ineligible_but_valid_trajectory_still_carries_temporal_credit():
    buffer = _buffer(num_steps=2, num_envs=1)
    buffer.rewards[:, 0] = torch.tensor([1.0, 2.0])
    buffer.values.zero_()
    buffer.dones.zero_()
    buffer.trajectory_valid[:, 0] = torch.tensor([True, True])
    buffer.optimization_valid[:, 0] = torch.tensor([True, False])
    buffer.compute_returns_and_advantages(
        next_value=torch.tensor([0.0]), next_done=torch.tensor([0.0]),
        gamma=1.0, gae_lambda=1.0,
    )
    assert buffer.advantages[:, 0].tolist() == [3.0, 2.0]
    batches = list(buffer.get_batches(batch_size=8))
    assert sum(batch["obs"].shape[0] for batch in batches) == 1


def test_invalid_next_trajectory_blocks_bootstrap_from_untrusted_state():
    buffer = _buffer(num_steps=2, num_envs=1)
    buffer.rewards[:, 0] = torch.tensor([1.0, 100.0])
    buffer.values[:, 0] = torch.tensor([0.0, 50.0])
    buffer.dones.zero_()
    buffer.trajectory_valid[:, 0] = torch.tensor([True, False])
    buffer.optimization_valid[:, 0] = torch.tensor([True, False])
    buffer.compute_returns_and_advantages(
        next_value=torch.tensor([0.0]), next_done=torch.tensor([0.0]),
        gamma=1.0, gae_lambda=1.0,
    )
    assert buffer.advantages[:, 0].tolist() == [1.0, 0.0]


def test_rollout_truncation_bootstraps_only_from_valid_correlated_next_state():
    valid = _buffer(num_steps=1, num_envs=1)
    valid.rewards[0, 0] = 1.0
    valid.values.zero_()
    valid.trajectory_valid[0, 0] = True
    valid.optimization_valid[0, 0] = True
    valid.compute_returns_and_advantages(
        next_value=torch.tensor([10.0]), next_done=torch.tensor([0.0]),
        next_state_valid=torch.tensor([True]), gamma=1.0, gae_lambda=1.0,
    )
    assert valid.advantages[0, 0].item() == 11.0

    invalid = _buffer(num_steps=1, num_envs=1)
    invalid.rewards[0, 0] = 1.0
    invalid.values.zero_()
    invalid.trajectory_valid[0, 0] = True
    invalid.optimization_valid[0, 0] = True
    invalid.compute_returns_and_advantages(
        next_value=torch.tensor([10.0]), next_done=torch.tensor([0.0]),
        next_state_valid=torch.tensor([False]), gamma=1.0, gae_lambda=1.0,
    )
    assert invalid.advantages[0, 0].item() == 1.0


def test_optimization_valid_must_be_subset_of_trajectory_valid():
    buffer = RolloutBuffer(num_steps=1, num_envs=1, obs_dim=1, action_dim=1, device="cpu")
    with pytest.raises(ValueError, match="subconjunto"):
        buffer.add(
            obs=torch.zeros((1, 1)), actions=torch.zeros((1, 1), dtype=torch.long),
            logprobs=torch.zeros(1), rewards=torch.zeros(1), dones=torch.zeros(1),
            values=torch.zeros(1), masks_dict={},
            trajectory_valid=torch.tensor([False]), optimization_valid=torch.tensor([True]),
        )



def test_terminal_done_disables_bootstrap_even_with_valid_next_state():
    buffer = _buffer(num_steps=1, num_envs=1)
    buffer.rewards[0, 0] = 1.0
    buffer.values.zero_()
    buffer.trajectory_valid[0, 0] = True
    buffer.optimization_valid[0, 0] = True
    buffer.compute_returns_and_advantages(
        next_value=torch.tensor([100.0]), next_done=torch.tensor([1.0]),
        next_state_valid=torch.tensor([True]), gamma=1.0, gae_lambda=1.0,
    )
    assert buffer.advantages[0, 0].item() == 1.0

def test_optimization_indices_are_flat_and_stable_for_an_update():
    buffer = _buffer(num_steps=2, num_envs=3)
    buffer.optimization_valid[:] = torch.tensor(
        [[True, False, True], [False, True, False]]
    )

    indices = buffer.optimization_indices()

    assert indices.dtype == torch.long
    assert indices.device == buffer.device
    assert indices.tolist() == [0, 2, 4]
    # The caller can reuse the same eligibility set across epochs while
    # get_batches independently reshuffles it for each epoch.
    assert buffer.optimization_indices().tolist() == indices.tolist()



def test_rollout_temporal_source_index_is_exact_and_cleared_on_reset():
    buffer = RolloutBuffer(num_steps=2, num_envs=8, obs_dim=1, action_dim=1, device="cpu")
    buffer.ptr = 1
    buffer.register_temporal_source(0, 3, "engine/episode/1/action/3")
    assert buffer.resolve_temporal_source("engine/episode/1/action/3") == (0, 3)
    with pytest.raises(ValueError, match="another PPO transition"):
        buffer.register_temporal_source(0, 4, "engine/episode/1/action/3")
    buffer.reset()
    assert buffer.resolve_temporal_source("engine/episode/1/action/3") is None



def test_rollout_reward_adjustment_is_limited_to_populated_finite_rows():
    buffer = RolloutBuffer(num_steps=2, num_envs=8, obs_dim=1, action_dim=1, device="cpu")
    buffer.ptr = 1
    buffer.rewards[0, 3] = 0.01
    buffer.adjust_reward(0, 3, -0.006)
    assert float(buffer.rewards[0, 3]) == pytest.approx(0.004)
    with pytest.raises(IndexError, match="populated rollout"):
        buffer.adjust_reward(1, 3, 0.001)
    with pytest.raises(ValueError, match="finite"):
        buffer.adjust_reward(0, 3, float("nan"))
