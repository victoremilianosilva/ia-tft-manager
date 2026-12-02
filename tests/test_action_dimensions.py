import pytest
import torch

from policy import TFTPolicy
from trainer import Trainer
from scripts.evaluate_composition_ablation import ACTION_DIMS as ABLATION_ACTION_DIMS
from semantic_fixtures import semantic_policy_state


def test_action_dimensions_match_the_environment_contract():
    assert Trainer.ACTION_DIMS == [9, 5, 9, 28, 28, 28]
    assert Trainer.ACTION_DIM == len(Trainer.ACTION_DIMS)


def test_ablation_evaluator_uses_nine_action_types_including_items():
    assert ABLATION_ACTION_DIMS == Trainer.ACTION_DIMS


def test_policy_heads_match_native_action_dimensions():
    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
    )

    assert policy.type_head.out_features == 9
    assert policy.shop_head[-1].out_features == 1
    assert policy.shop_head[0].in_features == 32 + 9 + policy.candidate_feature_dim
    assert policy.sell_head[-1].out_features == 1
    assert policy.sell_head[0].in_features == 32 + 9 + policy.candidate_feature_dim
    assert policy.bench_head.out_features == 9
    assert policy.bench_to_board_head.out_features == 28
    assert policy.board_source_head.out_features == 28
    assert policy.board_move_target_head.out_features == 28


def test_policy_rejects_invalid_action_dimensions():
    invalid_dimensions = [
        [7, 5, 9, 28, 28],
        [7, 5, 9, 28, 28, 27],
        [7, 5, 9, 28, 28, 28, 1],
    ]

    for dimensions in invalid_dimensions:
        with pytest.raises(ValueError):
            TFTPolicy(obs_dim=1, action_dims=dimensions, hidden_size=32)


def test_policy_rejects_legacy_flat_observation_contract():
    with pytest.raises(ValueError, match="one-scalar carrier"):
        TFTPolicy(obs_dim=162, action_dims=Trainer.ACTION_DIMS, hidden_size=32)


def test_policy_encodes_native_semantic_state_v8():
    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)
    observations = torch.zeros(8, 1, dtype=torch.float32)
    semantic_state = semantic_policy_state(8)

    encoded = policy.encode(observations, semantic_state=semantic_state)

    assert encoded.shape == (8, 32)
    assert torch.isfinite(encoded).all()
