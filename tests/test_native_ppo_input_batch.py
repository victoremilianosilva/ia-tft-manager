import numpy as np
import pytest
import torch

from action_contract import ACTION_DIMS, MASK_SHAPES
from native_ppo_input import (
    NativePPOInputBatch,
    PackedActionMaskViews,
    build_native_rollout_transition_metadata,
)
from policy import TFTPolicy
from rollout import RolloutBuffer
from semantic_observation import (
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_ITEM_OFFSET,
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_TRAIT_SLOTS,
)


def _projection(lobbies=2):
    agents = lobbies * 8
    return {
        "numeric": np.zeros((agents, SEMANTIC_NUMERIC_DIM), dtype=np.float32),
        "champion_ids": np.zeros((agents, SEMANTIC_ENTITY_SLOTS), dtype=np.int64),
        "trait_ids": np.zeros(
            (agents, SEMANTIC_ENTITY_SLOTS, SEMANTIC_TRAIT_SLOTS),
            dtype=np.int64,
        ),
        "identities": [{"episode_id": 1, "round": 1, "player_id": index % 8} for index in range(agents)],
        "hashes": ["0" * 64 for _ in range(agents)],
        "entity_identity": [{"occupied": [False] * SEMANTIC_ENTITY_SLOTS} for _ in range(agents)],
        "composition_candidates": [[None for _ in range(8)] for _ in range(lobbies)],
        "contract_id": "tft.ppo.semantic-native-state.v9",
        "contract_hash": "1" * 64,
    }


def _native_projection(lobbies=1):
    projection = _projection(lobbies)
    numeric = projection["numeric"].reshape(lobbies, 8, SEMANTIC_NUMERIC_DIM)
    projection["numeric"] = numeric
    projection["champion_ids"] = projection["champion_ids"].reshape(lobbies, 8, SEMANTIC_ENTITY_SLOTS)
    projection["trait_ids"] = projection["trait_ids"].reshape(
        lobbies, 8, SEMANTIC_ENTITY_SLOTS, SEMANTIC_TRAIT_SLOTS
    )
    fields = (
        ("components", 10, (10,)),
        ("inventory", 9 * 17, (9, 17)),
        ("recipes", 100 * 17, (100, 17)),
        ("inventory_target_fit", 9 * 37, (9, 37)),
        ("recipe_target_fit", 100 * 37, (100, 37)),
        ("anvil_state", 3, (3,)),
        ("anvil_options", 9 * 11, (9, 11)),
    )
    offset = SEMANTIC_ITEM_OFFSET
    blocks = {}
    for name, width, shape in fields:
        block = numeric[..., offset:offset + width].reshape((lobbies, 8) + shape)
        block.setflags(write=False)
        blocks[name] = block
        offset += width
    projection["item_blocks"] = blocks
    return projection


def test_native_ppo_input_batch_preserves_aligned_zero_copy_carriers():
    lobbies = 2
    observations = np.zeros((lobbies, 8, 1), dtype=np.float32)
    packed_masks = np.zeros((lobbies, 8, 1280), dtype=np.bool_)
    projection = _native_projection(lobbies)
    batch = NativePPOInputBatch.from_projection(
        observations, packed_masks, projection, torch.device("cpu")
    )

    assert batch.observations.shape == (lobbies * 8, 1)
    assert batch.masks["type_mask"].shape == (lobbies * 8, 9)
    assert batch.masks["board_move_target_masks"].shape == (lobbies * 8, 28, 28)
    assert batch.semantic_state["numeric"].shape == (lobbies * 8, SEMANTIC_NUMERIC_DIM)
    assert batch.semantic_state["items"]["trait_ids"].shape == (
        lobbies * 8, SEMANTIC_ENTITY_SLOTS, SEMANTIC_TRAIT_SLOTS
    )
    assert np.shares_memory(batch.observations.numpy(), observations)
    assert np.shares_memory(batch.masks["type_mask"].numpy(), packed_masks)
    assert np.shares_memory(batch.semantic_state["numeric"].numpy(), projection["numeric"])
    assert len(batch.identities) == lobbies * 8
    assert len(batch.hashes) == lobbies * 8
    assert batch.contract_id == "tft.ppo.semantic-native-state.v9"
    assert isinstance(batch.masks, PackedActionMaskViews)
    assert not isinstance(batch.masks, dict)
    assert len(tuple(batch.masks.items())) == len(MASK_SHAPES)
    assert torch.equal(
        batch.masks["board_move_target_masks"],
        torch.zeros((lobbies * 8, 28, 28), dtype=torch.bool),
    )




