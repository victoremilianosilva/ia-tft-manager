from pathlib import Path

import numpy as np
import pytest

from cpp_lobby_env import CppTFTLobbyWrapper, _NativeLobbyBatchManager, _NativeSemanticCatalog
from vector_lobby_env import LobbyVectorEnv
from semantic_observation import build_semantic_state_checkpoint_contract, catalog_identity



def _native_catalog(catalog_map, contract):
    identity = catalog_identity(catalog_map)
    return _NativeSemanticCatalog(
        catalog_map, identity["sha256"], contract["sha256"]
    )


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
        # The native PPO sidecar owns canonical identities. Wrapper-expanded
        # envelopes are deferred until a compatibility caller requests them.
        assert all(
            "player_identity_envelopes" not in env._last_snapshot_metadata
            for env in batch.envs
        )
        compatibility_metadata = batch.envs[0].get_snapshot_metadata()
        assert len(compatibility_metadata["player_identity_envelopes"]) == 8
        assert "player_identity_envelopes" not in batch.envs[0]._last_snapshot_metadata

        catalog_map = batch.envs[0].get_champion_id_map()
        contract = build_semantic_state_checkpoint_contract(catalog_map)
        native_catalog = _native_catalog(catalog_map, contract)
        assert native_catalog.catalog_fingerprint == catalog_identity(catalog_map)["sha256"]
        assert native_catalog.semantic_contract_hash == contract["sha256"]
        with pytest.raises(ValueError, match="fingerprint"):
            _NativeSemanticCatalog(catalog_map, "0" * 64, contract["sha256"])
        payload = batch.native_ppo_input(native_catalog)

        assert payload["contract_id"] == "tft.native-ppo-input"
        assert payload["contract_version"] == 2
        assert payload["kind"] == "reset"
        assert np.shares_memory(payload["observations"], batch._last_native_batch.observations)
        assert np.shares_memory(payload["action_masks"], batch._last_native_batch.action_masks)
        assert payload["semantic_projection"]["contract_id"] == "tft.ppo.semantic-native-state.v9"
        # The PPO payload does not retain the full ActionContext mapping;
        # it exposes only the compact rollout carrier after a StepResult.
        assert "action_contexts" not in payload
        assert "decision_contexts" not in payload
        assert len(payload["decision_identities"]) == 2
        assert type(payload["decision_identities"]).__name__ == "NativeDecisionIdentityBatch"
        assert payload["decision_identities"][0].player_count == 8
        assert "spatial_contexts" not in payload
        # Full audit/spatial inspection remains available only through the cold API.
        context = batch._last_native_batch.native_context(0)
        assert context.player_count == 8
        spatial = context.spatial_context(0)
        assert spatial.contract_id == "tft.native-spatial-context"
        assert spatial.player_index == 0

        batch.step(np.ascontiguousarray(_actions(2), dtype=np.int64))
        step_payload = batch.native_ppo_input(native_catalog)
        assert step_payload["kind"] == "step"
        assert not hasattr(batch._last_native_batch, "native_spatial_context")
        assert "spatial_contexts" not in step_payload
        assert step_payload["rewards"].shape == (2, 8)
        assert np.shares_memory(
            batch._last_native_batch.observations,
            batch._last_native_batch.transition.observations,
        )
        assert np.shares_memory(
            batch._last_native_batch.action_masks,
            batch._last_native_batch.transition.action_masks,
        )
        assert "action_contexts" not in step_payload
        compact_contexts = step_payload["rollout_action_contexts"]
        assert type(compact_contexts).__name__ == "NativeRolloutActionContextBatch"
        assert len(compact_contexts) == 2

        # Adapting the PPO payload must validate and retain the native event
        # carrier without invoking its cold per-lobby dict materializer.
        from native_ppo_input import NativePPOInputBatch

        class _NoMaterializationCarrier:
            def __init__(self, size):
                self.size = size
                self.validations = 0

            def __len__(self):
                return self.size

            def __getitem__(self, index):
                raise AssertionError("PPO must not materialize per-lobby event mappings")

            def validate_for_rollout(self):
                self.validations += 1

            def _validate_lobby_index(self, lobby_index):
                assert 0 <= lobby_index < self.size

            def engine_instance_id(self, lobby_index):
                self._validate_lobby_index(lobby_index)
                return f"guarded-native-engine-{lobby_index}"

            def episode_id(self, lobby_index):
                self._validate_lobby_index(lobby_index)
                return 7

            def round(self, lobby_index):
                self._validate_lobby_index(lobby_index)
                return 3

        guarded_carrier = _NoMaterializationCarrier(len(compact_contexts))
        guarded_payload = dict(step_payload)
        guarded_payload["rollout_action_contexts"] = guarded_carrier
        adapted = NativePPOInputBatch.from_native_payload(guarded_payload, "cpu")
        assert adapted.rollout_action_contexts is guarded_carrier
        assert guarded_carrier.validations == 1

        # Exercise the other production consumers used by Trainer. Both the
        # native event validator and reward ledger must use typed carrier
        # accessors rather than the cold __getitem__ dict materializer.
        from reward_contract import (
            RewardOutcomeLedger,
            validate_native_action_event_contexts,
        )

        validate_native_action_event_contexts(
            guarded_carrier, expected_lobbies=len(compact_contexts)
        )
        ledger = RewardOutcomeLedger(len(compact_contexts))
        neutral_rewards = np.zeros((len(compact_contexts), 8), dtype=np.float32)
        ledger.validate_and_record(
            guarded_carrier, neutral_rewards, neutral_rewards.copy()
        )
        assert guarded_carrier.validations == 2
        assert compact_contexts[0] == batch._last_native_batch.rollout_action_context(0)
        assert all(
            "action_traces" in context
            and "action_outcome_events" in context
            and "temporal_events" in context
            and "action_masks" not in context
            and "native_state_snapshot" not in context
            for context in compact_contexts
        )
        expected_anti_loop_metrics = {}
        for env in batch.envs:
            for name, value in env._engine.get_anti_loop_metrics().items():
                expected_anti_loop_metrics[name] = (
                    expected_anti_loop_metrics.get(name, 0) + value
                )
        assert batch.get_anti_loop_metrics() == expected_anti_loop_metrics
    finally:
        batch.close()


