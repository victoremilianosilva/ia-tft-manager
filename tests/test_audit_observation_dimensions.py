import hashlib

import torch

import scripts.audit_viewer_match as audit_module
from scripts.audit_viewer_match import (
    markdown_report,
    _resolve_policy_input_dimensions_from_checkpoint,
)
from semantic_observation import build_policy_input_dimension_contract


def _report(metadata):
    return {
        "issues": [],
        "log_files": [],
        "players_seen": [],
        "entries_read": 0,
        "session_metadata": metadata,
        "notes": [],
    }


def test_markdown_report_distinguishes_neutral_carrier_from_semantic_features():
    metadata = {
        "policy_class": "TFTPolicy",
        "observation_dim": 1,
        "observation_carrier_dim": 1,
        "observation_carrier_shape": [8, 1],
        "checkpoint_observation_carrier_dim": 1,
        "policy_input_dimensions": {
            "observation_carrier": {
                "shape": ["agent", 1],
                "dimension": 1,
                "role": "neutral_scalar_carrier",
            },
            "semantic_state": {
                "contract_id": "tft.ppo.semantic-native-state.v8",
                "contract_version": 8,
                "numeric": {"shape": ["agent", 4628]},
                "champion_ids": {"shape": ["agent", 42]},
                "trait_ids": {"shape": ["agent", 42, 10]},
                "item_blocks": {
                    "components": ["agent", 10],
                    "inventory": ["agent", 9, 17],
                    "recipes": ["agent", 100, 17],
                    "inventory_target_fit": ["agent", 9, 37],
                    "recipe_target_fit": ["agent", 100, 37],
                    "anvil_state": ["agent", 3],
                    "anvil_options": ["agent", 9, 11],
                },
            },
            "policy_encoder": {"semantic_encoder_input_dim": 3304},
        },
        "policy_input_dimensions_source": "checkpoint_training_run_manifest",
    }

    markdown = markdown_report(_report(metadata))

    assert "Observation carrier: ['agent', 1]" in markdown
    assert "neutral_scalar_carrier" in markdown
    assert "numeric ['agent', 4628]" in markdown
    assert "champion_ids ['agent', 42]" in markdown
    assert "trait_ids ['agent', 42, 10]" in markdown
    assert "Semantic item blocks:" in markdown
    assert "'recipes': ['agent', 100, 17]" in markdown
    assert "Entrada do semantic encoder: 3304" in markdown
    assert "Observation dim:" not in markdown


def test_markdown_report_does_not_treat_legacy_observation_dim_as_total_input():
    markdown = markdown_report(_report({
        "policy_class": "TFTPolicy",
        "observation_dim": 1,
    }))

    assert "Dimensões PPO: não registradas no contrato explícito." in markdown
    assert "observation_dim=1" in markdown
    assert "não é interpretado como dimensão total de features" in markdown


def test_legacy_session_dimensions_are_recovered_only_from_sha_verified_checkpoint(tmp_path):
    policy_state = {
        "semantic_encoder.0.weight": torch.zeros((256, 3304), dtype=torch.float32),
    }
    semantic_contract = {
        "contract": {
            "contract_id": "tft.ppo.semantic-native-state.v8",
            "version": 8,
        },
        "sha256": "a" * 64,
    }
    dimensions = build_policy_input_dimension_contract(1, semantic_contract, 3304)
    checkpoint = tmp_path / "checkpoint.pt"
    torch.save({
        "policy": policy_state,
        "semantic_state_contract": semantic_contract,
        "training_run_manifest": {
            "policy": {
                "observation_carrier_dim": 1,
                "semantic_encoder_input_dim": 3304,
                "input_dimensions": dimensions,
            },
        },
    }, checkpoint)
    digest = hashlib.sha256(checkpoint.read_bytes()).hexdigest()

    resolved = _resolve_policy_input_dimensions_from_checkpoint({
        "checkpoint_path": str(checkpoint),
        "checkpoint_sha256": digest,
        "observation_dim": 1,
    })

    assert resolved["policy_input_dimensions_verified"] is True
    assert resolved["observation_carrier_dim"] == 1
    assert resolved["checkpoint_observation_carrier_dim"] == 1
    assert resolved["observation_carrier_dimension_status"] == "matched"
    assert resolved["policy_input_dimensions"]["semantic_state"]["numeric"]["shape"] == ["agent", 4628]
    assert resolved["policy_input_dimensions_source"] == "checkpoint_file_sha256_verified"


def test_legacy_session_checkpoint_sha_mismatch_does_not_recover_dimensions(tmp_path):
    checkpoint = tmp_path / "checkpoint.pt"
    torch.save({"not": "a checkpoint"}, checkpoint)

    resolved = _resolve_policy_input_dimensions_from_checkpoint({
        "checkpoint_path": str(checkpoint),
        "checkpoint_sha256": "0" * 64,
        "observation_dim": 1,
    })

    assert resolved == {"policy_input_dimensions_error": "checkpoint_sha256_mismatch"}


def test_legacy_session_without_observation_dimension_is_not_assumed(tmp_path):
    policy_state = {
        "semantic_encoder.0.weight": torch.zeros((256, 3304), dtype=torch.float32),
    }
    semantic_contract = {
        "contract": {
            "contract_id": "tft.ppo.semantic-native-state.v8",
            "version": 8,
        },
        "sha256": "a" * 64,
    }
    checkpoint = tmp_path / "checkpoint.pt"
    torch.save({
        "policy": policy_state,
        "semantic_state_contract": semantic_contract,
        "training_run_manifest": {"policy": {"observation_carrier_dim": 1}},
    }, checkpoint)

    resolved = _resolve_policy_input_dimensions_from_checkpoint({
        "checkpoint_path": str(checkpoint),
        "checkpoint_sha256": hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
    })

    assert resolved == {
        "policy_input_dimensions_error": "session_observation_dimension_missing"
    }


def test_checkpoint_resolver_handles_relocated_windows_session_path(tmp_path, monkeypatch):
    policy_state = {
        "semantic_encoder.0.weight": torch.zeros((256, 3304), dtype=torch.float32),
    }
    semantic_contract = {
        "contract": {
            "contract_id": "tft.ppo.semantic-native-state.v8",
            "version": 8,
        },
        "sha256": "a" * 64,
    }
    checkpoint = tmp_path / "native_ppo_checkpoint.pt"
    torch.save({
        "policy": policy_state,
        "semantic_state_contract": semantic_contract,
        "training_run_manifest": {"policy": {"observation_carrier_dim": 1}},
    }, checkpoint)
    monkeypatch.setattr(audit_module, "REPO_ROOT", tmp_path)

    resolved = _resolve_policy_input_dimensions_from_checkpoint({
        "checkpoint_path": r"C:\Users\Victor\old-clone\native_ppo_checkpoint.pt",
        "checkpoint_sha256": hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
        "observation_dim": 1,
    })

    assert resolved["policy_input_dimensions_verified"] is True
    assert resolved["policy_input_dimensions_source"] == "checkpoint_file_sha256_verified"
