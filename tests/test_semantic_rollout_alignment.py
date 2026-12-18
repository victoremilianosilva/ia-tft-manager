import torch
import pytest

from action_contract import (
    MASK_SHAPES,
)
from native_ppo_input import PackedActionMaskViews
from rollout import RolloutBuffer
from semantic_fixtures import semantic_item_views
from semantic_observation import (
    SEMANTIC_ENTITY_SLOTS, SEMANTIC_NUMERIC_DIM, SEMANTIC_STATE_CONTRACT_ID
)


def test_rollout_keeps_semantic_projection_aligned_with_each_transition():
    batch_size = 2
    buffer = RolloutBuffer(
        num_steps=1,
        num_envs=batch_size,
        obs_dim=1,
        action_dim=6,
        device="cpu",
    )
    masks = {
        name: torch.zeros((batch_size, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    masks["type_mask"][:, 6] = True
    semantic_numeric = torch.zeros((batch_size, SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
    native_trait_ids = torch.zeros(
        (batch_size, SEMANTIC_ENTITY_SLOTS, 10), dtype=torch.long
    )
    native_trait_ids[:, 0, 0] = torch.tensor([1234, 4321])
    semantic_numeric[:, 70 + 29] = native_trait_ids[:, 0, 0].float() / 65536.0
    semantic = {
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "numeric": semantic_numeric,
        "items": semantic_item_views(
            semantic_numeric, trait_ids=native_trait_ids
        ),
        "champion_ids": torch.arange(
            batch_size * SEMANTIC_ENTITY_SLOTS, dtype=torch.long
        ).reshape(batch_size, SEMANTIC_ENTITY_SLOTS),
    }
    actions = torch.zeros(batch_size, 6, dtype=torch.long)
    actions[:, 0] = 6
    buffer.add(
        torch.zeros(batch_size, 1),
        actions,
        torch.zeros(batch_size),
        torch.zeros(batch_size),
        torch.zeros(batch_size),
        torch.zeros(batch_size),
        PackedActionMaskViews(torch.cat(
            [masks[name].reshape(batch_size, -1) for name in MASK_SHAPES], dim=1
        )),
        semantic_state=semantic,
    )

    # Omitted optional carriers must retain the historical zero/valid defaults.
    assert buffer.trajectory_valid[0].all()
    assert buffer.optimization_valid[0].all()
    assert not buffer.episode_starts[0].any()
    assert not buffer.recurrent_states[0].any()
    assert not buffer.composition_candidate_features[0].any()
    assert not buffer.composition_candidate_mask[0].any()

    batch = next(buffer.get_batches(batch_size=batch_size))
    # Minibatch order is intentionally shuffled; compare identity-bound rows
    # after sorting by the first champion ID, not by their original batch slot.
    expected_order = torch.argsort(semantic["champion_ids"][:, 0])
    batch_order = torch.argsort(batch["semantic_state"]["champion_ids"][:, 0])
    actual = batch["semantic_state"]["champion_ids"][batch_order]
    expected = semantic["champion_ids"][expected_order]
    assert torch.equal(actual, expected)
    actual_trait_ids = batch["semantic_state"]["items"]["trait_ids"][batch_order]
    expected_trait_ids = native_trait_ids[expected_order]
    assert torch.equal(actual_trait_ids, expected_trait_ids)
    actual_numeric = batch["semantic_state"]["numeric"][batch_order]
    assert torch.equal(actual_numeric, semantic["numeric"][expected_order])


def test_rollout_rejects_semantic_projection_shape_and_non_finite_values():
    buffer = RolloutBuffer(
        num_steps=1,
        num_envs=1,
        obs_dim=1,
        action_dim=6,
        device="cpu",
    )
    masks = {
        name: torch.zeros((1, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    masks["type_mask"][:, 6] = True
    invalid_numeric = torch.full((1, SEMANTIC_NUMERIC_DIM), float("nan"))
    invalid = {
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "numeric": invalid_numeric,
        "champion_ids": torch.zeros((1, SEMANTIC_ENTITY_SLOTS), dtype=torch.long),
        "items": semantic_item_views(invalid_numeric),
    }
    try:
        actions = torch.zeros(1, 6, dtype=torch.long)
        actions[:, 0] = 6
        buffer.add(
            torch.zeros(1, 1),
            actions,
            torch.zeros(1),
            torch.zeros(1),
            torch.zeros(1),
            torch.zeros(1),
            PackedActionMaskViews(torch.cat(
                [masks[name].reshape(1, -1) for name in MASK_SHAPES], dim=1
            )),
            semantic_state=invalid,
        )
    except ValueError as exc:
        assert "NaN" in str(exc)
    else:
        raise AssertionError("non-finite semantic state must be rejected")

def test_production_rollout_rejects_missing_semantic_state():
    buffer = RolloutBuffer(
        num_steps=1,
        num_envs=1,
        obs_dim=1,
        action_dim=6,
        device="cpu",
    )
    masks = {
        name: torch.zeros((1, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    masks["type_mask"][:, 6] = True
    actions = torch.zeros(1, 6, dtype=torch.long)
    actions[:, 0] = 6

    try:
        buffer.add(
            torch.zeros(1, 1), actions, torch.zeros(1), torch.zeros(1),
            torch.zeros(1), torch.zeros(1),
            PackedActionMaskViews(torch.cat(
                [masks[name].reshape(1, -1) for name in MASK_SHAPES], dim=1
            )),
        )
    except ValueError as exc:
        assert "semantic-state v9 contract" in str(exc)
    else:
        raise AssertionError("production rollout must reject a missing semantic state")


def test_rollout_packs_all_action_masks_and_minibatch_exposes_shared_views():
    batch_size = 2
    buffer = RolloutBuffer(
        num_steps=1,
        num_envs=batch_size,
        obs_dim=1,
        action_dim=6,
        device="cpu",
    )
    masks = {
        name: torch.zeros((batch_size, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    masks["type_mask"][:, 6] = True
    masks["item_component_pair_masks"][:, 2, 7] = True
    actions = torch.zeros(batch_size, 6, dtype=torch.long)
    actions[:, 0] = 6

    # Public named masks are views into one rollout allocation.
    rollout_views = buffer.masks
    storage_ids = {
        tensor.untyped_storage().data_ptr()
        for tensor in rollout_views.values()
    }
    assert len(storage_ids) == 1
    assert next(iter(storage_ids)) == buffer._mask_buffer.untyped_storage().data_ptr()

    packed_masks = torch.cat(
        [masks[name].reshape(batch_size, -1) for name in MASK_SHAPES],
        dim=1,
    )
    packed_views = PackedActionMaskViews(packed_masks)
    semantic_numeric = torch.zeros((batch_size, SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
    semantic_state = {
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "numeric": semantic_numeric,
        "champion_ids": torch.zeros(
            (batch_size, SEMANTIC_ENTITY_SLOTS), dtype=torch.long
        ),
        "items": semantic_item_views(semantic_numeric),
    }
    buffer.add(
        torch.zeros(batch_size, 1),
        actions,
        torch.zeros(batch_size),
        torch.zeros(batch_size),
        torch.zeros(batch_size),
        torch.zeros(batch_size),
        packed_views,
        semantic_state=semantic_state,
    )
    assert torch.equal(buffer._mask_buffer[0], packed_masks)

    batch = next(buffer.get_batches(batch_size=batch_size))
    batch_masks = batch["masks"]
    batch_storage_ids = {
        tensor.untyped_storage().data_ptr()
        for tensor in batch_masks.values()
    }
    assert len(batch_storage_ids) == 1
    assert batch_masks["type_mask"].shape == (batch_size, 9)
    assert batch_masks["item_component_pair_masks"].shape == (batch_size, 10, 10)

    for name, expected in masks.items():
        actual = batch_masks[name]
        assert sorted(row.contiguous().numpy().tobytes() for row in actual) == sorted(
            row.contiguous().numpy().tobytes() for row in expected
        )




def test_rollout_rejects_structured_mask_mapping():
    buffer = RolloutBuffer(
        num_steps=1,
        num_envs=1,
        obs_dim=1,
        action_dim=6,
        device="cpu",
    )
    masks = {
        name: torch.zeros((1, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    semantic_numeric = torch.zeros((1, SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
    semantic_state = {
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "numeric": semantic_numeric,
        "champion_ids": torch.zeros(
            (1, SEMANTIC_ENTITY_SLOTS), dtype=torch.long
        ),
        "items": semantic_item_views(semantic_numeric),
    }
    with pytest.raises(TypeError, match="packed native action-mask carrier"):
        buffer.add(
            torch.zeros(1, 1),
            torch.zeros(1, 6, dtype=torch.long),
            torch.zeros(1),
            torch.zeros(1),
            torch.zeros(1),
            torch.zeros(1),
            masks,
            semantic_state=semantic_state,
        )

def test_rollout_storage_is_independent_from_mutated_input_carriers():
    batch_size = 2
    buffer = RolloutBuffer(
        num_steps=1, num_envs=batch_size, obs_dim=1, action_dim=6, device="cpu"
    )
    obs = torch.tensor([[1.0], [2.0]])
    actions = torch.zeros(batch_size, 6, dtype=torch.long)
    actions[:, 0] = 6
    logprobs = torch.tensor([-0.1, -0.2])
    rewards = torch.tensor([1.0, 2.0])
    dones = torch.zeros(batch_size)
    values = torch.tensor([0.3, 0.4])
    packed_width = sum(
        int(torch.tensor(shape).prod().item()) for shape in MASK_SHAPES.values()
    )
    packed_masks = torch.zeros(batch_size, packed_width, dtype=torch.bool)
    packed_masks[:, 0] = True
    semantic_numeric = torch.zeros(batch_size, SEMANTIC_NUMERIC_DIM)
    champion_ids = torch.arange(
        batch_size * SEMANTIC_ENTITY_SLOTS, dtype=torch.long
    ).reshape(batch_size, SEMANTIC_ENTITY_SLOTS)
    trait_ids = torch.zeros(batch_size, SEMANTIC_ENTITY_SLOTS, 10, dtype=torch.long)
    trait_ids[:, 0, 0] = torch.tensor([123, 456])
    candidate_features = torch.zeros(batch_size, 32, 16)
    candidate_features[:, 0, 0] = torch.tensor([0.25, 0.75])
    candidate_mask = torch.zeros(batch_size, 32, dtype=torch.bool)
    candidate_mask[:, 0] = True
    candidate_identities = [
        [f"candidate-{agent}-{slot}" for slot in range(32)]
        for agent in range(batch_size)
    ]
    recurrent_state = torch.full((batch_size, buffer.recurrent_hidden_size), 0.5)
    episode_start = torch.tensor([True, False])
    semantic = {
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "numeric": semantic_numeric,
        "champion_ids": champion_ids,
        "items": semantic_item_views(semantic_numeric, trait_ids=trait_ids),
        "composition_candidate_features": candidate_features,
        "composition_candidate_mask": candidate_mask,
        "composition_candidate_identities": candidate_identities,
    }

    buffer.add(
        obs, actions, logprobs, rewards, dones, values,
        PackedActionMaskViews(packed_masks),
        semantic_state=semantic,
        recurrent_state=recurrent_state,
        episode_start=episode_start,
    )

    expected = {
        "obs": buffer.obs[0].clone(),
        "actions": buffer.actions[0].clone(),
        "logprobs": buffer.logprobs[0].clone(),
        "rewards": buffer.rewards[0].clone(),
        "dones": buffer.dones[0].clone(),
        "values": buffer.values[0].clone(),
        "masks": buffer._mask_buffer[0].clone(),
        "numeric": buffer.semantic_numeric[0].clone(),
        "champions": buffer.semantic_champion_ids[0].clone(),
        "traits": buffer.semantic_trait_ids[0].clone(),
        "candidate_features": buffer.composition_candidate_features[0].clone(),
        "candidate_mask": buffer.composition_candidate_mask[0].clone(),
        "recurrent": buffer.recurrent_states[0].clone(),
        "episode_start": buffer.episode_starts[0].clone(),
    }

    obs.fill_(99)
    actions.fill_(99)
    logprobs.fill_(99)
    rewards.fill_(99)
    dones.fill_(1)
    values.fill_(99)
    packed_masks.logical_not_()
    semantic_numeric.fill_(99)
    champion_ids.fill_(99)
    trait_ids.fill_(99)
    candidate_features.fill_(99)
    candidate_mask.logical_not_()
    candidate_identities[0][0] = "mutated-source-identity"
    recurrent_state.fill_(99)
    episode_start.logical_not_()

    torch.testing.assert_close(buffer.obs[0], expected["obs"])
    torch.testing.assert_close(buffer.actions[0], expected["actions"])
    torch.testing.assert_close(buffer.logprobs[0], expected["logprobs"])
    torch.testing.assert_close(buffer.rewards[0], expected["rewards"])
    torch.testing.assert_close(buffer.dones[0], expected["dones"])
    torch.testing.assert_close(buffer.values[0], expected["values"])
    torch.testing.assert_close(buffer._mask_buffer[0], expected["masks"])
    torch.testing.assert_close(buffer.semantic_numeric[0], expected["numeric"])
    torch.testing.assert_close(buffer.semantic_champion_ids[0], expected["champions"])
    torch.testing.assert_close(buffer.semantic_trait_ids[0], expected["traits"])
    torch.testing.assert_close(
        buffer.composition_candidate_features[0], expected["candidate_features"]
    )
    torch.testing.assert_close(
        buffer.composition_candidate_mask[0], expected["candidate_mask"]
    )
    torch.testing.assert_close(buffer.recurrent_states[0], expected["recurrent"])
    torch.testing.assert_close(buffer.episode_starts[0], expected["episode_start"])
    assert buffer.composition_candidate_identities[0][0][0] == "candidate-0-0"


def test_rollout_tensor_conversion_reuses_already_compatible_tensor():
    buffer = RolloutBuffer(
        num_steps=1, num_envs=1, obs_dim=1, action_dim=1, device="cpu"
    )
    value = torch.ones(1, dtype=torch.float32)
    assert buffer._to_tensor(value, dtype=torch.float32) is value

