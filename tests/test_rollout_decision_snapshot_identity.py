"""Identity correlation tests for vector auto-reset and PPO rollout storage."""

import numpy as np
import pytest
import torch

from rollout import RolloutBuffer


def test_freeze_snapshot_is_deeply_immutable_and_deepcopy_shares_ownership():
    from copy import deepcopy
    from immutable_snapshot import freeze_snapshot

    source = {
        "player_id": 3,
        "units": [{"champion_id": 42, "items": [1, 2]}],
        "strategic_state": {"active_unit_ids": [42]},
    }
    frozen = freeze_snapshot(source)
    source["units"][0]["items"].append(9)

    assert isinstance(frozen, dict)
    assert isinstance(frozen["units"], list)
    assert frozen["units"][0]["items"] == [1, 2]
    assert deepcopy(frozen) is frozen
    assert deepcopy({"native_player_state": frozen})["native_player_state"] is frozen

    with pytest.raises(TypeError, match="immutable"):
        frozen["player_id"] = 4
    with pytest.raises(TypeError, match="immutable"):
        frozen["units"][0]["items"].append(3)
    with pytest.raises(TypeError, match="immutable"):
        frozen["strategic_state"]["active_unit_ids"][0] = 99

def _native_rollout_ppo_input(decision_sequence):
    from native_ppo_input import NativePPOInputBatch

    identities = [
        {
            "engine_instance_id": "engine-native",
            "episode_id": 7,
            "decision_sequence": decision_sequence,
            "player_decision_sequence": decision_sequence + player_id,
            "player_id": player_id,
            "lobby_index": 0,
        }
        for player_id in range(8)
    ]
    projection = {
        "numeric": np.zeros((1, 8, 7960), dtype=np.float32),
        "champion_ids": np.zeros((1, 8, 42), dtype=np.int64),
        "trait_ids": np.zeros((1, 8, 42, 10), dtype=np.int64),
        "identities": identities,
        "hashes": ["a" * 64 for _ in range(8)],
        "entity_identity": [{} for _ in range(8)],
        "contract_id": "tft.ppo.semantic-native-state.v9",
        "contract_hash": "b" * 64,
    }
    fields = (
        ("components", 10, (10,)),
        ("inventory", 9 * 17, (9, 17)),
        ("recipes", 100 * 17, (100, 17)),
        ("inventory_target_fit", 9 * 37, (9, 37)),
        ("recipe_target_fit", 100 * 37, (100, 37)),
        ("anvil_state", 3, (3,)),
        ("anvil_options", 9 * 11, (9, 11)),
    )
    offset = 1962
    blocks = {}
    for name, width, shape in fields:
        view = projection["numeric"][..., offset:offset + width].reshape((1, 8) + shape)
        view.setflags(write=False)
        blocks[name] = view
        offset += width
    projection["item_blocks"] = blocks
    return NativePPOInputBatch.from_projection(
        np.zeros((1, 8, 1), dtype=np.float32),
        np.zeros((1, 8, 1280), dtype=np.bool_),
        projection,
        torch.device("cpu"),
    )


