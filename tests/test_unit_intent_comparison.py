import pytest
import torch

from semantic_observation import (
    SEMANTIC_ENTITY_OFFSET,
    SEMANTIC_ENTITY_FEATURES,
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_NUMERIC_DIM,
)
from unit_intent_comparison import (
    KEEP,
    SEEK,
    UPGRADE,
    REPLACE,
    SELL_CANDIDATE,
    HOLD,
    UNKNOWN,
    compare_ppo_action_intents,
)


def _state(batch=1):
    numeric = torch.zeros((batch, SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
    entities = numeric[:, SEMANTIC_ENTITY_OFFSET:SEMANTIC_ENTITY_OFFSET + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ENTITY_FEATURES].view(
        batch, SEMANTIC_ENTITY_SLOTS, SEMANTIC_ENTITY_FEATURES
    )
    numeric[:, 25] = 1.0  # planner_outputs_valid
    champion_ids = torch.zeros((batch, SEMANTIC_ENTITY_SLOTS), dtype=torch.long)
    return {"numeric": numeric, "champion_ids": champion_ids}, entities, champion_ids


def _set_unit(entities, champion_ids, slot, champion_id, evaluator_intent):
    entities[0, slot, 0] = 1.0
    entities[0, slot, 40] = evaluator_intent / 6.0
    champion_ids[0, slot] = champion_id


def test_buy_missing_champion_is_seek_and_compares_independently():
    state, entities, ids = _state()
    _set_unit(entities, ids, 37, 101, SEEK)
    actions = torch.tensor([[0, 0, 0, 0, 0, 0]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 37].item() == SEEK
    assert result["compared_count"].item() == 1
    assert result["match_count"].item() == 1


def test_buy_duplicate_is_upgrade_for_owned_and_shop_instances():
    state, entities, ids = _state()
    _set_unit(entities, ids, 0, 17, UPGRADE)
    _set_unit(entities, ids, 37, 17, UPGRADE)
    actions = torch.tensor([[0, 0, 0, 0, 0, 0]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 0].item() == UPGRADE
    assert result["predicted_intents"][0, 37].item() == UPGRADE
    assert result["match_count"].item() == 2


def test_sell_labels_only_the_selected_bench_unit():
    state, entities, ids = _state()
    _set_unit(entities, ids, 28, 31, SELL_CANDIDATE)
    _set_unit(entities, ids, 29, 32, KEEP)
    actions = torch.tensor([[5, 0, 0, 0, 0, 0]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 28].item() == SELL_CANDIDATE
    assert result["predicted_intents"][0, 29].item() == UNKNOWN
    assert result["compared_count"].item() == 1


def test_move_bench_labels_incoming_and_displaced_units():
    state, entities, ids = _state()
    _set_unit(entities, ids, 28, 41, KEEP)
    _set_unit(entities, ids, 3, 42, REPLACE)
    actions = torch.tensor([[3, 0, 0, 3, 0, 0]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 28].item() == KEEP
    assert result["predicted_intents"][0, 3].item() == REPLACE
    assert result["match_count"].item() == 2


def test_unaffected_units_are_unknown_and_excluded_from_comparison():
    state, entities, ids = _state()
    _set_unit(entities, ids, 0, 51, KEEP)
    actions = torch.tensor([[6, 0, 0, 0, 0, 0]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 0].item() == UNKNOWN
    assert result["compared_count"].item() == 0
    assert result["confusion_matrix"].sum().item() == 0
    assert result["predicted_intent_counts"][UNKNOWN].item() == 1


def test_invalid_planner_snapshot_is_not_compared():
    state, entities, ids = _state()
    _set_unit(entities, ids, 37, 101, SEEK)
    state["numeric"][:, 25] = 0.0
    actions = torch.tensor([[0, 0, 0, 0, 0, 0]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 37].item() == SEEK
    assert result["compared_count"].item() == 0


def test_comparison_rejects_misaligned_action_batch():
    state, _, _ = _state()
    with pytest.raises(ValueError, match="actions must be a \[batch, 6\]"):
        compare_ppo_action_intents(torch.zeros((1, 5), dtype=torch.long), state)


def test_pass_labels_owned_units_as_hold():
    state, entities, ids = _state()
    _set_unit(entities, ids, 0, 61, HOLD)
    _set_unit(entities, ids, 28, 62, HOLD)
    actions = torch.tensor([[6, 0, 0, 0, 0, 0]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 0].item() == HOLD
    assert result["predicted_intents"][0, 28].item() == HOLD
    assert result["match_count"].item() == 2


def test_policy_warm_start_preserves_old_weights_and_zero_initializes_intent_columns():
    from policy import migrate_policy_state_dict
    from semantic_observation import SEMANTIC_ENTITY_SLOTS, SEMANTIC_INTENT_CLASSES

    old_weight = torch.arange(24, dtype=torch.float32).reshape(3, 8)
    saved = {
        "semantic_encoder.0.weight": old_weight,
        "semantic_encoder.0.bias": torch.ones(3),
    }
    current = {
        "semantic_encoder.0.weight": torch.full(
            (3, 8 + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES), 9.0
        ),
        "semantic_encoder.0.bias": torch.zeros(3),
    }

    migrated = migrate_policy_state_dict(saved, current)

    assert torch.equal(migrated["semantic_encoder.0.weight"][:, :8], old_weight)
    assert torch.count_nonzero(migrated["semantic_encoder.0.weight"][:, 8:]) == 0
    assert torch.equal(migrated["semantic_encoder.0.bias"], saved["semantic_encoder.0.bias"])


def test_adam_moments_are_expanded_without_resetting_existing_history():
    from torch import nn
    from policy import migrate_optimizer_state_dict
    from semantic_observation import SEMANTIC_ENTITY_SLOTS, SEMANTIC_INTENT_CLASSES

    class _Policy(nn.Module):
        def __init__(self):
            super().__init__()
            self.semantic_encoder = nn.Sequential(
                nn.Linear(8 + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES, 3)
            )

    policy = _Policy()
    old_moment = torch.full((3, 8), 0.25)
    optimizer_state = {
        "state": {
            0: {
                "step": torch.tensor(7.0),
                "exp_avg": old_moment.clone(),
                "exp_avg_sq": old_moment.clone(),
            },
            1: {"step": torch.tensor(7.0)},
        },
        "param_groups": [{"params": [0, 1], "lr": 0.0001}],
    }

    migrated = migrate_optimizer_state_dict(optimizer_state, policy)
    expanded = migrated["state"][0]["exp_avg"]

    assert tuple(expanded.shape) == tuple(policy.semantic_encoder[0].weight.shape)
    assert torch.equal(expanded[:, :8], old_moment)
    assert torch.count_nonzero(expanded[:, 8:]) == 0
    assert migrated["state"][0]["step"].item() == 7.0


def test_retired_global_strategy_labels_are_absent_from_active_ppo_path():
    import re
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    active_paths = (
        "semantic_observation.py",
        "policy.py",
        "trainer.py",
        "native_ppo_input.py",
        "cpp/src/lobby/TftEngine.cpp",
        "cpp/include/lobby/TftEngine.hpp",
        "cpp/include/lobby/SemanticProjectionV8.hpp",
        "cpp/bindings/tft_engine_bindings.cpp",
    )
    active_source = "\n".join(
        (root / path).read_text(encoding="utf-8") for path in active_paths
    )
    retired_labels = ("ECON", "STABILIZE", "FAST8", "SLOWROLL", "ALL_IN", "WINSTREAK")

    for label in retired_labels:
        assert re.search(rf"\b{re.escape(label)}\b", active_source) is None


def test_policy_appends_zero_initialized_categorical_intent_inputs():
    from action_contract import ACTION_DIMS
    from policy import TFTPolicy
    from semantic_observation import (
        SEMANTIC_ENTITY_SLOTS,
        SEMANTIC_INTENT_CLASSES,
        SEMANTIC_ITEM_OFFSET,
        SEMANTIC_ID_EMBED_DIM,
        SEMANTIC_TRAIT_EMBED_DIM,
    )

    policy = TFTPolicy(1, ACTION_DIMS, hidden_size=32)
    old_input_dim = (
        SEMANTIC_ITEM_OFFSET
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
    )

    assert policy.semantic_encoder[0].in_features == (
        old_input_dim + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES
    )
    assert torch.count_nonzero(
        policy.semantic_encoder[0].weight[:, old_input_dim:]
    ).item() == 0