def test_native_trainer_reset_skips_per_lobby_wrapper_snapshot_expansion():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(2, 1600, item_catalog)
    try:
        assert batch.reset(seed=9225, return_observations=False) is None
        assert all(env._last_snapshot_metadata is None for env in batch.envs)

        packed_masks = batch.get_packed_action_masks_batch()
        assert packed_masks.shape == (
            2, 8, CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH
        )
        assert np.shares_memory(packed_masks, batch._last_native_batch.action_masks)

        catalog_map = batch.envs[0].get_champion_id_map()
        contract = build_semantic_state_checkpoint_contract(catalog_map)
        payload = batch.native_ppo_input(_native_catalog(catalog_map, contract))
        assert payload["kind"] == "reset"
        assert payload["observations"].shape[:2] == (2, 8)
        assert "decision_contexts" not in payload
        assert len(payload["decision_identities"]) == 2
        assert type(payload["decision_identities"]).__name__ == "NativeDecisionIdentityBatch"
        assert all(env._last_snapshot_metadata is None for env in batch.envs)
    finally:
        batch.close()


def test_native_ppo_step_skips_per_lobby_info_materialization():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(2, 1600, item_catalog)
    try:
        batch.reset(seed=9250)
        native_actions = np.ascontiguousarray(_actions(2), dtype=np.int64)
        _, rewards, dones, infos = batch.step(
            native_actions,
            return_observations=False,
            return_infos=False,
        )
        assert infos == []
        assert rewards.shape == (2, 8) and rewards.dtype == np.float32
        assert dones.shape == (2, 8) and dones.dtype == np.bool_
        assert np.shares_memory(rewards, batch._last_native_batch.rewards)
        assert np.shares_memory(dones, batch._last_native_batch.dones)
        assert batch.get_lobby_done_batch().shape == (2,)
        terminal_results = batch.get_terminal_results_batch()
        assert terminal_results is not None
        placements, ranking, rounds = terminal_results
        assert placements.shape == (2, 8) and placements.dtype == np.int32
        assert ranking.shape == (2, 8) and ranking.dtype == np.int32
        assert rounds.shape == (2,) and rounds.dtype == np.int32
        if not batch.get_lobby_done_batch().any():
            assert np.all(placements == -1)
            assert np.all(ranking == -1)
            assert np.all(rounds == -1)
    finally:
        batch.close()


def test_vector_env_returns_native_anti_loop_mapping_without_copying():
    from vector_lobby_env import LobbyVectorEnv

    metrics = {"execution_attempts": 17, "execution_blocks": 3}

    class MetricsOwner:
        @staticmethod
        def anti_loop_metrics():
            return metrics

    vector = LobbyVectorEnv.__new__(LobbyVectorEnv)
    vector._batch_manager = MetricsOwner()

    assert vector.get_anti_loop_metrics() is metrics


