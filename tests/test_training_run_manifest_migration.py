import copy

import pytest

from training_run_manifest import (
    _canonical_hash,
    migrate_training_run_manifest,
)


def _manifest(*, architecture_version, input_dim, revision, reward_id="reward-v1", dirty=False, tree_sha="tree-sha"):
    old_schema = [
        {"name": "semantic_encoder.0.bias", "shape": [2], "dtype": "torch.float32"},
        {"name": "semantic_encoder.0.weight", "shape": [2, input_dim], "dtype": "torch.float32"},
    ]
    policy = {
        "architecture_id": "tft.policy.native-semantic-ppo",
        "architecture_version": architecture_version,
        "implementation": "TFTPolicy",
        "recurrent_memory": {"cell": "gru-cell-v1", "hidden_size": 64},
        "observation_carrier_dim": 1,
        "semantic_encoder_input_dim": input_dim,
        "input_dimensions": {
            "contract_id": "policy-input-v1",
            "policy_encoder": {"semantic_encoder_input_dim": input_dim},
            "semantic_state": {"contract_version": 8},
        },
        "action_dimensions": [9, 5, 9, 28, 28, 28],
        "hidden_size": 64,
        "state_dict_schema": old_schema,
        "state_dict_schema_sha256": _canonical_hash(old_schema),
    }
    identity = {
        "manifest_id": "tft.ppo.native-training-run",
        "manifest_version": 1,
        "algorithm": "PPO",
        "seed": 123,
        "source": {
            "revision": revision,
            **({"tree_oid": tree_sha} if architecture_version >= 3 else {}),
            "working_tree_dirty": dirty,
            "tracked_diff_sha256": "dirty-diff" if dirty else "clean-diff",
        },
        "engine": {"module": "native_engine", "artifact_sha256": "engine-sha"},
        "catalogs": [{"catalog_id": "item_catalog", "sha256": "catalog-sha"}],
        "runtime_features": {"legacy_strategy_projection_disabled": True},
        "runtime": {"python": "3.12", "torch": "2.6", "numpy": "2.2"},
        "training_config": {"seed": 123, "learning_rate": 0.0003, "checkpoint_path": "first.pt", "total_updates": 200},
        "policy": policy,
        "contracts": {
            "semantic_state": {"contract_id": "semantic-v8"},
            "action_mask": {"contract_id": "action-mask-v1"},
            "critic_mask_input": {"contract_id": "critic-mask-v1"},
            "reward": {"contract_id": reward_id},
            "checkpoint_lineage": {"policy_input_dim": input_dim},
            "training_resume": {"contract_id": "resume-v1"},
        },
    }
    manifest = {
        **identity,
        "created_at": "2026-12-01T00:00:00+00:00",
        "identity_sha256": _canonical_hash(identity),
        "initial_policy_state_sha256": "initial-policy-sha",
    }
    manifest["manifest_sha256"] = _canonical_hash(manifest)
    return manifest


def _rehash(manifest):
    identity = {
        key: value
        for key, value in manifest.items()
        if key not in {"created_at", "identity_sha256", "initial_policy_state_sha256", "manifest_sha256", "checkpoint_migration"}
    }
    manifest["identity_sha256"] = _canonical_hash(identity)
    manifest["manifest_sha256"] = _canonical_hash(
        {key: value for key, value in manifest.items() if key != "manifest_sha256"}
    )
    return manifest


def _compatible_pair():
    old = _manifest(architecture_version=2, input_dim=100, revision="old-revision")
    new = _manifest(architecture_version=3, input_dim=352, revision="new-revision")
    new["contracts"]["checkpoint_lineage"] = {"policy_input_dim": 352}
    identity = {
        key: value
        for key, value in new.items()
        if key not in {"created_at", "identity_sha256", "initial_policy_state_sha256", "manifest_sha256"}
    }
    new["identity_sha256"] = _canonical_hash(identity)
    new["manifest_sha256"] = _canonical_hash({key: value for key, value in new.items() if key != "manifest_sha256"})
    return old, new


def test_training_manifest_allows_only_explicit_scalar_to_one_hot_migration():
    old, new = _compatible_pair()
    new["initial_policy_state_sha256"] = "resumed-policy-state-sha"
    _rehash(new)

    migrated, did_migrate = migrate_training_run_manifest(old, new)

    assert did_migrate is True
    assert migrated["identity_sha256"] == new["identity_sha256"]
    assert migrated["created_at"] == old["created_at"]
    assert migrated["checkpoint_migration"]["migration_id"] == "tft.policy.scalar-intent-to-one-hot.v1"
    assert migrated["checkpoint_migration"]["from_identity_sha256"] == old["identity_sha256"]
    assert migrated["initial_policy_state_sha256"] == old["initial_policy_state_sha256"]
    assert migrated["checkpoint_migration"]["resumed_policy_state_sha256"] == "resumed-policy-state-sha"
    assert migrated["manifest_sha256"] == _canonical_hash(
        {key: value for key, value in migrated.items() if key != "manifest_sha256"}
    )


