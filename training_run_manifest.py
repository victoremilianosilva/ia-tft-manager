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
from semantic_observation import (
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_INTENT_CLASSES,
    build_policy_input_dimension_contract,
)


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
_POLICY_INTENT_MIGRATION_ID = "tft.policy.scalar-intent-to-one-hot.v1"
_POLICY_INTENT_INPUT_DELTA = SEMANTIC_ENTITY_SLOTS * (SEMANTIC_INTENT_CLASSES - 1)


def _manifest_identity_payload(manifest: dict[str, Any]) -> dict[str, Any]:
    return {
        key: value
        for key, value in manifest.items()
        if key not in _RUN_MANIFEST_METADATA_KEYS
    }


def _validate_training_run_manifest_integrity(manifest: Any, label: str) -> None:
    if not isinstance(manifest, dict):
        raise ValueError(f"{label} training-run manifest is missing or invalid")
    identity_sha = manifest.get("identity_sha256")
    manifest_sha = manifest.get("manifest_sha256")
    if not isinstance(identity_sha, str) or _canonical_hash(
        _manifest_identity_payload(manifest)
    ) != identity_sha:
        raise ValueError(f"{label} training-run manifest identity hash is invalid")
    manifest_payload = {
        key: value for key, value in manifest.items() if key != "manifest_sha256"
    }
    if not isinstance(manifest_sha, str) or _canonical_hash(manifest_payload) != manifest_sha:
        raise ValueError(f"{label} training-run manifest hash is invalid")


def _validate_scalar_intent_policy_migration(saved_policy: dict, current_policy: dict) -> None:
    if (
        saved_policy.get("architecture_id") != current_policy.get("architecture_id")
        or saved_policy.get("architecture_version") != 2
        or current_policy.get("architecture_version") != 3
    ):
        raise ValueError("Checkpoint policy architecture is not eligible for the unit-intent migration")
    stable_fields = (
        "implementation",
        "recurrent_memory",
        "observation_carrier_dim",
        "action_dimensions",
        "hidden_size",
    )
    for field in stable_fields:
        if saved_policy.get(field) != current_policy.get(field):
            raise ValueError(f"Checkpoint policy field {field} changed outside the approved migration")
    if (
        current_policy.get("semantic_encoder_input_dim")
        != saved_policy.get("semantic_encoder_input_dim", -1) + _POLICY_INTENT_INPUT_DELTA
    ):
        raise ValueError("Checkpoint semantic encoder input dimension is not the approved one-hot expansion")

    saved_dimensions = copy.deepcopy(saved_policy.get("input_dimensions"))
    current_dimensions = copy.deepcopy(current_policy.get("input_dimensions"))
    if not isinstance(saved_dimensions, dict) or not isinstance(current_dimensions, dict):
        raise ValueError("Checkpoint policy input-dimension contract is missing")
    try:
        saved_dimensions["policy_encoder"]["semantic_encoder_input_dim"] = (
            current_dimensions["policy_encoder"]["semantic_encoder_input_dim"]
        )
    except (KeyError, TypeError) as exc:
        raise ValueError("Checkpoint policy input-dimension contract is malformed") from exc
    if saved_dimensions != current_dimensions:
        raise ValueError("Checkpoint policy input boundary changed beyond categorical unit intents")

    saved_schema = saved_policy.get("state_dict_schema")
    current_schema = current_policy.get("state_dict_schema")
    if not isinstance(saved_schema, list) or not isinstance(current_schema, list):
        raise ValueError("Checkpoint policy state-dict schema is missing")
    saved_by_name = {entry.get("name"): entry for entry in saved_schema if isinstance(entry, dict)}
    current_by_name = {entry.get("name"): entry for entry in current_schema if isinstance(entry, dict)}
    if len(saved_by_name) != len(saved_schema) or len(current_by_name) != len(current_schema):
        raise ValueError("Checkpoint policy state-dict schema contains invalid entries")
    if set(saved_by_name) != set(current_by_name):
        raise ValueError("Checkpoint policy parameter set changed during unit-intent migration")
    expanded_name = "semantic_encoder.0.weight"
    for name in saved_by_name:
        old_entry = saved_by_name[name]
        new_entry = current_by_name[name]
        if name != expanded_name:
            if old_entry != new_entry:
                raise ValueError(f"Checkpoint policy tensor {name} changed outside the approved migration")
            continue
        old_shape = old_entry.get("shape")
        new_shape = new_entry.get("shape")
        if (
            old_entry.get("dtype") != new_entry.get("dtype")
            or not isinstance(old_shape, list)
            or not isinstance(new_shape, list)
            or len(old_shape) != 2
            or len(new_shape) != 2
            or old_shape[0] != new_shape[0]
            or new_shape[1] != old_shape[1] + _POLICY_INTENT_INPUT_DELTA
        ):
            raise ValueError("Checkpoint semantic encoder weight is not the approved categorical expansion")
    if _canonical_hash(saved_schema) != saved_policy.get("state_dict_schema_sha256"):
        raise ValueError("Checkpoint policy state-dict schema hash is invalid")
    if _canonical_hash(current_schema) != current_policy.get("state_dict_schema_sha256"):
        raise ValueError("Current policy state-dict schema hash is invalid")


