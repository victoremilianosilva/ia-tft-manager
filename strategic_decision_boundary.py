"""Evidence-driven strategic decision boundaries for hierarchical PPO.

The boundary detector never chooses a strategy. It only decides when the
strategic policy may be queried again, using changes in the agent's own native
semantic evidence. Small changes accumulate; sufficiently large changes trigger
an immediate re-evaluation. There is deliberately no minimum strategy duration.
"""
from __future__ import annotations

import math
import torch


STRATEGY_NOVELTY_THRESHOLD = 0.035
STRATEGY_URGENT_DELTA_THRESHOLD = 0.12
STRATEGY_NOISE_FLOOR = 0.002
STRATEGY_AGE_NORMALIZER = 128.0
STRATEGY_ACTIVE_ENTITY_SLOTS = 28 + 9  # board + bench; shop offers are not immediate boundaries
STRATEGY_BOUNDARY_NONE = 0
STRATEGY_BOUNDARY_INITIAL = 1
STRATEGY_BOUNDARY_ENTITY_CHANGE = 2
STRATEGY_BOUNDARY_URGENT_NUMERIC_CHANGE = 3
STRATEGY_BOUNDARY_ACCUMULATED_NOVELTY = 4
STRATEGY_BOUNDARY_PLAN_REVISION = 5
# semantic_observation.py v9 global feature order: gold/200 is index 5.
# Crossing 50 gold and each additional 10-gold surplus band reopen PPO
# strategic arbitration; neither event forces spending.
STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD = 6
STRATEGY_BOUNDARY_COMPOSITION_CANDIDATE_INVALIDATED = 7
STRATEGY_GOLD_FEATURE_INDEX = 5
STRATEGY_GOLD_NORMALIZER = 200
STRATEGY_GOLD_INVESTMENT_THRESHOLD = 50
STRATEGY_GOLD_REVIEW_BAND_SIZE = 10


