"""Conservative native temporal attribution and rollout-source ledger.

This module tracks provenance only. It never invents a reward magnitude.
A delayed fact is trainable only while its originating transition is still in
the current, not-yet-optimized rollout and an independent value contract exists.
"""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any
import math

ATTRIBUTABLE = "attributable"
SHARED = "shared"
INCONCLUSIVE = "inconclusive"
TEMPORAL_LEDGER_CONTRACT_ID = "tft.ppo.temporal-attribution-ledger"
TEMPORAL_LEDGER_CONTRACT_VERSION = 2
MAX_RETAINED_SOURCES = 2048
MAX_RETAINED_EVENT_IDS = 8192

TEMPORAL_HORIZON_ROUNDS = {
    "combat_damage": 1, "combat_attack": 1, "combat_death": 1,
    "player_health_transition": 1, "player_elimination": 1,
    "pvp_result_credit": 1, "economy_resolution": 1,
    "level_transition": 1, "composition_transition": 2,
}
EXISTING_REWARD_OWNERS = {
    "combat_damage": "combat", "combat_attack": "combat",
    "combat_death": "combat", "player_health_transition": "combat",
    "player_elimination": "placement", "pvp_result_credit": "economy",
    "economy_resolution": "economy", "level_transition": "economy",
    "composition_transition": None,
}
# These facts do not create a second economic reward. They may only move the
# already-computed native economic component from the action row to its
# strategic decision row when the native causal link is exclusive.
TRANSFERABLE_ECONOMIC_EVENTS = {
    "economy_resolution": ("gold",),
    "level_transition": ("level",),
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
    source_transition_available: bool = False
    source_transition_update: int | None = None
    source_transition_step: int | None = None
    source_transition_agent: int | None = None
    competing_consequences: int = 0
    temporal_reward: float = 0.0
    credit_applied: bool = False
    fallback_restored: bool = False

    def as_dict(self) -> dict[str, Any]:
        return {
            "status": self.status, "reason": self.reason,
            "source_event_id": self.source_event_id,
            "consequence_event_id": self.consequence_event_id,
            "horizon_rounds": self.horizon_rounds,
            "intervening_actions": self.intervening_actions,
            "reward_owner": self.reward_owner,
            "source_transition_available": self.source_transition_available,
            "source_transition_update": self.source_transition_update,
            "source_transition_step": self.source_transition_step,
            "source_transition_agent": self.source_transition_agent,
            "competing_consequences": self.competing_consequences,
            "temporal_reward": self.temporal_reward,
            "credit_applied": self.credit_applied,
            "fallback_restored": self.fallback_restored,
        }


def classify_native_temporal_event(
    event: Mapping,
    source_action: Mapping | None,
    source_temporal_event: Mapping | None,
    *,
    history_complete: bool,
    already_credited: bool = False,
    competing_consequences: int = 0,
) -> TemporalAttribution:
    """Classify a delayed fact using the native action_outcome event for source round."""
    if not isinstance(event, Mapping):
        return TemporalAttribution(INCONCLUSIVE, "invalid_event")
    if (isinstance(competing_consequences, bool)
            or not isinstance(competing_consequences, int)
            or competing_consequences < 0):
        return TemporalAttribution(INCONCLUSIVE, "invalid_competing_consequence_count")
    event_type = event.get("event_type")
    horizon = TEMPORAL_HORIZON_ROUNDS.get(event_type)
    event_id, source_id = event.get("event_id", ""), event.get("causal_event_id", "")
    owner = EXISTING_REWARD_OWNERS.get(event_type)
    if (
        not isinstance(event_id, str) or not event_id.strip()
        or not isinstance(source_id, str) or not source_id.strip()
        or event_id == source_id or horizon is None
    ):
        return TemporalAttribution(INCONCLUSIVE, "invalid_identity_or_unsupported_type")
    if not history_complete:
        return TemporalAttribution(INCONCLUSIVE, "incomplete_history", source_id, event_id, horizon, reward_owner=owner)
    if event.get("delayed") is not True:
        return TemporalAttribution(INCONCLUSIVE, "not_delayed", source_id, event_id, horizon, reward_owner=owner)
    if not isinstance(source_action, Mapping) or source_action.get("event_id") != source_id:
        return TemporalAttribution(INCONCLUSIVE, "source_action_missing", source_id, event_id, horizon, reward_owner=owner)
    if not isinstance(source_temporal_event, Mapping):
        return TemporalAttribution(INCONCLUSIVE, "source_action_round_missing", source_id, event_id, horizon, reward_owner=owner)
    if (
        source_temporal_event.get("event_type") != "action_outcome"
        or source_temporal_event.get("event_id") != source_id
        or any(source_temporal_event.get(key) != source_action.get(key)
               for key in ("engine_instance_id", "episode_id", "player_id"))
        or source_temporal_event.get("source_player_decision_sequence") != source_action.get("source_player_decision_sequence")
        or source_temporal_event.get("observed_player_decision_sequence") != source_action.get("outcome_player_decision_sequence")
    ):
        return TemporalAttribution(INCONCLUSIVE, "source_action_round_mismatch", source_id, event_id, horizon, reward_owner=owner)
    if any(event.get(key) != source_action.get(key)
           for key in ("engine_instance_id", "episode_id", "player_id")):
        return TemporalAttribution(INCONCLUSIVE, "identity_mismatch", source_id, event_id, horizon, reward_owner=owner)
    if source_action.get("handler_applied") is not True or source_action.get("decision_advanced") is not True:
        return TemporalAttribution(INCONCLUSIVE, "source_action_not_applied", source_id, event_id, horizon, reward_owner=owner)

    source_sequence = event.get("source_player_decision_sequence")
    observed_sequence = event.get("observed_player_decision_sequence")
    source_action_sequence = source_action.get("source_player_decision_sequence")
    source_round, observed_round = source_temporal_event.get("round"), event.get("round")
    if (
        isinstance(source_sequence, bool) or not isinstance(source_sequence, int)
        or isinstance(observed_sequence, bool) or not isinstance(observed_sequence, int)
        or isinstance(source_action_sequence, bool) or not isinstance(source_action_sequence, int)
        or source_sequence <= 0 or observed_sequence <= source_sequence
        or source_sequence != source_action_sequence
        or isinstance(source_round, bool) or not isinstance(source_round, int)
        or isinstance(observed_round, bool) or not isinstance(observed_round, int)
        or source_round <= 0 or observed_round < source_round
    ):
        return TemporalAttribution(INCONCLUSIVE, "invalid_decision_sequence_or_round", source_id, event_id, horizon, reward_owner=owner)
    intervening = observed_sequence - source_sequence - 1
    if observed_round - source_round > horizon:
        return TemporalAttribution(INCONCLUSIVE, "expired_horizon", source_id, event_id, horizon, intervening, owner)
    if already_credited:
        return TemporalAttribution(INCONCLUSIVE, "duplicate_credit", source_id, event_id, horizon, intervening, owner)
    if owner is not None:
        transferable_resources = TRANSFERABLE_ECONOMIC_EVENTS.get(event_type)
        economic_value = source_action.get("economic_reward")
        economic_evidence = source_action.get("economic_reward_evidence_available") is True
        action_type = source_action.get("action_type")
        transferable_evidence = (
            owner == "economy"
            and transferable_resources is not None
            and event.get("resource") in transferable_resources
            and economic_evidence
            and source_action.get("economic_reward_contract_id") == "tft.ppo.economic-contextual"
            and source_action.get("economic_reward_contract_version") == 1
            and not isinstance(economic_value, bool)
            and isinstance(economic_value, (int, float))
            and math.isfinite(float(economic_value))
            and abs(float(economic_value)) <= 0.050001
            and not isinstance(action_type, bool)
            and isinstance(action_type, int)
            and action_type in (0, 1, 2, 5)
        )
        if not transferable_evidence:
            return TemporalAttribution(
                INCONCLUSIVE, "owned_by_existing_reward", source_id, event_id,
                horizon, intervening, owner)
    if intervening > 0:
        return TemporalAttribution(SHARED, "intervening_player_action", source_id, event_id, horizon, intervening, owner,
            competing_consequences=competing_consequences)
    if competing_consequences > 0:
        return TemporalAttribution(SHARED, "competing_temporal_event", source_id, event_id, horizon, intervening, owner,
            competing_consequences=competing_consequences)
    return TemporalAttribution(ATTRIBUTABLE, "causal_link_valid", source_id, event_id, horizon, intervening, owner)


class TemporalAttributionLedger:
    """Cross-step/cross-rollout shadow provenance with exact source transition locators.

    It refuses retroactive PPO credit after the source update is optimized.
    Checkpoints preserve audit state, but pending sources are invalidated on
    resume because native Engine state is not serialized.
    """
    def __init__(self):
        self._sources: OrderedDict[str, dict[str, Any]] = OrderedDict()
        self._processed_event_ids: OrderedDict[str, None] = OrderedDict()
        self._counts: dict[str, int] = {}
        self._discarded_on_resume = 0

    def observe_rollout_transition(self, rollout, *, step_index: int, update: int, action_contexts):
        if isinstance(step_index, bool) or not isinstance(step_index, int) or step_index < 0:
            raise ValueError("step_index must be a non-negative integer.")
        if isinstance(update, bool) or not isinstance(update, int) or update < 0:
            raise ValueError("update must be a non-negative integer.")
        if len(action_contexts) <= 0:
            raise ValueError("Native temporal attribution requires at least one lobby.")
        results = []
        for lobby_index in range(len(action_contexts)):
            context = action_contexts[lobby_index]
            if not isinstance(context, Mapping):
                raise TypeError("native action context must be a mapping.")
            engine_id, episode_id = context.get("engine_instance_id"), context.get("episode_id")
            history_complete = context.get("temporal_history_complete")
            outcomes, temporal_events = context.get("action_outcome_events"), context.get("temporal_events")
            if (
                not isinstance(engine_id, str) or not engine_id.strip()
                or isinstance(episode_id, bool) or not isinstance(episode_id, int) or episode_id < 0
                or not isinstance(history_complete, bool)
                or not isinstance(outcomes, (list, tuple))
                or not isinstance(temporal_events, (list, tuple))
            ):
                raise ValueError("Native temporal action context is missing identity/history metadata.")
            temporal_by_id = {
                event.get("event_id"): event for event in temporal_events
                if isinstance(event, Mapping) and isinstance(event.get("event_id"), str)
            }
            for action in outcomes:
                if not isinstance(action, Mapping):
                    raise TypeError("Native ActionOutcomeEvent must be a mapping.")
                event_id, player_id = action.get("event_id"), action.get("player_id")
                if not isinstance(event_id, str) or not event_id.strip():
                    raise ValueError("Native ActionOutcomeEvent has no event identity.")
                if isinstance(player_id, bool) or not isinstance(player_id, int) or not 0 <= player_id < 8:
                    raise ValueError("Native ActionOutcomeEvent has an invalid player identity.")
                source_temporal = temporal_by_id.get(event_id)
                if not isinstance(source_temporal, Mapping) or source_temporal.get("event_type") != "action_outcome":
                    self._increment("source_action_round_missing")
                    continue
                agent_index = lobby_index * 8 + player_id
                rollout.register_temporal_source(step_index, agent_index, event_id)
                strategy_locator = rollout.resolve_strategy_decision_source(step_index, agent_index)
                if (
                    not isinstance(strategy_locator, tuple)
                    or len(strategy_locator) != 2
                    or strategy_locator[1] != agent_index
                ):
                    strategy_locator = None
                coherence_value = action.get("strategic_coherence_reward", 0.0)
                coherence_evidence = action.get("strategic_coherence_evidence_available") is True
                coherence_is_valid = (
                    not isinstance(coherence_value, bool)
                    and isinstance(coherence_value, (int, float))
                    and math.isfinite(float(coherence_value))
                    and abs(float(coherence_value)) <= 0.010001
                )
                deferred_coherence = (
                    float(coherence_value)
                    if coherence_evidence and coherence_is_valid
                    and action.get("handler_applied") is True
                    and action.get("decision_advanced") is True
                    and strategy_locator is not None
                    else 0.0
                )
                economic_value = action.get("economic_reward", 0.0)
                economic_evidence = action.get("economic_reward_evidence_available") is True
                economic_contract_valid = (
                    action.get("economic_reward_contract_id") == "tft.ppo.economic-contextual"
                    and action.get("economic_reward_contract_version") == 1
                )
                economic_is_valid = (
                    not isinstance(economic_value, bool)
                    and isinstance(economic_value, (int, float))
                    and math.isfinite(float(economic_value))
                    and abs(float(economic_value)) <= 0.050001
                )
                economic_action_type = action.get("action_type")
                deferred_economic_reward = (
                    float(economic_value)
                    if economic_evidence and economic_contract_valid and economic_is_valid
                    and not isinstance(economic_action_type, bool)
                    and isinstance(economic_action_type, int)
                    and economic_action_type in (0, 1, 2, 5)
                    and action.get("handler_applied") is True
                    and action.get("decision_advanced") is True
                    and strategy_locator is not None
                    else 0.0
                )
                deferred_total = deferred_coherence + deferred_economic_reward
                if deferred_total:
                    # Move existing native reward, never mint a second reward:
                    # the exact source action row is debited now, and the same
                    # signed amount is credited to its strategy row only after
                    # an exclusive, identity-bound delayed consequence.
                    rollout.adjust_reward(step_index, agent_index, -deferred_total)
                elif coherence_evidence and not coherence_is_valid:
                    self._increment("invalid_strategic_coherence_value")
                if economic_evidence and (not economic_contract_valid or not economic_is_valid):
                    self._increment("invalid_economic_reward_evidence")
                if deferred_economic_reward:
                    self._increment("economic_reward_deferred")
                self._sources[event_id] = {
                    "action": dict(action), "source_temporal_event": dict(source_temporal),
                    "engine_instance_id": engine_id, "episode_id": episode_id,
                    "player_id": player_id, "update": update, "step_index": step_index,
                    "agent_index": agent_index, "optimized": False,
                    "deferred_coherence_reward": deferred_coherence,
                    "deferred_economic_reward": deferred_economic_reward,
                    "strategy_step_index": strategy_locator[0] if strategy_locator is not None else None,
                    "strategy_agent_index": strategy_locator[1] if strategy_locator is not None else None,
                    "temporal_reward_credited": False,
                    "economic_reward_credited": False,
                    "fallback_restored": False,
                }
                self._sources.move_to_end(event_id)

            for event in temporal_events:
                if not isinstance(event, Mapping) or event.get("delayed") is not True:
                    continue
                source_id, event_id = event.get("causal_event_id"), event.get("event_id")
                if not isinstance(source_id, str) or not source_id.strip():
                    continue
                if not isinstance(event_id, str) or not event_id.strip():
                    self._increment("invalid_event_identity")
                    continue
                if event_id in self._processed_event_ids:
                    result = TemporalAttribution(INCONCLUSIVE, "duplicate_credit", source_id, event_id,
                        TEMPORAL_HORIZON_ROUNDS.get(event.get("event_type"), 0))
                    self._increment(result.reason)
                    results.append(result)
                    continue
                self._remember_event(event_id)
                source = self._sources.get(source_id)
                if source is None:
                    result = TemporalAttribution(INCONCLUSIVE, "source_action_missing", source_id, event_id,
                        TEMPORAL_HORIZON_ROUNDS.get(event.get("event_type"), 0))
                else:
                    source_sequence = source["source_temporal_event"].get("global_sequence")
                    consequence_sequence = event.get("global_sequence")
                    competing_consequences = 0
                    if (
                        isinstance(source_sequence, int) and not isinstance(source_sequence, bool)
                        and isinstance(consequence_sequence, int) and not isinstance(consequence_sequence, bool)
                        and consequence_sequence > source_sequence
                    ):
                        competing_consequences = sum(
                            1 for candidate in temporal_events
                            if isinstance(candidate, Mapping)
                            and candidate.get("event_id") not in (source_id, event_id)
                            # Native unit/resource transitions caused by the source
                            # action are evidence for that action, not competitors.
                            and candidate.get("causal_event_id") != source_id
                            and candidate.get("engine_instance_id") == engine_id
                            and candidate.get("episode_id") == episode_id
                            and candidate.get("player_id") == source["player_id"]
                            and isinstance(candidate.get("global_sequence"), int)
                            and not isinstance(candidate.get("global_sequence"), bool)
                            and source_sequence < candidate["global_sequence"] < consequence_sequence
                        )
                    result = classify_native_temporal_event(
                        event, source["action"], source["source_temporal_event"],
                        history_complete=history_complete,
                        competing_consequences=competing_consequences,
                    )
                    if (
                        result.status == ATTRIBUTABLE
                        and event.get("event_type") in TRANSFERABLE_ECONOMIC_EVENTS
                        and source.get("economic_reward_credited", False)
                    ):
                        result = TemporalAttribution(
                            INCONCLUSIVE, "duplicate_credit", source_id, event_id,
                            result.horizon_rounds, result.intervening_actions,
                            result.reward_owner, competing_consequences=competing_consequences)
                    current_locator = rollout.resolve_temporal_source(source_id) if source["update"] == update else None
                    source_row_is_retained = current_locator == (source["step_index"], source["agent_index"])
                    deferred_coherence = float(source.get("deferred_coherence_reward", 0.0))
                    deferred_economic_reward = float(source.get("deferred_economic_reward", 0.0))
                    has_deferred_strategy_reward = (
                        deferred_coherence != 0.0 or deferred_economic_reward != 0.0)
                    strategy_row_is_retained = (
                        has_deferred_strategy_reward
                        and source.get("strategy_step_index") is not None
                        and source.get("strategy_agent_index") == source["agent_index"]
                        and source["update"] == update
                        and source["strategy_step_index"] < getattr(rollout, "ptr", 0)
                    )
                    strategy_credit_missing = has_deferred_strategy_reward and not strategy_row_is_retained
                    if result.status == ATTRIBUTABLE and (
                        source["optimized"] or source["update"] != update
                        or not source_row_is_retained or strategy_credit_missing
                    ):
                        reason = "source_transition_already_optimized" if (
                            source["optimized"] or source["update"] != update
                        ) else (
                            "strategy_decision_source_missing" if strategy_credit_missing
                            else "source_transition_not_in_rollout_buffer"
                        )
                        result = TemporalAttribution(
                            INCONCLUSIVE, reason, source_id, event_id,
                            result.horizon_rounds, result.intervening_actions, result.reward_owner,
                            False, source["update"], source["step_index"], source["agent_index"])
                    else:
                        temporal_value = 0.0
                        credit_applied = False
                        if result.status == ATTRIBUTABLE and source_row_is_retained:
                            if (
                                event.get("event_type") == "composition_transition"
                                and deferred_coherence
                                and not source.get("temporal_reward_credited", False)
                            ):
                                rollout.adjust_strategy_reward(
                                    source["strategy_step_index"],
                                    source["strategy_agent_index"],
                                    deferred_coherence,
                                )
                                source["temporal_reward_credited"] = True
                                temporal_value += deferred_coherence
                                credit_applied = True
                            if (
                                event.get("event_type") in TRANSFERABLE_ECONOMIC_EVENTS
                                and not source.get("economic_reward_credited", False)
                            ):
                                if deferred_economic_reward:
                                    rollout.adjust_strategy_reward(
                                        source["strategy_step_index"],
                                        source["strategy_agent_index"],
                                        deferred_economic_reward,
                                    )
                                    temporal_value += deferred_economic_reward
                                    credit_applied = True
                                source["economic_reward_credited"] = True
                                self._increment("economic_reward_attributed")
                        result = TemporalAttribution(
                            result.status, result.reason, result.source_event_id, result.consequence_event_id,
                            result.horizon_rounds, result.intervening_actions, result.reward_owner,
                            result.status == ATTRIBUTABLE and source_row_is_retained,
                            source["update"], source["step_index"], source["agent_index"],
                            result.competing_consequences, temporal_value, credit_applied, False)
                self._increment(result.reason)
                results.append(result)
        while len(self._sources) > MAX_RETAINED_SOURCES:
            self._sources.popitem(last=False)
        return results

    def finalize_rollout(self, rollout, update: int) -> dict[str, float | int]:
        """Restore unconfirmed deferred native rewards to their action rows before GAE."""
        if isinstance(update, bool) or not isinstance(update, int) or update < 0:
            raise ValueError("update must be a non-negative integer.")
        restored = 0
        restored_total = 0.0
        for source_id, source in self._sources.items():
            if source.get("update") != update or source.get("optimized"):
                continue
            if source.get("fallback_restored"):
                continue
            amount = 0.0
            if not source.get("temporal_reward_credited", False):
                amount += float(source.get("deferred_coherence_reward", 0.0))
            if not source.get("economic_reward_credited", False):
                amount += float(source.get("deferred_economic_reward", 0.0))
            if amount:
                locator = rollout.resolve_temporal_source(source_id)
                expected = (source["step_index"], source["agent_index"])
                if locator != expected:
                    raise RuntimeError("deferred temporal reward lost its original PPO transition")
                rollout.adjust_reward(expected[0], expected[1], amount)
                restored += 1
                restored_total += amount
                self._increment("fallback_restored_before_gae")
            source["fallback_restored"] = True
        return {
            "fallback_restored_count": restored,
            "fallback_restored_total": restored_total,
        }

    def mark_rollout_optimized(self, update: int) -> dict[str, int]:
        if isinstance(update, bool) or not isinstance(update, int) or update < 0:
            raise ValueError("update must be a non-negative integer.")
        for source in self._sources.values():
            if source["update"] == update:
                source["optimized"] = True
        return dict(self._counts)

    def _increment(self, reason: str) -> None:
        self._counts[reason] = self._counts.get(reason, 0) + 1

    def _remember_event(self, event_id: str) -> None:
        self._processed_event_ids[event_id] = None
        self._processed_event_ids.move_to_end(event_id)
        while len(self._processed_event_ids) > MAX_RETAINED_EVENT_IDS:
            self._processed_event_ids.popitem(last=False)

    def state_dict(self) -> dict[str, Any]:
        return {
            "contract_id": TEMPORAL_LEDGER_CONTRACT_ID,
            "version": TEMPORAL_LEDGER_CONTRACT_VERSION,
            "sources": [{"event_id": key, **value} for key, value in self._sources.items()],
            "processed_event_ids": list(self._processed_event_ids),
            "counts": dict(self._counts),
        }

    def load_state_dict(self, state: Mapping, *, discard_pending_sources: bool = True) -> int:
        if not isinstance(state, Mapping):
            raise TypeError("temporal attribution ledger checkpoint must be a mapping.")
        if state.get("contract_id") != TEMPORAL_LEDGER_CONTRACT_ID or state.get("version") != TEMPORAL_LEDGER_CONTRACT_VERSION:
            raise ValueError("temporal attribution ledger checkpoint contract is incompatible.")
        sources, event_ids, counts = state.get("sources"), state.get("processed_event_ids"), state.get("counts")
        if not isinstance(sources, list) or not isinstance(event_ids, list) or not isinstance(counts, Mapping):
            raise ValueError("temporal attribution ledger checkpoint is incomplete.")
        if any(not isinstance(value, str) or not value for value in event_ids):
            raise ValueError("temporal attribution ledger event deduplication state is invalid.")
        if any(not isinstance(key, str) or isinstance(value, bool) or not isinstance(value, int) or value < 0 for key, value in counts.items()):
            raise ValueError("temporal attribution ledger counters are invalid.")
        self._sources.clear()
        discarded = len(sources) if discard_pending_sources else 0
        if not discard_pending_sources:
            for row in sources[-MAX_RETAINED_SOURCES:]:
                if not isinstance(row, Mapping) or not isinstance(row.get("event_id"), str):
                    raise ValueError("temporal attribution ledger source row is invalid.")
                source = {key: value for key, value in row.items() if key != "event_id"}
                if not isinstance(source.get("action"), Mapping) or not isinstance(source.get("source_temporal_event"), Mapping):
                    raise ValueError("temporal attribution ledger source evidence is invalid.")
                self._sources[row["event_id"]] = dict(source)
        self._processed_event_ids = OrderedDict((value, None) for value in event_ids[-MAX_RETAINED_EVENT_IDS:])
        self._counts = {str(key): int(value) for key, value in counts.items()}
        self._discarded_on_resume = discarded
        return discarded

    @property
    def discarded_on_resume(self) -> int:
        return self._discarded_on_resume
