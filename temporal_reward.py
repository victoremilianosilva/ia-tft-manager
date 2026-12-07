"""Conservative attribution of native delayed facts to their source PPO action.

This module classifies provenance only. It deliberately does not produce a
reward value: existing combat/economy/placement components own their outcomes.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass


ATTRIBUTABLE = "attributable"
SHARED = "shared"
INCONCLUSIVE = "inconclusive"

# Round horizons are explicit per native fact family. They are provenance
# limits, not a claim that the fact has positive or negative strategic value.
TEMPORAL_HORIZON_ROUNDS = {
    "combat_damage": 1,
    "combat_attack": 1,
    "combat_death": 1,
    "player_health_transition": 1,
    "player_elimination": 1,
    "pvp_result_credit": 1,
    "economy_resolution": 1,
    "level_transition": 1,
    "composition_transition": 2,
}

# These facts already feed an existing reward owner or are state transitions
# without a non-overlapping native valuation. They must never create a second
# reward contribution through temporal attribution.
EXISTING_REWARD_OWNERS = {
    "combat_damage": "combat",
    "combat_attack": "combat",
    "combat_death": "combat",
    "player_health_transition": "combat",
    "player_elimination": "placement",
    "pvp_result_credit": "economy",
    "economy_resolution": "economy",
    "level_transition": "economy",
    "composition_transition": None,
}


@dataclass(frozen=True)
class TemporalAttribution:
    status: str
    reason: str
    source_event_id: str = ""
    consequence_event_id: str = ""
    horizon_rounds: int = 0
    intervening_actions: int = 0
    reward_owner: str | None = None


def classify_native_temporal_event(
    event: Mapping,
    source_action: Mapping | None,
    *,
    history_complete: bool,
    already_credited: bool = False,
) -> TemporalAttribution:
    """Classify a real Engine TemporalEvent against its ActionOutcomeEvent."""
    if not isinstance(event, Mapping):
        return TemporalAttribution(INCONCLUSIVE, "invalid_event")
    event_type = event.get("event_type")
    horizon = TEMPORAL_HORIZON_ROUNDS.get(event_type)
    event_id = event.get("event_id", "")
    source_id = event.get("causal_event_id", "")
    owner = EXISTING_REWARD_OWNERS.get(event_type)
    if (
        not isinstance(event_id, str) or not event_id.strip()
        or not isinstance(source_id, str) or not source_id.strip()
        or event_id == source_id
        or horizon is None
    ):
        return TemporalAttribution(INCONCLUSIVE, "invalid_identity_or_unsupported_type")
    if not history_complete:
        return TemporalAttribution(INCONCLUSIVE, "incomplete_history", source_id, event_id, horizon, reward_owner=owner)
    if not event.get("delayed"):
        return TemporalAttribution(INCONCLUSIVE, "not_delayed", source_id, event_id, horizon, reward_owner=owner)
    if not isinstance(source_action, Mapping) or source_action.get("event_id") != source_id:
        return TemporalAttribution(INCONCLUSIVE, "source_action_missing", source_id, event_id, horizon, reward_owner=owner)

    identity_fields = (
        ("engine_instance_id", "engine_instance_id"),
        ("episode_id", "episode_id"),
        ("player_id", "player_id"),
    )
    for event_key, action_key in identity_fields:
        if event.get(event_key) != source_action.get(action_key):
            return TemporalAttribution(INCONCLUSIVE, "identity_mismatch", source_id, event_id, horizon, reward_owner=owner)

    if not source_action.get("handler_applied") or not source_action.get("decision_advanced"):
        return TemporalAttribution(INCONCLUSIVE, "source_action_not_applied", source_id, event_id, horizon, reward_owner=owner)
    source_sequence = event.get("source_player_decision_sequence")
    observed_sequence = event.get("observed_player_decision_sequence")
    if (
        isinstance(source_sequence, bool) or not isinstance(source_sequence, int)
        or isinstance(observed_sequence, bool) or not isinstance(observed_sequence, int)
        or source_sequence <= 0 or observed_sequence <= source_sequence
    ):
        return TemporalAttribution(INCONCLUSIVE, "invalid_decision_sequence", source_id, event_id, horizon, reward_owner=owner)
    intervening = observed_sequence - source_sequence - 1
    if intervening > 0:
        return TemporalAttribution(SHARED, "intervening_player_action", source_id, event_id, horizon, intervening, owner)

    source_round = source_action.get("round")
    observed_round = event.get("round")
    if (
        isinstance(source_round, bool) or not isinstance(source_round, int)
        or isinstance(observed_round, bool) or not isinstance(observed_round, int)
        or source_round <= 0 or observed_round < source_round
    ):
        return TemporalAttribution(INCONCLUSIVE, "invalid_round", source_id, event_id, horizon, reward_owner=owner)
    if observed_round - source_round > horizon:
        return TemporalAttribution(INCONCLUSIVE, "expired_horizon", source_id, event_id, horizon, reward_owner=owner)
    if already_credited:
        return TemporalAttribution(INCONCLUSIVE, "duplicate_credit", source_id, event_id, horizon, reward_owner=owner)
    if owner is not None:
        return TemporalAttribution(INCONCLUSIVE, "owned_by_existing_reward", source_id, event_id, horizon, reward_owner=owner)
    return TemporalAttribution(ATTRIBUTABLE, "causal_link_valid", source_id, event_id, horizon, reward_owner=owner)
