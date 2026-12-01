"""Versioned PPO reward contract.

Reward v1 deliberately keeps action-level shaping neutral while the remaining
legacy composition-dependent signals lack a causal, calibrated contract.
Native PvP combat and one-time terminal placement remain the outcome rewards.
"""
from __future__ import annotations

import hashlib
import json

import numpy as np
from collections.abc import Mapping, Sequence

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


def validate_native_action_event_contexts(contexts, *, expected_lobbies: int) -> None:
    """Validate every lobby's native action/event envelope on the PPO path."""
    if (
        isinstance(contexts, (str, bytes))
        or not hasattr(contexts, "__len__")
        or not hasattr(contexts, "__getitem__")
        or len(contexts) != expected_lobbies
    ):
        raise ValueError("Native rollout action contexts must contain one row per lobby.")

    for lobby_index, context in enumerate(contexts):
        if not isinstance(context, Mapping):
            raise TypeError(f"Native action context {lobby_index} must be a mapping.")
        engine_id = context.get("engine_instance_id")
        episode_id = context.get("episode_id")
        decision_sequence = context.get("decision_sequence")
        player_sequences = context.get("player_decision_sequences")
        if (
            context.get("contract_id") != "tft.engine.action-context"
            or context.get("contract_version") != 1
            or not isinstance(engine_id, str) or not engine_id.strip()
            or isinstance(episode_id, bool) or not isinstance(episode_id, int) or episode_id < 0
            or isinstance(decision_sequence, bool) or not isinstance(decision_sequence, int) or decision_sequence <= 0
            or not isinstance(player_sequences, Sequence)
            or isinstance(player_sequences, (str, bytes))
            or len(player_sequences) != 8
        ):
            raise ValueError(f"Native action context {lobby_index} has invalid identity/contract.")
        traces = context.get("action_traces")
        outcomes = context.get("action_outcome_events")
        temporal_events = context.get("temporal_events")
        if (
            not isinstance(traces, Sequence) or isinstance(traces, (str, bytes)) or len(traces) != 8
            or not isinstance(outcomes, Sequence) or isinstance(outcomes, (str, bytes)) or len(outcomes) != 8
            or not isinstance(temporal_events, Sequence) or isinstance(temporal_events, (str, bytes))
        ):
            raise ValueError(f"Native action context {lobby_index} has incomplete event rows.")

        action_ids = set()
        for player_id, (trace, event) in enumerate(zip(traces, outcomes, strict=True)):
            if not isinstance(trace, Mapping) or not isinstance(event, Mapping):
                raise TypeError(f"Native action event row {lobby_index}/{player_id} must be mappings.")
            source_sequence = event.get("source_player_decision_sequence")
            outcome_sequence = event.get("outcome_player_decision_sequence")
            expected_id = (
                f"{engine_id}/episode/{episode_id}/decision/{source_sequence}/"
                f"player/{player_id}/action"
            )
            affected = event.get("affected_unit_uuids")
            if (
                event.get("contract_id") != "tft.engine.action-outcome-event"
                or event.get("contract_version") != 1
                or event.get("engine_instance_id") != engine_id
                or event.get("episode_id") != episode_id
                or event.get("player_id") != player_id
                or isinstance(source_sequence, bool) or not isinstance(source_sequence, int) or source_sequence < 0
                or isinstance(outcome_sequence, bool) or not isinstance(outcome_sequence, int)
                or outcome_sequence <= source_sequence
                or outcome_sequence != player_sequences[player_id]
                or event.get("event_id") != expected_id
                or not isinstance(event.get("mask_permitted"), bool)
                or event.get("preflight_accepted") is not True
                or event.get("decision_advanced") is not True
                or not isinstance(event.get("handler_applied"), bool)
                or not isinstance(event.get("status_reason"), str) or not event["status_reason"].strip()
                or not isinstance(event.get("execution_status"), str) or not event["execution_status"].strip()
                or event.get("requested_action") != trace.get("requested_action")
                or event.get("effective_action") != trace.get("effective_action")
                or event.get("normalized_action") != event.get("requested_action")
                or not isinstance(affected, Sequence) or isinstance(affected, (str, bytes))
            ):
                raise ValueError(f"Native ActionOutcomeEvent {lobby_index}/{player_id} is misaligned.")
            expected_status = (
                "applied" if event["handler_applied"] else
                ("not_processed" if event["status_reason"] == "player_eliminated" else
                 ("partial" if len(affected) else "no_effect"))
            )
            if event["execution_status"] != expected_status:
                raise ValueError(f"Native ActionOutcomeEvent {lobby_index}/{player_id} has inconsistent execution status.")
            action_ids.add(event["event_id"])

        temporal_ids = set()
        previous_sequence = 0
        for event in temporal_events:
            if not isinstance(event, Mapping):
                raise TypeError(f"Native TemporalEvent in lobby {lobby_index} must be a mapping.")
            sequence = event.get("global_sequence")
            event_id = event.get("event_id")
            if (
                event.get("contract_id") != "tft.engine.temporal-event"
                or event.get("contract_version") != 1
                or event.get("engine_instance_id") != engine_id
                or event.get("episode_id") != episode_id
                or not isinstance(event_id, str) or not event_id.strip()
                or isinstance(sequence, bool) or not isinstance(sequence, int)
                or sequence <= previous_sequence
                or event_id in temporal_ids
            ):
                raise ValueError(f"Native TemporalEvent in lobby {lobby_index} has invalid identity/order.")
            previous_sequence = sequence
            temporal_ids.add(event_id)
            if event.get("delayed") and event.get("causal_event_id"):
                source_sequence = event.get("source_player_decision_sequence")
                observed_sequence = event.get("observed_player_decision_sequence")
                if (
                    isinstance(source_sequence, bool) or not isinstance(source_sequence, int)
                    or isinstance(observed_sequence, bool) or not isinstance(observed_sequence, int)
                    or source_sequence >= observed_sequence
                ):
                    raise ValueError(f"Delayed TemporalEvent in lobby {lobby_index} has invalid causal sequence.")
        if not action_ids.issubset(temporal_ids):
            raise ValueError(f"Temporal history in lobby {lobby_index} omits ActionOutcomeEvents.")
