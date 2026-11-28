"""Canonical aggregate identity for PPO checkpoint lineages.

This manifest composes the independently owned contracts. It does not redefine
observation, action, mask, reward, catalog, or model semantics.
"""
from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping

CHECKPOINT_LINEAGE_V1_ID = "tft.ppo-checkpoint-lineage.v1"
CHECKPOINT_LINEAGE_ID = "tft.ppo-checkpoint-lineage.v2"
CHECKPOINT_LINEAGE_VERSION = 2
NATIVE_PPO_INPUT_CONTRACT_ID = "tft.native-ppo-input"
NATIVE_PPO_INPUT_CONTRACT_VERSION = 1


def build_native_ppo_input_contract() -> dict:
    payload = {
        "contract_id": NATIVE_PPO_INPUT_CONTRACT_ID,
        "version": NATIVE_PPO_INPUT_CONTRACT_VERSION,
        "observation_transport": "native-contiguous-f32",
        "action_mask_transport": "native-packed-bool-v1",
        "semantic_state_contract": "tft.ppo.semantic-native-state.v8",
        "auxiliary_contexts": [
            "tft.engine.action-context",
            "tft.engine.native-decision-context",
            "tft.engine.native-spatial-context",
            "tft.engine.temporal-history",
        ],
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
    validate_native_ppo_input_contract(native_contract)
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
    """Validate a historical lineage's own digest before an explicit component migration."""
    if not isinstance(manifest, Mapping):
        raise TypeError("checkpoint_contract deve ser um mapping.")
    manifest_version = manifest.get("manifest_version")
    if type(manifest_version) is not int or manifest_version not in (1, 2):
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

    historical_payload = manifest.get("contract", {})
    expected_components = expected["contract"]["components"]
    expected_legacy_components = {
        key: value for key, value in expected_components.items()
        if key != "native_ppo_input_contract"
    }
    historical_signature = historical_payload.get("policy_state_signature", [])
    expected_signature = expected["contract"]["policy_state_signature"]
    historical_without_retired_flat = [
        row for row in historical_signature
        if not str(row.get("name", "")).startswith("global_mlp.")
    ]
    if (
        manifest.get("manifest_version") == 1
        and historical_payload.get("version") == 1
        and historical_payload.get("contract_id") == CHECKPOINT_LINEAGE_V1_ID
        and historical_payload.get("compatibility") == expected["contract"]["compatibility"]
        and historical_payload.get("components") == expected_legacy_components
        and (
            historical_signature == expected_signature
            or historical_without_retired_flat == expected_signature
        )
    ):
        # Explicit v1 -> v2 transport-only migration. Neural and component
        # semantics are unchanged; the new transport contract is adopted on
        # the next checkpoint save, never silently inferred from tensor shape.
        return

    # The semantic-v6 policy no longer owns the retired positional global MLP.
    # Historical manifests remain immutable and hash-validated above; accept
    # them only when their sole structural difference is those unused weights.
    historical_payload = manifest.get("contract", {})
    expected_payload = expected["contract"]
    historical_signature = historical_payload.get("policy_state_signature", [])
    expected_signature = expected_payload.get("policy_state_signature", [])
    historical_without_retired_flat = [
        row for row in historical_signature
        if not str(row.get("name", "")).startswith("global_mlp.")
    ]
    if (
        historical_payload.get("components") == expected_payload["components"]
        and historical_without_retired_flat == expected_signature
    ):
        return

    raise ValueError(
        "checkpoint lineage incompatível: "
        "componentes, assinatura estrutural ou hash não correspondem ao runtime."
    )


TRAINING_RESUME_CONTRACT_ID = "tft.ppo-training-resume.v1"
TRAINING_RESUME_CONTRACT_VERSION = 1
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
    return {"manifest_version": 1, "contract": payload, "sha256": _canonical_hash(payload)}


def validate_training_resume_contract(manifest: Mapping, training_config: Mapping) -> bool:
    """Validate manifest integrity and report whether it matches this run's settings."""
    if not isinstance(manifest, Mapping):
        raise TypeError("training_resume_contract deve ser um mapping.")
    if type(manifest.get("manifest_version")) is not int or manifest.get("manifest_version") != 1:
        raise ValueError("Versão do training_resume_contract desconhecida.")
    payload = manifest.get("contract")
    if not isinstance(payload, Mapping):
        raise TypeError("training_resume_contract.contract deve ser um mapping.")
    if manifest.get("sha256") != _canonical_hash(payload):
        raise ValueError("Hash do training_resume_contract inválido.")
    return dict(manifest) == build_training_resume_contract(training_config)
