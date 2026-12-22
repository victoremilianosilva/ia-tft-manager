"""Independent comparison between PPO's chosen unit action and planner intent labels.

The PPO side is decoded only from its sampled action and the native pre-action state.
Evaluator intent values are read exclusively for comparison; they never supervise or
alter the policy decision in this module.
"""
from collections.abc import Mapping

import torch

from engine_contracts import ActionType
from semantic_observation import (
    SEMANTIC_ENTITY_OFFSET,
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_ENTITY_FEATURES,
    SEMANTIC_NUMERIC_DIM,
)

KEEP = 0
SEEK = 1
UPGRADE = 2
REPLACE = 3
HOLD = 4
SELL_CANDIDATE = 5
UNKNOWN = 6

# Semantic entity feature offsets within each 45-value slot.
_OCCUPIED = 0
_EVALUATOR_INTENT = 40
# Action contract: [type, shop_slot, bench_slot, board_target, board_source, board_move_target].
_BUY = int(ActionType.BUY)
_MOVE_BENCH = int(ActionType.MOVE_BENCH)
_MOVE_BOARD = int(ActionType.MOVE_BOARD)
_SELL = int(ActionType.SELL)
_PASS = int(ActionType.PASS)
_EQUIP_FROM_INVENTORY = int(ActionType.EQUIP_FROM_INVENTORY)
_CRAFT_AND_EQUIP = int(ActionType.CRAFT_AND_EQUIP)
_INTENT_NAMES = ("keep", "seek", "upgrade", "replace", "hold", "sell_candidate", "unknown")


