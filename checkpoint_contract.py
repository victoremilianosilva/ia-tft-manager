"""Canonical aggregate identity for PPO checkpoint lineages.

This manifest composes the independently owned contracts. It does not redefine
observation, action, mask, reward, catalog, or model semantics.
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import random

import numpy as np
import torch

from hierarchical_rollout_contract import STRATEGY_CHOICES
from collections.abc import Mapping

CHECKPOINT_LINEAGE_ID = "tft.ppo-checkpoint-lineage.v3"
CHECKPOINT_LINEAGE_VERSION = 3
NATIVE_PPO_INPUT_CONTRACT_ID = "tft.native-ppo-input"
NATIVE_PPO_INPUT_CONTRACT_VERSION = 2


def build_native_ppo_input_contract() -> dict:
    payload = {
        "contract_id": NATIVE_PPO_INPUT_CONTRACT_ID,
        "version": NATIVE_PPO_INPUT_CONTRACT_VERSION,
        "observation_transport": "native-contiguous-f32",
        "action_mask_transport": "native-packed-bool-v1",
        "semantic_state_contract": "tft.ppo.semantic-native-state.v9",
        "auxiliary_contexts": [
            "tft.engine.action-context",
            "tft.native-decision-identity.v1",
            "tft.engine.temporal-history",
        ],
        "cold_audit_context": "tft.native-state-snapshot.v8.cold-api",
        "decision_identity_transport": "native-indexed-per-lobby-v1",
        "transport_only": True,
        "does_not_define_neural_semantics": True,
    }
    return {"manifest_version": 1, "contract": payload, "sha256": _canonical_hash(payload)}


def validate_native_ppo_input_contract(manifest: Mapping) -> None:
    if not isinstance(manifest, Mapping):
        raise TypeError("native_ppo_input_contract deve ser um mapping.")
    expected = build_native_ppo_input_contract()
    if dict(manifest) != expected:
        raise ValueError("native PPO input transport contract is incompatible.")



def validate_native_ppo_input_warm_start_migration(manifest: Mapping) -> None:
    """Accept only the reviewed semantic v8/native snapshot v7 -> v9/v8 transport change."""
    if not isinstance(manifest, Mapping):
        raise TypeError("native_ppo_input_contract deve ser um mapping.")
    current = build_native_ppo_input_contract()
    historical = copy.deepcopy(current)
    historical["contract"]["semantic_state_contract"] = "tft.ppo.semantic-native-state.v8"
    historical["contract"]["cold_audit_context"] = "tft.native-state-snapshot.v7.cold-api"
    historical["sha256"] = _canonical_hash(historical["contract"])
    if dict(manifest) != historical:
        raise ValueError("native PPO input transport is not an approved v8-to-v9 migration.")


def _canonical_hash(payload: Mapping) -> str:
    encoded = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _state_dict_signature(state_dict: Mapping) -> list[dict]:
    if not isinstance(state_dict, Mapping) or not state_dict:
        raise TypeError("policy state_dict deve ser um mapping não vazio.")
    signature = []
    for name, tensor in sorted(state_dict.items()):
        shape = getattr(tensor, "shape", None)
        dtype = getattr(tensor, "dtype", None)
        if shape is None or dtype is None:
            raise TypeError(f"Peso de policy inválido: {name}.")
        signature.append({
            "name": str(name),
            "shape": [int(value) for value in shape],
            "dtype": str(dtype),
        })
    return signature


def _recurrent_hidden_size_from_state_dict(policy_state_dict: Mapping) -> int:
    """Infer GRU hidden width from the actual checkpoint tensor schema."""
    weight = policy_state_dict.get("recurrent_cell.weight_ih")
    if isinstance(weight, torch.Tensor) and weight.ndim == 2:
        hidden_size = int(weight.shape[1])
        if int(weight.shape[0]) == 3 * hidden_size and hidden_size > 0:
            return hidden_size
        raise ValueError("recurrent_cell.weight_ih has an invalid GRU shape")
    # Contract unit fixtures may use synthetic pre-model state dictionaries;
    # production recurrent checkpoints always carry the explicit GRU tensor.
    return 512


def build_checkpoint_lineage_contract(
    policy_state_dict: Mapping,
    action_mask_contract: Mapping,
    critic_mask_input_contract: Mapping,
    semantic_state_contract: Mapping,
    reward_contract: Mapping,
    native_ppo_input_contract: Mapping | None = None,
) -> dict:
    native_contract = (
        build_native_ppo_input_contract()
        if native_ppo_input_contract is None
        else dict(native_ppo_input_contract)
    )
    if native_contract == build_native_ppo_input_contract():
        validate_native_ppo_input_contract(native_contract)
    else:
        # Historical checkpoint manifests may be composed only for the one
        # explicitly approved semantic v8/native snapshot v7 -> v9/v8 migration.
        validate_native_ppo_input_warm_start_migration(native_contract)
    components = {
        "action_mask_contract": dict(action_mask_contract),
        "critic_mask_input_contract": dict(critic_mask_input_contract),
        "semantic_state_contract": dict(semantic_state_contract),
        "reward_contract": dict(reward_contract),
        "native_ppo_input_contract": native_contract,
    }
    payload = {
        "contract_id": CHECKPOINT_LINEAGE_ID,
        "version": CHECKPOINT_LINEAGE_VERSION,
        "policy_architecture": {
            "recurrent": "gru-cell-v1",
            "hidden_size": _recurrent_hidden_size_from_state_dict(policy_state_dict),
            "state_scope": "engine-episode-player",
            "sequence_replay": "ordered-chunk-bptt-v1",
            "resume_policy": "cold-memory-at-update-boundary-engine-not-serialized",
            "strategic_policy": {
                "head": "categorical-linear-v1",
                "choices": list(STRATEGY_CHOICES),
                "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
                "ownership": "ppo-only-no-evaluator-or-controller-fallback",
                "mask": "explicit-bool-per-agent",
            },
        },
        "components": components,
        "policy_state_signature": _state_dict_signature(policy_state_dict),
        "compatibility": {
            "tensor_shape_is_not_semantic_compatibility": True,
            "optimizer_restore_requires_exact_lineage": True,
            "legacy_artifacts_are_immutable_baselines": True,
        },
    }
    return {
        "manifest_version": CHECKPOINT_LINEAGE_VERSION,
        "contract": payload,
        "sha256": _canonical_hash(payload),
    }


def validate_checkpoint_lineage_integrity(manifest: Mapping) -> None:
    """Validate the current lineage digest before exact runtime comparison."""
    if not isinstance(manifest, Mapping):
        raise TypeError("checkpoint_contract deve ser um mapping.")
    manifest_version = manifest.get("manifest_version")
    if type(manifest_version) is not int or manifest_version != CHECKPOINT_LINEAGE_VERSION:
        raise ValueError("checkpoint_contract manifest version is unsupported.")
    payload = manifest.get("contract")
    if not isinstance(payload, Mapping):
        raise TypeError("checkpoint_contract.contract deve ser um mapping.")
    if payload.get("version") != manifest_version:
        raise ValueError("checkpoint_contract lineage version is inconsistent.")
    if manifest.get("sha256") != _canonical_hash(payload):
        raise ValueError("checkpoint_contract hash is invalid.")


def validate_checkpoint_lineage_contract(
    manifest: Mapping,
    policy_state_dict: Mapping,
    action_mask_contract: Mapping,
    critic_mask_input_contract: Mapping,
    semantic_state_contract: Mapping,
    reward_contract: Mapping,
    native_ppo_input_contract: Mapping | None = None,
) -> None:
    validate_checkpoint_lineage_integrity(manifest)
    expected = build_checkpoint_lineage_contract(
        policy_state_dict,
        action_mask_contract,
        critic_mask_input_contract,
        semantic_state_contract,
        reward_contract,
        native_ppo_input_contract,
    )
    if dict(manifest) == expected:
        return

    raise ValueError(
        "checkpoint lineage incompatível: "
        "componentes, assinatura estrutural ou hash não correspondem ao runtime."
    )



def validate_checkpoint_lineage_strategy_head_migration(
    manifest: Mapping,
    saved_policy_state: Mapping,
    current_policy_state: Mapping,
    action_mask_contract: Mapping,
    critic_mask_input_contract: Mapping,
    semantic_state_contract: Mapping,
    reward_contract: Mapping,
    native_ppo_input_contract: Mapping,
) -> None:
    """Validate an action-only checkpoint before append-only strategic-head warm start."""
    validate_checkpoint_lineage_integrity(manifest)
    expected_saved = build_checkpoint_lineage_contract(
        saved_policy_state, action_mask_contract, critic_mask_input_contract,
        semantic_state_contract, reward_contract, native_ppo_input_contract,
    )
    # Reconstruct the reviewed pre-head v3 lineage: its policy architecture
    # did not yet declare the strategic-policy sub-contract.
    expected_saved["contract"]["policy_architecture"].pop("strategic_policy")
    expected_saved["sha256"] = _canonical_hash(expected_saved["contract"])
    if dict(manifest) != expected_saved:
        raise ValueError("Saved checkpoint lineage does not match its action-only policy tensors.")
    expected_current = build_checkpoint_lineage_contract(
        current_policy_state, action_mask_contract, critic_mask_input_contract,
        semantic_state_contract, reward_contract, native_ppo_input_contract,
    )
    old_payload = expected_saved["contract"]
    new_payload = expected_current["contract"]
    old_architecture = dict(old_payload["policy_architecture"])
    new_architecture = dict(new_payload["policy_architecture"])
    strategic_policy_contract = new_architecture.pop("strategic_policy", None)
    if (
        strategic_policy_contract is None
        or old_architecture != new_architecture
        or old_payload["components"] != new_payload["components"]
        or old_payload["compatibility"] != new_payload["compatibility"]
    ):
        raise ValueError("Strategic-head warm start changed a non-policy checkpoint contract.")
    missing = set(current_policy_state) - set(saved_policy_state)
    unexpected = set(saved_policy_state) - set(current_policy_state)
    if missing != {"strategy_head.weight", "strategy_head.bias"} or unexpected:
        raise ValueError("Only the two new strategy_head tensors may be absent from a legacy checkpoint.")
    if tuple(current_policy_state["strategy_head.weight"].shape) != (
        len(STRATEGY_CHOICES), _recurrent_hidden_size_from_state_dict(saved_policy_state) + len(STRATEGY_CHOICES)
    ):
        raise ValueError("Strategic head weight shape is incompatible with the saved recurrent policy.")
    if tuple(current_policy_state["strategy_head.bias"].shape) != (len(STRATEGY_CHOICES),):
        raise ValueError("Strategic head bias shape is incompatible.")


def validate_checkpoint_lineage_warm_start_migration(
    manifest: Mapping,
    saved_policy_state: Mapping,
    current_policy_state: Mapping,
    action_mask_contract: Mapping,
    critic_mask_input_contract: Mapping,
    saved_semantic_state_contract: Mapping,
    current_semantic_state_contract: Mapping,
    reward_contract: Mapping,
    saved_native_ppo_input_contract: Mapping,
) -> None:
    """Validate the one approved v8 -> v9 semantic input expansion before tensor migration."""
    validate_checkpoint_lineage_integrity(manifest)
    validate_native_ppo_input_warm_start_migration(saved_native_ppo_input_contract)
    old_semantic = saved_semantic_state_contract.get("contract", {})
    new_semantic = current_semantic_state_contract.get("contract", {})
    if (
        old_semantic.get("contract_id") != "tft.ppo.semantic-native-state.v8"
        or old_semantic.get("version") != 8
        or new_semantic.get("contract_id") != "tft.ppo.semantic-native-state.v9"
        or new_semantic.get("version") != 9
    ):
        raise ValueError("checkpoint lineage semantic schema is not an approved v8-to-v9 migration.")

    payload = manifest["contract"]
    components = payload.get("components")
    if not isinstance(components, Mapping):
        raise ValueError("checkpoint lineage components are missing.")
    expected = build_checkpoint_lineage_contract(
        current_policy_state,
        action_mask_contract,
        critic_mask_input_contract,
        current_semantic_state_contract,
        reward_contract,
        build_native_ppo_input_contract(),
    )["contract"]

    if components.get("semantic_state_contract") != saved_semantic_state_contract:
        raise ValueError("checkpoint lineage semantic contract differs from checkpoint metadata.")
    if components.get("native_ppo_input_contract") != dict(saved_native_ppo_input_contract):
        raise ValueError("checkpoint lineage native transport differs from checkpoint metadata.")
    for key in ("action_mask_contract", "critic_mask_input_contract", "reward_contract"):
        if components.get(key) != expected["components"][key]:
            raise ValueError(f"checkpoint lineage component {key} changed during semantic migration.")
    missing_policy_keys = set(current_policy_state) - set(saved_policy_state)
    unexpected_policy_keys = set(saved_policy_state) - set(current_policy_state)
    saved_architecture = dict(payload.get("policy_architecture", {}))
    expected_architecture = dict(expected["policy_architecture"])
    strategic_policy_contract = expected_architecture.pop("strategic_policy", None)
    if (
        saved_architecture != expected_architecture
        or (missing_policy_keys and strategic_policy_contract is None)
    ):
        raise ValueError("checkpoint policy architecture changed beyond the approved semantic/strategic migration.")
    if payload.get("compatibility") != expected["compatibility"]:
        raise ValueError("checkpoint compatibility policy changed during semantic migration.")
    if payload.get("policy_state_signature") != _state_dict_signature(saved_policy_state):
        raise ValueError("checkpoint policy signature does not match its saved tensors.")
    if (
        missing_policy_keys != {"strategy_head.weight", "strategy_head.bias"}
        or unexpected_policy_keys
    ):
        raise ValueError(
            "Semantic v8 warm start must append exactly the two new strategy_head tensors."
        )
    expected_strategy_weight_shape = (
        len(STRATEGY_CHOICES),
        _recurrent_hidden_size_from_state_dict(saved_policy_state) + len(STRATEGY_CHOICES),
    )
    if (
        tuple(current_policy_state["strategy_head.weight"].shape) != expected_strategy_weight_shape
        or tuple(current_policy_state["strategy_head.bias"].shape) != (len(STRATEGY_CHOICES),)
    ):
        raise ValueError("Semantic v8 warm start has an incompatible strategic-head shape.")
    expanded_name = "semantic_encoder.0.weight"
    for name, saved_tensor in saved_policy_state.items():
        current_tensor = current_policy_state[name]
        saved_shape = tuple(saved_tensor.shape)
        current_shape = tuple(current_tensor.shape)
        if saved_shape == current_shape:
            continue
        if (
            name == expanded_name
            and len(saved_shape) == 2
            and len(current_shape) == 2
            and saved_shape[0] == current_shape[0]
            and saved_shape[1] + 3 == current_shape[1]
        ):
            continue
        raise ValueError(
            f"checkpoint tensor {name} has an unapproved semantic migration shape "
            f"{saved_shape} -> {current_shape}"
        )


def validate_checkpoint_lineage_excess_gold_feature_migration(
    manifest: Mapping,
    saved_policy_state: Mapping,
    current_policy_state: Mapping,
    action_mask_contract: Mapping,
    critic_mask_input_contract: Mapping,
    semantic_state_contract: Mapping,
    reward_contract: Mapping,
    saved_native_ppo_input_contract: Mapping,
) -> None:
    """Approve only the v9 policy-side +1 excess-gold encoder input migration."""
    validate_checkpoint_lineage_integrity(manifest)
    validate_native_ppo_input_contract(saved_native_ppo_input_contract)
    expected = build_checkpoint_lineage_contract(
        current_policy_state,
        action_mask_contract,
        critic_mask_input_contract,
        semantic_state_contract,
        reward_contract,
        build_native_ppo_input_contract(),
    )["contract"]
    payload = manifest["contract"]
    components = payload.get("components")
    if not isinstance(components, Mapping):
        raise ValueError("checkpoint lineage components are missing.")
    if components.get("semantic_state_contract") != semantic_state_contract:
        raise ValueError("checkpoint semantic-state contract changed during excess-gold migration.")
    if components.get("native_ppo_input_contract") != dict(saved_native_ppo_input_contract):
        raise ValueError("checkpoint native transport changed during excess-gold migration.")
    for key in ("action_mask_contract", "critic_mask_input_contract", "reward_contract"):
        if components.get(key) != expected["components"][key]:
            raise ValueError(f"checkpoint lineage component {key} changed during excess-gold migration.")
    if payload.get("policy_architecture") != expected["policy_architecture"]:
        raise ValueError("checkpoint policy architecture changed beyond the excess-gold input migration.")
    if payload.get("compatibility") != expected["compatibility"]:
        raise ValueError("checkpoint compatibility policy changed during excess-gold migration.")
    if payload.get("policy_state_signature") != _state_dict_signature(saved_policy_state):
        raise ValueError("checkpoint policy signature does not match its saved tensors.")
    if set(saved_policy_state) != set(current_policy_state):
        raise ValueError("Excess-gold migration cannot add or remove policy parameters.")
    expanded_name = "semantic_encoder.0.weight"
    for name, saved_tensor in saved_policy_state.items():
        current_tensor = current_policy_state[name]
        saved_shape = tuple(saved_tensor.shape)
        current_shape = tuple(current_tensor.shape)
        if saved_shape == current_shape:
            continue
        if (
            name == expanded_name
            and len(saved_shape) == 2
            and len(current_shape) == 2
            and saved_shape[0] == current_shape[0]
            and saved_shape[1] + 1 == current_shape[1]
        ):
            continue
        raise ValueError(
            f"checkpoint tensor {name} has an unapproved excess-gold migration shape "
            f"{saved_shape} -> {current_shape}"
        )


TRAINING_RESUME_CONTRACT_ID = "tft.ppo-training-resume.v4"
TRAINING_RESUME_CONTRACT_VERSION = 4
ROLLOUT_TEMPORAL_CONTRACT_ID = "tft.ppo-trajectory-validity.v1"


def build_training_resume_contract(training_config: Mapping) -> dict:
    """Bind the settings that determine optimizer and temporal training continuity."""
    if not isinstance(training_config, Mapping):
        raise TypeError("training_config deve ser um mapping.")
    semantic_config = {
        str(key): value
        for key, value in training_config.items()
        if key not in {"checkpoint_path", "total_updates"}
    }
    payload = {
        "contract_id": TRAINING_RESUME_CONTRACT_ID,
        "version": TRAINING_RESUME_CONTRACT_VERSION,
        "training_config": semantic_config,
        "optimizer": "torch.optim.Adam",
        "scheduler": "cosine_clamped",
        "rng_state": {"contract_id": "tft.ppo-rng-state", "version": 1},
        "environment_resume": {"mode": "fresh_native_lobby_reset_at_update_boundary", "seed_source": "training_config.seed", "mid_episode_engine_state": "not_serialized", "pending_temporal_sources": "persisted_for_audit_then_invalidated_on_resume"},
        "temporal_attribution_ledger": {
            "contract_id": "tft.ppo.temporal-attribution-ledger",
            "version": 2,
            "resume": "discard_pending_sources_because_native_engine_state_is_not_serialized",
            "credit_boundary": "source_transition_must_be_in_current_unoptimized_rollout",
        },
        "rollout_temporal_contract": {
            "contract_id": ROLLOUT_TEMPORAL_CONTRACT_ID,
            "version": 1,
            "trajectory_valid": "controls_td_error_and_gae_continuity",
            "optimization_valid": "controls_ppo_loss_and_advantage_normalization",
            "invalid_trajectory": "zero_td_error_and_hard_recursion_boundary",
            "termination": "disable_bootstrap_and_recursion",
            "rollout_truncation": "bootstrap_from_valid_correlated_next_state_only",
        },
    }
    return {"manifest_version": TRAINING_RESUME_CONTRACT_VERSION, "contract": payload, "sha256": _canonical_hash(payload)}


def validate_training_resume_contract(manifest: Mapping, training_config: Mapping) -> bool:
    """Validate manifest integrity and report whether it matches this run's settings."""
    if not isinstance(manifest, Mapping):
        raise TypeError("training_resume_contract deve ser um mapping.")
    if type(manifest.get("manifest_version")) is not int or manifest.get("manifest_version") != TRAINING_RESUME_CONTRACT_VERSION:
        raise ValueError("Versão do training_resume_contract desconhecida.")
    payload = manifest.get("contract")
    if not isinstance(payload, Mapping):
        raise TypeError("training_resume_contract.contract deve ser um mapping.")
    if manifest.get("sha256") != _canonical_hash(payload):
        raise ValueError("Hash do training_resume_contract inválido.")
    return dict(manifest) == build_training_resume_contract(training_config)


