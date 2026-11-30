import pytest
import torch

from semantic_observation import SEMANTIC_NUMERIC_DIM, SEMANTIC_STATE_CONTRACT_ID
from economy_finetuning.scenario_generator import (
    SCENARIOS,
    scenario_catalog,
    scenario_match_matrix,
)


def _semantic_batch(rows=8):
    numeric = torch.zeros((rows, SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
    numeric[:, 0] = 0.55
    numeric[:, 5] = 0.20
    numeric[:, 6] = 0.60
    numeric[:, 8] = 0.30
    numeric[:, 9] = 0.10
    numeric[:, 15] = 3.0 / 7.0
    numeric[:, 16] = 21.0 / 50.0
    return {"contract_id": SEMANTIC_STATE_CONTRACT_ID, "numeric": numeric}


def _scenario_ids(matches, player):
    return {
        SCENARIOS[index].scenario_id
        for index in range(len(SCENARIOS))
        if bool(matches[index, player])
    }


def test_catalog_matches_the_current_focused_curriculum():
    expected = (
        "critical_hp_high_gold",
        "late_game_high_gold_underleveled",
        "econ_gold_reserve",
        "econ_surplus_strong_board",
        "stabilize_weak_board",
        "fast8_strong_board",
        "all_in_emergency",
        "slowroll_winstreak",
    )
    assert tuple(item.scenario_id for item in SCENARIOS) == expected
    catalog = scenario_catalog()
    assert tuple(item["scenario_id"] for item in catalog) == expected
    assert all(item["trainable"] for item in catalog)
    assert all("strategies" not in item and "reward_mode" not in item for item in catalog)


def test_scenario_matrix_matches_critical_hp_and_gold_from_native_features():
    semantic = _semantic_batch()
    semantic["numeric"][3, 0] = 0.20
    semantic["numeric"][3, 5] = 0.45
    features, matches = scenario_match_matrix(semantic)
    assert features.shape == (8, 7)
    assert "critical_hp_high_gold" in _scenario_ids(matches, 3)


def test_scenario_matrix_uses_factual_winstreak_and_level_window():
    semantic = _semantic_batch()
    semantic["numeric"][2, 8] = 0.20
    _, matches = scenario_match_matrix(semantic)
    assert "slowroll_winstreak" in _scenario_ids(matches, 2)

    semantic["numeric"][2, 8] = 0.10
    _, matches = scenario_match_matrix(semantic)
    assert "slowroll_winstreak" not in _scenario_ids(matches, 2)


def test_econ_gold_reserve_matches_native_gold_feature():
    semantic = _semantic_batch()
    _, matches = scenario_match_matrix(semantic)
    assert "econ_gold_reserve" in _scenario_ids(matches, 0)


def test_scenario_matrix_rejects_wrong_contract_and_nonfinite_features():
    semantic = _semantic_batch()
    semantic["contract_id"] = "tft.ppo.semantic-native-state.v7"
    with pytest.raises(ValueError, match="semantic-state v8 contract"):
        scenario_match_matrix(semantic)

    semantic = _semantic_batch()
    semantic["numeric"][2, 5] = float("nan")
    with pytest.raises(ValueError, match="non-finite"):
        scenario_match_matrix(semantic)
