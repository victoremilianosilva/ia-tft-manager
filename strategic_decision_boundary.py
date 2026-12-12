"""Evidence-driven strategic decision boundaries for hierarchical PPO.

The boundary detector never chooses a strategy. It only decides when the
strategic policy may be queried again, using changes in the agent's own native
semantic evidence. Small changes accumulate; sufficiently large changes trigger
an immediate re-evaluation. There is deliberately no minimum strategy duration.
"""
from __future__ import annotations

import torch


STRATEGY_NOVELTY_THRESHOLD = 0.035
STRATEGY_URGENT_DELTA_THRESHOLD = 0.12
STRATEGY_NOISE_FLOOR = 0.002
STRATEGY_AGE_NORMALIZER = 128.0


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
    """Return (boundary mask, next accumulated novelty, current novelty).

    Entity/trait changes are urgent evidence changes. Continuous semantic drift
    is accumulated after a small noise deadband; a large delta is urgent.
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
    if not all(torch.isfinite(value).all() for value in (
        novelty_accumulator, current_numeric, previous_numeric
    )):
        raise ValueError("Strategic boundary evidence must be finite")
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
    champion_changed = (current_champion_ids != previous_champion_ids).any(dim=-1)
    traits_changed = (current_trait_ids != previous_trait_ids).any(dim=(-1, -2))
    urgent = champion_changed | traits_changed | (numeric_delta >= urgent_delta_threshold)
    accumulated = novelty_accumulator + (numeric_delta - noise_floor).clamp_min(0.0)
    first_decision = active_strategies < 0
    boundary = transition_valid & (first_decision | urgent | (accumulated >= novelty_threshold))
    next_accumulator = torch.where(boundary, torch.zeros_like(accumulated), accumulated)
    return boundary, next_accumulator, numeric_delta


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
    age = age / torch.log1p(torch.tensor(STRATEGY_AGE_NORMALIZER, device=age.device))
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
    if bool((decision_valid & (sampled_strategies < 0)).any()):
        raise ValueError("A valid strategic boundary must carry a sampled strategy.")
    return torch.where(decision_valid, sampled_strategies, active_strategies)
