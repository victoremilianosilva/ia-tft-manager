"""Configuração central, validada e auditável do treinamento PPO."""
from __future__ import annotations

import math
import os
from dataclasses import asdict, dataclass, fields
from typing import Any


def cosine_lr_factor(step: int, base_lr: float, min_lr: float, total_steps: int) -> float:
    """Cosine decay that clamps at min_lr instead of rising after its horizon."""
    if base_lr <= 0 or min_lr < 0 or min_lr > base_lr or total_steps <= 0:
        raise ValueError("Parâmetros inválidos para o schedule de learning rate.")
    progress = min(1.0, max(0.0, float(step) / float(total_steps)))
    min_factor = float(min_lr) / float(base_lr)
    return min_factor + (1.0 - min_factor) * 0.5 * (1.0 + math.cos(math.pi * progress))


@dataclass
class TrainingConfig:
    learning_rate: float = 3e-4
    min_learning_rate: float = 5e-5
    lr_schedule_updates: int = 1000
    adam_eps: float = 1e-5
    adam_beta1: float = 0.9
    adam_beta2: float = 0.999
    weight_decay: float = 0.0

    clip_coef: float = 0.2
    entropy_coef_initial: float = 0.02
    entropy_coef_final: float = 0.005
    entropy_decay_rate: float = 2.0
    entropy_schedule_updates: int = 1000
    vf_coef: float = 0.5
    max_grad_norm: float = 0.5
    target_kl: float | None = 0.02

    batch_size: int = 64
    ppo_epochs: int = 4
    rollout_steps: int = 128

    gamma: float = 0.99
    gae_lambda: float = 0.95

    num_lobbies: int = 4
    # 0 selects a bounded native default (up to 8 workers); 1 forces serial execution.
    lobby_workers: int = 0
    device: str = "cpu"
    total_updates: int = 280
    checkpoint_path: str = "checkpoints/native_ppo/seed_42.pt"
    seed: int = 42
    log_dir: str = "tft_logs/native_ppo"
    run_manifest_path: str = "training_runs/native_ppo/run_manifest.json"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def validate(self) -> None:
        finite_fields = (
            "learning_rate", "min_learning_rate", "adam_eps", "adam_beta1", "adam_beta2",
            "weight_decay", "clip_coef",
            "entropy_coef_initial", "entropy_coef_final", "entropy_decay_rate",
            "vf_coef", "max_grad_norm", "gamma", "gae_lambda",
        )
        for name in finite_fields:
            if not math.isfinite(float(getattr(self, name))):
                raise ValueError(f"{name} deve ser finito.")
        if self.target_kl is not None and not math.isfinite(float(self.target_kl)):
            raise ValueError("target_kl deve ser finito ou None.")
        integer_fields = (
            "lr_schedule_updates", "entropy_schedule_updates", "batch_size",
            "ppo_epochs", "rollout_steps", "num_lobbies", "total_updates",
        )
        for name in integer_fields:
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                raise ValueError(f"{name} deve ser um inteiro > 0.")
        if isinstance(self.lobby_workers, bool) or not isinstance(self.lobby_workers, int) or not 0 <= self.lobby_workers <= 64:
            raise ValueError("lobby_workers deve ser um inteiro entre 0 e 64 (0 = automatico).")
        if isinstance(self.seed, bool) or not isinstance(self.seed, int) or not 0 <= self.seed <= 0xFFFFFFFF:
            raise ValueError("seed deve ser um inteiro entre 0 e 2^32-1.")
        for name in ("learning_rate", "adam_eps"):
            if getattr(self, name) <= 0:
                raise ValueError(f"{name} deve ser > 0.")
        if not 0 <= self.min_learning_rate <= self.learning_rate:
            raise ValueError("min_learning_rate deve estar entre 0 e learning_rate.")
        if not 0 <= self.entropy_coef_final <= self.entropy_coef_initial:
            raise ValueError("entropy_coef_final deve estar entre 0 e entropy_coef_initial.")
        if self.entropy_decay_rate <= 0:
            raise ValueError("entropy_decay_rate deve ser > 0.")
        if not 0 < self.adam_beta1 < 1 or not 0 < self.adam_beta2 < 1:
            raise ValueError("adam_beta1 e adam_beta2 devem estar entre 0 e 1.")
        if self.weight_decay < 0:
            raise ValueError("weight_decay deve ser >= 0.")
        if not 0 < self.clip_coef < 1:
            raise ValueError("clip_coef deve estar entre 0 e 1.")
        if self.vf_coef < 0 or self.max_grad_norm <= 0:
            raise ValueError("vf_coef deve ser >= 0 e max_grad_norm deve ser > 0.")
        if self.target_kl is not None and self.target_kl <= 0:
            raise ValueError("target_kl deve ser > 0 ou None.")
        if not 0 <= self.gamma <= 1 or not 0 <= self.gae_lambda <= 1:
            raise ValueError("gamma e gae_lambda devem estar entre 0 e 1.")
        if self.device not in {"cpu", "cuda", "auto"}:
            raise ValueError("device deve ser 'cpu', 'cuda' ou 'auto'.")
        for name in ("checkpoint_path", "log_dir", "run_manifest_path"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} não pode ser vazio.")

    @classmethod
    def from_env(cls, base: TrainingConfig | dict[str, Any] | None = None) -> TrainingConfig:
        if isinstance(base, cls):
            values = base.to_dict()
        elif isinstance(base, dict):
            values = dict(base)
        elif base is None:
            values = {}
        else:
            raise TypeError("config deve ser TrainingConfig, dict ou None.")
        allowed = {field.name for field in fields(cls)}
        unknown = set(values) - allowed
        if unknown:
            raise ValueError(f"Parâmetros desconhecidos: {sorted(unknown)}")
        config = cls(**values)

        env_fields = {
            "learning_rate": ("TFT_PPO_LR", float),
            "min_learning_rate": ("TFT_PPO_MIN_LR", float),
            "lr_schedule_updates": ("TFT_PPO_LR_SCHEDULE_UPDATES", int),
            "adam_eps": ("TFT_PPO_ADAM_EPS", float),
            "adam_beta1": ("TFT_PPO_ADAM_BETA1", float),
            "adam_beta2": ("TFT_PPO_ADAM_BETA2", float),
            "weight_decay": ("TFT_PPO_WEIGHT_DECAY", float),
            "clip_coef": ("TFT_PPO_CLIP_COEF", float),
            "entropy_coef_initial": ("TFT_PPO_ENT_COEF", float),
            "entropy_coef_final": ("TFT_PPO_ENT_COEF_FINAL", float),
            "entropy_decay_rate": ("TFT_PPO_ENT_DECAY_RATE", float),
            "entropy_schedule_updates": ("TFT_PPO_ENT_SCHEDULE_UPDATES", int),
            "vf_coef": ("TFT_PPO_VF_COEF", float),
            "max_grad_norm": ("TFT_PPO_MAX_GRAD_NORM", float),
            "batch_size": ("TFT_PPO_BATCH_SIZE", int),
            "ppo_epochs": ("TFT_PPO_EPOCHS", int),
            "rollout_steps": ("TFT_ROLLOUT_STEPS", int),
            "num_lobbies": ("TFT_NUM_LOBBIES", int),
            "lobby_workers": ("TFT_LOBBY_WORKERS", int),
            "device": ("TFT_PPO_DEVICE", str),
            "total_updates": ("TFT_TOTAL_UPDATES", int),
            "gamma": ("TFT_PPO_GAMMA", float),
            "gae_lambda": ("TFT_PPO_GAE_LAMBDA", float),
            "seed": ("TFT_TRAIN_SEED", int),
        }
        for name, (env_name, converter) in env_fields.items():
            raw = os.getenv(env_name)
            if raw is not None and raw.strip():
                try:
                    setattr(config, name, converter(raw))
                except ValueError as exc:
                    raise ValueError(f"{env_name} inválido: {raw!r}") from exc

        raw_kl = os.getenv("TFT_PPO_TARGET_KL")
        if raw_kl is not None and raw_kl.strip():
            config.target_kl = None if raw_kl.strip().lower() in {"none", "off", "disabled"} else float(raw_kl)
        raw_checkpoint = os.getenv("TFT_CHECKPOINT_PATH")
        if raw_checkpoint:
            config.checkpoint_path = raw_checkpoint
        raw_log_dir = os.getenv("TFT_TRAIN_LOG_DIR")
        if raw_log_dir:
            config.log_dir = raw_log_dir
        raw_manifest_path = os.getenv("TFT_RUN_MANIFEST_PATH")
        if raw_manifest_path:
            config.run_manifest_path = raw_manifest_path
        config.validate()
        return config
