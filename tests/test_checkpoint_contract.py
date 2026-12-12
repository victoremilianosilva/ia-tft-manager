import copy
import hashlib
import json

import pytest
import torch

from checkpoint_contract import (
    CHECKPOINT_LINEAGE_ID,
    build_checkpoint_lineage_contract,
    build_native_ppo_input_contract,
    validate_native_ppo_input_contract,
    validate_native_ppo_input_warm_start_migration,
    validate_checkpoint_lineage_contract,
    validate_checkpoint_lineage_warm_start_migration,
    validate_checkpoint_lineage_strategy_head_migration,
    validate_checkpoint_lineage_excess_gold_feature_migration,
    _canonical_hash,
    validate_checkpoint_lineage_integrity,
    build_training_resume_contract,
    validate_training_resume_contract,
    capture_training_rng_state,
    restore_training_rng_state,
    optimizer_learning_rates_for_restore,
)


def _inputs():
    policy = {
        "actor.weight": torch.zeros((4, 3), dtype=torch.float32),
        "critic.weight": torch.zeros((1, 4), dtype=torch.float32),
    }
    return (
        policy,
        {"manifest_version": 1, "action_contract": {"id": "action-v1"}},
        {"manifest_version": 1, "contract": {"id": "critic-mask-v1"}},
        {"manifest_version": 1, "contract": {"id": "semantic-state-v1"}},
        {"contract_id": "reward-v1", "version": 1, "sha256": "a" * 64},
    )


def test_checkpoint_lineage_binds_all_component_contracts_and_policy_shape():
    inputs = _inputs()
    manifest = build_checkpoint_lineage_contract(*inputs)

    assert manifest["contract"]["contract_id"] == CHECKPOINT_LINEAGE_ID
    assert manifest["contract"]["components"]["reward_contract"] == inputs[-1]
    validate_checkpoint_lineage_contract(manifest, *inputs)


def test_checkpoint_lineage_v3_binds_recurrent_architecture_and_transport():
    inputs = _inputs()
    manifest = build_checkpoint_lineage_contract(*inputs)

    assert manifest["manifest_version"] == 3
    assert manifest["contract"]["version"] == 3
    assert manifest["contract"]["policy_architecture"]["recurrent"] == "gru-cell-v1"
    assert manifest["contract"]["policy_architecture"]["sequence_replay"] == "ordered-chunk-bptt-v1"
    assert manifest["contract"]["components"]["native_ppo_input_contract"] == build_native_ppo_input_contract()
    validate_native_ppo_input_contract(manifest["contract"]["components"]["native_ppo_input_contract"])
    validate_checkpoint_lineage_contract(manifest, *inputs)


def test_checkpoint_lineage_rejects_obsolete_v1_transport_manifest():
    inputs = _inputs()
    obsolete = build_checkpoint_lineage_contract(*inputs)
    obsolete["manifest_version"] = 1
    obsolete["contract"]["version"] = 1
    obsolete["contract"]["contract_id"] = "tft.ppo-checkpoint-lineage.v1"
    obsolete["contract"]["components"].pop("native_ppo_input_contract")
    obsolete["sha256"] = hashlib.sha256(
        json.dumps(
            obsolete["contract"],
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
        ).encode("utf-8")
    ).hexdigest()

    with pytest.raises(ValueError, match="manifest version is unsupported"):
        validate_checkpoint_lineage_integrity(obsolete)


def test_native_ppo_transport_contract_rejects_semantic_or_version_drift():
    contract = build_native_ppo_input_contract()
    validate_native_ppo_input_contract(contract)
    changed = copy.deepcopy(contract)
    changed["contract"]["version"] = 3
    with pytest.raises(ValueError, match="transport contract is incompatible"):
        validate_native_ppo_input_contract(changed)


def test_checkpoint_lineage_rejects_component_substitution():
    inputs = _inputs()
    manifest = build_checkpoint_lineage_contract(*inputs)
    changed = copy.deepcopy(manifest)
    changed["contract"]["components"]["reward_contract"]["sha256"] = "b" * 64

    with pytest.raises(ValueError, match="hash is invalid|linhagem incompatível"):
        validate_checkpoint_lineage_contract(changed, *inputs)


