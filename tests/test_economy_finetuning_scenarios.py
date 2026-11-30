import numpy as np
import torch

from economy_finetuning.scenario_generator import (
    decode_semantic_observation,
    decode_semantic_observations,
)
from semantic_observation import SEMANTIC_NUMERIC_DIM


def test_scenario_decoder_transfers_only_v8_global_prefix_for_whole_batch():
    numeric = np.zeros((8, SEMANTIC_NUMERIC_DIM), dtype=np.float32)
    numeric[:, 0] = np.linspace(0.1, 0.8, 8)
    numeric[:, 5] = 0.25
    numeric[:, 6] = 0.6
    numeric[:, 8] = 0.3
    numeric[:, 9] = 0.2
    numeric[:, 15] = 0.5
    numeric[:, 16] = 0.4
    semantic_state = {
        "numeric": torch.as_tensor(numeric),
        "identities": [{"player_id": player_id} for player_id in range(8)],
        "contract_id": "tft.ppo.semantic-native-state.v8",
        "contract_hash": "1" * 64,
    }

    states = decode_semantic_observations(semantic_state)

    assert len(states) == 8
    assert states[0]["hp"] == 10.0
    assert states[0]["gold"] == 50.0
    assert states[0]["level"] == 6.0
    assert states[0]["stage"] == 4
    assert states[0]["round_number"] == 20.0
    assert states[0]["win_streak"] == 3.0
    assert states[0]["loss_streak"] == 2.0
    assert states[7]["player_id"] == 7
    assert decode_semantic_observation(semantic_state, player_id=3) == states[3]
