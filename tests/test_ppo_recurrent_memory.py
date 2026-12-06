import torch

from action_contract import ACTION_DIMS
from policy import TFTPolicy
from rollout import RolloutBuffer


def test_policy_has_shared_gru_memory_for_actor_and_critic():
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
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


def test_sequence_evaluation_matches_collection_and_backpropagates_through_time():
    from action_contract import MASK_SHAPES
    from semantic_fixtures import semantic_policy_state

    torch.manual_seed(23)
    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)
    policy.eval()
    time_steps, agents = 3, 2
    observations = torch.zeros(time_steps, agents, 1)
    base_semantic = semantic_policy_state(agents)
    semantic_sequence = {
        "contract_id": base_semantic["contract_id"],
        "numeric": base_semantic["numeric"].unsqueeze(0).expand(time_steps, -1, -1).contiguous(),
        "champion_ids": base_semantic["champion_ids"].unsqueeze(0).expand(time_steps, -1, -1).contiguous(),
        "items": {
            name: value.unsqueeze(0).expand(time_steps, *value.shape).contiguous()
            for name, value in base_semantic["items"].items()
        },
    }
    one_step_masks = {
        name: torch.ones((agents, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    one_step_masks["type_mask"].zero_()
    one_step_masks["type_mask"][:, 6] = True
    sequence_masks = {
        name: value.unsqueeze(0).expand(time_steps, *value.shape).contiguous()
        for name, value in one_step_masks.items()
    }
    episode_starts = torch.zeros(time_steps, agents, dtype=torch.bool)
    initial_state = torch.zeros(agents, 32, requires_grad=True)
    hidden = initial_state
    actions, collected_logprobs = [], []
    with torch.no_grad():
        for time_index in range(time_steps):
            result = policy._get_action_and_value_impl(
                observations[time_index],
                masks=one_step_masks,
                deterministic=True,
                semantic_state=base_semantic,
                recurrent_state=hidden,
                episode_start=episode_starts[time_index],
                return_recurrent_state=True,
            )
            action, logprob, _, _, _, hidden = result
            actions.append(action)
            collected_logprobs.append(logprob)
    action_sequence = torch.stack(actions)
    expected_logprobs = torch.stack(collected_logprobs)

    logprobs, entropy, values, final_state = policy.evaluate_actions(
        observations,
        action_sequence,
        sequence_masks,
        semantic_state=semantic_sequence,
        validate_semantic_finite=False,
        recurrent_state=initial_state,
        episode_start=episode_starts,
        return_recurrent_state=True,
    )
    torch.testing.assert_close(logprobs, expected_logprobs, atol=1e-5, rtol=1e-5)
    assert values.shape == (time_steps, agents)
    assert final_state.shape == (agents, 32)
    assert torch.isfinite(entropy).all()

    values[-1].sum().backward()
    assert initial_state.grad is not None
    assert torch.isfinite(initial_state.grad).all()
    assert initial_state.grad.abs().sum().item() > 0.0