def test_checkpoint_lineage_rejects_policy_shape_change_even_when_components_match():
    inputs = _inputs()
    manifest = build_checkpoint_lineage_contract(*inputs)
    changed_policy = dict(inputs[0])
    changed_policy["actor.weight"] = torch.zeros((5, 3), dtype=torch.float32)

    with pytest.raises(ValueError, match="lineage incompatível"):
        validate_checkpoint_lineage_contract(manifest, changed_policy, *inputs[1:])


def test_checkpoint_lineage_rejects_retired_flat_global_mlp_weights():
    inputs = _inputs()
    retired_policy = dict(inputs[0])
    retired_policy["global_mlp.0.weight"] = torch.zeros((256, 128), dtype=torch.float32)
    retired_policy["global_mlp.0.bias"] = torch.zeros((256,), dtype=torch.float32)
    retired_policy["global_mlp.2.weight"] = torch.zeros((256, 256), dtype=torch.float32)
    retired_policy["global_mlp.2.bias"] = torch.zeros((256,), dtype=torch.float32)
    obsolete_manifest = build_checkpoint_lineage_contract(
        retired_policy, *inputs[1:]
    )

    with pytest.raises(ValueError, match="lineage incompatível"):
        validate_checkpoint_lineage_contract(obsolete_manifest, *inputs)


def test_checkpoint_lineage_rejects_missing_or_malformed_manifest():
    inputs = _inputs()
    with pytest.raises(TypeError, match="mapping"):
        validate_checkpoint_lineage_contract(None, *inputs)


def test_trainer_checkpoint_payload_uses_one_exact_contract_snapshot():
    from types import SimpleNamespace
    from trainer import Trainer

    policy_state = {"policy.weight": torch.zeros((2, 3), dtype=torch.float32)}
    semantic_contract = {"contract": {"contract_id": "semantic-v9"}, "sha256": "a" * 64}
    trainer = Trainer.__new__(Trainer)
    trainer.policy = SimpleNamespace(state_dict=lambda: policy_state)
    trainer.optimizer = SimpleNamespace(state_dict=lambda: {"optimizer": "state"})
    trainer.scheduler = SimpleNamespace(state_dict=lambda: {"scheduler": "state"})
    trainer.config = SimpleNamespace(to_dict=lambda: {"seed": 123})
    trainer.semantic_state_contract = semantic_contract
    trainer.training_run_manifest = {"identity_sha256": "b" * 64}
    from temporal_reward import TemporalAttributionLedger
    trainer.temporal_attribution_ledger = TemporalAttributionLedger()

    payload = trainer._build_checkpoint_payload(41)

    assert payload["policy"] is policy_state
    assert payload["update"] == 41
    assert payload["semantic_state_contract"] is semantic_contract
    assert payload["native_ppo_input_contract"] == build_native_ppo_input_contract()
    assert payload["rng_state"]["contract_id"] == "tft.ppo-rng-state"
    assert payload["rng_state"]["version"] == 1
    validate_checkpoint_lineage_contract(
        payload["checkpoint_contract"],
        policy_state,
        payload["action_mask_contract"],
        payload["critic_mask_input_contract"],
        semantic_contract,
        payload["reward_contract"],
        payload["native_ppo_input_contract"],
    )