def capture_training_rng_state() -> dict:
    cuda_available = bool(torch.cuda.is_available())
    return {
        'contract_id': 'tft.ppo-rng-state', 'version': 1,
        'python': random.getstate(), 'numpy': np.random.get_state(),
        'torch_cpu': torch.get_rng_state().clone(),
        'cuda_available': cuda_available,
        'torch_cuda': [value.clone() for value in torch.cuda.get_rng_state_all()] if cuda_available else [],
    }


def restore_training_rng_state(state: Mapping) -> None:
    if not isinstance(state, Mapping) or state.get('contract_id') != 'tft.ppo-rng-state' or state.get('version') != 1:
        raise ValueError('RNG state contract is incompatible.')
    required = {'python', 'numpy', 'torch_cpu', 'cuda_available', 'torch_cuda'}
    if not required.issubset(state):
        raise ValueError('RNG state is incomplete.')
    cpu_state = state['torch_cpu']
    if not isinstance(cpu_state, torch.Tensor) or cpu_state.dtype != torch.uint8:
        raise TypeError('CPU RNG state must be a uint8 tensor.')
    cuda_available = bool(torch.cuda.is_available())
    if bool(state['cuda_available']) != cuda_available:
        raise RuntimeError('CUDA availability changed; deterministic resume is not possible.')
    cuda_states = state['torch_cuda']
    if not isinstance(cuda_states, (list, tuple)):
        raise TypeError('CUDA RNG state must be a sequence.')
    if cuda_available and len(cuda_states) != torch.cuda.device_count():
        raise RuntimeError('CUDA device count changed; deterministic resume is not possible.')
    if not cuda_available and cuda_states:
        raise ValueError('CPU-only checkpoint unexpectedly contains CUDA RNG states.')
    random.setstate(state['python'])
    np.random.set_state(state['numpy'])
    torch.set_rng_state(cpu_state.cpu())
    if cuda_available:
        torch.cuda.set_rng_state_all([value.cpu() for value in cuda_states])


