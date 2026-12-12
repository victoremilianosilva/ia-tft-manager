"""Reproducible identity and provenance for native PPO training runs."""
from __future__ import annotations

from datetime import datetime, timezone
import copy
import hashlib
import importlib
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any

import numpy as np
import torch

from action_contract import (
    build_action_mask_checkpoint_contract,
    build_critic_mask_input_checkpoint_contract,
)
from reward_contract import build_reward_checkpoint_contract
from checkpoint_contract import (
    build_checkpoint_lineage_contract,
    build_training_resume_contract,
)
from semantic_observation import build_policy_input_dimension_contract


def state_dict_sha256(state_dict: Any) -> str:
    """Hash policy tensors with stable key, dtype, shape and byte ordering."""
    if not isinstance(state_dict, dict) or not state_dict:
        raise ValueError("policy state_dict must be a non-empty mapping")
    digest = hashlib.sha256()
    for name, tensor in sorted(state_dict.items()):
        if not isinstance(name, str) or not isinstance(tensor, torch.Tensor):
            raise TypeError("policy state_dict must map string keys to tensors")
        value = tensor.detach().cpu().contiguous()
        digest.update(name.encode("utf-8"))
        digest.update(str(value.dtype).encode("ascii"))
        digest.update(json.dumps(list(value.shape), separators=(",", ":")).encode("ascii"))
        digest.update(value.numpy().tobytes())
    return digest.hexdigest()


