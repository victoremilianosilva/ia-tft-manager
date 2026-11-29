"""Identity correlation tests for vector auto-reset and PPO rollout storage."""

import numpy as np
import pytest
import torch

from rollout import RolloutBuffer
from vector_lobby_env import LobbyVectorEnv
from trainer import Trainer
from action_contract import MASK_SHAPES, hash_mask_rows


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


def test_rollout_buffer_preserves_per_agent_snapshot_identity():
    buffer = RolloutBuffer(
        num_steps=2,
        num_envs=2,
        obs_dim=3,
        action_dim=6,
        device=torch.device("cpu"),
    )
    metadata = [
        {
            "engine_instance_id": "engine-A",
            "episode_id": 7,
            "decision_sequence": 12,
            "player_decision_sequence": 12,
            "round": 4,
            "stage": 2,
            "snapshot_kind": "step",
            "lobby_index": 0,
            "player_id": player_id,
            "mask_snapshot_hash": "a" * 64,
            "mask_snapshot_hash_algorithm": "tft-action-mask-snapshot-v1",
        }
        for player_id in range(2)
    ]
    result_metadata = [
        {
            **item,
            "decision_sequence": 13,
            "player_decision_sequence": 13,
            "snapshot_kind": "step_result",
            "action_trace": {
                "player_id": item["player_id"],
                "requested_action": [6, 0, 0, 0, 0, 0],
                "effective_action": [6, 0, 0, 0, 0, 0],
                "handler_applied": True,
                "status_reason": "applied",
            },
            "action_outcome_event": {
                "contract_id": "tft.engine.action-outcome-event",
                "contract_version": 1,
                "event_id": f"engine-A/episode/{item['episode_id']}/decision/12/player/{item['player_id']}/action",
                "engine_instance_id": item["engine_instance_id"],
                "episode_id": item["episode_id"],
                "player_id": item["player_id"],
                "source_player_decision_sequence": 12,
                "outcome_player_decision_sequence": 13,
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
            },
        }
        for item in metadata
    ]
    next_metadata = [dict(item) for item in result_metadata]

    buffer.add(
        obs=np.zeros((2, 3), dtype=np.float32),
        actions=np.tile(np.array([6, 0, 0, 0, 0, 0], dtype=np.int64), (2, 1)),
        logprobs=np.zeros(2, dtype=np.float32),
        rewards=np.zeros(2, dtype=np.float32),
        dones=np.zeros(2, dtype=np.float32),
        values=np.zeros(2, dtype=np.float32),
        masks_dict={},
        snapshot_metadata=metadata,
        result_snapshot_metadata=result_metadata,
        next_snapshot_metadata=next_metadata,
    )

    metadata[0]["episode_id"] = 999
    stored = buffer.snapshot_metadata[0]
    assert stored[0]["episode_id"] == 7
    assert stored[0]["decision_sequence"] == 12
    assert stored[0]["player_id"] == 0
    assert stored[1]["player_id"] == 1
    assert stored[1]["engine_instance_id"] == "engine-A"
    assert buffer.result_snapshot_metadata[0][0]["decision_sequence"] == 13
    assert buffer.result_snapshot_metadata[0][0]["action_trace"]["handler_applied"] is True
    assert buffer.next_snapshot_metadata[0][0]["decision_sequence"] == 13

    batch = next(buffer.get_batches(batch_size=2, include_metadata=True))
    assert len(batch["snapshot_metadata"]) == 2
    assert all(item["mask_snapshot_hash"] == "a" * 64 for item in batch["snapshot_metadata"])
    assert all(item["decision_sequence"] == 13 for item in batch["result_snapshot_metadata"])

    buffer.reset()
    assert buffer.snapshot_metadata[0] is None
    assert buffer.result_snapshot_metadata[0] is None
    assert buffer.next_snapshot_metadata[0] is None