def test_lobby_vector_batch_path_matches_individual_wrapper_path():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    count = 2
    batch = _make_batch_vector(count, 1700, item_catalog)
    individual_envs = [
        CppTFTLobbyWrapper(seed=1700 + index, item_catalog_path=str(item_catalog))
        for index in range(count)
    ]
    try:
        batch_obs = batch.reset(seed=9200)
        individual_obs = np.stack([
            env.reset(seed=9200 + index) for index, env in enumerate(individual_envs)
        ])
        np.testing.assert_array_equal(batch_obs, individual_obs)
        assert np.shares_memory(batch_obs, batch._last_native_batch.observations)
        reset_masks = batch.get_packed_action_masks_batch()
        assert reset_masks.shape == (count, 8, CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH)
        assert np.shares_memory(reset_masks, batch._last_native_batch.action_masks)
        individual_masks = np.stack([
            env.get_packed_action_masks_for_training() for env in individual_envs
        ])
        np.testing.assert_array_equal(reset_masks, individual_masks)

        batch_actions = np.ascontiguousarray(_actions(count), dtype=np.int64)
        individual_results = [
            env.step(_actions(1)[0]) for env in individual_envs
        ]
        batch_obs, batch_rewards, batch_dones, batch_infos = batch.step(batch_actions)
        individual_obs = np.stack([result[0] for result in individual_results])
        individual_rewards = np.stack([result[1] for result in individual_results])
        individual_infos = [result[3] for result in individual_results]
        individual_lobby_done = np.asarray([result[2] for result in individual_results], dtype=np.bool_)
        individual_dones = np.asarray([
            np.ones(8, dtype=np.bool_) if result[2]
            else np.asarray([not player["alive"] for player in result[3]["players"]], dtype=np.bool_)
            for result in individual_results
        ])
        np.testing.assert_array_equal(batch_obs, individual_obs)
        assert np.shares_memory(batch_obs, batch._last_native_batch.observations)
        # With no terminal lobby, NativeAutoResetBatch must alias the
        # transition carriers instead of allocating/copying a second batch.
        assert np.shares_memory(batch_obs, batch._last_native_batch.transition.observations)
        step_masks = batch.get_packed_action_masks_batch()
        assert np.shares_memory(step_masks, batch._last_native_batch.action_masks)
        assert np.shares_memory(step_masks, batch._last_native_batch.transition.action_masks)
        np.testing.assert_array_equal(batch_rewards, individual_rewards)
        np.testing.assert_array_equal(batch_dones, individual_dones)
        np.testing.assert_array_equal(batch.get_lobby_done_batch(), individual_lobby_done)
        assert all(
            isinstance(info.get("rollout_action_context"), dict)
            and info["rollout_action_context"].get("contract_id") == "tft.engine.action-context"
            and "action_traces" in info["rollout_action_context"]
            and "action_outcome_events" in info["rollout_action_context"]
            and "temporal_events" in info["rollout_action_context"]
            and isinstance(info.get("action_context"), dict)
            and info["action_context"].get("contract_id") == "tft.engine.action-context"
            and info["action_context"]["action_traces"] is info["action_traces"]
            and info["action_context"]["action_outcome_events"] is info["action_outcome_events"]
            and info["action_context"]["temporal_events"] is info["temporal_events"]
            for info in batch_infos
        )
        assert np.shares_memory(batch.get_lobby_done_batch(), batch._last_native_batch.lobby_done)
        np.testing.assert_array_equal(
            step_masks,
            np.stack([env.get_packed_action_masks_for_training() for env in individual_envs]),
        )
        for lobby_index, (batch_info, individual_info) in enumerate(zip(batch_infos, individual_infos)):
            assert np.shares_memory(
                batch_info["action_context"]["action_masks"],
                batch._last_native_batch.transition.action_masks[lobby_index],
            )
            assert batch_info["round"] == individual_info["round"]
            assert batch_info["stage"] == individual_info["stage"]
            assert batch_info["step_result_snapshot"]["episode_id"] == individual_info["next_snapshot"]["episode_id"]
            assert batch_info["step_result_snapshot"]["decision_sequence"] == individual_info["next_snapshot"]["decision_sequence"]
            assert batch_info["action_traces"] == individual_info["action_traces"]
    finally:
        batch.close()
        for env in individual_envs:
            env.close()

def test_lobby_vector_batch_reset_failure_invalidates_all_wrappers_and_recovers():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(2, 2700, item_catalog)
    real_manager = batch._batch_manager

    class FailingResetManager:
        def reset(self, *, seed=None, capture_audit_snapshot=True):
            raise RuntimeError("synthetic batch reset failure")

    try:
        batch.reset(seed=9300)
        reset_masks = batch.get_packed_action_masks_batch()
        assert reset_masks.shape == (
            2, 8, CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH
        )
        batch._batch_manager = FailingResetManager()

        with pytest.raises(RuntimeError, match="synthetic batch reset failure"):
            batch.reset(seed=9400)

        for env in batch.envs:
            with pytest.raises(RuntimeError, match="Execute reset"):
                env.get_packed_action_masks_for_training()
            with pytest.raises(RuntimeError, match="Execute reset"):
                env.get_snapshot_metadata()

        with pytest.raises(RuntimeError, match="estado inconsistente"):
            batch.step(np.ascontiguousarray(_actions(2), dtype=np.int64))

        batch._batch_manager = real_manager
        recovered = batch.reset(seed=9500)
        assert recovered.shape[0] == 2
        assert len(batch.step(np.ascontiguousarray(_actions(2), dtype=np.int64))[3]) == 2
    finally:
        batch._batch_manager = real_manager
        batch.close()


