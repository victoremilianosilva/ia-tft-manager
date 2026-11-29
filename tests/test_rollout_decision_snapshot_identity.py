"""Identity correlation tests for vector auto-reset and PPO rollout storage."""

import numpy as np
import pytest
import torch

from action_contract import MASK_SHAPES
from rollout import RolloutBuffer
from vector_lobby_env import LobbyVectorEnv


class FakeIdentityEnv:
    def __init__(self):
        self.episode_id = 0
        self.decision_sequence = 0
        self.player_decision_sequences = [0] * 8
        self.players = [
            type("Player", (), {"alive": True})() for _ in range(8)
        ]
        self._metadata = None

    def reset(self):
        self.episode_id += 1
        self.decision_sequence += 1
        self.player_decision_sequences = [value + 1 for value in self.player_decision_sequences]
        self._metadata = {
            "engine_instance_id": "engine-A",
            "episode_id": self.episode_id,
            "decision_sequence": self.decision_sequence,
            "player_decision_sequences": list(self.player_decision_sequences),
            "round": 0,
            "stage": 1,
            "snapshot_kind": "reset",
        }
        return np.full((8, 3), self.episode_id, dtype=np.float32)

    def get_snapshot_metadata(self):
        return dict(self._metadata)

    def step(self, _actions):
        self.decision_sequence += 1
        self.player_decision_sequences = [value + 1 for value in self.player_decision_sequences]
        self._metadata = {
            "engine_instance_id": "engine-A",
            "episode_id": self.episode_id,
            "decision_sequence": self.decision_sequence,
            "player_decision_sequences": list(self.player_decision_sequences),
            "round": 5,
            "stage": 2,
            "snapshot_kind": "step",
        }
        return (
            np.full((8, 3), 99, dtype=np.float32),
            np.full(8, 0.75, dtype=np.float32),
            True,
            {
                "decision_snapshot": dict(self._metadata),
                "players": [{"player_id": i, "alive": True} for i in range(8)],
                "action_trace": [
                    {
                        "player_id": player_id,
                        "requested_action": [6, 0, 0, 0, 0, 0],
                        "effective_action": [6, 0, 0, 0, 0, 0],
                        "handler_applied": True,
                        "status_reason": "applied",
                    }
                    for player_id in range(8)
                ],
                "action_outcome_events": [
                    {
                        "contract_id": "tft.engine.action-outcome-event",
                        "contract_version": 1,
                        "event_id": f"engine-A/episode/{self.episode_id}/decision/{self.player_decision_sequences[player_id] - 1}/player/{player_id}/action",
                        "engine_instance_id": "engine-A",
                        "episode_id": self.episode_id,
                        "player_id": player_id,
                        "source_player_decision_sequence": self.player_decision_sequences[player_id] - 1,
                        "outcome_player_decision_sequence": self.player_decision_sequences[player_id],
                        "requested_action": [6, 0, 0, 0, 0, 0],
                        "normalized_action": [6, 0, 0, 0, 0, 0],
                        "effective_action": [6, 0, 0, 0, 0, 0],
                        "mask_permitted": True,
                        "preflight_accepted": True,
                        "handler_applied": True,
                        "decision_advanced": True,
                        "execution_status": "applied",
                        "affected_unit_uuids": [],
                        "status_reason": "applied",
                    }
                    for player_id in range(8)
                ],
            },
        )

    def get_public_state(self):
        return {"players": [], "round": 5}

    def close(self):
        pass