def test_native_ppo_input_keeps_missing_legacy_candidate_sidecar_unavailable():
    projection = _native_projection(1)
    projection.pop("composition_candidates")
    batch = NativePPOInputBatch.from_projection(
        np.zeros((1, 8, 1), dtype=np.float32),
        np.zeros((1, 8, 1280), dtype=np.bool_),
        projection,
        torch.device("cpu"),
    )
    assert batch.semantic_state["composition_candidates"] == [None] * 8


def test_native_ppo_input_preserves_fresh_composition_candidate_sidecar():
    projection = _native_projection(1)
    candidate_set = {
        "schema_version": 1,
        "match_id": 1,
        "player_id": 3,
        "round": 1,
        "source_sequence": 6,
        "producer": "NativeStrategicCompositionGenerator",
        "valid": True,
        "has_options": True,
        "options": [{
            "composition_identity": "native:TraitA",
            "direction": "TraitA",
            "candidate_unit_ids": [17, 18],
            "main_carry_id": 17,
            "anchor_value": 0.8,
            "transition_cost": 0.2,
            "contestation": 0.1,
        }],
    }
    projection["identities"][3]["strategic_owner_provenance"] = {
        "strategic_context_sequence": 6,
    }
    projection["composition_candidates"][0][3] = candidate_set
    batch = NativePPOInputBatch.from_projection(
        np.zeros((1, 8, 1), dtype=np.float32),
        np.zeros((1, 8, 1280), dtype=np.bool_),
        projection,
        torch.device("cpu"),
    )
    assert batch.semantic_state["composition_candidates"][3] == candidate_set
    assert batch.semantic_state["composition_candidates"][2] is None
    candidate_features = batch.semantic_state["composition_candidate_features"]
    candidate_mask = batch.semantic_state["composition_candidate_mask"]
    candidate_identities = batch.semantic_state["composition_candidate_identities"]
    assert candidate_features.shape == (8, 32, 16)
    assert candidate_mask.shape == (8, 32)
    assert candidate_mask[3, 0]
    assert candidate_mask.sum().item() == 1
    assert candidate_identities[3][0] == "native:TraitA"
    assert candidate_features[3, 0, 0].item() == pytest.approx(0.016)


def test_native_ppo_input_rejects_stale_composition_candidate_sidecar():
    projection = _native_projection(1)
    projection["identities"][3]["strategic_owner_provenance"] = {
        "strategic_context_sequence": 6,
    }
    projection["composition_candidates"][0][3] = {
        "schema_version": 1,
        "match_id": 1,
        "player_id": 3,
        "round": 0,
        "source_sequence": 6,
        "valid": True,
        "options": [],
    }
    with pytest.raises(ValueError, match="identity, freshness, or schema"):
        NativePPOInputBatch.from_projection(
            np.zeros((1, 8, 1), dtype=np.float32),
            np.zeros((1, 8, 1280), dtype=np.bool_),
            projection,
            torch.device("cpu"),
        )


def test_native_ppo_input_copies_only_readonly_observation_carriers():
    observations = np.zeros((1, 8, 1), dtype=np.float32)
    observations.setflags(write=False)
    masks = np.zeros((1, 8, 1280), dtype=np.bool_)

    batch = NativePPOInputBatch.from_projection(
        observations, masks, _native_projection(1), torch.device("cpu")
    )

    assert batch.observations.shape == (8, 1)
    assert not np.shares_memory(batch.observations.numpy(), observations)
    assert batch.observations.is_contiguous()


def test_native_ppo_input_batch_rejects_misaligned_mask_contract():
    observations = np.zeros((1, 8, 1), dtype=np.float32)
    masks = np.zeros((1, 8, 1279), dtype=np.bool_)
    with pytest.raises(ValueError, match="Native action masks"):
        NativePPOInputBatch.from_projection(
            observations, masks, _native_projection(1), torch.device("cpu")
        )


def test_native_ppo_input_batch_rejects_incomplete_semantic_projection():
    observations = np.zeros((1, 8, 1), dtype=np.float32)
    masks = np.zeros((1, 8, 1280), dtype=np.bool_)
    projection = _native_projection(1)
    projection["trait_ids"] = np.zeros((8, SEMANTIC_ENTITY_SLOTS), dtype=np.int64)
    with pytest.raises(ValueError, match="semantic trait_ids"):
        NativePPOInputBatch.from_projection(
            observations, masks, projection, torch.device("cpu")
        )


