import copy

import pytest

from training_run_manifest import (
    _canonical_hash,
    validate_training_run_manifest_compatibility,
    migrate_training_run_manifest_semantic_v8_to_v9,
    migrate_training_run_manifest_strategy_head_v1,
    migrate_training_run_manifest_excess_gold_feature,
)


_METADATA = {
    "created_at",
    "initial_policy_state_sha256",
    "identity_sha256",
    "manifest_sha256",
    "checkpoint_migration",
}


def _manifest():
    identity = {
        "manifest_id": "tft.ppo.native-training-run",
        "manifest_version": 1,
        "algorithm": "PPO",
        "seed": 123,
        "source": {
            "revision": "revision-a",
            "tree_oid": "tree-a",
            "working_tree_dirty": False,
            "tracked_diff_sha256": "clean",
        },
        "engine": {"module": "native_engine", "artifact_sha256": "engine-a"},
        "catalogs": [{"catalog_id": "item_catalog", "sha256": "catalog-a"}],
        "runtime_features": {"legacy_strategy_projection_disabled": True},
        "runtime": {"python": "3.12", "torch": "2.6", "numpy": "2.2"},
        "training_config": {
            "seed": 123,
            "learning_rate": 0.0003,
            "checkpoint_path": "first.pt",
            "total_updates": 200,
        },
        "policy": {
            "architecture_id": "tft.policy.native-semantic-ppo",
            "architecture_version": 3,
            "action_dimensions": [9, 5, 9, 28, 28, 28],
            "state_dict_schema_sha256": "schema-a",
        },
        "contracts": {
            "semantic_state": {"contract_id": "semantic-v8"},
            "action_mask": {"contract_id": "action-mask-v1"},
            "critic_mask_input": {"contract_id": "critic-mask-v1"},
            "reward": {"contract_id": "reward-v1"},
            "checkpoint_lineage": {"contract_id": "lineage-v1"},
            "training_resume": {"contract_id": "resume-v1"},
        },
    }
    manifest = {
        **identity,
        "created_at": "2026-12-01T00:00:00+00:00",
        "initial_policy_state_sha256": "initial-policy",
        "identity_sha256": _canonical_hash(identity),
    }
    manifest["manifest_sha256"] = _canonical_hash(manifest)
    return manifest


def _rehash(manifest):
    identity = {key: value for key, value in manifest.items() if key not in _METADATA}
    manifest["identity_sha256"] = _canonical_hash(identity)
    manifest["manifest_sha256"] = _canonical_hash(
        {key: value for key, value in manifest.items() if key != "manifest_sha256"}
    )
    return manifest


def test_identical_training_identity_can_resume_without_migration():
    saved = _manifest()
    current = copy.deepcopy(saved)
    current["created_at"] = "2026-12-11T00:00:00+00:00"
    current["initial_policy_state_sha256"] = "different-initialization"
    _rehash(current)

    assert validate_training_run_manifest_compatibility(saved, current) is None


@pytest.mark.parametrize(
    ("section", "mutate", "expected"),
    [
        ("policy", lambda value: value.update(action_dimensions=[9, 5, 9, 28, 28]), "policy"),
        ("contracts", lambda value: value["reward"].update(contract_id="reward-v2"), "contracts"),
        ("runtime", lambda value: value.update(torch="2.7"), "runtime"),
    ],
)
def test_structural_or_runtime_identity_changes_reject_checkpoint(
    section, mutate, expected
):
    saved = _manifest()
    current = copy.deepcopy(saved)
    if section == "contracts":
        mutate(current[section])
    else:
        mutate(current[section])
    _rehash(current)

    with pytest.raises(ValueError, match=expected):
        validate_training_run_manifest_compatibility(saved, current)


def test_engine_binary_rebuild_can_resume_when_contracts_are_unchanged():
    saved = _manifest()
    current = copy.deepcopy(saved)
    current["engine"]["artifact_sha256"] = "engine-rebuilt"
    _rehash(current)

    assert validate_training_run_manifest_compatibility(saved, current) is None