def migrate_training_run_manifest(
    saved_manifest: Any,
    current_manifest: dict[str, Any],
) -> tuple[dict[str, Any], bool]:
    """Allow only the explicit v2 scalar-intent -> v3 categorical-intent resume migration."""
    _validate_training_run_manifest_integrity(saved_manifest, "saved")
    _validate_training_run_manifest_integrity(current_manifest, "current")
    if saved_manifest["identity_sha256"] == current_manifest["identity_sha256"]:
        return copy.deepcopy(saved_manifest), False

    saved_identity = _manifest_identity_payload(saved_manifest)
    current_identity = _manifest_identity_payload(current_manifest)
    stable_top_level = set(saved_identity) - {"source", "policy", "contracts", "training_config"}
    if set(saved_identity) != set(current_identity):
        raise ValueError("Training-run manifest identity fields changed outside the approved migration")
    for field in stable_top_level:
        if saved_identity.get(field) != current_identity.get(field):
            raise ValueError(f"Training-run identity field {field} changed; checkpoint resume is unsafe")

    saved_training_config = saved_identity.get("training_config")
    current_training_config = current_identity.get("training_config")
    if not isinstance(saved_training_config, dict) or not isinstance(current_training_config, dict):
        raise ValueError("Training-run configuration is missing")
    resumable_saved_config = {
        key: value for key, value in saved_training_config.items()
        if key not in {"checkpoint_path", "total_updates"}
    }
    resumable_current_config = {
        key: value for key, value in current_training_config.items()
        if key not in {"checkpoint_path", "total_updates"}
    }
    if resumable_saved_config != resumable_current_config:
        raise ValueError("Training configuration changed beyond the permitted resume fields")

    saved_source = copy.deepcopy(saved_identity.get("source"))
    current_source = copy.deepcopy(current_identity.get("source"))
    if not isinstance(saved_source, dict) or not isinstance(current_source, dict):
        raise ValueError("Training-run source identity is missing")
    saved_source.pop("revision", None)
    current_source.pop("revision", None)

    saved_contracts = saved_identity.get("contracts")
    current_contracts = current_identity.get("contracts")
    if not isinstance(saved_contracts, dict) or not isinstance(current_contracts, dict):
        raise ValueError("Training-run component contracts are missing")
    if set(saved_contracts) != set(current_contracts):
        raise ValueError("Training-run component contract set changed")

    saved_policy = saved_identity.get("policy")
    current_policy = current_identity.get("policy")
    if not isinstance(saved_policy, dict) or not isinstance(current_policy, dict):
        raise ValueError("Training-run policy identity is missing")
    saved_architecture_version = saved_policy.get("architecture_version")
    current_architecture_version = current_policy.get("architecture_version")

    if saved_architecture_version == 2 and current_architecture_version == 3:
        # The old v2 manifest predates source tree hashes; the approved policy
        # migration is the only case allowed to introduce this new source field.
        current_source.pop("tree_oid", None)
        if saved_source != current_source:
            raise ValueError("Source working-tree state changed; checkpoint resume is unsafe")
        for contract_name in set(saved_contracts) - {"checkpoint_lineage"}:
            if saved_contracts[contract_name] != current_contracts[contract_name]:
                raise ValueError(
                    f"Training-run contract {contract_name} changed; checkpoint resume is unsafe"
                )
        _validate_scalar_intent_policy_migration(saved_policy, current_policy)
        migration_id = _POLICY_INTENT_MIGRATION_ID
    elif saved_architecture_version == 3 and current_architecture_version == 3:
        # A PR merge may change the commit SHA while leaving the exact source tree
        # unchanged. Permit that identity refresh, but never a changed source tree.
        if (
            not saved_source.get("tree_oid")
            or saved_source.get("tree_sha256") != current_source.get("tree_oid")
            or saved_source != current_source
        ):
            raise ValueError("Source tree changed; checkpoint resume is unsafe")
        if saved_policy != current_policy:
            raise ValueError("Policy architecture changed without an approved migration")
        if saved_contracts != current_contracts:
            raise ValueError("Training-run component contracts changed; checkpoint resume is unsafe")
        migration_id = "tft.training-run.same-source-tree-revision.v1"
    else:
        raise ValueError("Checkpoint policy architecture is not eligible for a known resume migration")

    migrated = copy.deepcopy(current_manifest)
    migrated["created_at"] = saved_manifest.get(
        "created_at", current_manifest.get("created_at")
    )
    migrated["initial_policy_state_sha256"] = saved_manifest.get(
        "initial_policy_state_sha256", current_manifest.get("initial_policy_state_sha256")
    )
    migrated["checkpoint_migration"] = {
        "migration_id": migration_id,
        "from_identity_sha256": saved_manifest["identity_sha256"],
        "to_identity_sha256": current_manifest["identity_sha256"],
        "from_source_revision": saved_manifest["source"].get("revision"),
        "to_source_revision": current_manifest["source"].get("revision"),
        "from_policy_architecture_version": saved_policy["architecture_version"],
        "to_policy_architecture_version": current_policy["architecture_version"],
        "resumed_policy_state_sha256": current_manifest.get("initial_policy_state_sha256"),
    }
    migrated["manifest_sha256"] = _canonical_hash({
        key: value for key, value in migrated.items() if key != "manifest_sha256"
    })
    return migrated, True


def write_training_run_manifest(path: str | Path, manifest: dict[str, Any]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(target.suffix + ".tmp")
    temporary.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    temporary.replace(target)
