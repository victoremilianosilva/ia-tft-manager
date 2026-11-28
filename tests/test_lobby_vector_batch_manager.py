from pathlib import Path

import numpy as np
import pytest

from cpp_lobby_env import CppTFTLobbyWrapper, _NativeLobbyBatchManager
from vector_lobby_env import LobbyVectorEnv
from semantic_observation import build_semantic_state_checkpoint_contract


def _actions(lobbies):
    return [[[6, 0, 0, 0, 0, 0] for _ in range(8)] for _ in range(lobbies)]


def _without_instance_identifiers(value):
    if isinstance(value, dict):
        return {
            key: _without_instance_identifiers(item)
            for key, item in value.items()
            if key not in {"engine_instance_id", "event_id", "candidate_unit_uuids", "affected_unit_uuids"}
        }
    if isinstance(value, list):
        return [_without_instance_identifiers(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_without_instance_identifiers(item) for item in value)
    return value


def _make_batch_vector(count, seed, item_catalog):
    manager = _NativeLobbyBatchManager(count, seed, "", str(item_catalog))
    envs = [
        lambda index=index: CppTFTLobbyWrapper(
            seed=seed + index,
            item_catalog_path=str(item_catalog),
            native_engine=manager.engine(index),
        )
        for index in range(count)
    ]
    return LobbyVectorEnv(envs, batch_manager=manager)


def test_native_decision_batch_exposes_one_aggregated_ppo_input_contract():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(2, 1600, item_catalog)
    try:
        batch.reset(seed=9100)
        catalog_map = batch.envs[0].get_champion_id_map()
        contract = build_semantic_state_checkpoint_contract(catalog_map)
        payload = batch.native_ppo_input(catalog_map, contract["sha256"])

        assert payload["contract_id"] == "tft.native-ppo-input"
        assert payload["contract_version"] == 1
        assert payload["kind"] == "reset"
        assert np.shares_memory(payload["observations"], batch._last_native_batch.observations)
        assert np.shares_memory(payload["action_masks"], batch._last_native_batch.action_masks)
        assert payload["semantic_projection"]["contract_id"] == "tft.ppo.semantic-native-state.v8"
        assert len(payload["action_contexts"]) == 2
        assert len(payload["decision_contexts"]) == 2
        assert len(payload["spatial_contexts"]) == 2
        assert all(len(players) == 8 for players in payload["spatial_contexts"])

        batch.step(_actions(2))
        step_payload = batch.native_ppo_input(catalog_map, contract["sha256"])
        assert step_payload["kind"] == "step"
        assert step_payload["rewards"].shape == (2, 8)
        assert len(step_payload["action_contexts"]) == 2
        assert all("temporal_events" in context for context in step_payload["action_contexts"])
        assert batch.get_anti_loop_metrics() == batch._batch_manager.anti_loop_metrics()
    finally:
        batch.close()


def test_lobby_vector_batch_path_matches_individual_wrapper_path():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    count = 2
    batch = _make_batch_vector(count, 1700, item_catalog)
    individual = LobbyVectorEnv([
        lambda index=index: CppTFTLobbyWrapper(
            seed=1700 + index,
            item_catalog_path=str(item_catalog),
        )
        for index in range(count)
    ])
    try:
        batch_obs = batch.reset(seed=9200)
        individual_obs = individual.reset(seed=9200)
        np.testing.assert_array_equal(batch_obs, individual_obs)
        # The production reset result is a pinned view over the aggregate
        # NativeDecisionBatch carrier, not a stack of per-lobby copies.
        assert np.shares_memory(batch_obs, batch._last_native_batch.observations)
        reset_masks = batch.get_packed_action_masks_batch()
        assert reset_masks.shape == (count, 8, CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH)
        assert np.shares_memory(reset_masks, batch._last_native_batch.action_masks)
        for batch_env, individual_env in zip(batch.envs, individual.envs):
            batch_masks = batch_env.get_action_masks_for_training()
            individual_masks = individual_env.get_action_masks_for_training()
            for batch_player, individual_player in zip(batch_masks, individual_masks):
                assert batch_player.keys() == individual_player.keys()
                for key in batch_player:
                    np.testing.assert_array_equal(batch_player[key], individual_player[key])

        actions = _actions(count)
        individual_actions = _actions(count)
        # Cover the action-specific normalization previously performed by
        # Python dictionaries, then compare it with the canonical native rows.
        batch_actions = np.asarray(actions, dtype=np.int64)
        batch_actions[0, 0] = [7, 2, 3, 0, 0, 0]
        individual_actions[0][0] = {
            "type": 7, "item_slot": 2, "item_target": 3,
        }
        batch_actions[0, 1] = [8, 1, 2, 3, 0, 0]
        individual_actions[0][1] = {
            "type": 8, "component_first": 1,
            "component_second": 2, "item_target": 3,
        }
        batch_actions[0, 2] = [4, 0, 0, 3, 5, 7]
        individual_actions[0][2] = {
            "type": 4, "shop_slot": 0, "bench_slot": 0,
            "board_target": 3, "board_source": 5, "board_move_target": 7,
        }
        # Production sends one contiguous int64 [lobby, player, action] carrier;
        # the independent wrapper path keeps the mapping/list oracle.
        assert batch_actions.flags.c_contiguous
        batch_obs, batch_rewards, batch_dones, batch_infos = batch.step(batch_actions)
        individual_obs, individual_rewards, individual_dones, individual_infos = individual.step(individual_actions)
        np.testing.assert_array_equal(batch_obs, individual_obs)
        # Non-terminal step arrays and masks remain owned by the same aggregate.
        assert np.shares_memory(batch_obs, batch._last_native_batch.observations)
        step_masks = batch.get_packed_action_masks_batch()
        assert np.shares_memory(step_masks, batch._last_native_batch.action_masks)
        np.testing.assert_array_equal(batch_rewards, individual_rewards)
        np.testing.assert_array_equal(batch_dones, individual_dones)
        batch_lobby_done = batch.get_lobby_done_batch(batch_infos)
        individual_lobby_done = individual.get_lobby_done_batch(individual_infos)
        np.testing.assert_array_equal(batch_lobby_done, individual_lobby_done)
        assert np.shares_memory(batch_lobby_done, batch._last_native_batch.lobby_done)
        for batch_env, individual_env in zip(batch.envs, individual.envs):
            batch_masks = batch_env.get_action_masks_for_training()
            individual_masks = individual_env.get_action_masks_for_training()
            for batch_player, individual_player in zip(batch_masks, individual_masks):
                for key in batch_player:
                    np.testing.assert_array_equal(batch_player[key], individual_player[key])

        for batch_info, individual_info in zip(batch_infos, individual_infos):
            assert batch_info["round"] == individual_info["round"]
            assert batch_info["stage"] == individual_info["stage"]
            assert batch_info["step_result_snapshot"]["episode_id"] == individual_info["step_result_snapshot"]["episode_id"]
            assert batch_info["step_result_snapshot"]["decision_sequence"] == individual_info["step_result_snapshot"]["decision_sequence"]
            assert batch_info["action_trace"] == individual_info["action_trace"]
    finally:
        batch.close()
        individual.close()

def test_lobby_vector_batch_reset_failure_invalidates_all_wrappers_and_recovers():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(2, 2700, item_catalog)
    real_manager = batch._batch_manager

    class FailingResetManager:
        def reset(self, *, seed=None):
            raise RuntimeError("synthetic batch reset failure")

    try:
        batch.reset(seed=9300)
        assert all(env.get_action_masks_for_training() for env in batch.envs)
        batch._batch_manager = FailingResetManager()

        with pytest.raises(RuntimeError, match="synthetic batch reset failure"):
            batch.reset(seed=9400)

        for env in batch.envs:
            with pytest.raises(RuntimeError, match="Execute reset"):
                env.get_action_masks_for_training()
            with pytest.raises(RuntimeError, match="Execute reset"):
                env.get_snapshot_metadata()

        with pytest.raises(RuntimeError, match="estado inconsistente"):
            batch.step(_actions(2))

        batch._batch_manager = real_manager
        recovered = batch.reset(seed=9500)
        assert recovered.shape[0] == 2
        assert len(batch.step(_actions(2))[3]) == 2
    finally:
        batch._batch_manager = real_manager
        batch.close()


def test_lobby_vector_batch_parity_includes_reward_provenance_and_action_events():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(2, 3700, item_catalog)
    individual = LobbyVectorEnv([
        lambda index=index: CppTFTLobbyWrapper(
            seed=3700 + index,
            item_catalog_path=str(item_catalog),
        )
        for index in range(2)
    ])
    try:
        batch.reset(seed=10100)
        individual.reset(seed=10100)
        actions = _actions(2)
        _, batch_rewards, batch_dones, batch_infos = batch.step(actions)
        _, single_rewards, single_dones, single_infos = individual.step(actions)

        np.testing.assert_array_equal(batch_rewards, single_rewards)
        np.testing.assert_array_equal(batch_dones, single_dones)
        engine_ids = [info["step_result_snapshot"]["engine_instance_id"] for info in batch_infos]
        assert len(set(engine_ids)) == 2
        all_temporal_ids = set()
        for batch_info, single_info in zip(batch_infos, single_infos):
            for field in ("round", "stage", "lobby_done", "action_trace", "events", "temporal_events"):
                assert _without_instance_identifiers(batch_info[field]) == _without_instance_identifiers(single_info[field])
            for field in ("action_rewards", "combat_rewards", "placement_rewards"):
                np.testing.assert_array_equal(batch_info[field], single_info[field])
            assert batch_info["step_result_snapshot"]["episode_id"] == single_info["step_result_snapshot"]["episode_id"]
            assert batch_info["step_result_snapshot"]["decision_sequence"] == single_info["step_result_snapshot"]["decision_sequence"]
            assert batch_info["next_snapshot"]["episode_id"] == single_info["next_snapshot"]["episode_id"]
            assert batch_info["next_snapshot"]["decision_sequence"] == single_info["next_snapshot"]["decision_sequence"]
            assert _without_instance_identifiers(batch_info["action_outcome_events"]) == _without_instance_identifiers(single_info["action_outcome_events"])
            temporal_ids = {event["event_id"] for event in batch_info["temporal_events"]}
            assert len(temporal_ids) == len(batch_info["temporal_events"])
            assert not (all_temporal_ids & temporal_ids)
            all_temporal_ids.update(temporal_ids)
            assert all(event["engine_instance_id"] == batch_info["step_result_snapshot"]["engine_instance_id"]
                       for event in batch_info["temporal_events"])
            native_snapshot = batch_info["step_result_snapshot"]["native_state_snapshot"]
            assert native_snapshot["temporal_contract_id"] == "tft.engine.temporal-history"
            assert len(native_snapshot["temporal_events"]) >= len(batch_info["temporal_events"])
            assert len(native_snapshot["temporal_causal_anchor_ids"]) == 8
            assert all(player["anti_loop_history"]["contract_id"] == "tft.engine.anti-loop-history"
                       for player in native_snapshot["players"])
            assert _without_instance_identifiers(batch_info["reward_audit"]["player_rewards"]) == _without_instance_identifiers(single_info["reward_audit"]["player_rewards"])
    finally:
        batch.close()
        individual.close()

def test_batch_terminal_autoreset_keeps_transition_and_next_episode_snapshots_separate():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(1, 4800, item_catalog)
    try:
        batch.reset(seed=11100)
        env = batch.envs[0]
        consume = env._consume_step_result

        def force_terminal_boundary(result, source_snapshot):
            obs, rewards, _native_done, info = consume(result, source_snapshot)
            # Exercise the vector terminal-boundary contract without requiring
            # a full match simulation in this focused lifecycle test.
            return obs, rewards, True, info

        env._consume_step_result = force_terminal_boundary
        _, rewards, dones, infos = batch.step(_actions(1))
        # The wrapper reset is authoritative even if this focused test
        # synthesizes the terminal boundary before the native batch does.
        assert batch.native_ppo_input({}, "") is None
        info = infos[0]
        terminal_snapshot = info["step_result_snapshot"]
        next_snapshot = info["next_snapshot"]

        assert bool(dones.all())
        assert info["lobby_done"] is True
        assert terminal_snapshot["snapshot_kind"] == "step"
        assert next_snapshot["snapshot_kind"] == "reset"
        assert terminal_snapshot["episode_id"] != next_snapshot["episode_id"]
        assert terminal_snapshot["decision_sequence"] > 0
        terminal_native = terminal_snapshot["native_state_snapshot"]
        next_native = next_snapshot["native_state_snapshot"]
        assert terminal_native["temporal_events"]
        assert terminal_native["temporal_contract_id"] == "tft.engine.temporal-history"
        assert next_native["temporal_events"] == []
        assert next_native["episode_id"] == next_snapshot["episode_id"]
        current_snapshot = env.get_snapshot_metadata()
        assert next_snapshot["decision_sequence"] == current_snapshot["decision_sequence"]
        assert next_snapshot["player_decision_sequences"] == current_snapshot["player_decision_sequences"]
        assert rewards.shape == (1, 8)
    finally:
        batch.close()

def test_lobby_vector_batch_step_preparation_failure_invalidates_every_wrapper():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(2, 5700, item_catalog)
    try:
        batch.reset(seed=12100)
        original_prepare = batch.envs[0]._prepare_batch_step

        def fail_preparation(actions):
            raise RuntimeError("synthetic action preparation failure")

        batch.envs[0]._prepare_batch_step = fail_preparation
        with pytest.raises(RuntimeError, match="interrompido durante step"):
            batch.step(_actions(2))

        for env in batch.envs:
            with pytest.raises(RuntimeError, match="Execute reset"):
                env.get_action_masks_for_training()
            with pytest.raises(RuntimeError, match="Execute reset"):
                env.get_snapshot_metadata()

        with pytest.raises(RuntimeError, match="estado inconsistente"):
            batch.step(_actions(2))

        batch.envs[0]._prepare_batch_step = original_prepare
        assert batch.reset(seed=12200).shape[0] == 2
        assert len(batch.step(_actions(2))[3]) == 2
    finally:
        batch.close()