def test_source_revision_and_worktree_changes_can_resume_when_contracts_are_unchanged():
    saved = _manifest()
    current = copy.deepcopy(saved)
    current["source"].update(
        revision="revision-b",
        tree_oid="tree-b",
        working_tree_dirty=True,
        tracked_diff_sha256="different-source",
    )
    _rehash(current)

    assert validate_training_run_manifest_compatibility(saved, current) is None


def test_changing_native_engine_module_rejects_checkpoint_reuse():
    saved = _manifest()
    current = copy.deepcopy(saved)
    current["engine"]["module"] = "different_native_engine"
    _rehash(current)

    with pytest.raises(ValueError, match="engine"):
        validate_training_run_manifest_compatibility(saved, current)


def test_only_checkpoint_path_and_total_updates_are_operational_resume_overrides():
    saved = _manifest()
    current = copy.deepcopy(saved)
    current["training_config"]["checkpoint_path"] = "resumed.pt"
    current["training_config"]["total_updates"] = 500
    _rehash(current)

    assert validate_training_run_manifest_compatibility(saved, current) is None


def test_learning_rate_change_rejects_checkpoint_reuse():
    saved = _manifest()
    current = copy.deepcopy(saved)
    current["training_config"]["learning_rate"] = 0.001
    _rehash(current)

    with pytest.raises(ValueError, match="training_config"):
        validate_training_run_manifest_compatibility(saved, current)


def test_manifest_integrity_is_checked_before_compatibility():
    saved = _manifest()
    current = _manifest()
    saved["training_config"]["learning_rate"] = 0.001

    with pytest.raises(ValueError, match="identity hash is invalid"):
        validate_training_run_manifest_compatibility(saved, current)



def test_semantic_v8_to_v9_manifest_migration_preserves_run_provenance():
    saved = _manifest()
    current = copy.deepcopy(saved)

    saved["policy"].update({
        "implementation": "TFTPolicy",
        "recurrent_memory": {"cell": "gru-cell-v1", "hidden_size": 64},
        "observation_carrier_dim": 1,
        "semantic_encoder_input_dim": 3556,
        "input_dimensions": {"semantic_numeric": 7958, "encoder_input": 3556},
        "hidden_size": 64,
        "state_dict_schema": [
            {"name": "semantic_encoder.0.weight", "shape": [256, 3556], "dtype": "torch.float32"},
            {"name": "fusion.0.weight", "shape": [64, 256], "dtype": "torch.float32"},
        ],
        "state_dict_schema_sha256": "old-schema",
    })
    current["policy"] = copy.deepcopy(saved["policy"])
    current["policy"]["semantic_encoder_input_dim"] = 3559
    current["policy"]["input_dimensions"] = {
        "semantic_numeric": 7960, "encoder_input": 3559
    }
    current["policy"]["state_dict_schema"][0]["shape"] = [256, 3559]
    current["policy"]["state_dict_schema"].extend([
        {"name": "strategy_head.weight", "shape": [5, 69], "dtype": "torch.float32"},
        {"name": "strategy_head.bias", "shape": [5], "dtype": "torch.float32"},
    ])
    current["policy"]["state_dict_schema_sha256"] = "new-schema"
    current["policy"]["strategic_policy"] = {
        "head": "categorical-linear-v1",
        "choices": [
            "PRESERVE_WIN_STREAK", "ACCUMULATE_RESOURCES", "EMERGENCY_INVESTMENT",
            "PRESERVE_LOSS_STREAK", "STABILIZE_BOARD",
        ],
        "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
        "ownership": "ppo-only-no-evaluator-or-controller-fallback",
        "selection": "masked-categorical-stochastic-training-deterministic-inference",
    }

    saved["contracts"]["semantic_state"] = {
        "contract": {
            "contract_id": "tft.ppo.semantic-native-state.v8",
            "version": 8,
            "source": {"contract_version": 7},
            "strategic_owner_source": {"contract_version": 3},
        },
        "sha256": "old-semantic-hash",
    }
    current["contracts"]["semantic_state"] = {
        "contract": {
            "contract_id": "tft.ppo.semantic-native-state.v9",
            "version": 9,
            "source": {"contract_version": 8},
            "strategic_owner_source": {"contract_version": 4},
        },
        "sha256": "new-semantic-hash",
    }
    saved["contracts"]["checkpoint_lineage"] = {
        "contract": {
            "components": {},
            "policy_architecture": {"recurrent": "gru-cell-v1", "hidden_size": 64},
            "compatibility": {},
        }
    }
    current["contracts"]["checkpoint_lineage"] = copy.deepcopy(
        saved["contracts"]["checkpoint_lineage"]
    )
    current["contracts"]["checkpoint_lineage"]["contract"]["policy_architecture"]["strategic_policy"] = {
        "head": "categorical-linear-v1",
        "choices": [
            "PRESERVE_WIN_STREAK", "ACCUMULATE_RESOURCES", "EMERGENCY_INVESTMENT",
            "PRESERVE_LOSS_STREAK", "STABILIZE_BOARD",
        ],
        "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
        "ownership": "ppo-only-no-evaluator-or-controller-fallback",
        "mask": "explicit-bool-per-agent",
    }
    _rehash(saved)
    _rehash(current)

    migrated = migrate_training_run_manifest_semantic_v8_to_v9(saved, current)
    assert migrated["checkpoint_migration"]["from_semantic_contract"] == (
        "tft.ppo.semantic-native-state.v8"
    )
    assert migrated["checkpoint_migration"]["to_semantic_contract"] == (
        "tft.ppo.semantic-native-state.v9"
    )
    assert migrated["initial_policy_state_sha256"] == saved["initial_policy_state_sha256"]
    assert validate_training_run_manifest_compatibility(migrated, current) is None



