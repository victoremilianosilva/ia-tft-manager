"""Synthetic semantic-state fixtures shared by policy and rollout tests.

Production PPO obtains these views directly from NativeDecisionBatch.
"""
import torch

from semantic_observation import (
    SEMANTIC_ANVIL_OPTION_FEATURES,
    SEMANTIC_ANVIL_OPTIONS,
    SEMANTIC_ENTITY_FEATURES,
    SEMANTIC_ENTITY_OFFSET,
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_GLOBAL_FEATURES,
    SEMANTIC_ITEM_COMPONENT_FEATURES,
    SEMANTIC_ITEM_OFFSET,
    SEMANTIC_ITEM_SEMANTIC_FEATURES,
    SEMANTIC_ITEM_TARGETS,
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_TRAIT_SLOTS,
    SEMANTIC_TRAIT_VOCAB_SIZE,
    SEMANTIC_STATE_CONTRACT_ID,
)


def semantic_item_views(numeric, trait_ids=None):
    """Build policy-shaped tensor views for synthetic unit-test inputs only."""
    if not isinstance(numeric, torch.Tensor):
        raise TypeError("semantic numeric input must be a torch tensor")
    if numeric.ndim != 2 or numeric.shape[-1] != SEMANTIC_NUMERIC_DIM:
        raise ValueError("semantic numeric input has an incompatible v8 shape")

    batch = numeric.shape[0]
    offset = SEMANTIC_ITEM_OFFSET
    components = numeric[:, offset:offset + SEMANTIC_ITEM_COMPONENT_FEATURES]
    offset += SEMANTIC_ITEM_COMPONENT_FEATURES
    inventory = numeric[:, offset:offset + 9 * SEMANTIC_ITEM_SEMANTIC_FEATURES].reshape(
        batch, 9, SEMANTIC_ITEM_SEMANTIC_FEATURES
    )
    offset += 9 * SEMANTIC_ITEM_SEMANTIC_FEATURES
    recipes = numeric[:, offset:offset + 100 * SEMANTIC_ITEM_SEMANTIC_FEATURES].reshape(
        batch, 100, SEMANTIC_ITEM_SEMANTIC_FEATURES
    )
    offset += 100 * SEMANTIC_ITEM_SEMANTIC_FEATURES
    inventory_fit = numeric[:, offset:offset + 9 * SEMANTIC_ITEM_TARGETS].reshape(
        batch, 9, SEMANTIC_ITEM_TARGETS
    )
    offset += 9 * SEMANTIC_ITEM_TARGETS
    recipe_fit = numeric[:, offset:offset + 100 * SEMANTIC_ITEM_TARGETS].reshape(
        batch, 100, SEMANTIC_ITEM_TARGETS
    )
    offset += 100 * SEMANTIC_ITEM_TARGETS
    anvil_state = numeric[:, offset:offset + 3]
    offset += 3
    anvil_options = numeric[:, offset:].reshape(
        batch, SEMANTIC_ANVIL_OPTIONS, SEMANTIC_ANVIL_OPTION_FEATURES
    )
    entity_numeric = numeric[:, SEMANTIC_ENTITY_OFFSET:SEMANTIC_ITEM_OFFSET].reshape(
        batch, SEMANTIC_ENTITY_SLOTS, SEMANTIC_ENTITY_FEATURES
    )
    if trait_ids is None:
        trait_ids = (
            entity_numeric[:, :, 29:29 + SEMANTIC_TRAIT_SLOTS]
            * SEMANTIC_TRAIT_VOCAB_SIZE
        ).round().long()
    return {
        "trait_ids": trait_ids,
        "components": components,
        "inventory": inventory,
        "recipes": recipes,
        "inventory_target_fit": inventory_fit,
        "recipe_target_fit": recipe_fit,
        "anvil_pending": anvil_state[:, 0] > 0.5,
        "anvil_component": anvil_state[:, 1] > 0.5,
        "anvil_completed_item": anvil_state[:, 2] > 0.5,
        "anvil_kind_features": anvil_state[:, 1:3],
        "anvil_options": anvil_options,
    }


def semantic_policy_state(batch_size, device="cpu"):
    """Create the complete policy-facing v8 tensors for native-path unit tests."""
    numeric = torch.zeros(
        (batch_size, SEMANTIC_NUMERIC_DIM),
        dtype=torch.float32,
        device=device,
    )
    champion_ids = torch.zeros(
        (batch_size, SEMANTIC_ENTITY_SLOTS),
        dtype=torch.long,
        device=device,
    )
    return {
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "numeric": numeric,
        "champion_ids": champion_ids,
        "items": semantic_item_views(numeric),
    }
