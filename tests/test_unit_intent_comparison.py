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
    assert result["evaluator_labeled_count"].item() == 1
    assert result["compared_count"].item() == 1
    assert result["match_count"].item() == 1
    assert result["comparison_rows"] == [{
        "batch_index": 0,
        "entity_slot": 37,
        "entity_area": "shop",
        "champion_id": 101,
        "ppo_intent": "seek",
        "evaluator_intent": "seek",
        "match": True,
    }]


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
    actions = torch.tensor([[1, 0, 0, 0, 0, 0]], dtype=torch.long)  # REROLL does not select a unit.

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
    assert result["evaluator_labeled_count"].item() == 0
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


def test_policy_warm_start_preserves_function_when_projecting_scalar_intents():
    from policy import migrate_policy_state_dict
    from semantic_observation import (
        SEMANTIC_ENTITY_SLOTS,
        SEMANTIC_ENTITY_FEATURES,
        SEMANTIC_GLOBAL_FEATURES,
        SEMANTIC_V8_GLOBAL_FEATURES,
        SEMANTIC_V8_ITEM_OFFSET,
        SEMANTIC_INTENT_CLASSES,
        SEMANTIC_INTENT_FEATURE_INDEX,
        SEMANTIC_ITEM_OFFSET,
        SEMANTIC_ID_EMBED_DIM,
        SEMANTIC_TRAIT_EMBED_DIM,
    )

    embedding_dim = SEMANTIC_ENTITY_SLOTS * (SEMANTIC_ID_EMBED_DIM + SEMANTIC_TRAIT_EMBED_DIM)
    old_input_dim = SEMANTIC_V8_ITEM_OFFSET + embedding_dim
    new_numeric_dim = SEMANTIC_ITEM_OFFSET - SEMANTIC_ENTITY_SLOTS
    new_input_dim = new_numeric_dim + embedding_dim + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES + 1
    old_weight = torch.arange(3 * old_input_dim, dtype=torch.float32).reshape(3, old_input_dim)
    saved = {
        "semantic_encoder.0.weight": old_weight,
        "semantic_encoder.0.bias": torch.ones(3),
    }
    current = {
        "semantic_encoder.0.weight": torch.full((3, new_input_dim), 9.0),
        "semantic_encoder.0.bias": torch.zeros(3),
    }

    migrated = migrate_policy_state_dict(saved, current)
    old_intent_indices = [
        SEMANTIC_V8_GLOBAL_FEATURES + slot * SEMANTIC_ENTITY_FEATURES + SEMANTIC_INTENT_FEATURE_INDEX
        for slot in range(SEMANTIC_ENTITY_SLOTS)
    ]
    assert torch.equal(
        migrated["semantic_encoder.0.weight"][:, :SEMANTIC_V8_GLOBAL_FEATURES],
        old_weight[:, :SEMANTIC_V8_GLOBAL_FEATURES],
    )
    assert torch.count_nonzero(migrated["semantic_encoder.0.weight"][:, 70:72]) == 0
    assert torch.equal(
        migrated["semantic_encoder.0.weight"][:, 72],
        old_weight[:, SEMANTIC_V8_GLOBAL_FEATURES],
    )
    assert torch.equal(
        migrated["semantic_encoder.0.weight"][:, new_numeric_dim:new_numeric_dim + embedding_dim],
        old_weight[:, SEMANTIC_V8_ITEM_OFFSET:],
    )
    categorical_offset = new_numeric_dim + embedding_dim
    for slot, old_index in enumerate(old_intent_indices):
        for intent_code in range(SEMANTIC_INTENT_CLASSES):
            expected = old_weight[:, old_index] * (intent_code / 6.0)
            actual = migrated["semantic_encoder.0.weight"][:, categorical_offset + slot * SEMANTIC_INTENT_CLASSES + intent_code]
            assert torch.equal(actual, expected)
    assert torch.equal(migrated["semantic_encoder.0.bias"], saved["semantic_encoder.0.bias"])