def test_action_only_manifest_migrates_only_the_new_strategy_head():
    saved = _manifest()
    current = copy.deepcopy(saved)
    saved["policy"].update({
        "implementation": "TFTPolicy",
        "recurrent_memory": {"cell": "gru-cell-v1", "hidden_size": 64},
        "hidden_size": 64,
        "state_dict_schema": [
            {"name": "recurrent_cell.weight_ih", "shape": [192, 64], "dtype": "torch.float32"},
            {"name": "fusion.0.weight", "shape": [64, 256], "dtype": "torch.float32"},
        ],
        "state_dict_schema_sha256": "old-schema",
    })
    current["policy"] = copy.deepcopy(saved["policy"])
    current["policy"]["state_dict_schema"].extend([
        {"name": "strategy_head.weight", "shape": [5, 69], "dtype": "torch.float32"},
        {"name": "strategy_head.bias", "shape": [5], "dtype": "torch.float32"},
    ])
    current["policy"]["state_dict_schema_sha256"] = "new-schema"
    current["policy"]["strategic_policy"] = {
        "head": "categorical-linear-v1",
        "choices": [
            "PRESERVE_WIN_STREAK", "ACCUMULATE_RESOURCES", "EMERGENCY_INVESTMENT",
            "PRESERVE_LOSS_STREAK", "STABILIZE_BOARD",
        ],
        "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
        "ownership": "ppo-only-no-evaluator-or-controller-fallback",
        "selection": "masked-categorical-stochastic-training-deterministic-inference",
    }
    lineage = {
        "contract": {
            "components": {"action_mask": "same", "semantic_state": "same"},
            "policy_architecture": {"recurrent": "gru-cell-v1", "hidden_size": 64},
            "compatibility": {"optimizer_restore_requires_exact_lineage": True},
        },
        "sha256": "lineage",
    }
    saved["contracts"]["checkpoint_lineage"] = copy.deepcopy(lineage)
    current["contracts"]["checkpoint_lineage"] = copy.deepcopy(lineage)
    current["contracts"]["checkpoint_lineage"]["contract"]["policy_architecture"]["strategic_policy"] = {
        "head": "categorical-linear-v1",
        "choices": [
            "PRESERVE_WIN_STREAK", "ACCUMULATE_RESOURCES", "EMERGENCY_INVESTMENT",
            "PRESERVE_LOSS_STREAK", "STABILIZE_BOARD",
        ],
        "input": "shared-ppo-recurrent-latent-plus-previous-strategy-onehot",
        "ownership": "ppo-only-no-evaluator-or-controller-fallback",
        "mask": "explicit-bool-per-agent",
    }
    _rehash(saved)
    _rehash(current)

    migrated = migrate_training_run_manifest_strategy_head_v1(saved, current)
    assert migrated["checkpoint_migration"]["policy_migration"] == (
        "preserve_all_existing_tensors_and_initialize_only_strategy_head"
    )
    assert migrated["initial_policy_state_sha256"] == saved["initial_policy_state_sha256"]
    assert validate_training_run_manifest_compatibility(migrated, current) is None