def test_trainer_persists_lineage_for_periodic_and_final_checkpoints():
    from pathlib import Path

    source = (
        Path(__file__).resolve().parents[1] / "trainer.py"
    ).read_text(encoding="utf-8")
    assert source.count("def _build_checkpoint_payload(") == 1
    # The payload is built once inside _save_checkpoint; periodic and final
    # checkpoint paths both delegate to that shared persistence boundary.
    assert source.count("self._build_checkpoint_payload(") == 1
    assert source.count("self._save_checkpoint(") == 2
    assert source.count(
        '"checkpoint_contract": build_checkpoint_lineage_contract('
    ) == 1
    assert source.count('"training_run_manifest": self.training_run_manifest') == 1
    assert "TFT_ALLOW_UNVERSIONED_CHECKPOINT_LINEAGE" not in source
    assert 'migrate_policy_state_dict(checkpoint["policy"], self.policy.state_dict())' in source
    assert 'migrate_optimizer_state_dict(checkpoint["optimizer"], self.policy)' in source
    # Only the reviewed semantic v8 -> v9 migration may continue a run; all
    # other training identity changes remain strict and are rejected.
    assert "validate_training_run_manifest_compatibility(" in source
    assert "migrate_training_run_manifest_semantic_v8_to_v9(" in source
    assert "self.start_update = 1" in source
    assert "validate_checkpoint_lineage_contract(" in source
    assert '"native_ppo_input_contract": native_input_contract' in source



def test_training_resume_contract_binds_gae_and_optimizer_semantics():
    config = {
        "learning_rate": 0.0003, "adam_eps": 1e-5, "gamma": 0.99,
        "gae_lambda": 0.95, "rollout_steps": 128, "batch_size": 64,
        "ppo_epochs": 4, "checkpoint_path": "first.pt", "total_updates": 200,
    }
    manifest = build_training_resume_contract(config)
    assert validate_training_resume_contract(manifest, {
        **config, "checkpoint_path": "second.pt", "total_updates": 500
    })
    assert not validate_training_resume_contract(manifest, {**config, "gae_lambda": 0.90})
    assert not validate_training_resume_contract(manifest, {**config, "learning_rate": 0.0001})


def test_training_resume_contract_rejects_tampered_manifest():
    manifest = build_training_resume_contract({"gamma": 0.99, "gae_lambda": 0.95})
    tampered = copy.deepcopy(manifest)
    tampered["contract"]["training_config"]["gamma"] = 0.5
    with pytest.raises(ValueError, match="Hash"):
        validate_training_resume_contract(tampered, {"gamma": 0.99, "gae_lambda": 0.95})


def test_trainer_persists_and_requires_training_resume_contract():
    from pathlib import Path
    source = (Path(__file__).resolve().parents[1] / "trainer.py").read_text(encoding="utf-8")
    assert source.count("def _build_checkpoint_payload(") == 1
    assert source.count('"training_resume_contract": build_training_resume_contract(') == 1
    assert "TFT_ALLOW_TRAINING_CONFIG_WARM_START" not in source
    assert "TFT_WARM_START_OUTPUT_CHECKPOINT" not in source
    assert '"warm_start_source":' not in source
    assert "validate_training_resume_contract(" in source
    assert source.count("def _build_checkpoint_payload(") == 1
    assert source.count('"training_resume_contract": build_training_resume_contract(') == 1



def test_semantic_v8_checkpoint_uses_only_the_explicit_v9_warm_start_path():
    from pathlib import Path

    source = (
        Path(__file__).resolve().parents[1] / "trainer.py"
    ).read_text(encoding="utf-8")
    assert "TFT_ALLOW_SEMANTIC_STATE_WARM_START" not in source
    assert "TFT_WARM_START_OUTPUT_CHECKPOINT" not in source
    assert "validate_semantic_state_checkpoint_contract(" in source
    assert "validate_semantic_state_warm_start_migration(" in source
    assert "validate_checkpoint_lineage_warm_start_migration(" in source
    assert "migrate_training_run_manifest_semantic_v8_to_v9(" in source
    assert '"semantic_state_contract"' in source
    assert 'migrate_policy_state_dict(checkpoint["policy"], self.policy.state_dict())' in source
    assert "Checkpoint não pertence à linhagem PPO nativa" in source