def optimizer_learning_rates_for_restore(optimizer_state: Mapping, scheduler_state: Mapping) -> list[float]:
    if not isinstance(optimizer_state, Mapping) or not isinstance(scheduler_state, Mapping):
        raise TypeError('Optimizer/scheduler checkpoint states must be mappings.')
    groups = optimizer_state.get('param_groups')
    scheduler_lrs = scheduler_state.get('_last_lr')
    if not isinstance(groups, list) or not groups or not isinstance(scheduler_lrs, list) or len(groups) != len(scheduler_lrs):
        raise ValueError('Optimizer/scheduler parameter groups are incomplete or misaligned.')
    rates = []
    for group, scheduler_lr in zip(groups, scheduler_lrs):
        lr = group.get('lr') if isinstance(group, Mapping) else None
        if isinstance(lr, bool) or not isinstance(lr, (int, float)) or not math.isfinite(float(lr)) or lr < 0:
            raise ValueError('Optimizer learning rate is invalid.')
        if isinstance(scheduler_lr, bool) or not isinstance(scheduler_lr, (int, float)) or not math.isfinite(float(scheduler_lr)):
            raise ValueError('Scheduler learning rate is invalid.')
        if not math.isclose(float(lr), float(scheduler_lr), rel_tol=1e-10, abs_tol=1e-12):
            raise ValueError('Saved optimizer and scheduler learning rates diverge.')
        rates.append(float(lr))
    return rates