def compute_strategy_decision_boundary(
    *,
    transition_valid: torch.Tensor,
    active_strategies: torch.Tensor,
    novelty_accumulator: torch.Tensor,
    current_numeric: torch.Tensor,
    previous_numeric: torch.Tensor,
    current_champion_ids: torch.Tensor,
    previous_champion_ids: torch.Tensor,
    current_trait_ids: torch.Tensor,
    previous_trait_ids: torch.Tensor,
    novelty_threshold: float = STRATEGY_NOVELTY_THRESHOLD,
    urgent_delta_threshold: float = STRATEGY_URGENT_DELTA_THRESHOLD,
    noise_floor: float = STRATEGY_NOISE_FLOOR,
):
    """Return boundary mask, novelty state, current novelty and reason codes.

    Reason codes are 0=none, 1=initial identity, 2=entity/trait change,
    3=urgent numeric change, 4=accumulated semantic novelty, 5=native plan
    revision and 6=crossing 50 gold or another 10-gold surplus band.
    """
    vectors = (
        transition_valid, active_strategies, novelty_accumulator,
    )
    if not isinstance(transition_valid, torch.Tensor) or transition_valid.dtype != torch.bool:
        raise TypeError("transition_valid must be a bool tensor")
    if not isinstance(active_strategies, torch.Tensor) or active_strategies.dtype != torch.long:
        raise TypeError("active_strategies must be an int64 tensor")
    if not isinstance(novelty_accumulator, torch.Tensor) or not novelty_accumulator.is_floating_point():
        raise TypeError("novelty_accumulator must be a floating tensor")
    batch = transition_valid.shape
    if transition_valid.ndim != 1 or any(tuple(value.shape) != tuple(batch) for value in vectors[1:]):
        raise ValueError("Strategic boundary vectors must be aligned [agents] tensors")
    if any(value.device != transition_valid.device for value in vectors[1:]):
        raise ValueError("Strategic boundary vectors must share a device")
    # NativePPOInputBatch/policy validate semantic finiteness once at the
    # policy boundary. Do not add another device-to-host synchronization here.
    if current_numeric.ndim != 2 or previous_numeric.shape != current_numeric.shape or current_numeric.shape[0] != batch[0]:
        raise ValueError("Strategic numeric evidence must be aligned [agents, features]")
    if current_champion_ids.shape != previous_champion_ids.shape or current_champion_ids.shape[0] != batch[0]:
        raise ValueError("Strategic champion identities must be aligned")
    if current_trait_ids.shape != previous_trait_ids.shape or current_trait_ids.shape[0] != batch[0]:
        raise ValueError("Strategic trait identities must be aligned")
    if not all(value.device == transition_valid.device for value in (
        current_numeric, previous_numeric, current_champion_ids, previous_champion_ids,
        current_trait_ids, previous_trait_ids,
    )):
        raise ValueError("Strategic evidence must share the boundary device")
    if novelty_threshold <= 0 or urgent_delta_threshold <= 0 or noise_floor < 0:
        raise ValueError("Strategic novelty thresholds must be positive and finite")

    numeric_delta = (current_numeric - previous_numeric).abs().mean(dim=-1)
    active_slots = min(STRATEGY_ACTIVE_ENTITY_SLOTS, current_champion_ids.shape[-1])
    champion_changed = (
        current_champion_ids[..., :active_slots] != previous_champion_ids[..., :active_slots]
    ).any(dim=-1)
    traits_changed = (
        current_trait_ids[..., :active_slots, :] != previous_trait_ids[..., :active_slots, :]
    ).any(dim=(-1, -2))
    entity_urgent = champion_changed | traits_changed
    numeric_urgent = numeric_delta >= urgent_delta_threshold
    # A 50-gold threshold crossing is economically material even though
    # normalized gold changes sit below the generic novelty deadband. Reopen
    # again at each additional 10-gold surplus band, in either direction, so
    # accumulated reserves are periodically reconsidered without forcing spend.
    gold_review_band_changed = torch.zeros_like(transition_valid)
    if current_numeric.shape[-1] > STRATEGY_GOLD_FEATURE_INDEX:
        current_gold = torch.round(
            current_numeric[:, STRATEGY_GOLD_FEATURE_INDEX] * STRATEGY_GOLD_NORMALIZER
        ).to(dtype=torch.long)
        previous_gold = torch.round(
            previous_numeric[:, STRATEGY_GOLD_FEATURE_INDEX] * STRATEGY_GOLD_NORMALIZER
        ).to(dtype=torch.long)
        current_surplus_band = torch.div(
            current_gold - STRATEGY_GOLD_INVESTMENT_THRESHOLD,
            STRATEGY_GOLD_REVIEW_BAND_SIZE,
            rounding_mode="floor",
        )
        previous_surplus_band = torch.div(
            previous_gold - STRATEGY_GOLD_INVESTMENT_THRESHOLD,
            STRATEGY_GOLD_REVIEW_BAND_SIZE,
            rounding_mode="floor",
        )
        current_surplus_band = torch.where(
            current_gold >= STRATEGY_GOLD_INVESTMENT_THRESHOLD,
            current_surplus_band,
            torch.full_like(current_surplus_band, -1),
        )
        previous_surplus_band = torch.where(
            previous_gold >= STRATEGY_GOLD_INVESTMENT_THRESHOLD,
            previous_surplus_band,
            torch.full_like(previous_surplus_band, -1),
        )
        gold_review_band_changed = current_surplus_band != previous_surplus_band
    accumulated = novelty_accumulator + (numeric_delta - noise_floor).clamp_min(0.0)
    first_decision = active_strategies < 0
    accumulated_boundary = accumulated >= novelty_threshold
    reason = torch.full_like(active_strategies, STRATEGY_BOUNDARY_NONE)
    reason = torch.where(accumulated_boundary, STRATEGY_BOUNDARY_ACCUMULATED_NOVELTY, reason)
    reason = torch.where(numeric_urgent, STRATEGY_BOUNDARY_URGENT_NUMERIC_CHANGE, reason)
    reason = torch.where(
        gold_review_band_changed,
        torch.full_like(reason, STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD),
        reason,
    )
    reason = torch.where(entity_urgent, STRATEGY_BOUNDARY_ENTITY_CHANGE, reason)
    reason = torch.where(first_decision, STRATEGY_BOUNDARY_INITIAL, reason)
    reason = torch.where(transition_valid, reason, torch.full_like(reason, STRATEGY_BOUNDARY_NONE))
    boundary = reason != STRATEGY_BOUNDARY_NONE
    next_accumulator = torch.where(boundary, torch.zeros_like(accumulated), accumulated)
    return boundary, next_accumulator, numeric_delta, reason