def _canonical_hash(value: Any) -> str:
    encoded = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _source_identity() -> dict[str, Any]:
    root = Path(__file__).resolve().parent
    revision = os.environ.get("TFT_SOURCE_REVISION", "").strip()
    if not revision:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0 or not result.stdout.strip():
            raise RuntimeError(
                "Não foi possível identificar a revisão Git do treinamento. "
                "Execute a partir de um checkout versionado ou defina TFT_SOURCE_REVISION."
            )
        revision = result.stdout.strip()

    tree_result = subprocess.run(
        ["git", "rev-parse", "HEAD^{tree}"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    tree_oid = tree_result.stdout.strip() if tree_result.returncode == 0 else None

    diff = subprocess.run(
        ["git", "diff", "--binary", "HEAD"],
        cwd=root,
        capture_output=True,
        check=False,
    )
    diff_bytes = diff.stdout if diff.returncode == 0 else b""
    return {
        "revision": revision,
        "tree_oid": tree_oid,
        "working_tree_dirty": bool(diff_bytes),
        "tracked_diff_sha256": hashlib.sha256(diff_bytes).hexdigest(),
    }


def _engine_identity(engine: Any) -> dict[str, str]:
    module_name = type(engine).__module__
    module = sys.modules.get(module_name)
    if module is None:
        module = importlib.import_module(module_name)
    module_path = getattr(module, "__file__", None)
    if not module_path:
        raise RuntimeError(
            f"Não foi possível localizar o binário nativo do Engine: {module_name}."
        )
    path = Path(module_path).resolve()
    if not path.is_file():
        raise RuntimeError(f"Artefato nativo do Engine não encontrado: {path}.")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return {"module": module_name, "artifact_sha256": digest}


def _catalog_identity() -> list[dict[str, str]]:
    root = Path(__file__).resolve().parent
    configured_items = os.environ.get("TFT_ITEM_CATALOG_PATH", "").strip()
    paths = [
        ("item_catalog", Path(configured_items).expanduser() if configured_items else root / "data" / "itens.json"),
        ("trait_catalog", root / "data" / "traits.json"),
    ]
    configured_meta = os.environ.get("TFT_OPGG_META_CATALOG", "").strip()
    if configured_meta:
        paths.append(("composition_meta_catalog", Path(configured_meta).expanduser()))

    catalogs = []
    for catalog_id, raw_path in paths:
        path = raw_path.resolve()
        if not path.is_file():
            raise RuntimeError(f"Catálogo obrigatório não encontrado ({catalog_id}): {path}.")
        catalogs.append({
            "catalog_id": catalog_id,
            "file_name": path.name,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        })
    return catalogs

def _policy_identity(policy: Any, semantic_state_contract: dict) -> dict[str, Any]:
    state_schema = [
        {
            "name": name,
            "shape": list(tensor.shape),
            "dtype": str(tensor.dtype),
        }
        for name, tensor in sorted(policy.state_dict().items())
    ]
    return {
        "architecture_id": "tft.policy.native-semantic-ppo",
        "architecture_version": 3,
        "implementation": type(policy).__qualname__,
        "recurrent_memory": {
            "cell": "gru-cell-v1",
            "hidden_size": int(policy.recurrent_hidden_size),
            "state_scope": "engine-episode-player",
            "sequence_length": 16,
            "training": "ordered-chunk-truncated-bptt",
            "reset_boundaries": [
                "player_termination",
                "lobby_auto_reset",
                "native_identity_change",
            ],
        },
        "strategic_policy": {
            "head": "categorical-linear-v1",
            "choices": [
                "PRESERVE_WIN_STREAK",
                "ACCUMULATE_RESOURCES",
                "EMERGENCY_INVESTMENT",
                "PRESERVE_LOSS_STREAK",
                "STABILIZE_BOARD",
            ],
            "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
            "ownership": "ppo-only-no-evaluator-or-controller-fallback",
            "selection": "masked-categorical-stochastic-training-deterministic-inference",
        },
        "observation_carrier_dim": int(policy.obs_dim),
        "semantic_encoder_input_dim": int(policy.semantic_encoder[0].in_features),
        "input_dimensions": build_policy_input_dimension_contract(
            int(policy.obs_dim),
            semantic_state_contract,
            int(policy.semantic_encoder[0].in_features),
        ),
        "action_dimensions": [int(value) for value in policy.action_dims],
        "hidden_size": int(policy.fusion[0].out_features),
        "state_dict_schema": state_schema,
        "state_dict_schema_sha256": _canonical_hash(state_schema),
    }


def build_training_run_manifest(
    *,
    config: Any,
    policy: Any,
    semantic_state_contract: dict,
    engine: Any,
) -> dict[str, Any]:
    identity = {
        "manifest_id": "tft.ppo.native-training-run",
        "manifest_version": 1,
        "algorithm": "PPO",
        "seed": int(config.seed),
        "source": _source_identity(),
        "engine": _engine_identity(engine),
        "catalogs": _catalog_identity(),
        "runtime_features": {
            "legacy_strategy_projection_disabled": os.environ.get(
                "TFT_DISABLE_LEGACY_STRATEGY_PROJECTION", ""
            ).strip().lower() in {"1", "true", "yes"},
            "external_catalog_refresh_disabled": os.environ.get(
                "TFT_OPGG_DISABLE_REFRESH", ""
            ).strip().lower() in {"1", "true", "yes"},
        },
        "runtime": {
            "python": sys.version.split()[0],
            "torch": str(torch.__version__),
            "numpy": str(np.__version__),
        },
        "training_config": config.to_dict(),
        "policy": _policy_identity(policy, semantic_state_contract),
        "contracts": {
            "semantic_state": semantic_state_contract,
            "action_mask": build_action_mask_checkpoint_contract(),
            "critic_mask_input": build_critic_mask_input_checkpoint_contract(),
            "reward": build_reward_checkpoint_contract(),
            "checkpoint_lineage": build_checkpoint_lineage_contract(
                policy.state_dict(),
                build_action_mask_checkpoint_contract(),
                build_critic_mask_input_checkpoint_contract(),
                semantic_state_contract,
                build_reward_checkpoint_contract(),
            ),
            "training_resume": build_training_resume_contract(config.to_dict()),
        },
    }
    manifest = {
        **identity,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "identity_sha256": _canonical_hash(identity),
    }
    manifest["initial_policy_state_sha256"] = state_dict_sha256(policy.state_dict())
    manifest["manifest_sha256"] = _canonical_hash(manifest)
    return manifest



_RUN_MANIFEST_METADATA_KEYS = {
    "created_at",
    "initial_policy_state_sha256",
    "identity_sha256",
    "manifest_sha256",
    "checkpoint_migration",
}


def _manifest_identity_payload(manifest: dict[str, Any]) -> dict[str, Any]:
    """Return only fields that define compatibility for a training run."""
    if not isinstance(manifest, dict):
        raise TypeError("Training-run manifest must be a mapping")
    return {
        key: value
        for key, value in manifest.items()
        if key not in _RUN_MANIFEST_METADATA_KEYS
    }


def _validate_training_run_manifest_integrity(
    manifest: Any,
    label: str,
) -> None:
    """Validate both identity and full-manifest hashes before trusting metadata."""
    if not isinstance(manifest, dict):
        raise TypeError(f"{label} training-run manifest is missing or invalid")
    identity = _manifest_identity_payload(manifest)
    expected_identity_hash = manifest.get("identity_sha256")
    if not isinstance(expected_identity_hash, str) or expected_identity_hash != _canonical_hash(identity):
        raise ValueError(f"{label} training-run manifest identity hash is invalid")
    expected_manifest_hash = manifest.get("manifest_sha256")
    manifest_payload = {
        key: value for key, value in manifest.items() if key != "manifest_sha256"
    }
    if not isinstance(expected_manifest_hash, str) or expected_manifest_hash != _canonical_hash(manifest_payload):
        raise ValueError(f"{label} training-run manifest hash is invalid")
def validate_training_run_manifest_compatibility(
    saved_manifest: Any,
    current_manifest: dict[str, Any],
) -> None:
    """Reject checkpoint reuse whenever the training identity has changed.

    Operational resume settings (checkpoint destination and requested total
    updates) may differ. Source revision and native Engine binary hashes are
    retained as provenance but may change across implementation rebuilds.
    Explicit policy, action/observation, mask, reward, catalog, runtime and
    optimizer-resume contracts must still match exactly. No tensor, optimizer,
    scheduler, or contract migration is performed.
    """
    _validate_training_run_manifest_integrity(saved_manifest, "saved")
    _validate_training_run_manifest_integrity(current_manifest, "current")

    saved_identity = _manifest_identity_payload(saved_manifest)
    current_identity = _manifest_identity_payload(current_manifest)
    if set(saved_identity) != set(current_identity):
        raise ValueError(
            "Training-run identity fields changed; checkpoint reuse is disabled"
        )

    saved_config = saved_identity.get("training_config")
    current_config = current_identity.get("training_config")
    if not isinstance(saved_config, dict) or not isinstance(current_config, dict):
        raise ValueError("Training-run configuration is missing")

    saved_comparable = copy.deepcopy(saved_identity)
    current_comparable = copy.deepcopy(current_identity)

    # Source revision/tree and native binary hashes are provenance, not neural
    # checkpoint structure. A rebuilt Engine or reward/runtime implementation
    # may continue from the checkpoint when the explicit policy, observation,
    # action, mask, reward, catalog and resume contracts below remain identical.
    # Keep the Engine module identity strict: changing the native carrier/module
    # itself is not an in-place implementation update.
    for comparable in (saved_comparable, current_comparable):
        comparable.pop("source", None)
        engine_identity = comparable.get("engine")
        if not isinstance(engine_identity, dict) or not engine_identity.get("module"):
            raise ValueError("Training-run Engine identity is missing or invalid")
        comparable["engine"] = {"module": engine_identity["module"]}
        config = comparable.get("training_config")
        if not isinstance(config, dict):
            raise ValueError("Training-run configuration is missing")
        config.pop("checkpoint_path", None)
        config.pop("total_updates", None)

    if saved_comparable != current_comparable:
        changed = sorted(
            key for key in set(saved_comparable) | set(current_comparable)
            if saved_comparable.get(key) != current_comparable.get(key)
        )
        details = ", ".join(changed) if changed else "unknown identity field"
        raise ValueError(
            "Training-run identity changed "
            f"({details}); checkpoint reuse is disabled. Start a new training run."
        )



def migrate_training_run_manifest_semantic_v8_to_v9(
    saved_manifest: Any,
    current_manifest: dict[str, Any],
) -> dict[str, Any]:
    """Create an auditable run-manifest continuation for the reviewed v8 -> v9 input migration."""
    _validate_training_run_manifest_integrity(saved_manifest, "saved")
    _validate_training_run_manifest_integrity(current_manifest, "current")
    saved_identity = _manifest_identity_payload(saved_manifest)
    current_identity = _manifest_identity_payload(current_manifest)

    old_contracts = saved_identity.get("contracts")
    new_contracts = current_identity.get("contracts")
    if not isinstance(old_contracts, dict) or not isinstance(new_contracts, dict):
        raise ValueError("Training-run contracts are missing for semantic migration.")
    old_semantic = old_contracts.get("semantic_state", {}).get("contract", {})
    new_semantic = new_contracts.get("semantic_state", {}).get("contract", {})
    if (
        old_semantic.get("contract_id") != "tft.ppo.semantic-native-state.v8"
        or old_semantic.get("version") != 8
        or old_semantic.get("source", {}).get("contract_version") != 7
        or old_semantic.get("strategic_owner_source", {}).get("contract_version") != 3
        or new_semantic.get("contract_id") != "tft.ppo.semantic-native-state.v9"
        or new_semantic.get("version") != 9
        or new_semantic.get("source", {}).get("contract_version") != 8
        or new_semantic.get("strategic_owner_source", {}).get("contract_version") != 4
    ):
        raise ValueError("Training-run semantic contracts are not an approved v8 -> v9 migration.")

    old_policy = saved_identity.get("policy")
    new_policy = current_identity.get("policy")
    if not isinstance(old_policy, dict) or not isinstance(new_policy, dict):
        raise ValueError("Training-run policy identity is missing.")
    expected_strategic_policy = {
        "head": "categorical-linear-v1",
        "choices": [
            "PRESERVE_WIN_STREAK", "ACCUMULATE_RESOURCES", "EMERGENCY_INVESTMENT",
            "PRESERVE_LOSS_STREAK", "STABILIZE_BOARD",
        ],
        "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
        "ownership": "ppo-only-no-evaluator-or-controller-fallback",
        "selection": "masked-categorical-stochastic-training-deterministic-inference",
    }
    expected_native_strategy_contract = {
        "head": "categorical-linear-v1",
        "choices": [
            "PRESERVE_WIN_STREAK", "ACCUMULATE_RESOURCES", "EMERGENCY_INVESTMENT",
            "PRESERVE_LOSS_STREAK", "STABILIZE_BOARD",
        ],
        "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
        "ownership": "ppo-only-no-evaluator-or-controller-fallback",
        "mask": "explicit-bool-per-agent",
    }
    policy_without_semantic_shape = (
        "semantic_encoder_input_dim",
        "input_dimensions",
        "state_dict_schema",
        "state_dict_schema_sha256",
    )
    old_policy_core = copy.deepcopy(old_policy)
    new_policy_core = copy.deepcopy(new_policy)
    for key in policy_without_semantic_shape:
        old_policy_core.pop(key, None)
        new_policy_core.pop(key, None)
    old_policy_core.pop("strategic_policy", None)
    new_policy_core.pop("strategic_policy", None)
    new_lineage = new_contracts.get("checkpoint_lineage", {}).get("contract", {})
    new_lineage_strategy = new_lineage.get("policy_architecture", {}).get("strategic_policy")
    if (
        old_policy_core != new_policy_core
        or new_policy.get("strategic_policy") != expected_strategic_policy
        or new_lineage_strategy != expected_native_strategy_contract
    ):
        raise ValueError("Training-run policy architecture changed beyond semantic input width or PPO strategy contract.")

    old_schema = old_policy.get("state_dict_schema")
    new_schema = new_policy.get("state_dict_schema")
    if not isinstance(old_schema, list) or not isinstance(new_schema, list):
        raise ValueError("Training-run policy state schema is missing.")
    old_rows = {row.get("name"): row for row in old_schema if isinstance(row, dict)}
    new_rows = {row.get("name"): row for row in new_schema if isinstance(row, dict)}
    missing_policy_rows = set(new_rows) - set(old_rows)
    unexpected_policy_rows = set(old_rows) - set(new_rows)
    if (
        missing_policy_rows != {"strategy_head.weight", "strategy_head.bias"}
        or unexpected_policy_rows
        or len(old_rows) != len(old_schema)
        or len(new_rows) != len(new_schema)
    ):
        raise ValueError("Semantic v8 run migration must append exactly the two strategic-head schema rows.")
    hidden_size = new_policy.get("recurrent_memory", {}).get("hidden_size")
    if (
        new_rows["strategy_head.weight"].get("shape") != [5, hidden_size + 5]
        or new_rows["strategy_head.bias"].get("shape") != [5]
        or new_rows["strategy_head.weight"].get("dtype") != "torch.float32"
        or new_rows["strategy_head.bias"].get("dtype") != "torch.float32"
    ):
        raise ValueError("Semantic v8 run migration has an incompatible strategic-head schema.")
    for name, old_row in old_rows.items():
        new_row = new_rows[name]
        if old_row == new_row:
            continue
        old_shape = old_row.get("shape")
        new_shape = new_row.get("shape")
        if not (
            name == "semantic_encoder.0.weight"
            and old_row.get("dtype") == new_row.get("dtype")
            and isinstance(old_shape, list) and isinstance(new_shape, list)
            and len(old_shape) == 2 and len(new_shape) == 2
            and old_shape[0] == new_shape[0]
            and old_shape[1] + 3 == new_shape[1]
        ):
            raise ValueError(f"Unapproved policy tensor schema change for {name}.")
    if old_policy.get("semantic_encoder_input_dim", 0) + 3 != new_policy.get("semantic_encoder_input_dim"):
        raise ValueError("Semantic encoder input expansion is not exactly two target-level columns plus one excess-gold column.")
    if new_policy.get("strategic_policy") != expected_strategic_policy:
        raise ValueError("Strategic policy catalog/ownership contract is missing or incompatible during semantic migration.")

    if set(old_contracts) != set(new_contracts):
        raise ValueError("Training-run contract set changed during semantic migration.")
    for key in set(old_contracts) - {"semantic_state", "checkpoint_lineage"}:
        if old_contracts[key] != new_contracts[key]:
            raise ValueError(f"Training-run contract {key} changed during semantic migration.")

    # Reuse the normal strict identity comparison after normalizing only the
    # two reviewed semantic contracts and the verified +3 policy input shape.
    saved_normalized = copy.deepcopy(saved_identity)
    current_normalized = copy.deepcopy(current_identity)
    for normalized in (saved_normalized, current_normalized):
        normalized.pop("source", None)
        engine = normalized.get("engine")
        if not isinstance(engine, dict) or not engine.get("module"):
            raise ValueError("Training-run Engine identity is missing or invalid.")
        normalized["engine"] = {"module": engine["module"]}
        config = normalized.get("training_config")
        if not isinstance(config, dict):
            raise ValueError("Training-run configuration is missing.")
        config.pop("checkpoint_path", None)
        config.pop("total_updates", None)
    saved_normalized["policy"] = copy.deepcopy(current_normalized["policy"])
    saved_normalized["contracts"]["semantic_state"] = current_normalized["contracts"]["semantic_state"]
    saved_normalized["contracts"]["checkpoint_lineage"] = current_normalized["contracts"]["checkpoint_lineage"]
    if saved_normalized != current_normalized:
        raise ValueError("Training-run identity contains changes outside the approved semantic migration.")

    migrated = copy.deepcopy(current_manifest)
    migrated["created_at"] = saved_manifest.get("created_at", migrated.get("created_at"))
    migrated["initial_policy_state_sha256"] = saved_manifest.get(
        "initial_policy_state_sha256", migrated.get("initial_policy_state_sha256")
    )
    migrated["checkpoint_migration"] = {
        "contract_id": "tft.training-run-manifest-semantic-migration",
        "version": 1,
        "from_manifest_sha256": saved_manifest["manifest_sha256"],
        "from_identity_sha256": saved_manifest["identity_sha256"],
        "from_source": saved_manifest.get("source"),
        "from_engine_identity": saved_identity.get("engine"),
        "from_semantic_contract": "tft.ppo.semantic-native-state.v8",
        "to_semantic_contract": "tft.ppo.semantic-native-state.v9",
        "policy_migration": "preserve_existing_columns_append_two_zero_initialized_target_level_features_and_one_zero_initialized_excess_gold_feature",
        "optimizer_migration": "preserve_adam_moments_with_the_same_semantic_column_mapping_and_zero_initialize_excess_gold_column",
    }
    migrated["manifest_sha256"] = _canonical_hash({
        key: value for key, value in migrated.items() if key != "manifest_sha256"
    })
    validate_training_run_manifest_compatibility(migrated, current_manifest)
    return migrated


def migrate_training_run_manifest_strategy_head_v1(
    saved_manifest: Any,
    current_manifest: dict[str, Any],
) -> dict[str, Any]:
    """Auditable action-only -> PPO strategic-head continuation without resetting learned state."""
    _validate_training_run_manifest_integrity(saved_manifest, "saved")
    _validate_training_run_manifest_integrity(current_manifest, "current")
    saved_identity = _manifest_identity_payload(saved_manifest)
    current_identity = _manifest_identity_payload(current_manifest)

    old_policy = saved_identity.get("policy")
    new_policy = current_identity.get("policy")
    if not isinstance(old_policy, dict) or not isinstance(new_policy, dict):
        raise ValueError("Training-run policy identity is missing.")
    expected_strategic_policy = {
        "head": "categorical-linear-v1",
        "choices": [
            "PRESERVE_WIN_STREAK", "ACCUMULATE_RESOURCES", "EMERGENCY_INVESTMENT",
            "PRESERVE_LOSS_STREAK", "STABILIZE_BOARD",
        ],
        "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
        "ownership": "ppo-only-no-evaluator-or-controller-fallback",
        "selection": "masked-categorical-stochastic-training-deterministic-inference",
    }
    expected_native_strategy_contract = {
        "head": "categorical-linear-v1",
        "choices": [
            "PRESERVE_WIN_STREAK", "ACCUMULATE_RESOURCES", "EMERGENCY_INVESTMENT",
            "PRESERVE_LOSS_STREAK", "STABILIZE_BOARD",
        ],
        "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
        "ownership": "ppo-only-no-evaluator-or-controller-fallback",
        "mask": "explicit-bool-per-agent",
    }
    old_core = copy.deepcopy(old_policy)
    new_core = copy.deepcopy(new_policy)
    for value in (old_core, new_core):
        value.pop("state_dict_schema", None)
        value.pop("state_dict_schema_sha256", None)
        value.pop("strategic_policy", None)
    if (
        old_core != new_core
        or new_policy.get("strategic_policy") != expected_strategic_policy
    ):
        raise ValueError("Policy architecture changed beyond the strategic-head addition.")

    old_schema = old_policy.get("state_dict_schema")
    new_schema = new_policy.get("state_dict_schema")
    if not isinstance(old_schema, list) or not isinstance(new_schema, list):
        raise ValueError("Training-run policy state schema is missing.")
    old_rows = {row.get("name"): row for row in old_schema if isinstance(row, dict)}
    new_rows = {row.get("name"): row for row in new_schema if isinstance(row, dict)}
    if (
        set(new_rows) - set(old_rows) != {"strategy_head.weight", "strategy_head.bias"}
        or set(old_rows) - set(new_rows)
        or len(old_rows) != len(old_schema)
        or len(new_rows) != len(new_schema)
    ):
        raise ValueError("Only the new strategy_head weight and bias may be added.")
    for name, row in old_rows.items():
        if row != new_rows[name]:
            raise ValueError(f"Existing policy tensor schema changed during strategic-head migration: {name}.")
    hidden_size = old_policy.get("recurrent_memory", {}).get("hidden_size")
    if (
        new_rows["strategy_head.weight"].get("shape") != [5, hidden_size + 5]
        or new_rows["strategy_head.bias"].get("shape") != [5]
        or new_rows["strategy_head.weight"].get("dtype") != "torch.float32"
        or new_rows["strategy_head.bias"].get("dtype") != "torch.float32"
    ):
        raise ValueError("Strategic-head schema does not match the five supported choices.")

    old_contracts = saved_identity.get("contracts")
    new_contracts = current_identity.get("contracts")
    if not isinstance(old_contracts, dict) or not isinstance(new_contracts, dict):
        raise ValueError("Training-run contracts are missing.")
    if set(old_contracts) != set(new_contracts):
        raise ValueError("Training-run contract set changed during strategic-head migration.")
    for key in set(old_contracts) - {"checkpoint_lineage"}:
        if old_contracts[key] != new_contracts[key]:
            raise ValueError(f"Training-run contract {key} changed during strategic-head migration.")
    old_lineage = old_contracts["checkpoint_lineage"].get("contract", {})
    new_lineage = new_contracts["checkpoint_lineage"].get("contract", {})
    old_architecture = copy.deepcopy(old_lineage.get("policy_architecture", {}))
    new_architecture = copy.deepcopy(new_lineage.get("policy_architecture", {}))
    new_strategic_contract = new_architecture.pop("strategic_policy", None)
    if (
        old_lineage.get("components") != new_lineage.get("components")
        or old_architecture != new_architecture
        or new_strategic_contract != expected_native_strategy_contract
        or old_lineage.get("compatibility") != new_lineage.get("compatibility")
    ):
        raise ValueError("Checkpoint lineage changed beyond the strategic-head parameter schema.")

    saved_normalized = copy.deepcopy(saved_identity)
    current_normalized = copy.deepcopy(current_identity)
    for normalized in (saved_normalized, current_normalized):
        normalized.pop("source", None)
        engine = normalized.get("engine")
        if not isinstance(engine, dict) or not engine.get("module"):
            raise ValueError("Training-run Engine identity is missing or invalid.")
        normalized["engine"] = {"module": engine["module"]}
        config = normalized.get("training_config")
        if not isinstance(config, dict):
            raise ValueError("Training-run configuration is missing.")
        config.pop("checkpoint_path", None)
        config.pop("total_updates", None)
    saved_normalized["policy"] = copy.deepcopy(current_normalized["policy"])
    saved_normalized["contracts"]["checkpoint_lineage"] = copy.deepcopy(
        current_normalized["contracts"]["checkpoint_lineage"]
    )
    if saved_normalized != current_normalized:
        raise ValueError("Training-run identity contains changes outside the strategic-head migration.")

    migrated = copy.deepcopy(current_manifest)
    migrated["created_at"] = saved_manifest.get("created_at", migrated.get("created_at"))
    migrated["initial_policy_state_sha256"] = saved_manifest.get(
        "initial_policy_state_sha256", migrated.get("initial_policy_state_sha256")
    )
    migrated["checkpoint_migration"] = {
        "contract_id": "tft.training-run-manifest-strategy-head-migration",
        "version": 1,
        "from_manifest_sha256": saved_manifest["manifest_sha256"],
        "from_identity_sha256": saved_manifest["identity_sha256"],
        "from_source": saved_manifest.get("source"),
        "from_semantic_contract": "tft.ppo.semantic-native-state.v9",
        "to_semantic_contract": "tft.ppo.semantic-native-state.v9",
        "policy_migration": "preserve_all_existing_tensors_and_initialize_only_strategy_head",
        "optimizer_migration": "preserve_existing_adam_state_and_append_empty_strategy_head_slots",
    }
    migrated["manifest_sha256"] = _canonical_hash({
        key: value for key, value in migrated.items() if key != "manifest_sha256"
    })
    validate_training_run_manifest_compatibility(migrated, current_manifest)
    return migrated


def migrate_training_run_manifest_excess_gold_feature(
    saved_manifest: Any,
    current_manifest: dict[str, Any],
) -> dict[str, Any]:
    """Approve only the v9 policy-side +1 excess-gold encoder feature migration."""
    _validate_training_run_manifest_integrity(saved_manifest, "saved")
    _validate_training_run_manifest_integrity(current_manifest, "current")
    saved_identity = _manifest_identity_payload(saved_manifest)
    current_identity = _manifest_identity_payload(current_manifest)
    old_policy = saved_identity.get("policy")
    new_policy = current_identity.get("policy")
    if not isinstance(old_policy, dict) or not isinstance(new_policy, dict):
        raise ValueError("Training-run policy identity is missing.")

    old_core = copy.deepcopy(old_policy)
    new_core = copy.deepcopy(new_policy)
    for value in (old_core, new_core):
        for key in (
            "semantic_encoder_input_dim", "input_dimensions",
            "state_dict_schema", "state_dict_schema_sha256",
        ):
            value.pop(key, None)
    if old_core != new_core:
        raise ValueError("Policy architecture changed beyond the excess-gold input feature.")

    old_dim = old_policy.get("semantic_encoder_input_dim")
    new_dim = new_policy.get("semantic_encoder_input_dim")
    if type(old_dim) is not int or new_dim != old_dim + 1:
        raise ValueError("Excess-gold policy input expansion must add exactly one column.")
    old_dimensions = copy.deepcopy(old_policy.get("input_dimensions"))
    new_dimensions = copy.deepcopy(new_policy.get("input_dimensions"))
    if not isinstance(old_dimensions, dict) or not isinstance(new_dimensions, dict):
        raise ValueError("Training-run policy input dimensions are missing.")
    old_encoder_dim = old_dimensions.get("policy_encoder", {}).get("semantic_encoder_input_dim")
    new_encoder_dim = new_dimensions.get("policy_encoder", {}).get("semantic_encoder_input_dim")
    if old_encoder_dim != old_dim or new_encoder_dim != new_dim:
        raise ValueError("Training-run policy input dimension declarations are inconsistent.")
    old_dimensions["policy_encoder"]["semantic_encoder_input_dim"] = new_dim
    if old_dimensions != new_dimensions:
        raise ValueError("Training-run input contract changed beyond the excess-gold feature.")

    old_schema = old_policy.get("state_dict_schema")
    new_schema = new_policy.get("state_dict_schema")
    if not isinstance(old_schema, list) or not isinstance(new_schema, list):
        raise ValueError("Training-run policy state schema is missing.")
    old_rows = {row.get("name"): row for row in old_schema if isinstance(row, dict)}
    new_rows = {row.get("name"): row for row in new_schema if isinstance(row, dict)}
    if (
        set(old_rows) != set(new_rows)
        or len(old_rows) != len(old_schema)
        or len(new_rows) != len(new_schema)
    ):
        raise ValueError("Excess-gold migration cannot add or remove policy tensors.")
    for name, old_row in old_rows.items():
        new_row = new_rows[name]
        if old_row == new_row:
            continue
        old_shape = old_row.get("shape")
        new_shape = new_row.get("shape")
        if not (
            name == "semantic_encoder.0.weight"
            and old_row.get("dtype") == new_row.get("dtype")
            and isinstance(old_shape, list) and isinstance(new_shape, list)
            and len(old_shape) == 2 and len(new_shape) == 2
            and old_shape[0] == new_shape[0]
            and old_shape[1] + 1 == new_shape[1]
        ):
            raise ValueError(f"Unapproved policy tensor schema change for {name}.")

    old_contracts = saved_identity.get("contracts")
    new_contracts = current_identity.get("contracts")
    if not isinstance(old_contracts, dict) or not isinstance(new_contracts, dict):
        raise ValueError("Training-run contracts are missing.")
    if set(old_contracts) != set(new_contracts):
        raise ValueError("Training-run contract set changed during excess-gold migration.")
    for key in set(old_contracts) - {"checkpoint_lineage"}:
        if old_contracts[key] != new_contracts[key]:
            raise ValueError(f"Training-run contract {key} changed during excess-gold migration.")
    old_lineage = old_contracts.get("checkpoint_lineage", {}).get("contract", {})
    new_lineage = new_contracts.get("checkpoint_lineage", {}).get("contract", {})
    if (
        old_lineage.get("components") != new_lineage.get("components")
        or old_lineage.get("policy_architecture") != new_lineage.get("policy_architecture")
        or old_lineage.get("compatibility") != new_lineage.get("compatibility")
    ):
        raise ValueError("Checkpoint lineage changed beyond the excess-gold policy input feature.")

    saved_normalized = copy.deepcopy(saved_identity)
    current_normalized = copy.deepcopy(current_identity)
    for normalized in (saved_normalized, current_normalized):
        normalized.pop("source", None)
        engine = normalized.get("engine")
        if not isinstance(engine, dict) or not engine.get("module"):
            raise ValueError("Training-run Engine identity is missing or invalid.")
        normalized["engine"] = {"module": engine["module"]}
        config = normalized.get("training_config")
        if not isinstance(config, dict):
            raise ValueError("Training-run configuration is missing.")
        config.pop("checkpoint_path", None)
        config.pop("total_updates", None)
    saved_normalized["policy"] = copy.deepcopy(current_normalized["policy"])
    saved_normalized["contracts"]["checkpoint_lineage"] = copy.deepcopy(
        current_normalized["contracts"]["checkpoint_lineage"]
    )
    if saved_normalized != current_normalized:
        raise ValueError("Training-run identity contains changes outside the excess-gold migration.")

    migrated = copy.deepcopy(current_manifest)
    migrated["created_at"] = saved_manifest.get("created_at", migrated.get("created_at"))
    migrated["initial_policy_state_sha256"] = saved_manifest.get(
        "initial_policy_state_sha256", migrated.get("initial_policy_state_sha256")
    )
    migrated["checkpoint_migration"] = {
        "contract_id": "tft.training-run-manifest-excess-gold-migration",
        "version": 1,
        "from_manifest_sha256": saved_manifest["manifest_sha256"],
        "from_identity_sha256": saved_manifest["identity_sha256"],
        "from_source": saved_manifest.get("source"),
        "from_semantic_contract": "tft.ppo.semantic-native-state.v9",
        "to_semantic_contract": "tft.ppo.semantic-native-state.v9",
        "policy_migration": "preserve_existing_columns_append_one_zero_initialized_gold_excess_feature",
        "optimizer_migration": "preserve_existing_adam_moments_append_one_zero_initialized_gold_excess_column",
    }
    migrated["manifest_sha256"] = _canonical_hash({
        key: value for key, value in migrated.items() if key != "manifest_sha256"
    })
    validate_training_run_manifest_compatibility(migrated, current_manifest)
    return migrated


def write_training_run_manifest(path: str | Path, manifest: dict[str, Any]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(target.suffix + ".tmp")
    temporary.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    temporary.replace(target)