def test_native_ppo_input_batch_preserves_compact_identity_and_rollout_handles():
    class NativeEventCarrier:
        validated = False
        def __len__(self):
            return 1
        def validate_for_rollout(self):
            self.validated = True
        def __getitem__(self, _index):
            raise AssertionError("PPO input validation must not materialize event mappings.")

    event_carrier = NativeEventCarrier()
    payload = {
        "contract_id": "tft.native-ppo-input",
        "contract_version": 2,
        "kind": "step",
        "observations": np.zeros((1, 8, 1), dtype=np.float32),
        "action_masks": np.zeros((1, 8, 1280), dtype=np.bool_),
        "semantic_projection": _native_projection(1),
        "rollout_action_contexts": event_carrier,
        "decision_identities": [object()],
    }
    batch = NativePPOInputBatch.from_native_payload(payload, torch.device("cpu"))

    assert not hasattr(batch, "action_contexts")
    assert batch.rollout_action_contexts is event_carrier
    assert event_carrier.validated
    assert batch.decision_identities is payload["decision_identities"]
    assert not hasattr(batch, "spatial_contexts")
    assert "action_contexts" not in batch.semantic_state
    assert "decision_identities" not in batch.semantic_state
    assert "spatial_contexts" not in batch.semantic_state
    for name in (
        "components",
        "inventory",
        "recipes",
        "inventory_target_fit",
        "recipe_target_fit",
        "anvil_options",
    ):
        native_view = payload["semantic_projection"]["item_blocks"][name]
        policy_tensor = batch.semantic_state["items"][name]
        policy_view = policy_tensor.numpy()
        assert np.shares_memory(policy_view, native_view)
        assert (
            policy_tensor.untyped_storage().data_ptr()
            == batch.semantic_state["numeric"].untyped_storage().data_ptr()
        )
    assert np.shares_memory(
        batch.semantic_state["items"]["anvil_kind_features"].numpy(),
        payload["semantic_projection"]["item_blocks"]["anvil_state"],
    )



def test_native_ppo_input_accepts_lazy_indexed_decision_identity_carrier():
    class LazyContexts:
        def __init__(self):
            self.accessed = []

        def __len__(self):
            return 2

        def __getitem__(self, index):
            self.accessed.append(index)
            return f"context-{index}"

    contexts = LazyContexts()
    class NativeEventCarrier:
        validated = False
        def __len__(self):
            return 2
        def validate_for_rollout(self):
            self.validated = True
        def __getitem__(self, _index):
            raise AssertionError("Native event carrier must not be indexed on the PPO path.")
    event_carrier = NativeEventCarrier()
    payload = {
        "contract_id": "tft.native-ppo-input",
        "contract_version": 2,
        "kind": "step",
        "observations": np.zeros((2, 8, 1), dtype=np.float32),
        "action_masks": np.zeros((2, 8, 1280), dtype=np.bool_),
        "semantic_projection": _native_projection(2),
        "rollout_action_contexts": event_carrier,
        "decision_identities": contexts,
    }

    batch = NativePPOInputBatch.from_native_payload(payload, torch.device("cpu"))

    assert batch.decision_identities is contexts
    assert contexts.accessed == []
    assert batch.decision_identities[1] == "context-1"
    assert contexts.accessed == [1]


def test_tft_policy_resolves_typed_native_input_as_one_contract():
    observations = np.zeros((1, 8, 1), dtype=np.float32)
    masks = np.zeros((1, 8, 1280), dtype=np.bool_)
    batch = NativePPOInputBatch.from_projection(
        observations, masks, _native_projection(1), torch.device("cpu")
    )

    resolved_obs, resolved_masks, resolved_semantic = TFTPolicy._resolve_native_ppo_input(
        None, None, None, batch
    )
    assert resolved_obs is batch.observations
    assert resolved_masks is batch.masks
    assert resolved_semantic is batch.semantic_state

    with pytest.raises(ValueError, match="not both"):
        TFTPolicy._resolve_native_ppo_input(
            batch.observations, None, None, batch
        )


