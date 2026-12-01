"""Versioned PPO reward contract.

Reward v1 deliberately keeps action-level shaping neutral while the remaining
legacy composition-dependent signals lack a causal, calibrated contract.
Native PvP combat and one-time terminal placement remain the outcome rewards.
"""
from __future__ import annotations

import hashlib
import json

import numpy as np
from collections.abc import Mapping

REWARD_CONTRACT_ID = "tft.ppo.outcome-reward.v1"
REWARD_CONTRACT_VERSION = 1

_REWARD_CONTRACT_PAYLOAD = {
    "contract_id": REWARD_CONTRACT_ID,
    "version": REWARD_CONTRACT_VERSION,
    "action_reward": {
        "mode": "neutral",
        "value": 0.0,
        "reason": "uncalibrated_action_shaping_disabled",
    },
    "combat_reward": {
        "owner": "TFTLobby::step",
        "source": "resolved_native_pvp_outcome",
        "credit": "once_per_player_per_resolved_pvp_round",
    },
    "placement_reward": {
        "owner": "TFTLobby::step",
        "source": "validated_final_placement",
        "credit": "once_per_player_when_placement_becomes_known",
        "formula": "1 - 2 * (placement - 1) / (lobby_size - 1)",
    },
    "invalid_transition": "contract_failure_not_player_reward",
    "temporal_credit": {
        "algorithm": "per_agent_gae",
        "validity_boundary": "invalid_transition_breaks_recursion",
    },
}


def _canonical_hash(payload: Mapping) -> str:
    encoded = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


REWARD_CONTRACT_HASH = _canonical_hash(_REWARD_CONTRACT_PAYLOAD)


def build_reward_checkpoint_contract() -> dict:
    return {
        "contract_id": REWARD_CONTRACT_ID,
        "version": REWARD_CONTRACT_VERSION,
        "sha256": REWARD_CONTRACT_HASH,
    }


def validate_reward_checkpoint_contract(manifest: Mapping) -> None:
    if not isinstance(manifest, Mapping):
        raise TypeError("reward_contract do checkpoint deve ser um mapping.")
    expected = build_reward_checkpoint_contract()
    if dict(manifest) != expected:
        raise ValueError(
            "reward_contract incompatível: "
            f"esperado {expected}, recebido {dict(manifest)}."
        )


def validate_reward_batch_components(
    rewards,
    action_rewards,
    combat_rewards,
    placement_rewards,
    *,
    expected_shape,
    tolerance: float = 1e-5,
) -> None:
    """Validate native PPO reward decomposition without rebuilding player rows."""
    if not np.isfinite(tolerance) or tolerance <= 0.0:
        raise ValueError("tolerance deve ser positivo e finito.")
    arrays = {
        "rewards": rewards,
        "action_rewards": action_rewards,
        "combat_rewards": combat_rewards,
        "placement_rewards": placement_rewards,
    }
    for name, values in arrays.items():
        if not isinstance(values, np.ndarray):
            raise TypeError(f"{name} deve permanecer no carrier NumPy nativo.")
        if values.dtype != np.float32 or values.shape != tuple(expected_shape):
            raise ValueError(
                f"{name} deve ser float32 com shape {tuple(expected_shape)}; "
                f"recebido {values.dtype} {values.shape}."
            )
        if not values.flags.c_contiguous:
            raise ValueError(f"{name} deve permanecer contíguo.")
        if not np.isfinite(values).all():
            raise ValueError(f"{name} contém valor não finito.")
    if np.any(np.abs(action_rewards) > tolerance):
        raise ValueError(
            "Reward Contract v1 exige action_rewards neutros; "
            "shaping exige novo contrato versionado."
        )
    components = action_rewards + combat_rewards + placement_rewards
    if not np.allclose(rewards, components, rtol=0.0, atol=tolerance):
        raise ValueError("Reward total diverge da soma action + combat + placement.")