def compare_ppo_action_intents(actions, semantic_state):
    """Decode action-grounded PPO intents and compare only evidence-backed units.

    The PPO label is an immediate action intent, not a copy of the planner's
    strategic classification. Units untouched by the sampled action remain UNKNOWN
    and are excluded from agreement metrics.
    """
    if not isinstance(actions, torch.Tensor) or actions.ndim != 2 or actions.shape[1] != 6:
        raise ValueError("PPO actions must be a [batch, 6] tensor")
    if actions.dtype != torch.long:
        raise TypeError("PPO actions must use torch.long")
    if not isinstance(semantic_state, Mapping):
        raise TypeError("semantic_state must be a mapping")
    numeric = semantic_state.get("numeric")
    champion_ids = semantic_state.get("champion_ids")
    batch = actions.shape[0]
    if not isinstance(numeric, torch.Tensor) or tuple(numeric.shape) != (batch, SEMANTIC_NUMERIC_DIM):
        raise ValueError("semantic numeric tensor is missing or misaligned")
    if not isinstance(champion_ids, torch.Tensor) or tuple(champion_ids.shape) != (batch, SEMANTIC_ENTITY_SLOTS):
        raise ValueError("semantic champion IDs are missing or misaligned")
    if actions.device != numeric.device or champion_ids.device != numeric.device:
        raise ValueError("actions and semantic state must share a device")

    entities = numeric[:, SEMANTIC_ENTITY_OFFSET:SEMANTIC_ENTITY_OFFSET + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ENTITY_FEATURES].reshape(
        batch, SEMANTIC_ENTITY_SLOTS, SEMANTIC_ENTITY_FEATURES
    )
    predicted = torch.full(
        (batch, SEMANTIC_ENTITY_SLOTS), UNKNOWN, dtype=torch.long, device=actions.device
    )
    occupied = entities[:, :, _OCCUPIED] > 0.5

    # BUY: a duplicate purchase is an upgrade intent for that champion; otherwise
    # the shop offer is a seek intent. The evaluator label is not consulted here.
    buy_rows = torch.where(actions[:, 0] == _BUY)[0]
    if buy_rows.numel():
        shop_indices = 37 + actions[buy_rows, 1]
        bought_ids = champion_ids[buy_rows, shop_indices]
        owned_ids = champion_ids[buy_rows, :37]
        owned_matches = (owned_ids == bought_ids.unsqueeze(1)) & (bought_ids.unsqueeze(1) > 0)
        upgradeable_matches = owned_matches & (entities[buy_rows, :37, 1] < 1.0)
        has_owned_copy = owned_matches.any(dim=1)
        has_upgradeable_copy = upgradeable_matches.any(dim=1)
        shop_labels = torch.where(
            has_upgradeable_copy,
            torch.full_like(bought_ids, UPGRADE),
            torch.where(
                has_owned_copy,
                torch.full_like(bought_ids, UNKNOWN),
                torch.full_like(bought_ids, SEEK),
            ),
        )
        valid_shop = (bought_ids > 0) & occupied[buy_rows, shop_indices]
        predicted[buy_rows, shop_indices] = torch.where(
            valid_shop, shop_labels, torch.full_like(shop_labels, UNKNOWN)
        )
        if upgradeable_matches.any():
            predicted[buy_rows, :37] = torch.where(
                upgradeable_matches,
                torch.full_like(owned_ids, UPGRADE),
                predicted[buy_rows, :37],
            )

    # SELL: the selected bench unit is the PPO's sell candidate.
    sell_rows = torch.where(actions[:, 0] == _SELL)[0]
    if sell_rows.numel():
        slots = 28 + actions[sell_rows, 2]
        valid = occupied[sell_rows, slots]
        predicted[sell_rows, slots] = torch.where(
            valid,
            torch.full_like(slots, SELL_CANDIDATE),
            torch.full_like(slots, UNKNOWN),
        )

    # MOVE_BENCH: incoming unit is kept/deployed; an occupied destination is replaced.
    move_bench_rows = torch.where(actions[:, 0] == _MOVE_BENCH)[0]
    if move_bench_rows.numel():
        source_slots = 28 + actions[move_bench_rows, 2]
        target_slots = actions[move_bench_rows, 3]
        source_ids = champion_ids[move_bench_rows, source_slots]
        target_ids = champion_ids[move_bench_rows, target_slots]
        source_valid = occupied[move_bench_rows, source_slots] & (source_ids > 0)
        target_valid = occupied[move_bench_rows, target_slots]
        same_champion = (source_ids > 0) & (source_ids == target_ids) & target_valid
        source_star = entities[move_bench_rows, source_slots, 1]
        target_star = entities[move_bench_rows, target_slots, 1]
        can_upgrade = same_champion & (source_star < 1.0) & torch.isclose(
            source_star, target_star, rtol=0.0, atol=1e-6
        )
        source_labels = torch.where(
            can_upgrade,
            torch.full_like(source_slots, UPGRADE),
            torch.where(same_champion, torch.full_like(source_slots, UNKNOWN), torch.full_like(source_slots, KEEP)),
        )
        target_labels = torch.where(
            can_upgrade,
            torch.full_like(target_slots, UPGRADE),
            torch.where(same_champion, torch.full_like(target_slots, UNKNOWN), torch.full_like(target_slots, REPLACE)),
        )
        predicted[move_bench_rows, source_slots] = torch.where(
            source_valid, source_labels, torch.full_like(source_slots, UNKNOWN)
        )
        predicted[move_bench_rows, target_slots] = torch.where(
            target_valid, target_labels, torch.full_like(target_slots, UNKNOWN)
        )

    # MOVE_BOARD: both units stay on board during a positional swap; same-champion merges upgrade.
    move_board_rows = torch.where(actions[:, 0] == _MOVE_BOARD)[0]
    if move_board_rows.numel():
        source_slots = actions[move_board_rows, 4]
        target_slots = actions[move_board_rows, 5]
        source_ids = champion_ids[move_board_rows, source_slots]
        target_ids = champion_ids[move_board_rows, target_slots]
        source_valid = occupied[move_board_rows, source_slots] & (source_ids > 0)
        target_valid = occupied[move_board_rows, target_slots]
        same_champion = (source_ids > 0) & (source_ids == target_ids) & target_valid
        source_star = entities[move_board_rows, source_slots, 1]
        target_star = entities[move_board_rows, target_slots, 1]
        can_upgrade = same_champion & (source_star < 1.0) & torch.isclose(
            source_star, target_star, rtol=0.0, atol=1e-6
        )
        source_labels = torch.where(
            can_upgrade,
            torch.full_like(source_slots, UPGRADE),
            torch.where(same_champion, torch.full_like(source_slots, UNKNOWN), torch.full_like(source_slots, KEEP)),
        )
        target_labels = torch.where(
            can_upgrade,
            torch.full_like(target_slots, UPGRADE),
            torch.where(same_champion, torch.full_like(target_slots, UNKNOWN), torch.full_like(target_slots, KEEP)),
        )
        predicted[move_board_rows, source_slots] = torch.where(
            source_valid, source_labels, torch.full_like(source_slots, UNKNOWN)
        )
        predicted[move_board_rows, target_slots] = torch.where(
            target_valid, target_labels, torch.full_like(target_slots, UNKNOWN)
        )

    # PASS is an explicit no-op: all currently owned units are held for this decision.
    pass_rows = torch.where(actions[:, 0] == _PASS)[0]
    if pass_rows.numel():
        owned_occupied = occupied[pass_rows, :37]
        predicted[pass_rows, :37] = torch.where(
            owned_occupied,
            torch.full_like(predicted[pass_rows, :37], HOLD),
            torch.full_like(predicted[pass_rows, :37], UNKNOWN),
        )

    # Item assignment is a keep/equip intent for the addressed owned unit.
    equip_rows = torch.where(actions[:, 0] == _EQUIP_FROM_INVENTORY)[0]
    if equip_rows.numel():
        target_slots = actions[equip_rows, 2]  # EQUIP_FROM_INVENTORY stores item_target in bench_slot.
        target_valid = (target_slots < 37) & occupied[equip_rows, target_slots]
        predicted[equip_rows, target_slots] = torch.where(
            target_valid,
            torch.full_like(target_slots, KEEP),
            torch.full_like(target_slots, UNKNOWN),
        )
    craft_rows = torch.where(actions[:, 0] == _CRAFT_AND_EQUIP)[0]
    if craft_rows.numel():
        target_slots = actions[craft_rows, 3]  # CRAFT_AND_EQUIP stores item_target in board_target.
        target_valid = (target_slots < 37) & occupied[craft_rows, target_slots]
        predicted[craft_rows, target_slots] = torch.where(
            target_valid,
            torch.full_like(target_slots, KEEP),
            torch.full_like(target_slots, UNKNOWN),
        )

    planner_valid = numeric[:, 25] > 0.5  # planner_outputs_valid in semantic-state v8.
    evaluator = torch.round(entities[:, :, _EVALUATOR_INTENT] * 6.0).long()
    evaluator_valid = (
        planner_valid.unsqueeze(1)
        & occupied
        & (champion_ids > 0)
        & (evaluator >= KEEP)
        & (evaluator <= SELL_CANDIDATE)
    )
    comparison_mask = evaluator_valid & (predicted >= KEEP) & (predicted <= SELL_CANDIDATE)
    compared = comparison_mask.sum()
    matches = ((predicted == evaluator) & comparison_mask).sum()
    flat_pairs = evaluator[comparison_mask] * 6 + predicted[comparison_mask]
    confusion = torch.bincount(flat_pairs, minlength=36).reshape(6, 6)
    predicted_counts = torch.bincount(predicted[occupied], minlength=7)
    compared_indices = torch.nonzero(comparison_mask, as_tuple=False)
    comparison_rows = []
    if compared_indices.numel():
        batch_indices = compared_indices[:, 0]
        entity_slots = compared_indices[:, 1]
        row_values = torch.stack((
            batch_indices,
            entity_slots,
            champion_ids[batch_indices, entity_slots],
            predicted[batch_indices, entity_slots],
            evaluator[batch_indices, entity_slots],
            (predicted[batch_indices, entity_slots] == evaluator[batch_indices, entity_slots]).long(),
        ), dim=1).detach().cpu().tolist()
        for batch_index, entity_slot, champion_id, ppo_code, evaluator_code, matched in row_values:
            area = "board" if entity_slot < 28 else "bench" if entity_slot < 37 else "shop"
            comparison_rows.append({
                "batch_index": batch_index,
                "entity_slot": entity_slot,
                "entity_area": area,
                "champion_id": champion_id,
                "ppo_intent": _INTENT_NAMES[ppo_code],
                "evaluator_intent": _INTENT_NAMES[evaluator_code],
                "match": bool(matched),
            })
    return {
        "predicted_intents": predicted,
        "evaluator_intents": evaluator,
        "comparison_mask": comparison_mask,
        "predicted_intent_counts": predicted_counts,
        "comparison_rows": comparison_rows,
        "evaluator_labeled_count": evaluator_valid.sum(),
        "compared_count": compared,
        "match_count": matches,
        "confusion_matrix": confusion,
    }
