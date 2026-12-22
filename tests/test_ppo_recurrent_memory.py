import torch

from action_contract import ACTION_DIMS
from policy import TFTPolicy
from rollout import RolloutBuffer


def test_temporal_mapping_view_reuses_cursor_and_slices_nested_tensors():
    from policy import _TemporalMappingView

    time_steps = 3
    cursor = [0]
    source = {
        "contract_id": "native-v9",
        "numeric": torch.arange(time_steps * 2 * 4).reshape(time_steps, 2, 4),
        "items": {
            "trait_ids": torch.arange(time_steps * 2 * 3).reshape(time_steps, 2, 3),
        },
    }
    view = _TemporalMappingView(source, cursor, time_steps)

    for time_index in range(time_steps):
        cursor[0] = time_index
        torch.testing.assert_close(view["numeric"], source["numeric"][time_index])
        torch.testing.assert_close(
            view["items"]["trait_ids"], source["items"]["trait_ids"][time_index]
        )
        assert view["contract_id"] == "native-v9"
        assert tuple(view) == ("contract_id", "numeric", "items")


def test_policy_has_shared_gru_memory_for_actor_and_critic():
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    assert policy.recurrent_hidden_size == 32
    assert isinstance(policy.recurrent_cell, torch.nn.GRUCell)
    assert policy.recurrent_cell.input_size == 32
    assert policy.recurrent_cell.hidden_size == 32



def test_gru_compile_defaults_on_and_preserves_checkpoint_parameter_contract(monkeypatch):
    monkeypatch.delenv("TFT_GRU_COMPILE", raising=False)
    compile_calls = []

    def fake_compile(function, **kwargs):
        compile_calls.append(kwargs)
        return function

    monkeypatch.setattr(torch, "compile", fake_compile)
    compiled_policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    assert compiled_policy.recurrent_compile_enabled is True
    assert compile_calls == [{"mode": "default"}]

    expected_keys = set(compiled_policy.state_dict())
    assert "recurrent_cell.weight_ih" in expected_keys
    assert "recurrent_cell.weight_hh" in expected_keys

    inputs = torch.randn(2, 32, requires_grad=True)
    hidden = torch.zeros(2, 32, requires_grad=True)
    output = compiled_policy.recurrent_cell(inputs, hidden)
    assert output.shape == (2, 32)
    assert torch.isfinite(output).all()
    output.square().mean().backward()
    assert inputs.grad is not None and torch.isfinite(inputs.grad).all()
    assert hidden.grad is not None and torch.isfinite(hidden.grad).all()

    monkeypatch.setenv("TFT_GRU_COMPILE", "0")
    eager_policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    assert eager_policy.recurrent_compile_enabled is False
    assert set(eager_policy.state_dict()) == expected_keys


def test_gru_compile_rejects_invalid_environment_values(monkeypatch):
    monkeypatch.setenv("TFT_GRU_COMPILE", "sometimes")
    try:
        TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    except ValueError as exc:
        assert "TFT_GRU_COMPILE" in str(exc)
    else:
        raise AssertionError("invalid TFT_GRU_COMPILE value must fail fast")


def test_gru_backpropagates_credit_through_previous_decision():
    torch.manual_seed(19)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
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
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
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