def test_rollout_retains_compact_native_provenance_without_pinning_next_snapshot():
    import gc
    import weakref

    decision_input = _native_rollout_ppo_input(10)
    next_input = _native_rollout_ppo_input(11)
    action_context = {
        "contract_id": "tft.engine.action-context",
        "contract_version": 1,
        "engine_instance_id": "engine-native",
        "episode_id": 7,
        "decision_sequence": 11,
        "player_decision_sequences": tuple(range(11, 19)),
        "action_mask_contract_id": "tft.engine.action-mask",
        "action_mask_contract_version": 1,
        "action_mask_layout": (("move", 7),),
        "action_traces": [{} for _ in range(8)],
        "action_outcome_events": [
            {
                "contract_id": "tft.engine.action-outcome-event",
                "contract_version": 1,
                "event_id": f"engine-native/episode/7/decision/{10 + player_id}/player/{player_id}/action",
                "engine_instance_id": "engine-native",
                "episode_id": 7,
                "player_id": player_id,
                "source_player_decision_sequence": 10 + player_id,
                "outcome_player_decision_sequence": 11 + player_id,
                "action_type": 6,
                "handler_applied": True,
                "execution_status": "applied",
                "effective_action": [6, 0, 0, 0, 0, 0],
                "economic_reward": 0.01,
            }
            for player_id in range(8)
        ],
        "temporal_events": [],
    }
    class FakeNativeDecisionIdentity:
        engine_instance_id = "engine-native"
        episode_id = 7
        snapshot_sequence = 11
        player_count = 8

    next_context_identity = FakeNativeDecisionIdentity()
    class FakeNativeRolloutEventCarrier:
        def __init__(self, rows):
            self.rows = rows

        def __len__(self):
            return len(self.rows)

        def __getitem__(self, index):
            return self.rows[index]

        def validate_for_rollout(self):
            for row in self.rows:
                assert row["contract_id"] == "tft.engine.action-context"
                assert row["contract_version"] == 1
                assert len(row["action_traces"]) == 8
                assert len(row["action_outcome_events"]) == 8
                assert isinstance(row["temporal_events"], (list, tuple))

    action_contexts = FakeNativeRolloutEventCarrier((action_context,))
    native_metadata = {
        "contract_id": "tft.native-rollout-transition",
        "contract_version": 4,
        "reward_contract_id": "tft.ppo.native-reward-components",
        "reward_contract_version": 1,
        "reward_components_validated": True,
        "reward_components": {
            "total": np.full((1, 8), 0.6, dtype=np.float32),
            "action": np.full((1, 8), 0.2, dtype=np.float32),
            "combat": np.full((1, 8), 0.3, dtype=np.float32),
            "placement": np.full((1, 8), 0.1, dtype=np.float32),
        },
        "decision_identities": decision_input.identities,
        "decision_hashes": decision_input.hashes,
        "decision_entity_identity": decision_input.entity_identity,
        "decision_contract_id": decision_input.contract_id,
        "decision_contract_hash": decision_input.contract_hash,
        "action_contexts": action_contexts,
        "next_identities": next_input.identities,
        "next_hashes": next_input.hashes,
        "next_entity_identity": next_input.entity_identity,
        "next_contract_id": next_input.contract_id,
        "next_contract_hash": next_input.contract_hash,
        "next_context_identities": (next_context_identity,),
    }
    buffer = RolloutBuffer(
        num_steps=1,
        num_envs=8,
        obs_dim=1,
        action_dim=6,
        device=torch.device("cpu"),
    )

    buffer.add(
        obs=decision_input.observations,
        actions=torch.zeros((8, 6), dtype=torch.long),
        logprobs=torch.zeros(8),
        rewards=torch.zeros(8),
        dones=torch.zeros(8),
        values=torch.zeros(8),
        masks_dict=decision_input.masks,
        semantic_state=decision_input.semantic_state,
        native_metadata=native_metadata,
    )

    legacy_metadata = dict(native_metadata)
    legacy_metadata["contract_version"] = 3
    for key in (
        "reward_contract_id", "reward_contract_version",
        "reward_components_validated", "reward_components",
    ):
        legacy_metadata.pop(key, None)
    legacy_buffer = RolloutBuffer(
        num_steps=1,
        num_envs=8,
        obs_dim=1,
        action_dim=6,
        device=torch.device("cpu"),
    )
    legacy_buffer.add(
        obs=decision_input.observations,
        actions=torch.zeros((8, 6), dtype=torch.long),
        logprobs=torch.zeros(8),
        rewards=torch.zeros(8),
        dones=torch.zeros(8),
        values=torch.zeros(8),
        masks_dict=decision_input.masks,
        semantic_state=decision_input.semantic_state,
        native_metadata=legacy_metadata,
    )
    assert legacy_buffer.get_transition_metadata(0, 3)["reward_components"] is None

    mismatched_metadata = dict(native_metadata)
    mismatched_metadata["decision_contract_hash"] = "0" * 64
    rejected_buffer = RolloutBuffer(
        num_steps=1,
        num_envs=8,
        obs_dim=1,
        action_dim=6,
        device=torch.device("cpu"),
    )
    with pytest.raises(ValueError, match="decision contract does not match"):
        rejected_buffer.add(
            obs=decision_input.observations,
            actions=torch.zeros((8, 6), dtype=torch.long),
            logprobs=torch.zeros(8),
            rewards=torch.zeros(8),
            dones=torch.zeros(8),
            values=torch.zeros(8),
            masks_dict=decision_input.masks,
            semantic_state=decision_input.semantic_state,
            native_metadata=mismatched_metadata,
        )

    next_context_identity_ref = weakref.ref(next_context_identity)
    transition = buffer.get_transition_metadata(0, 3)
    retained = transition["native_metadata"]
    assert transition["action_outcome_event"]["event_id"] == (
        "engine-native/episode/7/decision/13/player/3/action"
    )
    assert transition["outcome_snapshot_identity"]["decision_sequence"] == 11
    assert transition["outcome_snapshot_identity"]["player_decision_sequence"] == 14
    assert transition["reward_components"] == {
        "total": pytest.approx(0.6),
        "action": pytest.approx(0.2),
        "combat": pytest.approx(0.3),
        "placement": pytest.approx(0.1),
    }
    assert retained["reward_components"]["total"] is native_metadata["reward_components"]["total"]
    assert retained is not native_metadata
    assert "next_context_identities" not in retained
    assert "decision_input" not in retained
    assert "next_input" not in retained
    assert retained["decision_identities"] is decision_input.identities
    assert retained["decision_hashes"] is decision_input.hashes
    assert retained["decision_entity_identity"] is decision_input.entity_identity
    assert retained["next_identities"] is next_input.identities
    assert retained["next_hashes"] is next_input.hashes
    assert retained["next_entity_identity"] is next_input.entity_identity
    assert len(retained["decision_identities"]) == 8
    assert len(retained["next_hashes"]) == 8
    assert retained["action_contexts"] is action_contexts
    assert retained["action_contexts"][0] is action_context
    assert retained["action_contexts"][0]["engine_instance_id"] == "engine-native"
    assert retained["action_contexts"][0]["episode_id"] == 7
    assert retained["action_contexts"][0]["decision_sequence"] == 11
    assert retained["action_contexts"][0]["player_decision_sequences"] == tuple(range(11, 19))
    assert retained["action_contexts"][0]["player_decision_sequences"] is action_context["player_decision_sequences"]
    assert retained["action_contexts"][0]["action_mask_contract_id"] == "tft.engine.action-mask"
    assert retained["action_contexts"][0]["action_mask_layout"] is action_context["action_mask_layout"]
    assert retained["action_contexts"][0]["action_outcome_events"] is action_context["action_outcome_events"]
    action_event = action_context["action_outcome_events"][3]
    original_source_sequence = action_event["source_player_decision_sequence"]
    action_event["source_player_decision_sequence"] = 999
    with pytest.raises(ValueError, match="exact PPO transition identity"):
        buffer.get_transition_metadata(0, 3)
    action_event["source_player_decision_sequence"] = original_source_sequence
    original_outcome_sequence = action_event["outcome_player_decision_sequence"]
    action_event["outcome_player_decision_sequence"] = 999
    with pytest.raises(ValueError, match="exact PPO transition identity"):
        buffer.get_transition_metadata(0, 3)
    action_event["outcome_player_decision_sequence"] = original_outcome_sequence

    assert retained["action_contexts"][0]["temporal_events"] is action_context["temporal_events"]

    transition = buffer.get_transition_metadata(0, 3)
    assert transition["native_metadata"] is retained
    assert transition["lobby_index"] == 0
    assert transition["player_index"] == 3
    assert transition["decision_identity"] is retained["decision_identities"][3]
    assert transition["next_identity"] is retained["next_identities"][3]
    assert transition["action_context"]["action_outcome_events"] is action_context["action_outcome_events"]
    assert "next_snapshot" not in transition

    del legacy_buffer, legacy_metadata
    del native_metadata, mismatched_metadata, next_context_identity
    gc.collect()
    assert next_context_identity_ref() is None

    buffer.reset()
    with pytest.raises(IndexError, match="step_index"):
        buffer.get_transition_metadata(0, 0)
