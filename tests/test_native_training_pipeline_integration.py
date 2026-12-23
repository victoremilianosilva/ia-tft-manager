"""End-to-end proof that native lobby experience updates the PPO policy."""
from __future__ import annotations

from pathlib import Path
import json

import numpy as np
import torch

from trainer import Trainer
from training_config import TrainingConfig
from cpp_lobby_env import CppTFTLobbyWrapper, _NativeLobbyBatchManager, _NativeSemanticCatalog
from native_ppo_input import NativePPOInputBatch, build_native_rollout_transition_metadata
from semantic_observation import build_semantic_state_checkpoint_contract, catalog_identity
from vector_lobby_env import LobbyVectorEnv


def test_native_lobby_experience_reaches_gae_and_updates_policy(
    tmp_path, monkeypatch
):
    # Keep the production Trainer/NativeLobbyBatchManager path, but make the
    # workload deterministic, CPU-only, and short enough for every CI run.
    monkeypatch.setenv("TFT_NUM_LOBBIES", "1")
    monkeypatch.setenv("TFT_ROLLOUT_STEPS", "2")
    monkeypatch.setenv("TFT_PPO_BATCH_SIZE", "8")
    monkeypatch.setenv("TFT_PPO_EPOCHS", "1")
    monkeypatch.setenv("TFT_TOTAL_UPDATES", "1")
    monkeypatch.setenv("TFT_PPO_DEVICE", "cpu")
    monkeypatch.setenv("TFT_PPO_TARGET_KL", "none")
    monkeypatch.setenv("TFT_TRAIN_SEED", "608123")
    monkeypatch.setenv("TFT_CHECKPOINT_PATH", str(tmp_path / "native-ppo.pt"))
    monkeypatch.setenv("TFT_TRAIN_LOG_DIR", str(tmp_path / "tensorboard"))
    monkeypatch.setenv("TFT_RUN_MANIFEST_PATH", str(tmp_path / "run-manifest.json"))
    rollout_audit_path = tmp_path / "ppo-rollout-audit.jsonl"
    monkeypatch.setenv("TFT_PPO_ROLLOUT_AUDIT_PATH", str(rollout_audit_path))

    config = TrainingConfig(
        seed=608123,
        num_lobbies=1,
        rollout_steps=2,
        batch_size=8,
        ppo_epochs=1,
        total_updates=1,
        device="cpu",
        target_kl=None,
        checkpoint_path=str(tmp_path / "native-ppo.pt"),
        log_dir=str(tmp_path / "tensorboard"),
        run_manifest_path=str(tmp_path / "run-manifest.json"),
    )
    trainer = Trainer(config=config)
    before = {
        name: parameter.detach().clone()
        for name, parameter in trainer.policy.named_parameters()
        if parameter.requires_grad
    }
    captured = {"losses": []}
    original_update = trainer.ppo.update
    original_compute_loss = trainer.ppo.compute_loss

    def observe_real_loss(*args, **kwargs):
        result = original_compute_loss(*args, **kwargs)
        captured["losses"].append(result[0].detach().clone())
        return result

    trainer.ppo.compute_loss = observe_real_loss

    def observe_real_ppo_update(rollout, batch_size=256, epochs=4):
        # This wrapper observes the real RolloutBuffer after Trainer has
        # collected native transitions and computed GAE. It does not replace
        # PPO.update, the optimizer, policy, or native Engine.
        captured["rollout"] = rollout
        captured["advantages"] = rollout.advantages[:rollout.ptr].detach().clone()
        captured["returns"] = rollout.returns[:rollout.ptr].detach().clone()
        captured["metadata"] = tuple(rollout._native_metadata_records[:rollout.ptr])
        metrics = original_update(rollout, batch_size=batch_size, epochs=epochs)
        captured["metrics"] = metrics
        captured["gradients"] = [
            parameter.grad.detach().clone()
            for parameter in trainer.policy.parameters()
            if parameter.grad is not None
        ]
        return metrics

    trainer.ppo.update = observe_real_ppo_update
    trainer.train(total_updates=1, rollout_steps=2)

    assert "rollout" in captured
    rollout = captured["rollout"]
    assert rollout.ptr == 2
    assert rollout.num_envs == 8
    assert bool(rollout.trajectory_valid[:rollout.ptr].all())
    assert bool(rollout.optimization_valid[:rollout.ptr].all())

    # Actions, old log-probabilities, values, rewards, dones and masks were
    # written by Trainer from the native step and policy output.
    assert rollout.actions.shape[:2] == (2, 8)
    assert rollout.logprobs.shape == (2, 8)
    assert rollout.values.shape == (2, 8)
    assert rollout.rewards.shape == (2, 8)
    assert rollout.dones.shape == (2, 8)
    assert rollout._mask_buffer.shape[:2] == (2, 8)
    assert torch.isfinite(rollout.logprobs[:2]).all()
    assert torch.isfinite(rollout.values[:2]).all()
    assert torch.isfinite(rollout.rewards[:2]).all()
    assert torch.isfinite(rollout.dones[:2]).all()
    assert bool(rollout._mask_buffer[:2].any(dim=-1).all())

    # The native transition sidecar binds decision/next-state identities,
    # C++ action events and compact native reward decomposition per lobby.
    assert len(captured["metadata"]) == 2
    for metadata in captured["metadata"]:
        assert metadata["contract_id"] == "tft.native-rollout-transition"
        assert metadata["contract_version"] == 4
        assert metadata["reward_contract_id"] == "tft.ppo.native-reward-components"
        assert metadata["reward_components_validated"] is True
        assert len(metadata["reward_components"]["total"]) == 1
        np.testing.assert_allclose(
            metadata["reward_components"]["total"],
            metadata["reward_components"]["action"]
            + metadata["reward_components"]["combat"]
            + metadata["reward_components"]["placement"],
            rtol=0.0,
            atol=1e-5,
        )
        assert len(metadata["decision_identities"]) == 8
        assert len(metadata["next_identities"]) == 8
        assert len(metadata["action_contexts"]) == 1
        metadata["action_contexts"].validate_for_rollout()

    assert torch.isfinite(captured["advantages"]).all()
    assert torch.isfinite(captured["returns"]).all()
    assert captured["advantages"].shape == (2, 8)
    assert captured["returns"].shape == (2, 8)

    metrics = captured["metrics"]
    assert metrics["optimizer_steps"] >= 1
    assert captured["losses"]
    assert all(torch.isfinite(loss).all() for loss in captured["losses"])
    assert captured["gradients"]
    assert all(torch.isfinite(gradient).all() for gradient in captured["gradients"])

    after = dict(trainer.policy.named_parameters())
    changed = [
        name for name, previous in before.items()
        if not torch.equal(previous, after[name].detach())
    ]
    assert changed, "PPO completed without changing any trainable policy parameter"
    assert all(torch.isfinite(parameter).all() for parameter in after.values())
    assert rollout_audit_path.exists()
    audit_rows = [
        json.loads(line)
        for line in rollout_audit_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(audit_rows) == 16
    assert all(row["reward_components"] for row in audit_rows)
    assert all(row["training_provenance"]["status"] == "manifest_bound" for row in audit_rows)
    assert rollout_audit_path.with_suffix(".md").exists()



def test_native_terminal_autoreset_keeps_elimination_and_identity_aligned():
    """A native elimination and terminal reset preserve old and new identities."""
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    manager = _NativeLobbyBatchManager(1, 608124, "", str(item_catalog))
    envs = [
        lambda: CppTFTLobbyWrapper(
            seed=608124,
            item_catalog_path=str(item_catalog),
            native_engine=manager.engine(0),
        )
    ]
    batch = LobbyVectorEnv(
        envs,
        batch_manager=manager,
        capture_audit_snapshot=False,
    )
    try:
        batch.reset(seed=608124, return_observations=False)
        catalog_map = batch.envs[0].get_champion_id_map()
        semantic_contract = build_semantic_state_checkpoint_contract(catalog_map)
        identity = catalog_identity(catalog_map)
        catalog = _NativeSemanticCatalog(
            catalog_map,
            identity["sha256"],
            semantic_contract["sha256"],
        )
        decision_input = NativePPOInputBatch.from_native_payload(
            batch.native_ppo_input(catalog), "cpu"
        )
        initial_identity = decision_input.decision_identities[0]

        # Keep two players alive through preparation so the native Engine
        # advances to its first PvP round. Player 1 starts at zero HP and is
        # eliminated by the real combat-resolution boundary; players 2-7 are
        # already eliminated by the deterministic native fixture.
        for player_id in range(2, 8):
            assert batch.envs[0]._engine.set_player_alive_for_testing(
                player_id, False
            )
        assert batch.envs[0]._engine.set_player_hp_for_testing(1, 0.0)

        saw_eliminated_transition = False
        saw_terminal_autoreset = False
        terminal_step_index = None
        # Keep advancing the real native preparation/PvP cycle until the
        # engine reports terminal. The 15-action preparation limit is an
        # implementation detail; the test should prove the terminal contract
        # without coupling its stop condition to a guessed round count.
        for step_index in range(120):
            actions = np.zeros((1, 8, 6), dtype=np.int64)
            actions[:, :, 0] = 6
            _, rewards, dones, infos = batch.step(
                actions,
                return_observations=False,
                return_infos=False,
            )
            assert infos == []
            assert rewards.shape == (1, 8) and rewards.dtype == np.float32
            assert dones.shape == (1, 8) and dones.dtype == np.bool_
            assert np.isfinite(rewards).all()

            next_input = NativePPOInputBatch.from_native_payload(
                batch.native_ppo_input(catalog), "cpu"
            )
            transition = build_native_rollout_transition_metadata(
                decision_input, next_input
            )
            transition["action_contexts"].validate_for_rollout()
            assert transition["action_contexts"].outcome_count(0) == 8
            assert transition["action_contexts"].episode_id(0) == (
                decision_input.decision_identities[0].episode_id
            )

            if step_index == 0:
                assert not batch.get_lobby_done_batch()[0]
                assert dones[0, 0] == np.bool_(False)
                assert dones[0, 1] == np.bool_(False)
                assert dones[0, 2:].all()
                saw_eliminated_transition = True

            if batch.get_lobby_done_batch()[0]:
                terminal_step_index = step_index
                assert dones[0].all()
                placements, ranking, rounds = batch.get_terminal_results_batch()
                assert placements.shape == (1, 8)
                assert ranking.shape == (1, 8)
                assert rounds.shape == (1,)
                assert rounds.dtype == np.int32
                assert np.isfinite(next_input.observations).all()
                assert next_input.masks.packed_tensor.shape[0] == 8
                assert bool(next_input.masks.packed_tensor.any(dim=-1).all())

                reset_identity = next_input.decision_identities[0]
                assert reset_identity.engine_instance_id == initial_identity.engine_instance_id
                assert reset_identity.episode_id > initial_identity.episode_id
                assert transition["action_contexts"].episode_id(0) < reset_identity.episode_id
                assert np.shares_memory(
                    rewards, batch._last_native_batch.rewards
                )
                assert np.shares_memory(
                    dones, batch._last_native_batch.dones
                )
                saw_terminal_autoreset = True
                break

            decision_input = next_input

        assert saw_eliminated_transition
        assert saw_terminal_autoreset, "native lobby did not reach terminal auto-reset within 120 decisions"
        assert terminal_step_index is not None
    finally:
        batch.close()