def test_packed_action_mask_views_are_lazy_contract_mapping_over_one_owner():
    packed = torch.zeros((16, 1280), dtype=torch.bool)
    packed[3, 0] = True
    packed[7, 9:37] = True
    masks = PackedActionMaskViews(packed)

    assert set(masks) == set(MASK_SHAPES)
    assert len(masks) == len(MASK_SHAPES)
    type_view = masks["type_mask"]
    assert type_view.shape == (16, 9)
    assert type_view[3, 0]
    assert masks["type_mask"] is type_view
    assert masks._views.count(None) == len(MASK_SHAPES) - 1
    assert masks["shop_mask"].shape == (16, 5)
    assert masks["bench_source_mask"].shape == (16, 9)
    assert masks["type_mask"].untyped_storage().data_ptr() == packed.untyped_storage().data_ptr()

    with pytest.raises(KeyError):
        _ = masks["unknown_mask"]


def test_packed_action_mask_views_reject_invalid_carrier():
    with pytest.raises(TypeError, match="bool"):
        PackedActionMaskViews(torch.zeros((8, 1280), dtype=torch.float32))
    with pytest.raises(ValueError, match="width"):
        PackedActionMaskViews(torch.zeros((8, 1279), dtype=torch.bool))


def test_native_rollout_transition_metadata_uses_aligned_native_carriers():
    observations = np.zeros((1, 8, 1), dtype=np.float32)
    packed_masks = np.zeros((1, 8, 1280), dtype=np.bool_)
    projection = _native_projection(1)
    decision = NativePPOInputBatch.from_native_payload(
        {
            "contract_id": "tft.native-ppo-input",
            "contract_version": 2,
            "kind": "reset",
            "observations": observations,
            "action_masks": packed_masks,
            "semantic_projection": projection,
            "decision_identities": (object(),),
        },
        torch.device("cpu"),
    )
    class NativeEventCarrier:
        def __len__(self):
            return 1
        def validate_for_rollout(self):
            return None
        def __getitem__(self, _index):
            raise AssertionError("Transition metadata must retain the native event carrier.")
    action_context = NativeEventCarrier()
    next_input = NativePPOInputBatch.from_native_payload(
        {
            "contract_id": "tft.native-ppo-input",
            "contract_version": 2,
            "kind": "step",
            "observations": observations,
            "action_masks": packed_masks,
            "semantic_projection": projection,
            "decision_identities": (object(),),
            "rollout_action_contexts": action_context,
        },
        torch.device("cpu"),
    )

    rewards = {
        "total": np.full((1, 8), 0.6, dtype=np.float32),
        "action": np.full((1, 8), 0.2, dtype=np.float32),
        "combat": np.full((1, 8), 0.3, dtype=np.float32),
        "placement": np.full((1, 8), 0.1, dtype=np.float32),
    }
    metadata = build_native_rollout_transition_metadata(
        decision, next_input, reward_components=rewards
    )

    assert metadata["contract_id"] == "tft.native-rollout-transition"
    assert metadata["contract_version"] == 4
    assert metadata["reward_contract_id"] == "tft.ppo.native-reward-components"
    assert metadata["reward_components_validated"] is True
    assert not np.shares_memory(metadata["reward_components"]["total"], rewards["total"])
    np.testing.assert_array_equal(metadata["reward_components"]["total"], rewards["total"])
    default_metadata = build_native_rollout_transition_metadata(decision, next_input)
    assert default_metadata["contract_version"] == 3
    assert "reward_components" not in default_metadata
    assert metadata["decision_identities"] is decision.identities
    assert metadata["next_identities"] is next_input.identities
    assert metadata["action_contexts"] is next_input.rollout_action_contexts
    assert metadata["next_context_identities"] is next_input.decision_identities
    assert metadata["action_contract_id"] == "tft.ppo-action.v1"
    assert metadata["mask_contract_id"] == "tft.ppo-action-mask.v1"


def test_native_rollout_transition_rejects_inconsistent_reward_component_sum():
    observations = np.zeros((1, 8, 1), dtype=np.float32)
    packed_masks = np.zeros((1, 8, 1280), dtype=np.bool_)
    projection = _native_projection(1)
    decision = NativePPOInputBatch.from_projection(
        observations, packed_masks, projection, torch.device("cpu")
    )

    class NativeEventCarrier:
        def __len__(self):
            return 1
        def validate_for_rollout(self):
            return None
        def __getitem__(self, _index):
            raise AssertionError("Transition metadata must retain the native event carrier.")

    next_input = NativePPOInputBatch.from_native_payload(
        {
            "contract_id": "tft.native-ppo-input",
            "contract_version": 2,
            "kind": "step",
            "observations": observations,
            "action_masks": packed_masks,
            "semantic_projection": projection,
            "decision_identities": (object(),),
            "rollout_action_contexts": NativeEventCarrier(),
        },
        torch.device("cpu"),
    )
    rewards = {
        "total": np.full((1, 8), 0.6, dtype=np.float32),
        "action": np.full((1, 8), 0.2, dtype=np.float32),
        "combat": np.full((1, 8), 0.3, dtype=np.float32),
        "placement": np.full((1, 8), 0.2, dtype=np.float32),
    }
    with pytest.raises(ValueError, match="diverges from action"):
        build_native_rollout_transition_metadata(
            decision, next_input, reward_components=rewards
        )