def test_rollout_buffer_rejects_incomplete_snapshot_identity():
    buffer = RolloutBuffer(
        num_steps=1,
        num_envs=1,
        obs_dim=3,
        action_dim=6,
        device=torch.device("cpu"),
    )
    with pytest.raises(ValueError, match="campos obrigatórios"):
        buffer.add(
            obs=np.zeros((1, 3), dtype=np.float32),
            actions=np.zeros((1, 6), dtype=np.int64),
            logprobs=np.zeros(1, dtype=np.float32),
            rewards=np.zeros(1, dtype=np.float32),
            dones=np.zeros(1, dtype=np.float32),
            values=np.zeros(1, dtype=np.float32),
            masks_dict={},
            snapshot_metadata=[{"episode_id": 1, "player_id": 0}],
            result_snapshot_metadata=[{
                "engine_instance_id": "engine-A", "episode_id": 1,
                "decision_sequence": 2, "player_decision_sequence": 2, "player_id": 0, "lobby_index": 0,
            }],
            next_snapshot_metadata=[{
                "engine_instance_id": "engine-A", "episode_id": 1,
                "decision_sequence": 2, "player_decision_sequence": 2, "player_id": 0, "lobby_index": 0,
            }],
        )


def test_rollout_buffer_preserves_terminal_result_and_new_episode_identity():
    buffer = RolloutBuffer(
        num_steps=1, num_envs=1, obs_dim=3, action_dim=6, device=torch.device("cpu")
    )
    decision = {
        "engine_instance_id": "engine-A", "episode_id": 4,
        "decision_sequence": 21, "player_decision_sequence": 21, "player_id": 0, "lobby_index": 0,
        "mask_snapshot_hash": "b" * 64,
        "mask_snapshot_hash_algorithm": "tft-action-mask-snapshot-v1",
    }
    result = {
        "engine_instance_id": "engine-A", "episode_id": 4,
        "decision_sequence": 22, "player_decision_sequence": 22, "player_id": 0, "lobby_index": 0,
        "action_trace": {
            "player_id": 0,
            "requested_action": [0, 0, 0, 0, 0, 0],
            "effective_action": [0, 0, 0, 0, 0, 0],
            "handler_applied": False, "status_reason": "rejected",
        },
        "action_outcome_event": {
            "contract_id": "tft.engine.action-outcome-event",
            "contract_version": 1,
            "event_id": "engine-A/episode/4/decision/21/player/0/action",
            "engine_instance_id": "engine-A", "episode_id": 4, "player_id": 0,
            "source_player_decision_sequence": 21, "outcome_player_decision_sequence": 22,
            "requested_action": [0, 0, 0, 0, 0, 0],
            "normalized_action": [0, 0, 0, 0, 0, 0],
            "effective_action": [0, 0, 0, 0, 0, 0],
            "mask_permitted": True, "preflight_accepted": True, "handler_applied": False,
            "decision_advanced": True, "execution_status": "no_effect",
            "affected_unit_uuids": [], "status_reason": "rejected",
        },
    }
    next_state = {
        "engine_instance_id": "engine-A", "episode_id": 5,
        "decision_sequence": 23, "player_decision_sequence": 23, "player_id": 0, "lobby_index": 0,
    }
    buffer.add(
        obs=np.zeros((1, 3), dtype=np.float32),
        actions=np.zeros((1, 6), dtype=np.int64),
        logprobs=np.zeros(1, dtype=np.float32),
        rewards=np.ones(1, dtype=np.float32),
        dones=np.ones(1, dtype=np.float32),
        values=np.zeros(1, dtype=np.float32),
        masks_dict={},
        snapshot_metadata=[decision],
        result_snapshot_metadata=[result],
        next_snapshot_metadata=[next_state],
    )
    assert buffer.snapshot_metadata[0][0]["decision_sequence"] == 21
    assert buffer.result_snapshot_metadata[0][0]["decision_sequence"] == 22
    assert buffer.next_snapshot_metadata[0][0]["episode_id"] == 5