def test_sequence_replay_batches_encoder_once_and_preserves_bptt():
    from action_contract import MASK_SHAPES
    from semantic_fixtures import semantic_policy_state

    torch.manual_seed(31)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    policy.eval()
    time_steps, agents = 4, 2
    observations = torch.zeros(time_steps, agents, 1)
    base = semantic_policy_state(agents)
    semantic = {
        "contract_id": base["contract_id"],
        "numeric": base["numeric"].unsqueeze(0).expand(time_steps, -1, -1).contiguous(),
        "champion_ids": base["champion_ids"].unsqueeze(0).expand(time_steps, -1, -1).contiguous(),
        "items": {
            name: value.unsqueeze(0).expand(time_steps, *value.shape).contiguous()
            for name, value in base["items"].items()
        },
    }
    one_step_masks = {
        name: torch.ones((agents, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    one_step_masks["type_mask"].zero_()
    one_step_masks["type_mask"][:, 6] = True
    masks = {
        name: value.unsqueeze(0).expand(time_steps, *value.shape).contiguous()
        for name, value in one_step_masks.items()
    }
    actions = torch.zeros(time_steps, agents, 6, dtype=torch.long)
    actions[..., 0] = 6
    starts = torch.zeros(time_steps, agents, dtype=torch.bool)
    starts[2, 1] = True  # Mid-sequence reset must remain local to this agent.
    initial = torch.zeros(agents, 32, requires_grad=True)

    calls = 0
    validation_calls = {"masks": 0, "actions": 0}
    original_encode = policy.encode
    original_mask_validation = policy._validate_mask_bundle
    original_action_validation = policy._validate_canonical_action_parameters

    def counted_encode(*args, **kwargs):
        nonlocal calls
        calls += 1
        return original_encode(*args, **kwargs)

    def counted_mask_validation(*args, **kwargs):
        validation_calls["masks"] += 1
        return original_mask_validation(*args, **kwargs)

    def counted_action_validation(*args, **kwargs):
        validation_calls["actions"] += 1
        return original_action_validation(*args, **kwargs)

    policy.encode = counted_encode
    policy._validate_mask_bundle = counted_mask_validation
    policy._validate_canonical_action_parameters = counted_action_validation
    logprobs, entropy, values, _ = policy.evaluate_actions(
        observations, actions, masks, semantic_state=semantic,
        recurrent_state=initial, episode_start=starts, return_recurrent_state=True,
    )
    assert calls == 1
    assert validation_calls == {"masks": 1, "actions": 1}
    assert logprobs.shape == (time_steps, agents)
    assert entropy.shape == (time_steps, agents)
    assert values.shape == (time_steps, agents)
    values[-1].sum().backward()
    assert initial.grad is not None
    assert initial.grad.abs().sum().item() > 0.0


def test_recurrent_batch_cache_is_invalidated_on_reset():
    rollout = RolloutBuffer(
        num_steps=4, num_envs=2, obs_dim=1, action_dim=6, device="cpu"
    )
    rollout.ptr = 4
    rollout.optimization_valid.fill_(True)
    batches = list(rollout.get_recurrent_batches(batch_size=2, sequence_length=2))
    assert len(batches) == 4
    assert (4, 2) in rollout._recurrent_chunk_cache
    rollout.reset()
    assert rollout._recurrent_chunk_cache == {}


def test_recurrent_batches_flat_gather_preserves_all_carriers_and_partial_chunks():
    rollout = RolloutBuffer(
        num_steps=5, num_envs=3, obs_dim=1, action_dim=6, device="cpu"
    )
    rollout.ptr = 5

    # Two full temporal chunks and one incomplete tail. Player 1 is absent
    # from the first chunk; player 2 is absent from the second and tail.
    rollout.optimization_valid.zero_()
    rollout.optimization_valid[0:2, 0] = True
    rollout.optimization_valid[0:2, 2] = True
    rollout.optimization_valid[2:4, 1] = True
    rollout.optimization_valid[4, 0] = True

    for step in range(5):
        for agent in range(3):
            marker = step * 100 + agent
            rollout.obs[step, agent, 0] = marker
            rollout.actions[step, agent, 0] = marker
            rollout.logprobs[step, agent] = marker
            rollout.advantages[step, agent] = marker
            rollout.returns[step, agent] = marker
            rollout.values[step, agent] = marker
            rollout.semantic_numeric[step, agent, 0] = marker
            rollout.semantic_champion_ids[step, agent, 0] = marker
            rollout.semantic_trait_ids[step, agent, 0, 0] = marker
            rollout.composition_candidate_features[step, agent, 0, 0] = marker
            rollout.composition_candidate_mask[step, agent, 0] = bool(marker % 2)
            rollout.recurrent_states[step, agent, 0] = marker
            rollout.episode_starts[step, agent] = bool(step == 0)
            rollout._mask_buffer[step, agent, 0] = bool(marker % 2)
            rollout.composition_plan_identities[step][agent] = f"step-{step}-agent-{agent}"

    batches = list(rollout.get_recurrent_batches(batch_size=4, sequence_length=2))
    assert sorted(batch["obs"].shape[0] for batch in batches) == [1, 2, 2]

    seen = set()
    for batch in batches:
        length, batch_agents = batch["obs"].shape[:2]
        for batch_agent in range(batch_agents):
            first_marker = int(batch["obs"][0, batch_agent, 0].item())
            start = first_marker // 100
            agent = first_marker % 100
            assert int(batch["agent_indices"][batch_agent].item()) == agent
            assert torch.equal(
                batch["recurrent_state"][batch_agent, :1],
                torch.tensor([float(start * 100 + agent)]),
            )

            for time_index in range(length):
                step = start + time_index
                marker = step * 100 + agent
                seen.add((step, agent))
                assert batch["obs"][time_index, batch_agent, 0].item() == marker
                assert batch["actions"][time_index, batch_agent, 0].item() == marker
                assert batch["logprobs"][time_index, batch_agent].item() == marker
                assert batch["advantages"][time_index, batch_agent].item() == marker
                assert batch["returns"][time_index, batch_agent].item() == marker
                assert batch["values"][time_index, batch_agent].item() == marker
                assert batch["semantic_state"]["numeric"][time_index, batch_agent, 0].item() == marker
                assert batch["semantic_state"]["champion_ids"][time_index, batch_agent, 0].item() == marker
                assert batch["semantic_state"]["composition_candidate_features"][time_index, batch_agent, 0, 0].item() == marker
                assert batch["semantic_state"]["composition_candidate_mask"][time_index, batch_agent, 0].item() == bool(marker % 2)
                assert batch["episode_start"][time_index, batch_agent].item() == (step == 0)
                assert batch["loss_mask"][time_index, batch_agent].item() == bool(rollout.optimization_valid[step, agent].item())
                assert batch["masks"]["type_mask"][time_index, batch_agent].reshape(-1)[0].item() == bool(marker % 2)
                assert batch["composition_plan_identities"][time_index][batch_agent] == f"step-{step}-agent-{agent}"

    assert seen == {
        (0, 0), (1, 0), (0, 2), (1, 2),
        (2, 1), (3, 1), (4, 0),
    }

def test_recurrent_sequence_compile_is_opt_in_and_preserves_eager_default(monkeypatch):
    monkeypatch.setenv("TFT_GRU_COMPILE", "0")
    monkeypatch.delenv("TFT_GRU_SEQUENCE_COMPILE", raising=False)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    assert policy.recurrent_sequence_compile_enabled is False
    assert policy._compiled_recurrent_sequence is None


def test_recurrent_sequence_compile_matches_eager_outputs_and_gradients(monkeypatch):
    monkeypatch.setenv("TFT_GRU_COMPILE", "0")
    monkeypatch.setenv("TFT_GRU_SEQUENCE_COMPILE", "1")
    monkeypatch.setenv("TFT_GRU_SEQUENCE_COMPILE_MODE", "default")
    compile_calls = []

    def fake_compile(function, **kwargs):
        compile_calls.append(kwargs)
        return function

    monkeypatch.setattr(torch, "compile", fake_compile)
    monkeypatch.setattr(
        TFTPolicy, "_windows_cpp_compiler_available", staticmethod(lambda: True)
    )
    torch.manual_seed(47)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    encoded = torch.randn(5, 3, 32, requires_grad=True)
    initial = torch.randn(3, 32, requires_grad=True)
    starts = torch.tensor([
        [False, False, False],
        [False, True, False],
        [False, False, False],
        [True, False, True],
        [False, False, False],
    ])
    actual = policy._run_recurrent_sequence(encoded, initial, starts)
    actual_weights = torch.randn_like(actual)
    (actual * actual_weights).sum().backward()
    assert len(compile_calls) == 1
    assert compile_calls == [{"mode": "default"}]
    assert encoded.grad is not None and initial.grad is not None

    monkeypatch.setenv("TFT_GRU_SEQUENCE_COMPILE", "0")
    eager_policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    eager_policy.load_state_dict(policy.state_dict())
    expected_encoded = encoded.detach().clone().requires_grad_(True)
    expected_initial = initial.detach().clone().requires_grad_(True)
    expected = eager_policy._run_recurrent_sequence(
        expected_encoded, expected_initial, starts
    )
    (expected * actual_weights).sum().backward()
    torch.testing.assert_close(actual, expected, atol=1e-6, rtol=1e-5)
    torch.testing.assert_close(encoded.grad, expected_encoded.grad, atol=1e-6, rtol=1e-5)
    torch.testing.assert_close(initial.grad, expected_initial.grad, atol=1e-6, rtol=1e-5)
    for (_, actual_parameter), (_, expected_parameter) in zip(
        policy.recurrent_cell.named_parameters(),
        eager_policy.recurrent_cell.named_parameters(),
    ):
        torch.testing.assert_close(
            actual_parameter.grad, expected_parameter.grad, atol=1e-6, rtol=1e-5
        )


def test_recurrent_sequence_compile_failure_falls_back_to_eager(monkeypatch):
    monkeypatch.setenv("TFT_GRU_COMPILE", "0")
    monkeypatch.setenv("TFT_GRU_SEQUENCE_COMPILE", "1")
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)

    def fail_compile(*args, **kwargs):
        raise RuntimeError("synthetic compiler failure")

    monkeypatch.setattr(torch, "compile", fail_compile)
    monkeypatch.setattr(
        TFTPolicy, "_windows_cpp_compiler_available", staticmethod(lambda: True)
    )
    encoded = torch.randn(3, 2, 32)
    initial = torch.randn(2, 32)
    starts = torch.zeros(3, 2, dtype=torch.bool)
    actual = policy._run_recurrent_sequence(encoded, initial, starts)
    monkeypatch.setenv("TFT_GRU_SEQUENCE_COMPILE", "0")
    reference_policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    reference_policy.load_state_dict(policy.state_dict())
    expected = reference_policy._run_recurrent_sequence(encoded, initial, starts)
    torch.testing.assert_close(actual, expected)
    assert policy._recurrent_sequence_compile_failed is True
    assert policy._compiled_recurrent_sequence is None


def test_batched_gru_input_projection_matches_cell_outputs_and_gradients(monkeypatch):
    monkeypatch.setenv("TFT_GRU_COMPILE", "0")
    torch.manual_seed(41)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    reference = torch.nn.GRUCell(32, 32)
    reference.load_state_dict(policy.recurrent_cell.state_dict())

    encoded = torch.randn(5, 3, 32, requires_grad=True)
    reference_encoded = encoded.detach().clone().requires_grad_(True)
    initial = torch.randn(3, 32, requires_grad=True)
    reference_initial = initial.detach().clone().requires_grad_(True)
    episode_start = torch.tensor([
        [False, False, False],
        [False, True, False],
        [False, False, False],
        [True, False, True],
        [False, False, False],
    ])

    actual = policy._run_recurrent_sequence(encoded, initial, episode_start)
    hidden = reference_initial
    expected_rows = []
    for time_index in range(encoded.shape[0]):
        hidden = hidden * (~episode_start[time_index]).to(encoded.dtype).unsqueeze(-1)
        hidden = reference(reference_encoded[time_index], hidden)
        expected_rows.append(hidden)
    expected = torch.stack(expected_rows)

    torch.testing.assert_close(actual, expected, atol=1e-6, rtol=1e-5)
    weights = torch.randn_like(actual)
    (actual * weights).sum().backward()
    (expected * weights).sum().backward()

    torch.testing.assert_close(encoded.grad, reference_encoded.grad, atol=1e-6, rtol=1e-5)
    torch.testing.assert_close(initial.grad, reference_initial.grad, atol=1e-6, rtol=1e-5)
    for (_, actual_parameter), (_, expected_parameter) in zip(
        policy.recurrent_cell.named_parameters(), reference.named_parameters()
    ):
        torch.testing.assert_close(
            actual_parameter.grad, expected_parameter.grad, atol=1e-6, rtol=1e-5
        )




import pytest


@pytest.mark.parametrize("deterministic", [True, False])
def test_sequential_inference_returns_hidden_state_for_the_next_decision(deterministic):
    from action_contract import MASK_SHAPES
    from semantic_fixtures import semantic_policy_state

    torch.manual_seed(20261222)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    policy.eval()
    semantic = semantic_policy_state(1)
    masks = {
        name: torch.ones((1, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    observations = [torch.tensor([[0.25]]), torch.tensor([[0.75]])]
    initial = torch.zeros(1, 32)

    with torch.inference_mode():
        first = policy._get_action_and_value_impl(
            observations[0], masks=masks, deterministic=deterministic,
            semantic_state=semantic, recurrent_state=initial,
            return_recurrent_state=True,
        )
        state_after_first = first[-1]
        second_chained = policy._get_action_and_value_impl(
            observations[1], masks=masks, deterministic=deterministic,
            semantic_state=semantic, recurrent_state=state_after_first,
            return_recurrent_state=True,
        )
        second_reset = policy._get_action_and_value_impl(
            observations[1], masks=masks, deterministic=deterministic,
            semantic_state=semantic, recurrent_state=torch.zeros_like(initial),
            return_recurrent_state=True,
        )

    assert torch.isfinite(state_after_first).all()
    assert torch.isfinite(second_chained[-1]).all()
    assert not torch.allclose(second_chained[-1], second_reset[-1])


@pytest.mark.parametrize("deterministic", [True, False])
def test_episode_start_resets_only_the_matching_agents_hidden_state(deterministic):
    from action_contract import MASK_SHAPES
    from semantic_fixtures import semantic_policy_state

    torch.manual_seed(20261223)
    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32)
    policy.eval()
    batch_size = 2
    semantic = semantic_policy_state(batch_size)
    masks = {
        name: torch.ones((batch_size, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    observations = torch.tensor([[0.2], [0.8]])
    initial = torch.stack([torch.full((32,), 3.0), torch.full((32,), -2.0)])
    episode_start = torch.tensor([True, False])

    with torch.inference_mode():
        batched = policy._get_action_and_value_impl(
            observations, masks=masks, deterministic=deterministic,
            semantic_state=semantic, recurrent_state=initial,
            episode_start=episode_start, return_recurrent_state=True,
        )
        reset_agent = policy._get_action_and_value_impl(
            observations[:1], masks={
                name: value[:1] for name, value in masks.items()
            }, deterministic=deterministic,
            semantic_state=semantic_policy_state(1),
            recurrent_state=torch.zeros_like(initial[:1]),
            return_recurrent_state=True,
        )
        continuing_agent = policy._get_action_and_value_impl(
            observations[1:], masks={
                name: value[1:] for name, value in masks.items()
            }, deterministic=deterministic,
            semantic_state=semantic_policy_state(1),
            recurrent_state=initial[1:],
            return_recurrent_state=True,
        )

    torch.testing.assert_close(batched[-1][0], reset_agent[-1][0])
    torch.testing.assert_close(batched[-1][1], continuing_agent[-1][0])