def test_training_manifest_rejects_reward_engine_and_config_changes():
    old, new = _compatible_pair()
    changed_reward = copy.deepcopy(new)
    changed_reward["contracts"]["reward"] = {"contract_id": "reward-v2"}
    identity = {
        key: value
        for key, value in changed_reward.items()
        if key not in {"created_at", "identity_sha256", "initial_policy_state_sha256", "manifest_sha256"}
    }
    changed_reward["identity_sha256"] = _canonical_hash(identity)
    changed_reward["manifest_sha256"] = _canonical_hash(
        {key: value for key, value in changed_reward.items() if key != "manifest_sha256"}
    )
    with pytest.raises(ValueError, match="contract reward"):
        migrate_training_run_manifest(old, changed_reward)

    changed_engine = copy.deepcopy(new)
    changed_engine["engine"]["artifact_sha256"] = "different-engine"
    identity = {
        key: value
        for key, value in changed_engine.items()
        if key not in {"created_at", "identity_sha256", "initial_policy_state_sha256", "manifest_sha256"}
    }
    changed_engine["identity_sha256"] = _canonical_hash(identity)
    changed_engine["manifest_sha256"] = _canonical_hash(
        {key: value for key, value in changed_engine.items() if key != "manifest_sha256"}
    )
    with pytest.raises(ValueError, match="identity field engine"):
        migrate_training_run_manifest(old, changed_engine)

    changed_config = copy.deepcopy(new)
    changed_config["training_config"]["learning_rate"] = 0.001
    _rehash(changed_config)
    with pytest.raises(ValueError, match="Training configuration changed"):
        migrate_training_run_manifest(old, changed_config)


def test_training_manifest_rejects_unapproved_policy_or_source_changes():
    old, new = _compatible_pair()
    changed_policy = copy.deepcopy(new)
    changed_policy["policy"]["hidden_size"] = 128
    identity = {
        key: value
        for key, value in changed_policy.items()
        if key not in {"created_at", "identity_sha256", "initial_policy_state_sha256", "manifest_sha256"}
    }
    changed_policy["identity_sha256"] = _canonical_hash(identity)
    changed_policy["manifest_sha256"] = _canonical_hash(
        {key: value for key, value in changed_policy.items() if key != "manifest_sha256"}
    )
    with pytest.raises(ValueError, match="policy field hidden_size"):
        migrate_training_run_manifest(old, changed_policy)

    changed_source = copy.deepcopy(new)
    changed_source["source"]["working_tree_dirty"] = True
    changed_source["source"]["tracked_diff_sha256"] = "unreviewed-diff"
    identity = {
        key: value
        for key, value in changed_source.items()
        if key not in {"created_at", "identity_sha256", "initial_policy_state_sha256", "manifest_sha256"}
    }
    changed_source["identity_sha256"] = _canonical_hash(identity)
    changed_source["manifest_sha256"] = _canonical_hash(
        {key: value for key, value in changed_source.items() if key != "manifest_sha256"}
    )
    with pytest.raises(ValueError, match="Source working-tree state"):
        migrate_training_run_manifest(old, changed_source)


def test_training_manifest_integrity_is_checked_before_migration():
    old, new = _compatible_pair()
    tampered = copy.deepcopy(old)
    tampered["training_config"]["learning_rate"] = 0.001

    with pytest.raises(ValueError, match="identity hash is invalid"):
        migrate_training_run_manifest(tampered, new)


def test_training_manifest_allows_only_checkpoint_path_and_total_update_changes():
    old, new = _compatible_pair()
    new["training_config"]["checkpoint_path"] = "resumed.pt"
    new["training_config"]["total_updates"] = 500
    _rehash(new)

    migrated, did_migrate = migrate_training_run_manifest(old, new)

    assert did_migrate is True
    assert migrated["training_config"]["checkpoint_path"] == "resumed.pt"
    assert migrated["training_config"]["total_updates"] == 500



def test_training_manifest_allows_revision_change_only_for_identical_source_tree():
    saved = _manifest(architecture_version=3, input_dim=352, revision="pull-request-head")
    current = _manifest(architecture_version=3, input_dim=352, revision="merge-commit")

    migrated, did_migrate = migrate_training_run_manifest(saved, current)

    assert did_migrate is True
    assert migrated["checkpoint_migration"]["migration_id"] == "tft.training-run.same-source-tree-revision.v1"
    assert migrated["checkpoint_migration"]["from_source_revision"] == "pull-request-head"
    assert migrated["checkpoint_migration"]["to_source_revision"] == "merge-commit"


def test_training_manifest_rejects_source_revision_with_different_tree():
    saved = _manifest(architecture_version=3, input_dim=352, revision="pull-request-head")
    current = _manifest(
        architecture_version=3,
        input_dim=352,
        revision="merge-commit",
        tree_sha="different-tree",
    )

    with pytest.raises(ValueError, match="Source tree changed"):
        migrate_training_run_manifest(saved, current)
