import torch

from policy import TFTPolicy
from rollout import RolloutBuffer
from trainer import Trainer


def test_policy_has_shared_gru_memory_for_actor_and_critic():
    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)
    assert policy.recurrent_hidden_size == 32
    assert isinstance(policy.recurrent_cell, torch.nn.GRUCell)
    assert policy.recurrent_cell.input_size == 32
    assert policy.recurrent_cell.hidden_size == 32


def test_gru_backpropagates_credit_through_previous_decision():
    torch.manual_seed(19)
    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)
    first = torch.randn(3, 32, requires_grad=True)
    second = torch.randn(3, 32, requires_grad=True)
    initial = torch.zeros(3, 32)
    state_after_first = policy.recurrent_cell(first, initial)
    state_after_second = policy.recurrent_cell(second, state_after_first)
    state_after_second.square().mean().backward()
    assert first.grad is not None
    assert torch.isfinite(first.grad).all()
    assert first.grad.abs().sum().item() > 0.0


def test_recurrent_rollout_batches_keep_each_players_temporal_order():
    rollout = RolloutBuffer(
        num_steps=4, num_envs=2, obs_dim=1, action_dim=6, device="cpu"
    )
    rollout.ptr = 4
    rollout.obs[:, 0, 0] = torch.tensor([0.0, 1.0, 2.0, 3.0])
    rollout.obs[:, 1, 0] = torch.tensor([10.0, 11.0, 12.0, 13.0])
    rollout.optimization_valid.fill_(True)
    rollout.semantic_numeric.zero_()
    rollout.semantic_champion_ids.zero_()
    rollout.semantic_trait_ids.zero_()
    rollout._mask_buffer.zero_()
    rollout.recurrent_states.zero_()
    rollout.recurrent_states[0, 0, 0] = 100.0
    rollout.recurrent_states[0, 1, 0] = 200.0

    batches = list(rollout.get_recurrent_batches(batch_size=2, sequence_length=2))
    sequences = sorted(
        tuple(batch["obs"][:, 0, 0].tolist()) for batch in batches
    )
    assert sequences == [(0.0, 1.0), (2.0, 3.0), (10.0, 11.0), (12.0, 13.0)]
    assert all(batch["obs"].shape[0] == 2 for batch in batches)
    assert all(batch["episode_start"].shape == (2, 1) for batch in batches)
    assert all(batch["loss_mask"].all() for batch in batches)
