"""End-to-end proof that native lobby experience updates the PPO policy."""
from __future__ import annotations

import copy

import numpy as np
import torch

from trainer import Trainer
from training_config import TrainingConfig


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
    captured = {}
    original_update = trainer.ppo.update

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

    # The native transition sidecar pins decision/next-state identities and
    # the C++ action-event carrier for each lobby in each rollout step.
    assert len(captured["metadata"]) == 2
    for metadata in captured["metadata"]:
        assert metadata["contract_id"] == "tft.native-rollout-transition"
        assert metadata["contract_version"] == 3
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
    assert metrics["batches_processed"] >= 1
    assert captured["gradients"]
    assert all(torch.isfinite(gradient).all() for gradient in captured["gradients"])

    after = dict(trainer.policy.named_parameters())
    changed = [
        name for name, previous in before.items()
        if not torch.equal(previous, after[name].detach())
    ]
    assert changed, "PPO completed without changing any trainable policy parameter"
    assert all(torch.isfinite(parameter).all() for parameter in after.values())