@pytest.mark.skipif(not torch.cuda.is_available(), reason="CUDA runner unavailable")
def test_native_ppo_input_and_rollout_stay_on_cuda_without_minibatch_host_roundtrip():
    device = torch.device("cuda")
    observations = np.zeros((1, 8, 1), dtype=np.float32)
    packed_masks = np.zeros((1, 8, 1280), dtype=np.bool_)
    batch = NativePPOInputBatch.from_projection(
        observations, packed_masks, _native_projection(1), device
    )
    batch.masks["type_mask"][:, 0] = True
    batch.masks["shop_mask"][:, 0] = True

    policy = TFTPolicy(obs_dim=1, action_dims=ACTION_DIMS, hidden_size=32).to(device)
    actions, logprobs, _, values = policy.get_action_and_value(
        native_input=batch,
        deterministic=True,
        compute_entropy=False,
    )
    assert actions.device == device
    assert logprobs.device == device
    assert values.device == device
    assert batch.observations.device == device
    assert batch.masks.packed_tensor.device == device
    assert batch.semantic_state["numeric"].device == device
    assert batch.semantic_state["champion_ids"].device == device
    assert batch.semantic_state["items"]["trait_ids"].device == device
    assert (
        batch.semantic_state["items"]["inventory"].untyped_storage().data_ptr()
        == batch.semantic_state["numeric"].untyped_storage().data_ptr()
    )

    rollout = RolloutBuffer(1, 8, 1, len(ACTION_DIMS), device)
    rollout.add(
        obs=batch.observations,
        actions=actions,
        logprobs=logprobs,
        rewards=torch.zeros(8, device=device),
        dones=torch.zeros(8, device=device),
        values=values.reshape(-1),
        masks_dict=batch.masks,
        semantic_state=batch.semantic_state,
    )
    rollout.compute_returns_and_advantages(
        next_value=torch.zeros(8, device=device),
        next_done=torch.zeros(8, device=device),
    )
    minibatch = next(rollout.get_batches(batch_size=8))
    assert all(
        tensor.device == device
        for tensor in (
            minibatch["obs"],
            minibatch["actions"],
            minibatch["logprobs"],
            minibatch["advantages"],
            minibatch["returns"],
            minibatch["semantic_state"]["numeric"],
            minibatch["masks"]["type_mask"],
        )
    )



def test_policy_only_trusts_item_views_inside_the_validated_numeric_carrier():
    backing = torch.zeros(SEMANTIC_NUMERIC_DIM + 2, dtype=torch.float32)
    numeric = backing[:SEMANTIC_NUMERIC_DIM].view(1, SEMANTIC_NUMERIC_DIM)
    unrelated_alias = backing[SEMANTIC_NUMERIC_DIM:].view(1, 2)
    unrelated_alias[0, 0] = float("nan")
    semantic_state = {
        "contract_id": "tft.ppo.semantic-native-state.v9",
        "numeric": numeric,
        "items": {"external_alias": unrelated_alias},
    }

    with pytest.raises(ValueError, match="external_alias"):
        TFTPolicy._validate_semantic_state_finite(
            semantic_state, torch.zeros((1, 1), dtype=torch.float32)
        )


@pytest.mark.parametrize("mutation", ["missing", "unexpected"])
def test_native_ppo_input_rejects_noncanonical_item_block_keys(mutation):
    projection = _native_projection(1)
    if mutation == "missing":
        projection["item_blocks"].pop("recipes")
    else:
        projection["item_blocks"]["unexpected"] = np.empty((1,), dtype=np.float32)

    with pytest.raises(ValueError, match="item block views are incomplete"):
        NativePPOInputBatch.from_projection(
            np.zeros((1, 8, 1), dtype=np.float32),
            np.zeros((1, 8, 1280), dtype=np.bool_),
            projection,
            torch.device("cpu"),
        )