def test_terminal_auto_reset_keeps_transition_and_next_episode_identity_separate():
    env = LobbyVectorEnv([FakeIdentityEnv])
    try:
        initial_obs = env.reset()
        assert np.all(initial_obs == 1)
        assert env.get_snapshot_metadata()[0]["episode_id"] == 1

        observations, rewards, dones, infos = env.step(
            [[{"type": 6} for _ in range(8)]]
        )

        assert np.all(observations == 2)
        assert np.all(rewards == 0.75)
        assert np.all(dones)

        info = infos[0]
        assert info["step_result_snapshot"]["episode_id"] == 1
        assert info["step_result_snapshot"]["round"] == 5
        assert info["step_result_snapshot"]["decision_sequence"] == 2
        assert info["step_result_snapshot"]["player_decision_sequences"] == [2] * 8
        assert len(info["action_trace"]) == 8
        assert info["action_trace"][0]["handler_applied"] is True
        assert info["next_snapshot"]["episode_id"] == 2
        assert info["next_snapshot"]["decision_sequence"] == 3
        assert info["next_snapshot"]["player_decision_sequences"] == [3] * 8
        assert info["next_snapshot"]["snapshot_kind"] == "reset"
        assert env.get_snapshot_metadata()[0]["episode_id"] == 2
        assert env.get_snapshot_metadata()[0]["decision_sequence"] == 3
    finally:
        env.close()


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
            "player_decision_sequence": decision_sequence,
            "player_id": player_id,
            "lobby_index": 0,
        }
        for player_id in range(8)
    ]
    projection = {
        "numeric": np.zeros((1, 8, 7958), dtype=np.float32),
        "champion_ids": np.zeros((1, 8, 42), dtype=np.int64),
        "trait_ids": np.zeros((1, 8, 42, 10), dtype=np.int64),
        "identities": identities,
        "hashes": ["a" * 64 for _ in range(8)],
        "entity_identity": [{} for _ in range(8)],
        "contract_id": "tft.ppo.semantic-native-state.v8",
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
    offset = 1960
    blocks = {}
    for name, width, shape in fields:
        view = projection["numeric"][..., offset:offset + width].reshape((1, 8) + shape)
        view.setflags(write=False)
        blocks[name] = view
        offset += width
    projection["item_blocks"] = blocks
    return NativePPOInputBatch.from_projection(
        np.zeros((1, 8, 3), dtype=np.float32),
        np.zeros((1, 8, 1280), dtype=np.bool_),
        projection,
        torch.device("cpu"),
    )


def test_rollout_stores_native_transition_metadata_as_one_lobby_sidecar():
    decision_input = _native_rollout_ppo_input(10)
    next_input = _native_rollout_ppo_input(11)
    action_context = {
        "contract_id": "tft.engine.action-context",
        "contract_version": 1,
        "action_traces": [{} for _ in range(8)],
        "action_outcome_events": [{} for _ in range(8)],
        "temporal_events": [],
    }
    class FakeNativeDecisionContext:
        engine_instance_id = "engine-native"
        episode_id = 7
        snapshot_sequence = 11
        player_count = 8

    next_snapshot = FakeNativeDecisionContext()
    native_metadata = {
        "contract_id": "tft.native-rollout-transition",
        "contract_version": 2,
        "decision_identities": decision_input.identities,
        "decision_hashes": decision_input.hashes,
        "decision_entity_identity": decision_input.entity_identity,
        "decision_contract_id": decision_input.contract_id,
        "decision_contract_hash": decision_input.contract_hash,
        "action_contexts": (action_context,),
        "next_identities": next_input.identities,
        "next_hashes": next_input.hashes,
        "next_entity_identity": next_input.entity_identity,
        "next_contract_id": next_input.contract_id,
        "next_contract_hash": next_input.contract_hash,
        "next_snapshots": (next_snapshot,),
    }
    buffer = RolloutBuffer(
        num_steps=1,
        num_envs=8,
        obs_dim=3,
        action_dim=6,
        device=torch.device("cpu"),
        mask_shapes=MASK_SHAPES,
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

    assert buffer.native_metadata_records[0] is native_metadata
    assert "decision_input" not in native_metadata
    assert "next_input" not in native_metadata
    assert native_metadata["decision_identities"] is decision_input.identities
    assert native_metadata["decision_hashes"] is decision_input.hashes
    assert native_metadata["decision_entity_identity"] is decision_input.entity_identity
    assert native_metadata["next_identities"] is next_input.identities
    assert native_metadata["next_hashes"] is next_input.hashes
    assert native_metadata["next_entity_identity"] is next_input.entity_identity
    assert len(native_metadata["decision_identities"]) == 8
    assert len(native_metadata["next_hashes"]) == 8

    transition = buffer.get_transition_metadata(0, 3)
    assert transition["native_metadata"] is native_metadata
    assert transition["lobby_index"] == 0
    assert transition["player_index"] == 3
    assert transition["decision_identity"] is native_metadata["decision_identities"][3]
    assert transition["next_identity"] is native_metadata["next_identities"][3]
    assert transition["action_context"] is action_context
    assert transition["next_snapshot"] is next_snapshot

    buffer.reset()
    assert buffer.native_metadata_records == ()