def include_plan_revision_boundary(
    decision_valid: torch.Tensor,
    boundary_reason: torch.Tensor,
    plan_transition: torch.Tensor,
    *,
    candidate_identity_invalidated: torch.Tensor | None = None,
):
    """Reopen strategic arbitration when the native composition plan is revised."""
    if (
        not isinstance(decision_valid, torch.Tensor)
        or decision_valid.dtype != torch.bool
        or not isinstance(plan_transition, torch.Tensor)
        or plan_transition.dtype != torch.bool
        or tuple(plan_transition.shape) != tuple(decision_valid.shape)
        or plan_transition.device != decision_valid.device
        or not isinstance(boundary_reason, torch.Tensor)
        or boundary_reason.dtype != torch.long
        or tuple(boundary_reason.shape) != tuple(decision_valid.shape)
        or boundary_reason.device != decision_valid.device
    ):
        raise ValueError("Plan revision boundary inputs must be aligned bool/long tensors.")
    if candidate_identity_invalidated is None:
        candidate_identity_invalidated = torch.zeros_like(plan_transition)
    if (
        not isinstance(candidate_identity_invalidated, torch.Tensor)
        or candidate_identity_invalidated.dtype != torch.bool
        or tuple(candidate_identity_invalidated.shape) != tuple(decision_valid.shape)
        or candidate_identity_invalidated.device != decision_valid.device
    ):
        raise ValueError("Candidate invalidation must be an aligned bool tensor.")
    combined_valid = decision_valid | plan_transition | candidate_identity_invalidated
    combined_reason = torch.where(
        candidate_identity_invalidated
        & ~plan_transition
        & (boundary_reason == STRATEGY_BOUNDARY_NONE),
        torch.full_like(boundary_reason, STRATEGY_BOUNDARY_COMPOSITION_CANDIDATE_INVALIDATED),
        boundary_reason,
    )
    combined_reason = torch.where(
        plan_transition & (boundary_reason == STRATEGY_BOUNDARY_NONE),
        torch.full_like(boundary_reason, STRATEGY_BOUNDARY_PLAN_REVISION),
        combined_reason,
    )
    return combined_valid, combined_reason


def build_strategy_context(strategy_age: torch.Tensor, outcome_ema: torch.Tensor):
    """Compact context consumed by the strategy head: normalized age and outcome."""
    if (
        not isinstance(strategy_age, torch.Tensor)
        or strategy_age.dtype != torch.long
        or strategy_age.ndim != 1
        or not isinstance(outcome_ema, torch.Tensor)
        or not outcome_ema.is_floating_point()
        or tuple(outcome_ema.shape) != tuple(strategy_age.shape)
        or outcome_ema.device != strategy_age.device
    ):
        raise ValueError("Strategy age/outcome context must be aligned agent vectors")
    age = torch.log1p(strategy_age.clamp_min(0).to(dtype=torch.float32))
    age = age / math.log1p(STRATEGY_AGE_NORMALIZER)
    outcome = outcome_ema.to(dtype=torch.float32).clamp(-1.0, 1.0)
    return torch.stack((age.clamp(0.0, 2.0), outcome), dim=-1)


def apply_strategy_decision(
    active_strategies: torch.Tensor,
    sampled_strategies: torch.Tensor,
    decision_valid: torch.Tensor,
):
    """Maintain intent between boundaries; accept a new PPO choice only at a boundary."""
    if (
        not isinstance(active_strategies, torch.Tensor)
        or active_strategies.dtype != torch.long
        or not isinstance(sampled_strategies, torch.Tensor)
        or sampled_strategies.dtype != torch.long
        or not isinstance(decision_valid, torch.Tensor)
        or decision_valid.dtype != torch.bool
        or tuple(active_strategies.shape) != tuple(sampled_strategies.shape)
        or tuple(active_strategies.shape) != tuple(decision_valid.shape)
        or active_strategies.device != sampled_strategies.device
        or active_strategies.device != decision_valid.device
    ):
        raise ValueError("Active, sampled and boundary strategy vectors must be aligned.")
    return torch.where(decision_valid, sampled_strategies, active_strategies)