def test_lobby_vector_batch_parity_includes_reward_provenance_and_action_events():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    count = 2
    batch = _make_batch_vector(count, 3700, item_catalog)
    individual_envs = [
        CppTFTLobbyWrapper(seed=3700 + index, item_catalog_path=str(item_catalog))
        for index in range(count)
    ]
    try:
        batch.reset(seed=10100)
        for index, env in enumerate(individual_envs):
            env.reset(seed=10100 + index)
        native_actions = np.ascontiguousarray(_actions(count), dtype=np.int64)
        individual_results = [env.step(_actions(1)[0]) for env in individual_envs]
        _, batch_rewards, batch_dones, batch_infos = batch.step(native_actions)
        single_rewards = np.stack([result[1] for result in individual_results])
        single_dones = np.asarray([
            np.ones(8, dtype=np.bool_) if result[2]
            else np.asarray([not player["alive"] for player in result[3]["players"]], dtype=np.bool_)
            for result in individual_results
        ])
        single_infos = [result[3] for result in individual_results]

        np.testing.assert_array_equal(batch_rewards, single_rewards)
        np.testing.assert_array_equal(batch_dones, single_dones)
        engine_ids = [info["step_result_snapshot"]["engine_instance_id"] for info in batch_infos]
        assert len(set(engine_ids)) == count
        all_temporal_ids = set()
        for batch_info, single_info in zip(batch_infos, single_infos):
            for field in ("round", "stage", "lobby_done", "events", "temporal_events"):
                assert _without_instance_identifiers(batch_info[field]) == _without_instance_identifiers(single_info[field])
            assert _without_instance_identifiers(batch_info["action_traces"]) == _without_instance_identifiers(single_info["action_traces"])
            for field in ("action_rewards", "combat_rewards", "placement_rewards"):
                np.testing.assert_array_equal(batch_info[field], single_info[field])
            assert batch_info["step_result_snapshot"]["episode_id"] == single_info["next_snapshot"]["episode_id"]
            assert batch_info["step_result_snapshot"]["decision_sequence"] == single_info["next_snapshot"]["decision_sequence"]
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
    finally:
        batch.close()
        for env in individual_envs:
            env.close()

