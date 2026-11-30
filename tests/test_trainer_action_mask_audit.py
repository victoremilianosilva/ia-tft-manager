import numpy as np
import torch

from action_contract import MASK_SHAPES
from engine_contracts import ActionType
from trainer import Trainer


def test_action_mask_audit_is_vectorized_and_preserves_action_legality_counts():
    trainer = Trainer.__new__(Trainer)
    trainer.device = torch.device("cpu")

    masks = {
        name: torch.zeros((8, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    actions = torch.zeros((8, Trainer.ACTION_DIM), dtype=torch.long)

    cases = (
        (0, ActionType.BUY, (1, 2), ("shop_mask", (2,))),
        (1, ActionType.SELL, (2, 3), ("bench_source_mask", (3,))),
        (2, ActionType.MOVE_BENCH, (2, 5), ("bench_move_source_mask", (2,))),
        (3, ActionType.MOVE_BOARD, (4, 7), ("board_source_mask", (4,))),
        (4, ActionType.EQUIP_FROM_INVENTORY, (1, 12), ("item_inventory_mask", (1,))),
        (5, ActionType.CRAFT_AND_EQUIP, (2, 3, 12), ("item_component_first_mask", (2,))),
        (6, ActionType.PASS, (), None),
    )
    for row, action_type, parameters, primary_mask in cases:
        actions[row, 0] = int(action_type)
        masks["type_mask"][row, int(action_type)] = True
        if action_type == ActionType.BUY:
            actions[row, 1] = parameters[1]
        elif action_type == ActionType.SELL:
            actions[row, 2] = parameters[1]
        elif action_type == ActionType.MOVE_BENCH:
            actions[row, 2], actions[row, 3] = parameters
            masks["bench_to_board_target_masks"][row, parameters[0], parameters[1]] = True
        elif action_type == ActionType.MOVE_BOARD:
            actions[row, 4], actions[row, 5] = parameters
            masks["board_move_target_masks"][row, parameters[0], parameters[1]] = True
        elif action_type == ActionType.EQUIP_FROM_INVENTORY:
            actions[row, 1], actions[row, 2] = parameters
            masks["item_target_mask"][row, parameters[1]] = True
        elif action_type == ActionType.CRAFT_AND_EQUIP:
            actions[row, 1], actions[row, 2], actions[row, 3] = parameters
            masks["item_component_pair_masks"][row, parameters[0], parameters[1]] = True
            masks["item_target_mask"][row, parameters[2]] = True
        if primary_mask is not None:
            name, indices = primary_mask
            masks[name][(row, *indices)] = True

    actions[7, 0] = 99
    result = trainer._audit_selected_action_masks(actions, masks)

    assert result == {
        "actions_checked": 8,
        "type_invalid": 1,
        "conditional_invalid": 0,
        "selected_invalid": 1,
    }

    masks["bench_source_mask"][1, 3] = False
    masks["board_move_target_masks"][3, 4, 7] = False
    masks["item_target_mask"][4, 12] = False
    masks["item_component_pair_masks"][5, 2, 3] = False
    result = trainer._audit_selected_action_masks(actions, masks)

    assert result == {
        "actions_checked": 8,
        "type_invalid": 1,
        "conditional_invalid": 4,
        "selected_invalid": 5,
    }


def test_flatten_vector_preserves_native_bool_dones_as_a_zero_copy_view():
    trainer = Trainer.__new__(Trainer)
    trainer.num_envs = 2
    trainer.num_agents = 16

    native_dones = np.zeros((2, 8), dtype=np.bool_)
    native_dones[1, 3] = True
    flattened = trainer._flatten_native_agent_vector(
        native_dones, "player_dones", dtype=np.bool_
    )

    assert flattened.dtype == np.bool_
    assert flattened.shape == (16,)
    assert flattened[11]
    assert np.shares_memory(flattened, native_dones)


def test_native_agent_vector_rejects_dtype_conversion_and_noncontiguous_carriers():
    trainer = Trainer.__new__(Trainer)
    trainer.num_envs = 2
    trainer.num_agents = 16

    with np.testing.assert_raises(TypeError):
        trainer._flatten_native_agent_vector(
            np.zeros((2, 8), dtype=np.int64),
            "rewards",
            dtype=np.float32,
        )

    noncontiguous = np.zeros((2, 16), dtype=np.float32)[:, ::2]
    assert noncontiguous.shape == (2, 8)
    assert not noncontiguous.flags.c_contiguous
    with np.testing.assert_raises(ValueError):
        trainer._flatten_native_agent_vector(
            noncontiguous,
            "rewards",
            dtype=np.float32,
        )