def test_v9_training_run_manifest_migrates_only_one_excess_gold_policy_column():
    saved = _manifest()
    current = copy.deepcopy(saved)
    saved["policy"].update({
        "semantic_encoder_input_dim": 3304,
        "input_dimensions": {"policy_encoder": {"semantic_encoder_input_dim": 3304}},
        "state_dict_schema": [
            {"name": "semantic_encoder.0.weight", "shape": [256, 3304], "dtype": "torch.float32"},
            {"name": "fusion.0.weight", "shape": [64, 256], "dtype": "torch.float32"},
        ],
        "state_dict_schema_sha256": "old-schema",
    })
    current["policy"] = copy.deepcopy(saved["policy"])
    current["policy"]["semantic_encoder_input_dim"] = 3305
    current["policy"]["input_dimensions"]["policy_encoder"]["semantic_encoder_input_dim"] = 3305
    current["policy"]["state_dict_schema"][0]["shape"] = [256, 3305]
    current["policy"]["state_dict_schema_sha256"] = "new-schema"
    lineage = {
        "contract": {
            "components": {"semantic_state": "same", "reward": "same"},
            "policy_architecture": {"recurrent": "gru-cell-v1", "hidden_size": 64},
            "compatibility": {"optimizer_restore_requires_exact_lineage": True},
        },
        "sha256": "lineage",
    }
    saved["contracts"]["semantic_state"] = {
        "contract": {"contract_id": "tft.ppo.semantic-native-state.v9", "version": 9},
        "sha256": "semantic",
    }
    current["contracts"]["semantic_state"] = copy.deepcopy(saved["contracts"]["semantic_state"])
    saved["contracts"]["checkpoint_lineage"] = copy.deepcopy(lineage)
    current["contracts"]["checkpoint_lineage"] = copy.deepcopy(lineage)
    _rehash(saved)
    _rehash(current)

    migrated = migrate_training_run_manifest_excess_gold_feature(saved, current)
    assert migrated["checkpoint_migration"]["from_semantic_contract"] == (
        "tft.ppo.semantic-native-state.v9"
    )
    assert migrated["checkpoint_migration"]["policy_migration"] == (
        "preserve_existing_columns_append_one_zero_initialized_gold_excess_feature"
    )
    assert validate_training_run_manifest_compatibility(migrated, current) is None

    invalid = copy.deepcopy(current)
    invalid["policy"]["semantic_encoder_input_dim"] = 3306
    invalid["policy"]["input_dimensions"]["policy_encoder"]["semantic_encoder_input_dim"] = 3306
    invalid["policy"]["state_dict_schema"][0]["shape"] = [256, 3306]
    _rehash(invalid)
    with pytest.raises(ValueError, match="exactly one column"):
        migrate_training_run_manifest_excess_gold_feature(saved, invalid)