def test_batch_terminal_autoreset_keeps_transition_and_next_episode_snapshots_separate():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(2, 4800, item_catalog)
    try:
        batch.reset(seed=11100)
        terminal_engine = batch._batch_manager.engine(0)

        # Both lobbies advance through the opening rounds in lockstep.
        for _ in range(4 * 15):
            batch.step(
                np.ascontiguousarray(_actions(2), dtype=np.int64),
                return_observations=False,
                return_infos=False,
            )
            assert not bool(np.asarray(batch._last_native_batch.lobby_done).any())

        # Force only lobby zero to finish through the real combat elimination path.
        assert terminal_engine.set_player_hp_for_testing(0, 1_000_000.0)
        for player_id in range(1, 8):
            assert terminal_engine.set_player_hp_for_testing(player_id, 0.0)

        for _ in range(15):
            _, rewards, dones, infos = batch.step(
                np.ascontiguousarray(_actions(2), dtype=np.int64),
                return_observations=False,
                return_infos=False,
            )
            lobby_done = np.asarray(batch._last_native_batch.lobby_done)
            if bool(lobby_done[0]):
                break
        else:
            pytest.fail("Native Engine did not reach a terminal PvP boundary")

        native_batch = batch._last_native_batch
        assert native_batch.kind == "step"
        np.testing.assert_array_equal(native_batch.lobby_done, np.asarray([True, False]))
        assert native_batch.contract_id == "tft.native-auto-reset-batch"
        assert native_batch.transition.kind == "step"
        assert native_batch.next_state.kind == "next_state"
        catalog_map = batch.envs[0].get_champion_id_map()
        contract = build_semantic_state_checkpoint_contract(catalog_map)
        payload = batch.native_ppo_input(_native_catalog(catalog_map, contract))
        repeated_payload = batch.native_ppo_input(_native_catalog(catalog_map, contract))
        assert payload is not None
        assert payload["kind"] == "step"
        assert "decision_contexts" not in payload
        assert len(payload["decision_identities"]) == 2
        next_context = native_batch.next_state.native_context(0)
        assert payload["decision_identities"][0].engine_instance_id == next_context.engine_instance_id
        assert payload["decision_identities"][0].snapshot_sequence == next_context.snapshot_sequence
        assert len(payload["rollout_action_contexts"]) == 2
        assert payload["rollout_action_contexts"] is repeated_payload["rollout_action_contexts"]
        assert payload["rollout_action_contexts"][0] == repeated_payload["rollout_action_contexts"][0]

        assert infos == []
        terminal_snapshot_only = batch.get_terminal_lobby_snapshot(0)
        assert terminal_snapshot_only["snapshot_kind"] == "step"
        assert terminal_snapshot_only["lobby_done"] is True
        assert "action_context" not in terminal_snapshot_only
        assert "rollout_action_context" not in terminal_snapshot_only
        assert "observations" not in terminal_snapshot_only
        assert "action_masks" not in terminal_snapshot_only
        with pytest.raises(RuntimeError, match="no terminal StepResult"):
            batch.get_terminal_lobby_snapshot(1)

        terminal_info = native_batch.lobby_result(0)
        active_info = native_batch.lobby_result(1)
        assert terminal_info["rollout_action_context"] == payload["rollout_action_contexts"][0]
        terminal_snapshot = terminal_info["step_result_snapshot"]
        reset_snapshot = terminal_info["next_snapshot"]
        active_step_snapshot = active_info["step_result_snapshot"]
        active_next_snapshot = active_info["next_snapshot"]

        assert bool(dones[0].all())
        assert not bool(dones[1].any())
        assert terminal_info["lobby_done"] is True
        assert "snapshot_metadata" not in terminal_info
        assert "decision_snapshot" not in terminal_info
        assert "terminal_snapshot" not in terminal_info
        assert "reset_info" not in terminal_info
        assert "finished" not in terminal_info
        assert "action_trace" not in terminal_info
        assert terminal_snapshot["snapshot_kind"] == "step"
        assert reset_snapshot["snapshot_kind"] == "reset"
        assert terminal_info["next_snapshot"]["episode_id"] == reset_snapshot["episode_id"]
        assert terminal_snapshot["episode_id"] != reset_snapshot["episode_id"]
        assert terminal_snapshot["decision_sequence"] > 0
        terminal_native = terminal_snapshot["native_state_snapshot"]
        reset_native = reset_snapshot["native_state_snapshot"]
        assert terminal_native["temporal_events"]
        assert terminal_native["temporal_contract_id"] == "tft.engine.temporal-history"
        assert reset_native["temporal_events"] == []
        assert reset_native["episode_id"] == reset_snapshot["episode_id"]
        assert active_info["lobby_done"] is False
        assert active_step_snapshot["snapshot_kind"] == "step"
        assert active_next_snapshot["snapshot_kind"] == "step"
        assert active_step_snapshot["episode_id"] == active_next_snapshot["episode_id"]
        assert active_step_snapshot["decision_sequence"] == active_next_snapshot["decision_sequence"]
        reset_decision_snapshot = terminal_info["next_snapshot"]
        assert reset_snapshot["decision_sequence"] == reset_decision_snapshot["decision_sequence"]
        assert reset_snapshot["player_decision_sequences"] == reset_decision_snapshot["player_decision_sequences"]
        placements, ranking, rounds = batch.get_terminal_results_batch()
        assert sorted(int(value) for value in placements[0] if int(value) > 0) == list(range(1, 9))
        assert sorted(int(value) for value in ranking[0] if int(value) >= 0) == list(range(8))
        assert rounds[0] > 0
        assert rewards.shape == (2, 8)
    finally:
        batch.close()

def test_native_ppo_input_keeps_native_payload_when_item_actions_are_ablated(monkeypatch):
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(1, 5800, item_catalog)
    try:
        batch.reset(seed=12300)
        catalog_map = batch.envs[0].get_champion_id_map()
        contract = build_semantic_state_checkpoint_contract(catalog_map)
        monkeypatch.setenv("TFT_ABLATE_ITEM_ACTIONS", "1")

        payload = batch.native_ppo_input(_native_catalog(catalog_map, contract))
        assert payload is not None
        assert payload["kind"] == "reset"
        packed = np.asarray(payload["action_masks"])
        assert packed.dtype == np.bool_
        assert packed.shape == (
            1, 8, CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH
        )
        type_masks = packed[..., :9]
        assert not type_masks[..., 8].any()
        mandatory_anvil = (type_masks.sum(axis=-1) == 1) & type_masks[..., 7]
        np.testing.assert_array_equal(type_masks[..., 7], mandatory_anvil)
        assert np.shares_memory(payload["observations"], batch._last_native_batch.observations)
        assert not np.shares_memory(payload["action_masks"], batch._last_native_batch.action_masks)
    finally:
        batch.close()


