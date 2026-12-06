from scripts.audit_viewer_match import markdown_report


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