def test_checkpoint_lineage_integrity_rejects_tampering_before_runtime_comparison():
    inputs = _inputs()
    manifest = build_checkpoint_lineage_contract(*inputs)
    validate_checkpoint_lineage_integrity(manifest)
    tampered = copy.deepcopy(manifest)
    tampered["contract"]["components"]["semantic_state_contract"]["contract_id"] = "old-owner-v1"
    with pytest.raises(ValueError, match="hash is invalid"):
        validate_checkpoint_lineage_integrity(tampered)


def test_training_rng_state_round_trip_restores_python_numpy_and_torch_streams():
    import random
    import numpy as np
    random.seed(19)
    np.random.seed(19)
    torch.manual_seed(19)
    state = capture_training_rng_state()
    expected = (random.random(), float(np.random.random()), torch.rand(4))
    random.random()
    np.random.random()
    torch.rand(7)
    restore_training_rng_state(state)
    actual = (random.random(), float(np.random.random()), torch.rand(4))
    assert actual[0] == expected[0]
    assert actual[1] == expected[1]
    assert torch.equal(actual[2], expected[2])


def test_training_rng_state_rejects_incomplete_state():
    with pytest.raises(ValueError, match='incompatible'):
        restore_training_rng_state({'contract_id': 'wrong', 'version': 1})


def test_optimizer_scheduler_restore_preserves_checkpoint_learning_rates():
    optimizer_state = {'param_groups': [{'lr': 0.00005}, {'lr': 0.0001}]}
    scheduler_state = {'_last_lr': [0.00005, 0.0001]}
    assert optimizer_learning_rates_for_restore(optimizer_state, scheduler_state) == [0.00005, 0.0001]


def test_optimizer_scheduler_restore_rejects_divergent_learning_rates():
    optimizer_state = {'param_groups': [{'lr': 0.0003}]}
    scheduler_state = {'_last_lr': [0.00005]}
    with pytest.raises(ValueError, match='diverge'):
        optimizer_learning_rates_for_restore(optimizer_state, scheduler_state)


def test_training_resume_contract_declares_rng_and_environment_boundary_semantics():
    manifest = build_training_resume_contract({'seed': 42, 'gamma': 0.99})
    contract = manifest['contract']
    assert contract['version'] == 4
    assert contract['rng_state']['contract_id'] == 'tft.ppo-rng-state'
    assert contract['environment_resume']['mode'] == 'fresh_native_lobby_reset_at_update_boundary'
    assert contract['environment_resume']['mid_episode_engine_state'] == 'not_serialized'
    assert contract['temporal_attribution_ledger']['version'] == 2
    assert contract['temporal_attribution_ledger']['resume'] == 'discard_pending_sources_because_native_engine_state_is_not_serialized'



def test_checkpoint_lineage_accepts_only_explicit_semantic_v8_to_v9_input_expansion():
    saved_policy = {
        "semantic_encoder.0.weight": torch.arange(12, dtype=torch.float32).reshape(3, 4),
        "actor.weight": torch.zeros((2, 3), dtype=torch.float32),
    }
    current_policy = {
        "semantic_encoder.0.weight": torch.zeros((3, 7), dtype=torch.float32),
        "actor.weight": torch.zeros((2, 3), dtype=torch.float32),
        "strategy_head.weight": torch.zeros((5, 517), dtype=torch.float32),
        "strategy_head.bias": torch.zeros((5,), dtype=torch.float32),
    }
    action_mask = {"manifest_version": 1, "action_contract": {"id": "action-v1"}}
    critic_mask = {"manifest_version": 1, "contract": {"id": "critic-mask-v1"}}
    reward = {"contract_id": "reward-v1", "version": 1, "sha256": "a" * 64}
    saved_semantic = {
        "manifest_version": 1,
        "contract": {
            "contract_id": "tft.ppo.semantic-native-state.v8",
            "version": 8,
        },
        "sha256": "old-semantic",
    }
    current_semantic = {
        "manifest_version": 1,
        "contract": {
            "contract_id": "tft.ppo.semantic-native-state.v9",
            "version": 9,
        },
        "sha256": "new-semantic",
    }
    saved_native = copy.deepcopy(build_native_ppo_input_contract())
    saved_native["contract"]["semantic_state_contract"] = (
        "tft.ppo.semantic-native-state.v8"
    )
    saved_native["contract"]["cold_audit_context"] = (
        "tft.native-state-snapshot.v7.cold-api"
    )
    saved_native["sha256"] = _canonical_hash(saved_native["contract"])
    validate_native_ppo_input_warm_start_migration(saved_native)

    lineage = build_checkpoint_lineage_contract(
        saved_policy, action_mask, critic_mask, saved_semantic, reward, saved_native
    )
    # Model the actual pre-strategic-head v3 checkpoint lineage.
    lineage["contract"]["policy_architecture"].pop("strategic_policy")
    lineage["sha256"] = _canonical_hash(lineage["contract"])
    validate_checkpoint_lineage_warm_start_migration(
        lineage,
        saved_policy,
        current_policy,
        action_mask,
        critic_mask,
        saved_semantic,
        current_semantic,
        reward,
        saved_native,
    )

    incompatible_policy = copy.deepcopy(current_policy)
    incompatible_policy["semantic_encoder.0.weight"] = torch.zeros((3, 8))
    with pytest.raises(ValueError, match="unapproved semantic migration shape"):
        validate_checkpoint_lineage_warm_start_migration(
            lineage,
            saved_policy,
            incompatible_policy,
            action_mask,
            critic_mask,
            saved_semantic,
            current_semantic,
            reward,
            saved_native,
        )