def test_ppo_batch_keeps_inspection_mappings_unmaterialized_without_audit():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    manager = _NativeLobbyBatchManager(1, 5905, "", str(item_catalog))
    env = LobbyVectorEnv(
        [lambda: CppTFTLobbyWrapper(
            seed=5905,
            item_catalog_path=str(item_catalog),
            native_engine=manager.engine(0),
        )],
        batch_manager=manager,
        capture_audit_snapshot=False,
    )
    try:
        env.reset(seed=15905, return_observations=False)
        reset_batch = env._last_native_batch
        with pytest.raises(RuntimeError, match="Per-lobby inspection mappings"):
            _ = reset_batch.lobby_results
        catalog_map = manager.engine(0).get_champion_id_map()
        contract = build_semantic_state_checkpoint_contract(catalog_map)
        catalog = _native_catalog(catalog_map, contract)
        reset_payload = env.native_ppo_input(catalog)
        assert reset_payload["kind"] == "reset"
        assert reset_payload["semantic_projection"]["contract_id"] == (
            "tft.ppo.semantic-native-state.v9"
        )

        actions = np.ascontiguousarray([_actions(1)[0]], dtype=np.int64)
        env.step(actions, return_observations=False, return_infos=False)
        step_batch = env._last_native_batch
        with pytest.raises(IndexError, match="Inspection mappings are unavailable"):
            step_batch.lobby_result(0)
        payload = env.native_ppo_input(catalog)
        carrier = payload["rollout_action_contexts"]
        assert type(carrier).__name__ == "NativeRolloutActionContextBatch"
        carrier.validate_for_rollout()
        assert carrier.trace_count(0) == 8
        assert carrier.outcome_count(0) == 8
        assert carrier.round(0) > 0
    finally:
        env.close()


def test_native_action_batch_validation_failure_invalidates_every_wrapper():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(2, 5700, item_catalog)
    try:
        batch.reset(seed=12100)
        invalid_actions = np.zeros((2, 8, 5), dtype=np.int64)
        with pytest.raises(ValueError, match="Native action batch must"):
            batch.step(invalid_actions)

        for env in batch.envs:
            with pytest.raises(RuntimeError, match="Execute reset"):
                env.get_packed_action_masks_for_training()
            with pytest.raises(RuntimeError, match="Execute reset"):
                env.get_snapshot_metadata()

        with pytest.raises(RuntimeError, match="estado inconsistente"):
            batch.step(np.ascontiguousarray(_actions(2), dtype=np.int64))

        assert batch.reset(seed=12200).shape[0] == 2
        assert len(batch.step(np.ascontiguousarray(_actions(2), dtype=np.int64))[3]) == 2
    finally:
        batch.close()

def test_native_rollout_event_carrier_owns_events_after_batch_and_engine_release():
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    manager = _NativeLobbyBatchManager(1, 5950, "", str(item_catalog))
    env = LobbyVectorEnv(
        [lambda: CppTFTLobbyWrapper(
            seed=5950,
            item_catalog_path=str(item_catalog),
            native_engine=manager.engine(0),
        )],
        batch_manager=manager,
        capture_audit_snapshot=False,
    )
    env.reset(seed=15950, return_observations=False)
    catalog_map = manager.engine(0).get_champion_id_map()
    contract = build_semantic_state_checkpoint_contract(catalog_map)
    env.step(
        np.ascontiguousarray([_actions(1)[0]], dtype=np.int64),
        return_observations=False,
        return_infos=False,
    )
    payload = env.native_ppo_input(_native_catalog(catalog_map, contract))
    carrier = payload["rollout_action_contexts"]
    assert type(carrier).__name__ == "NativeRolloutActionContextBatch"
    carrier.validate_for_rollout()
    expected_context = carrier[0]
    assert len(expected_context["action_traces"]) == 8
    assert len(expected_context["action_outcome_events"]) == 8

    # The sidecar is a self-owned shared_ptr carrier. It must remain readable
    # after the vector environment and its Engine manager release their owners.
    env.close()
    del payload, env, manager
    carrier.validate_for_rollout()
    assert carrier[0] == expected_context


