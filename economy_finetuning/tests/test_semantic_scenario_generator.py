import pytest
import torch

from semantic_observation import SEMANTIC_NUMERIC_DIM, SEMANTIC_STATE_CONTRACT_ID
from economy_finetuning.scenario_generator import (
    SCENARIOS,
    scenario_catalog,
    scenario_match_matrix,
)


def _semantic_batch():
    numeric = torch.zeros((8, SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
    numeric[:, 0] = 0.55
    numeric[:, 5] = 0.20  # 40 gold
    numeric[:, 6] = 0.60  # level 6
    numeric[:, 8] = 0.30  # 3 win streak
    numeric[:, 9] = 0.10  # 1 loss streak
    numeric[:, 15] = 3.0 / 7.0
    numeric[:, 16] = 21.0 / 50.0
    return {
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "contract_hash": "1" * 64,
        "numeric": numeric,
    }


def test_finetuning_scenarios_match_authoritative_semantic_global_facts():
    features, matches = scenario_match_matrix(_semantic_batch())
    assert features[3].tolist() == pytest.approx([55.0, 40.0, 6.0, 3.0, 21.0, 3.0, 1.0])
    scenario_index = next(
        index for index, item in enumerate(SCENARIOS)
        if item.scenario_id == "econ_gold_reserve"
    )
    assert bool(matches[scenario_index, 3])


def test_scenario_catalog_contains_only_active_matching_fields():
    catalog = scenario_catalog()
    reserve_scenario = next(
        item for item in catalog if item["scenario_id"] == "econ_gold_reserve"
    )
    assert reserve_scenario["trainable"] is True
    assert "strategies" not in reserve_scenario
    assert "player_ids" not in reserve_scenario


def test_semantic_scenario_matcher_rejects_nonfinite_or_misaligned_rows():
    semantic = _semantic_batch()
    semantic["numeric"][2, 5] = float("nan")
    with pytest.raises(ValueError, match="non-finite"):
        scenario_match_matrix(semantic)

    semantic = _semantic_batch()
    semantic["numeric"] = torch.zeros((8, SEMANTIC_NUMERIC_DIM - 1))
    with pytest.raises(ValueError, match="numeric carrier"):
        scenario_match_matrix(semantic)


def test_semantic_scenario_matcher_uses_batch_rows_without_python_identity_rebuild():
    semantic = _semantic_batch()
    semantic["numeric"][7, 5] = 0.45
    _, matches = scenario_match_matrix(semantic)
    reserve_index = next(
        index for index, item in enumerate(SCENARIOS)
        if item.scenario_id == "econ_gold_reserve"
    )
    assert bool(matches[reserve_index, 0])
    assert not bool(matches[reserve_index, 7])