def test_action_only_checkpoint_lineage_allows_only_the_new_strategic_head():
    inputs = _inputs()
    saved_policy = inputs[0]
    current_policy = {
        **saved_policy,
        "strategy_head.weight": torch.zeros((5, 517), dtype=torch.float32),
        "strategy_head.bias": torch.zeros((5,), dtype=torch.float32),
    }
    native_contract = build_native_ppo_input_contract()
    manifest = build_checkpoint_lineage_contract(
        saved_policy, *inputs[1:], native_contract
    )
    # Model the pre-strategy-head action-only checkpoint lineage.
    manifest["contract"]["policy_architecture"].pop("strategic_policy")
    manifest["sha256"] = _canonical_hash(manifest["contract"])
    validate_checkpoint_lineage_strategy_head_migration(
        manifest,
        saved_policy,
        current_policy,
        inputs[1],
        inputs[2],
        inputs[3],
        inputs[4],
        native_contract,
    )

    incompatible = dict(current_policy)
    incompatible["unexpected.weight"] = torch.zeros((1,), dtype=torch.float32)
    with pytest.raises(ValueError, match="Only the two new strategy_head"):
        validate_checkpoint_lineage_strategy_head_migration(
            manifest,
            saved_policy,
            incompatible,
            inputs[1],
            inputs[2],
            inputs[3],
            inputs[4],
            native_contract,
        )


def test_checkpoint_lineage_approves_only_one_excess_gold_encoder_column():
    action, critic, semantic, reward = (
        _inputs()[1], _inputs()[2],
        {"contract": {"contract_id": "tft.ppo.semantic-native-state.v9", "version": 9}},
        _inputs()[4],
    )
    saved_policy = {"semantic_encoder.0.weight": torch.zeros((256, 900))}
    current_policy = {"semantic_encoder.0.weight": torch.zeros((256, 901))}
    manifest = build_checkpoint_lineage_contract(
        saved_policy, action, critic, semantic, reward, build_native_ppo_input_contract()
    )
    validate_checkpoint_lineage_excess_gold_feature_migration(
        manifest, saved_policy, current_policy, action, critic, semantic, reward,
        build_native_ppo_input_contract(),
    )

    incompatible_policy = {"semantic_encoder.0.weight": torch.zeros((256, 902))}
    with pytest.raises(ValueError, match="unapproved excess-gold migration shape"):
        validate_checkpoint_lineage_excess_gold_feature_migration(
            manifest, saved_policy, incompatible_policy, action, critic, semantic, reward,
            build_native_ppo_input_contract(),
        )