def test_native_rollout_event_carrier_owns_storage_after_batch_release():
    """The Python carrier must keep its C++ shared_ptr owner alive independently."""
    import gc

    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    manager = _NativeLobbyBatchManager(1, 7690, "", str(item_catalog))
    env = LobbyVectorEnv(
        [
            lambda: CppTFTLobbyWrapper(
                seed=7690,
                item_catalog_path=str(item_catalog),
                native_engine=manager.engine(0),
            )
        ],
        batch_manager=manager,
        capture_audit_snapshot=False,
    )
    env.reset(seed=97690, return_observations=False)
    catalog_map = manager.engine(0).get_champion_id_map()
    contract = build_semantic_state_checkpoint_contract(catalog_map)
    native_catalog = _native_catalog(catalog_map, contract)
    env.step(
        np.ascontiguousarray(
            [[[6, 0, 0, 0, 0, 0] for _ in range(8)]],
            dtype=np.int64,
        ),
        return_observations=False,
        return_infos=False,
    )

    step_batch = env._last_native_batch
    step_payload = env.native_ppo_input(native_catalog)
    carrier = step_payload["rollout_action_contexts"]
    expected_counts = (
        carrier.trace_count(0),
        carrier.outcome_count(0),
        carrier.temporal_count(0),
    )
    assert len(carrier) == 1
    assert expected_counts[0] > 0
    carrier.validate_for_rollout()

    # Drop every Python reference to the batch/manager. The pybind carrier's
    # shared_ptr must independently retain the event vectors and lobby offsets.
    env.close()
    del step_payload
    del step_batch
    del env
    del manager
    gc.collect()

    assert len(carrier) == 1
    assert (
        carrier.trace_count(0),
        carrier.outcome_count(0),
        carrier.temporal_count(0),
    ) == expected_counts
    carrier.validate_for_rollout()

    # Explicit indexing remains the supported cold diagnostic materializer.
    inspected = carrier[0]
    assert len(inspected["action_traces"]) == expected_counts[0]
    assert len(inspected["action_outcome_events"]) == expected_counts[1]
    assert len(inspected["temporal_events"]) == expected_counts[2]

    # Diagnostic dicts are detached snapshots: mutating them must never mutate
    # the native carrier's private C++ vectors or its lobby offsets.
    inspected["action_traces"].clear()
    inspected["action_outcome_events"].clear()
    inspected["temporal_events"].clear()
    assert (
        carrier.trace_count(0),
        carrier.outcome_count(0),
        carrier.temporal_count(0),
    ) == expected_counts
    re_inspected = carrier[0]
    assert len(re_inspected["action_traces"]) == expected_counts[0]
    assert len(re_inspected["action_outcome_events"]) == expected_counts[1]
    assert len(re_inspected["temporal_events"]) == expected_counts[2]



