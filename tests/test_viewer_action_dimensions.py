import pytest
import torch

from policy import ACTION_DIMS, TFTPolicy
from viewer.session import ACTION_NAMES


def test_policy_exposes_only_the_current_native_action_dimensions():
    assert ACTION_DIMS == [9, 5, 9, 28, 28, 28]


def test_policy_rejects_obsolete_seven_action_architecture():
    with pytest.raises(ValueError, match="Dimensões de ação inválidas"):
        TFTPolicy(
            obs_dim=1,
            action_dims=[7, 5, 9, 28, 28, 28],
            hidden_size=64,
            require_semantic_state=True,
        )


def test_policy_state_loading_is_strict():
    policy = TFTPolicy(
        obs_dim=1,
        action_dims=ACTION_DIMS,
        hidden_size=64,
        require_semantic_state=True,
    )
    state = policy.state_dict()
    incomplete = dict(state)
    incomplete.pop(next(iter(incomplete)))
    with pytest.raises(RuntimeError):
        policy.load_state_dict(incomplete, strict=True)


def test_viewer_has_names_for_item_actions():
    assert ACTION_NAMES[7] == "EQUIP_FROM_INVENTORY"
    assert ACTION_NAMES[8] == "CRAFT_AND_EQUIP"
