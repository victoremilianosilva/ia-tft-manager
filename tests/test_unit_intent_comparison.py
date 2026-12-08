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