def test_adam_moments_are_projected_without_resetting_existing_history():
    from torch import nn
    from policy import migrate_optimizer_state_dict
    from semantic_observation import (
        SEMANTIC_ENTITY_SLOTS,
        SEMANTIC_ENTITY_FEATURES,
        SEMANTIC_GLOBAL_FEATURES,
        SEMANTIC_V8_GLOBAL_FEATURES,
        SEMANTIC_V8_ITEM_OFFSET,
        SEMANTIC_INTENT_CLASSES,
        SEMANTIC_INTENT_FEATURE_INDEX,
        SEMANTIC_ITEM_OFFSET,
        SEMANTIC_ID_EMBED_DIM,
        SEMANTIC_TRAIT_EMBED_DIM,
    )

    embedding_dim = SEMANTIC_ENTITY_SLOTS * (SEMANTIC_ID_EMBED_DIM + SEMANTIC_TRAIT_EMBED_DIM)
    old_input_dim = SEMANTIC_V8_ITEM_OFFSET + embedding_dim
    new_numeric_dim = SEMANTIC_ITEM_OFFSET - SEMANTIC_ENTITY_SLOTS
    new_input_dim = new_numeric_dim + embedding_dim + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES + 1

    class _Policy(nn.Module):
        def __init__(self):
            super().__init__()
            self.semantic_encoder = nn.Sequential(nn.Linear(new_input_dim, 3))

    policy = _Policy()
    old_moment = torch.full((3, old_input_dim), 0.25)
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
    expanded_avg = migrated["state"][0]["exp_avg"]
    expanded_sq = migrated["state"][0]["exp_avg_sq"]
    intent_indices = [
        SEMANTIC_V8_GLOBAL_FEATURES + slot * SEMANTIC_ENTITY_FEATURES + SEMANTIC_INTENT_FEATURE_INDEX
        for slot in range(SEMANTIC_ENTITY_SLOTS)
    ]
    assert tuple(expanded_avg.shape) == tuple(policy.semantic_encoder[0].weight.shape)
    assert torch.count_nonzero(expanded_avg[:, 70:72]) == 0
    assert torch.all(expanded_avg[:, 72] == 0.25)
    assert torch.equal(
        expanded_avg[:, new_numeric_dim:new_numeric_dim + embedding_dim],
        old_moment[:, SEMANTIC_V8_ITEM_OFFSET:],
    )
    categorical_offset = new_numeric_dim + embedding_dim
    for slot, old_index in enumerate(intent_indices):
        for intent_code in range(SEMANTIC_INTENT_CLASSES):
            scale = intent_code / 6.0
            assert torch.equal(
                expanded_avg[:, categorical_offset + slot * SEMANTIC_INTENT_CLASSES + intent_code],
                old_moment[:, old_index] * scale,
            )
            assert torch.equal(
                expanded_sq[:, categorical_offset + slot * SEMANTIC_INTENT_CLASSES + intent_code],
                old_moment[:, old_index] * (scale ** 2),
            )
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
        "cpp/include/lobby/SemanticProjectionV9.hpp",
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
    new_input_dim = (
        old_input_dim - SEMANTIC_ENTITY_SLOTS
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES
        + 1
    )

    assert policy.semantic_encoder[0].in_features == new_input_dim
    categorical_offset = old_input_dim - SEMANTIC_ENTITY_SLOTS
    assert torch.count_nonzero(
        policy.semantic_encoder[0].weight[:, categorical_offset:]
    ).item() == 0


def test_buying_duplicate_of_max_star_unit_is_not_mislabeled_as_upgrade():
    state, entities, ids = _state()
    _set_unit(entities, ids, 0, 17, KEEP)
    _set_unit(entities, ids, 37, 17, KEEP)
    entities[0, 0, 1] = 1.0  # 3-star: no further upgrade is possible.
    actions = torch.tensor([[0, 0, 0, 0, 0, 0]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 0].item() == UNKNOWN
    assert result["predicted_intents"][0, 37].item() == UNKNOWN
    assert result["compared_count"].item() == 0


def test_moving_duplicate_onto_same_champion_is_upgrade_not_replacement():
    state, entities, ids = _state()
    _set_unit(entities, ids, 28, 71, UPGRADE)
    _set_unit(entities, ids, 3, 71, UPGRADE)
    entities[0, 28, 1] = 1.0 / 3.0
    entities[0, 3, 1] = 1.0 / 3.0
    actions = torch.tensor([[3, 0, 0, 3, 0, 0]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 28].item() == UPGRADE
    assert result["predicted_intents"][0, 3].item() == UPGRADE
    assert result["match_count"].item() == 2


def test_same_champion_with_different_star_tiers_is_not_a_merge_intent():
    state, entities, ids = _state()
    _set_unit(entities, ids, 28, 72, UPGRADE)
    _set_unit(entities, ids, 3, 72, UPGRADE)
    entities[0, 28, 1] = 1.0 / 3.0
    entities[0, 3, 1] = 2.0 / 3.0
    bench_action = torch.tensor([[3, 0, 0, 3, 0, 0]], dtype=torch.long)

    bench_result = compare_ppo_action_intents(bench_action, state)

    assert bench_result["predicted_intents"][0, 28].item() == UNKNOWN
    assert bench_result["predicted_intents"][0, 3].item() == UNKNOWN

    state, entities, ids = _state()
    _set_unit(entities, ids, 0, 73, UPGRADE)
    _set_unit(entities, ids, 1, 73, UPGRADE)
    entities[0, 0, 1] = 1.0 / 3.0
    entities[0, 1, 1] = 2.0 / 3.0
    board_action = torch.tensor([[4, 0, 0, 0, 0, 1]], dtype=torch.long)

    board_result = compare_ppo_action_intents(board_action, state)

    assert board_result["predicted_intents"][0, 0].item() == UNKNOWN
    assert board_result["predicted_intents"][0, 1].item() == UNKNOWN


def test_board_to_board_positioning_keeps_both_units():
    state, entities, ids = _state()
    _set_unit(entities, ids, 0, 81, KEEP)
    _set_unit(entities, ids, 1, 82, KEEP)
    actions = torch.tensor([[4, 0, 0, 0, 0, 1]], dtype=torch.long)

    result = compare_ppo_action_intents(actions, state)

    assert result["predicted_intents"][0, 0].item() == KEEP
    assert result["predicted_intents"][0, 1].item() == KEEP
    assert result["match_count"].item() == 2