def test_rollout_buffer_rejects_result_identity_from_another_episode():
    buffer = RolloutBuffer(
        num_steps=1, num_envs=1, obs_dim=3, action_dim=6, device=torch.device("cpu")
    )
    decision = {
        "engine_instance_id": "engine-A", "episode_id": 4,
        "decision_sequence": 21, "player_decision_sequence": 21, "player_id": 0, "lobby_index": 0,
        "mask_snapshot_hash": "c" * 64,
        "mask_snapshot_hash_algorithm": "tft-action-mask-snapshot-v1",
    }
    result = {
        "engine_instance_id": "engine-A", "episode_id": 5,
        "decision_sequence": 22, "player_decision_sequence": 22, "player_id": 0, "lobby_index": 0,
    }
    with pytest.raises(ValueError, match="Episode divergente"):
        buffer.add(
            obs=np.zeros((1, 3), dtype=np.float32),
            actions=np.zeros((1, 6), dtype=np.int64),
            logprobs=np.zeros(1, dtype=np.float32),
            rewards=np.ones(1, dtype=np.float32),
            dones=np.ones(1, dtype=np.float32),
            values=np.zeros(1, dtype=np.float32),
            masks_dict={},
            snapshot_metadata=[decision],
            result_snapshot_metadata=[result],
            next_snapshot_metadata=[result],
        )


