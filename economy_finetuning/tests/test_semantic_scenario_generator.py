import pytest
import torch

from semantic_observation import SEMANTIC_NUMERIC_DIM

from economy_finetuning.scenario_generator import (
    SCENARIOS,
    decode_semantic_observations,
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
        "numeric": numeric,
        "identities": [{"player_id": player_id} for player_id in range(8)],
        "contract_id": "tft.ppo.semantic-native-state.v8",
        "contract_hash": "1" * 64,
    }


def test_finetuning_scenarios_decode_authoritative_semantic_global_facts():
    state = decode_semantic_observations(_semantic_batch())[3]

    assert state == pytest.approx({
        "hp": 55.0,
        "gold": 40.0,
        "level": 6.0,
        "stage": 3,
        "round_number": 21.0,
        "win_streak": 3.0,
        "loss_streak": 1.0,
        "player_id": 3,
    })
    assert "strategy" not in state


def test_scenario_catalog_contains_only_active_matching_fields():
    state = decode_semantic_observations(_semantic_batch())[0]
    reserve_scenario = next(item for item in SCENARIOS if item.scenario_id == "econ_gold_reserve")
    exported = reserve_scenario.to_dict()

    assert reserve_scenario.matches(state)
    assert "strategies" not in exported
    assert exported["player_ids"] == []


def test_semantic_scenario_decoder_rejects_nonfinite_or_misaligned_rows():
    semantic = _semantic_batch()
    semantic["numeric"][2, 5] = float("nan")
    with pytest.raises(ValueError, match="non-finite or non-numeric global features"):
        decode_semantic_observations(semantic)

    semantic = _semantic_batch()
    semantic["identities"][2]["player_id"] = 8
    with pytest.raises(ValueError, match="player identity is invalid"):
        decode_semantic_observations(semantic)


def test_semantic_scenario_decoder_uses_native_player_identity_not_batch_position():
    semantic = _semantic_batch()
    semantic["numeric"][7, 5] = 0.45
    semantic["identities"] = [
        {"player_id": index} for index in [7, 6, 5, 4, 3, 2, 1, 0]
    ]

    states = decode_semantic_observations(semantic)
    assert states[7]["player_id"] == 0
    assert states[7]["gold"] == pytest.approx(90.0)