def test_post_action_semantic_projection_tracks_reroll_buy_sell_and_buy_xp():
    """The next PPO decision must use the exact state produced by each action."""
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    batch = _make_batch_vector(1, 6800, item_catalog)
    try:
        batch.reset(seed=16800)
        engine = batch._batch_manager.engine(0)
        catalog_map = batch.envs[0].get_champion_id_map()
        contract = build_semantic_state_checkpoint_contract(catalog_map)
        native_catalog = _native_catalog(catalog_map, contract)
        champion_names = list(catalog_map)[:5]
        assert len(champion_names) == 5

        def execute(action):
            actions = np.asarray(_actions(1), dtype=np.int64)
            actions[0, 0] = np.asarray(action, dtype=np.int64)
            _, _, _, infos = batch.step(actions)
            payload = batch.native_ppo_input(native_catalog)
            assert payload["kind"] == "step"
            return infos[0], payload

        def assert_projection_matches_snapshot(info, payload, expected_action_count):
            projection = payload["semantic_projection"]
            numeric = projection["numeric"]
            champion_ids = projection["champion_ids"]
            snapshot_player = info["next_snapshot"]["native_state_snapshot"]["players"][0]
            assert numeric.shape[0:2] == (1, 8)
            assert champion_ids.shape == (1, 8, 42)
            assert numeric[0, 0, 5] == pytest.approx(snapshot_player["gold"] / 200.0)
            assert numeric[0, 0, 7] == pytest.approx(snapshot_player["xp"] / 10.0)
            assert numeric[0, 0, 23] == pytest.approx(
                min(expected_action_count, 10) / 10.0
            )
            assert snapshot_player["actions_taken_this_round"] == expected_action_count
            assert payload["decision_identities"][0].snapshot_sequence == (
                info["next_snapshot"]["decision_sequence"]
            )
            return projection, snapshot_player

        # REROLL: gold, offer identities/revisions and action count must all
        # reflect the handler result, not the pre-action PPO snapshot.
        assert engine.set_player_economy_for_testing(0, 30, 5, 0)
        assert engine.set_next_shop_roll_for_testing(0, champion_names)
        initial_snapshot_player = engine.get_audit_snapshot()["players"][0]
        initial_action_count = initial_snapshot_player["actions_taken_this_round"]
        initial_shop_uuids = [offer["uuid"] for offer in initial_snapshot_player["shop"]]
        initial_shop_revisions = initial_snapshot_player["shop_offer_revisions"]
        reroll_info, reroll_payload = execute([1, 0, 0, 0, 0, 0])
        reroll_event = reroll_info["action_outcome_events"][0]
        assert reroll_event["action_family"] == "reroll"
        assert reroll_event["handler_applied"] is True
        assert reroll_event["gold_before"] == 30
        assert reroll_event["gold_after"] == 28
        reroll_projection, reroll_player = assert_projection_matches_snapshot(
            reroll_info, reroll_payload, initial_action_count + 1
        )
        reroll_shop_uuids = [offer["uuid"] for offer in reroll_player["shop"]]
        assert reroll_shop_uuids != initial_shop_uuids
        assert reroll_player["shop_offer_revisions"] != initial_shop_revisions
        # Semantic champion IDs reserve zero for empty/unknown; catalog IDs are shifted by one.
        expected_shop_ids = [catalog_map[name] + 1 for name in champion_names]
        np.testing.assert_array_equal(
            reroll_projection["champion_ids"][0, 0, 37:42],
            np.asarray(expected_shop_ids, dtype=np.int64),
        )
        assert reroll_player["gold"] == reroll_event["gold_after"]

        # BUY then SELL: the next semantic row must add the purchased unit to
        # the bench and remove it again after the sale, while gold follows suit.
        purchase_name = champion_names[0]
        purchase_id = catalog_map[purchase_name]
        assert engine.set_player_economy_for_testing(0, 30, 5, 0)
        assert engine.set_shop_offer_for_testing(0, 0, purchase_name)
        pre_buy_bench = engine.get_audit_snapshot()["players"][0]["bench"]
        pre_buy_uuids = {
            unit["uuid"] for unit in pre_buy_bench
            if unit["occupied"] and unit.get("uuid")
        }
        buy_info, buy_payload = execute([0, 0, 0, 0, 0, 0])
        buy_event = buy_info["action_outcome_events"][0]
        assert buy_event["action_family"] == "purchase"
        assert buy_event["handler_applied"] is True
        buy_projection, buy_player = assert_projection_matches_snapshot(
            buy_info, buy_payload, initial_action_count + 2
        )
        assert purchase_id + 1 in buy_projection["champion_ids"][0, 0, 28:37]
        purchased_units = [
            (slot, unit) for slot, unit in enumerate(buy_player["bench"])
            if unit["occupied"] and unit.get("uuid")
            and unit["uuid"] not in pre_buy_uuids
            and unit["champion_internal_id"] == purchase_id
        ]
        assert len(purchased_units) == 1
        purchased_bench_slot, purchased_unit = purchased_units[0]
        purchased_unit_uuid = purchased_unit["uuid"]
        assert buy_player["gold"] == buy_event["gold_after"]

        # The action schema places bench_slot in component 2. Sell the exact
        # unit purchased above instead of assuming it occupies bench slot zero.
        sell_info, sell_payload = execute([5, 0, purchased_bench_slot, 0, 0, 0])
        sell_event = sell_info["action_outcome_events"][0]
        assert sell_event["action_family"] == "sale"
        assert sell_event["handler_applied"] is True
        assert sell_event["sale_proceeds"] > 0
        sell_projection, sell_player = assert_projection_matches_snapshot(
            sell_info, sell_payload, initial_action_count + 3
        )
        assert not any(
            unit["occupied"] and unit.get("uuid") == purchased_unit_uuid
            for unit in sell_player["bench"]
        )
        assert purchased_unit_uuid not in sell_player["entity_identity"]["unit_uuids"][28:37]
        assert purchase_id + 1 not in sell_projection["champion_ids"][0, 0, 28:37]
        assert sell_player["gold"] == sell_event["gold_after"]

        # BUY_XP: both XP and gold in the following PPO projection must match
        # the factual native action outcome.
        assert engine.set_player_economy_for_testing(0, 30, 5, 0)
        xp_info, xp_payload = execute([2, 0, 0, 0, 0, 0])
        xp_event = xp_info["action_outcome_events"][0]
        assert xp_event["action_family"] == "xp_purchase"
        assert xp_event["handler_applied"] is True
        assert xp_event["xp_after"] > xp_event["xp_before"]
        xp_projection, xp_player = assert_projection_matches_snapshot(
            xp_info, xp_payload, initial_action_count + 4
        )
        assert xp_projection["numeric"][0, 0, 7] == pytest.approx(
            xp_event["xp_after"] / 10.0
        )
        assert xp_player["gold"] == xp_event["gold_after"]
    finally:
        batch.close()