def test_mask_snapshot_hash_is_deterministic_and_sensitive_to_payload():
    masks = {
        name: torch.zeros((2, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    first = hash_mask_rows(masks, MASK_SHAPES)
    second = hash_mask_rows(masks, MASK_SHAPES)
    assert first == second
    assert first[0] == first[1]

    masks["type_mask"][1, 3] = True
    changed = hash_mask_rows(masks, MASK_SHAPES)
    assert changed[0] == first[0]
    assert changed[1] != first[1]


def test_rollout_metadata_isolated_on_store_and_shared_read_only_in_batches():
    buffer = RolloutBuffer(
        num_steps=1, num_envs=1, obs_dim=3, action_dim=6, device=torch.device("cpu")
    )
    decision = {
        "engine_instance_id": "engine-A", "episode_id": 4,
        "decision_sequence": 21, "player_decision_sequence": 21, "player_id": 0, "lobby_index": 0,
        "mask_snapshot_hash": "a" * 64,
        "mask_snapshot_hash_algorithm": "tft-action-mask-snapshot-v1",
        "native_player_state": {
            "board": [{"unit": "unit-a", "items": ["item-a", "item-b"]}],
            "bench": [],
            "traits": [{"name": "trait-a", "count": 2}],
        },
        "item_recipes": [{"components": ["item-a", "item-b"], "result": "item-c"}],
    }
    trace = {
        "player_id": 0,
        "requested_action": [6, 0, 0, 0, 0, 0],
        "effective_action": [6, 0, 0, 0, 0, 0],
        "handler_applied": True,
        "status_reason": "applied",
    }
    result = {
        "engine_instance_id": "engine-A", "episode_id": 4,
        "decision_sequence": 22, "player_decision_sequence": 22, "player_id": 0, "lobby_index": 0,
        "action_trace": trace,
        "action_outcome_event": {
            "contract_id": "tft.engine.action-outcome-event",
            "contract_version": 1,
            "event_id": "engine-A/episode/4/decision/21/player/0/action",
            "engine_instance_id": "engine-A", "episode_id": 4, "player_id": 0,
            "source_player_decision_sequence": 21, "outcome_player_decision_sequence": 22,
            "requested_action": [6, 0, 0, 0, 0, 0],
            "normalized_action": [6, 0, 0, 0, 0, 0],
            "effective_action": [6, 0, 0, 0, 0, 0],
            "mask_permitted": True, "preflight_accepted": True, "handler_applied": True,
            "decision_advanced": True, "execution_status": "applied",
            "affected_unit_uuids": [], "status_reason": "applied",
        },
    }
    next_state = dict(result)

    buffer.add(
        obs=np.zeros((1, 3), dtype=np.float32),
        actions=np.array([[6, 0, 0, 0, 0, 0]], dtype=np.int64),
        logprobs=np.zeros(1, dtype=np.float32),
        rewards=np.zeros(1, dtype=np.float32),
        dones=np.zeros(1, dtype=np.float32),
        values=np.zeros(1, dtype=np.float32),
        masks_dict={},
        snapshot_metadata=[decision],
        result_snapshot_metadata=[result],
        next_snapshot_metadata=[next_state],
    )

    trace["requested_action"][0] = 0
    result["action_trace"]["status_reason"] = "caller-mutated"
    # Compatibility accessors return defensive copies; compare their values,
    # then retain the canonical sidecar reference for zero-copy batch checks.
    stored_trace = buffer.result_snapshot_metadata[0][0]["action_trace"]
    canonical_trace = buffer._metadata_records[0][0][1]["action_trace"]
    assert stored_trace is not canonical_trace
    assert stored_trace == canonical_trace
    assert stored_trace["requested_action"] == [6, 0, 0, 0, 0, 0]
    assert stored_trace["status_reason"] == "applied"

    assert buffer._metadata_records[0][0][1] is buffer._metadata_records[0][0][2]
    audit = buffer.get_transition_metadata(0, 0)
    assert audit["snapshot_metadata"]["mask_snapshot_hash"] == "a" * 64
    assert audit["snapshot_metadata"]["native_player_state"]["board"][0]["items"] == ["item-a", "item-b"]
    assert audit["snapshot_metadata"]["item_recipes"][0]["result"] == "item-c"
    assert audit["result_snapshot_metadata"]["action_trace"]["status_reason"] == "applied"
    audit["result_snapshot_metadata"]["action_trace"]["status_reason"] = "audit-mutated"
    assert buffer.result_snapshot_metadata[0][0]["action_trace"]["status_reason"] == "applied"

    training_batch = next(buffer.get_batches(batch_size=1))
    assert training_batch["snapshot_metadata"] is None
    assert training_batch["result_snapshot_metadata"] is None
    assert training_batch["next_snapshot_metadata"] is None
    assert "identities" not in training_batch["semantic_state"]
    assert "hashes" not in training_batch["semantic_state"]

    batch = next(buffer.get_batches(batch_size=1, include_metadata=True))
    batch_trace = batch["result_snapshot_metadata"][0]["action_trace"]
    assert batch["snapshot_metadata"][0] is buffer._metadata_records[0][0][0]
    assert batch["result_snapshot_metadata"][0] is buffer._metadata_records[0][0][1]
    assert batch["next_snapshot_metadata"][0] is buffer._metadata_records[0][0][2]
    assert batch_trace is canonical_trace
    assert batch_trace["effective_action"] == [6, 0, 0, 0, 0, 0]
    assert batch_trace["status_reason"] == "applied"


@pytest.mark.parametrize(
    ("field", "invalid_value"),
    [
        ("engine_instance_id", ""),
        ("engine_instance_id", 123),
        ("episode_id", True),
        ("episode_id", "4"),
        ("decision_sequence", False),
        ("decision_sequence", "21"),
        ("player_id", True),
        ("player_id", "0"),
        ("lobby_index", False),
        ("lobby_index", "0"),
    ],
)
def test_rollout_rejects_malformed_identity_field_types(field, invalid_value):
    buffer = RolloutBuffer(
        num_steps=1, num_envs=1, obs_dim=3, action_dim=6, device=torch.device("cpu")
    )
    decision = {
        "engine_instance_id": "engine-A", "episode_id": 4,
        "decision_sequence": 21, "player_decision_sequence": 21, "player_id": 0, "lobby_index": 0,
        "mask_snapshot_hash": "a" * 64,
        "mask_snapshot_hash_algorithm": "tft-action-mask-snapshot-v1",
    }
    decision[field] = invalid_value
    result = {
        "engine_instance_id": "engine-A", "episode_id": 4,
        "decision_sequence": 22, "player_decision_sequence": 22, "player_id": 0, "lobby_index": 0,
        "action_trace": {
            "player_id": 0,
            "requested_action": [6, 0, 0, 0, 0, 0],
            "effective_action": [6, 0, 0, 0, 0, 0],
            "handler_applied": True,
            "status_reason": "applied",
        },
    }
    next_state = {
        "engine_instance_id": "engine-A", "episode_id": 4,
        "decision_sequence": 22, "player_decision_sequence": 22, "player_id": 0, "lobby_index": 0,
    }

    with pytest.raises(ValueError, match=field):
        buffer.add(
            obs=np.zeros((1, 3), dtype=np.float32),
            actions=np.array([[6, 0, 0, 0, 0, 0]], dtype=np.int64),
            logprobs=np.zeros(1, dtype=np.float32),
            rewards=np.zeros(1, dtype=np.float32),
            dones=np.zeros(1, dtype=np.float32),
            values=np.zeros(1, dtype=np.float32),
            masks_dict={},
            snapshot_metadata=[decision],
            result_snapshot_metadata=[result],
            next_snapshot_metadata=[next_state],
        )

def test_observation_rows_receive_stable_content_hashes():
    observations = torch.tensor(
        [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]],
        dtype=torch.float32,
    )
    first = Trainer._hash_observation_rows(observations)
    repeated = Trainer._hash_observation_rows(observations.clone())
    assert first == repeated
    assert len(first) == 2
    assert first[0] != first[1]

    changed = observations.clone()
    changed[0, 1] += 0.001
    changed_hashes = Trainer._hash_observation_rows(changed)
    assert changed_hashes[0] != first[0]
    assert changed_hashes[1] == first[1]


def test_observation_row_hash_rejects_non_float32_or_non_matrix_input():
    with pytest.raises(TypeError, match="float32"):
        Trainer._hash_observation_rows(torch.zeros((2, 3), dtype=torch.float64))
    with pytest.raises(TypeError, match="batch"):
        Trainer._hash_observation_rows(torch.zeros(3, dtype=torch.float32))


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

def test_metadata_equality_short_circuits_shared_immutable_subtrees():
    class EqualityMustNotRun(dict):
        def __eq__(self, _other):
            raise AssertionError("shared subtree equality should be skipped")

    shared_native_state = EqualityMustNotRun({"board": [{"unit": 42}]})
    left = {
        "identity": {"episode_id": 3, "player_id": 1},
        "native_player_state": shared_native_state,
        "action_trace": {"requested_action": [6, 0, 0, 0, 0, 0]},
    }
    right = {
        "identity": {"episode_id": 3, "player_id": 1},
        "native_player_state": shared_native_state,
        "action_trace": {"requested_action": [6, 0, 0, 0, 0, 0]},
    }

    assert RolloutBuffer._metadata_values_equal(left, right)

    changed = {
        **right,
        "action_trace": {"requested_action": [6, 1, 0, 0, 0, 0]},
    }
    assert not RolloutBuffer._metadata_values_equal(left, changed)


def test_metadata_equality_handles_non_scalar_equality_results_safely():
    class AmbiguousEquality:
        def __eq__(self, _other):
            return np.array([True, False])

    assert not RolloutBuffer._metadata_values_equal(
        {"value": AmbiguousEquality()},
        {"value": AmbiguousEquality()},
    )



def test_metadata_equality_preserves_list_and_tuple_type_semantics():
    assert not RolloutBuffer._metadata_values_equal([1, 2], (1, 2))
    assert RolloutBuffer._metadata_values_equal([1, 2], [1, 2])
    assert RolloutBuffer._metadata_values_equal((1, 2), (1, 2))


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
        "decision_identities": tuple(decision_input.identities),
        "decision_hashes": tuple(decision_input.hashes),
        "decision_entity_identity": tuple(decision_input.entity_identity),
        "decision_contract_id": decision_input.contract_id,
        "decision_contract_hash": decision_input.contract_hash,
        "action_contexts": (action_context,),
        "next_identities": tuple(next_input.identities),
        "next_hashes": tuple(next_input.hashes),
        "next_entity_identity": tuple(next_input.entity_identity),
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
    assert len(native_metadata["decision_identities"]) == 8
    assert len(native_metadata["next_hashes"]) == 8
    assert buffer.snapshot_metadata[0] is None
    assert buffer.result_snapshot_metadata[0] is None
    assert buffer.next_snapshot_metadata[0] is None

    transition = buffer.get_transition_metadata(0, 3)
    assert transition["native_metadata"] is native_metadata
    assert transition["lobby_index"] == 0
    assert transition["player_index"] == 3
    assert transition["decision_identity"] is native_metadata["decision_identities"][3]
    assert transition["next_identity"] is native_metadata["next_identities"][3]
    assert transition["action_context"] is action_context
    assert transition["next_snapshot"] is next_snapshot

    batch = next(buffer.get_batches(batch_size=8, include_metadata=True))
    assert len(batch["native_metadata"]) == 8
    assert all(item[0] is native_metadata for item in batch["native_metadata"])
    assert all(item[1] == 0 for item in batch["native_metadata"])
    assert {item[2] for item in batch["native_metadata"]} == set(range(8))

    buffer.reset()
    assert buffer.native_metadata_records == ()
