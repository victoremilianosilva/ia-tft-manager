"""Conservative action-efficiency diagnostics for PPO rollouts.

The Python auditor is diagnostic-only; the bounded scalar is owned by the native
RewardManager. Delayed events are provenance links, not independent reward labels.
Missing or ambiguous effects never become penalties.
"""
from __future__ import annotations

from collections import OrderedDict, deque
from collections.abc import Mapping, Sequence


_COUNTERS = (
    "applied", "applied_without_observable_progress", "no_effect", "blocked",
    "partial", "not_processed", "neutral_pass", "inconclusive",
    "repeated_no_op", "observable_progress", "native_carrier_uninspected",
    "purchase_target_observed", "purchase_target_unconfirmed",
    "reroll_shop_changed", "reroll_shop_unchanged",
    "item_target_observed", "item_target_unconfirmed",
    "movement_reversal_observed", "delayed_consequence_linked",
    "delayed_consequence_unmatched", "active_penalty_count", "active_penalty_micros",
)
_BLOCK_REASONS = {
    "anti_loop_blocked", "board_capacity_limit", "action_mask_blocked",
    "preflight_rejected", "invalid_action",
}
_DELAYED_TYPES = {
    "combat_damage", "combat_attack", "combat_death", "economy_resolution",
    "level_transition", "pvp_result_credit", "player_health_transition",
    "player_elimination", "composition_transition",
}


def _integer(value):
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def _sequence(value):
    return isinstance(value, Sequence) and not isinstance(value, (str, bytes))


def _signature(event: Mapping) -> tuple:
    action = event.get("effective_action")
    if not _sequence(action) or len(action) != 6:
        return ()
    return (
        event.get("action_family", ""), tuple(action),
        event.get("catalog_champion_id", -1), event.get("item_action_kind", ""),
        event.get("item_id", ""), event.get("first_component_id", ""),
        event.get("second_component_id", ""),
        tuple(event.get("candidate_unit_uuids", ())),
        event.get("gold_before"), event.get("xp_before"), event.get("level_before"),
    )


def _has_observable_progress(event: Mapping) -> bool:
    if any(event.get(before) != event.get(after) for before, after in (
        ("gold_before", "gold_after"), ("xp_before", "xp_after"),
        ("level_before", "level_after"),
    )):
        return True
    affected = event.get("affected_unit_uuids")
    if _sequence(affected) and affected:
        return True
    if event.get("item_action_kind"):
        return True
    return event.get("strategic_board_changed") is True


class ActionEfficiencyAuditor:
    """Bounded rolling diagnostics keyed by exact Engine/episode/player identity."""

    def __init__(self, *, history_size: int = 8, max_players: int = 4096):
        if not _integer(history_size) or history_size < 2 or not _integer(max_players) or max_players < 8:
            raise ValueError("history_size/max_players outside supported bounds")
        self._history_size = history_size
        self._max_players = max_players
        self._recent_action_history = OrderedDict()
        self._actions_by_id = OrderedDict()
        self._seen_delayed = OrderedDict()
        self._recent_moves = OrderedDict()

    def _remember(self, store, key, value, limit):
        store[key] = value
        store.move_to_end(key)
        while len(store) > limit:
            store.popitem(last=False)

    def _record_positioning(self, event, identity, counts):
        before = {
            event.get("positioning_source_slot"): event.get("positioning_source_uuid_before"),
            event.get("positioning_target_slot"): event.get("positioning_target_uuid_before"),
        }
        after = {
            event.get("positioning_source_slot"): event.get("positioning_source_uuid_after"),
            event.get("positioning_target_slot"): event.get("positioning_target_uuid_after"),
        }
        locations_before = {unit: slot for slot, unit in before.items() if isinstance(unit, str) and unit}
        locations_after = {unit: slot for slot, unit in after.items() if isinstance(unit, str) and unit}
        reversal_found = False
        for unit in locations_before.keys() & locations_after.keys():
            old_slot, new_slot = locations_before[unit], locations_after[unit]
            if old_slot == new_slot:
                continue
            key = (*identity, unit)
            previous = self._recent_moves.get(key)
            if previous is not None and previous[0] == new_slot and previous[1] == old_slot:
                reversal_found = True
            self._remember(
                self._recent_moves, key, (old_slot, new_slot),
                self._max_players * self._history_size,
            )
        if reversal_found:
            counts["movement_reversal_observed"] += 1

    def _record_action_provenance(self, event, identity, counts):
        family = event.get("action_family")
        candidates = set(x for x in event.get("candidate_unit_uuids", ()) if x)
        affected = set(x for x in event.get("affected_unit_uuids", ()) if x)
        if family == "purchase" and event.get("handler_applied"):
            if candidates & affected or event.get("auto_merge") is True:
                counts["purchase_target_observed"] += 1
            else:
                counts["purchase_target_unconfirmed"] += 1
        elif family == "reroll" and event.get("handler_applied"):
            before, after = tuple(event.get("shop_offer_uuids_before", ())), tuple(event.get("shop_offer_uuids_after", ()))
            if before != after:
                counts["reroll_shop_changed"] += 1
            else:
                counts["reroll_shop_unchanged"] += 1
        elif family == "item_action" and event.get("handler_applied"):
            if event.get("item_action_kind") and affected:
                counts["item_target_observed"] += 1
            else:
                counts["item_target_unconfirmed"] += 1
        elif family in {"deploy", "positioning"} and event.get("handler_applied"):
            self._record_positioning(event, identity, counts)

    def _observe_contexts(self, contexts, counts):
        for context in contexts:
            if not isinstance(context, Mapping):
                counts["inconclusive"] += 8
                continue
            engine_id, episode_id = context.get("engine_instance_id"), context.get("episode_id")
            outcomes = context.get("action_outcome_events")
            delayed = context.get("delayed_consequences", ())
            if (
                not isinstance(engine_id, str) or not engine_id.strip()
                or not _integer(episode_id)
                or not _sequence(outcomes) or len(outcomes) != 8
                or not _sequence(delayed)
            ):
                counts["inconclusive"] += 8
                continue
            for player_id, event in enumerate(outcomes):
                if not isinstance(event, Mapping):
                    counts["inconclusive"] += 1
                    continue
                sequence = event.get("source_player_decision_sequence")
                expected_id = (
                    f"{engine_id}/episode/{episode_id}/decision/{sequence}/"
                    f"player/{player_id}/action"
                )
                action = event.get("effective_action")
                if (
                    event.get("contract_id") != "tft.engine.action-outcome-event"
                    or event.get("action_efficiency_contract_id") != "tft.ppo.action-efficiency"
                    or event.get("action_efficiency_contract_version") != 1
                    or not isinstance(event.get("action_efficiency_evidence_available"), bool)
                    or not _integer(event.get("action_efficiency_prior_repeats"))
                    or event.get("action_efficiency_prior_repeats") > self._history_size
                    or isinstance(event.get("action_efficiency_reward"), bool)
                    or not isinstance(event.get("action_efficiency_reward"), (int, float))
                    or event.get("engine_instance_id") != engine_id
                    or event.get("episode_id") != episode_id
                    or event.get("player_id") != player_id
                    or not _integer(sequence)
                    or event.get("event_id") != expected_id
                    or not _sequence(action) or len(action) != 6
                    or not isinstance(event.get("execution_status"), str)
                    or not isinstance(event.get("handler_applied"), bool)
                    or event.get("decision_advanced") is not True
                ):
                    counts["inconclusive"] += 1
                    continue
                expected_status = (
                    "applied" if event["handler_applied"] else
                    ("not_processed" if event.get("status_reason") == "player_eliminated" else
                     ("partial" if event.get("affected_unit_uuids") else "no_effect"))
                )
                if event.get("execution_status") != expected_status:
                    counts["inconclusive"] += 1
                    continue
                identity = (engine_id, episode_id, player_id)
                reason, status = event.get("status_reason", ""), event["execution_status"]
                efficiency_reward = event.get("action_efficiency_reward", 0.0)
                efficiency_repeats = event.get("action_efficiency_prior_repeats", 0)
                if (
                    event.get("action_efficiency_evidence_available") is True
                    and status == "no_effect" and not event["handler_applied"]
                    and event.get("mask_permitted") is True
                    and event.get("preflight_accepted") is True
                    and reason not in _BLOCK_REASONS
                    and reason != "player_eliminated"
                    and action[0] != 6
                    and isinstance(efficiency_repeats, int) and not isinstance(efficiency_repeats, bool)
                    and efficiency_repeats >= 2
                    and abs(efficiency_reward + 0.002 * min(efficiency_repeats - 1, 3)) <= 1e-9
                ):
                    counts["active_penalty_count"] += 1
                    counts["active_penalty_micros"] += int(round(abs(efficiency_reward) * 1_000_000))
                if event.get("mask_permitted") is False or event.get("preflight_accepted") is not True or reason in _BLOCK_REASONS:
                    counts["blocked"] += 1
                elif status == "not_processed" or reason == "player_eliminated":
                    counts["not_processed"] += 1
                elif status == "partial":
                    counts["partial"] += 1
                elif status == "no_effect":
                    pass
                elif status == "applied" and event["handler_applied"]:
                    if int(action[0]) == 6:
                        counts["neutral_pass"] += 1
                    else:
                        counts["applied"] += 1
                        if _has_observable_progress(event):
                            counts["observable_progress"] += 1
                        else:
                            counts["applied_without_observable_progress"] += 1
                    self._record_action_provenance(event, identity, counts)
                else:
                    counts["inconclusive"] += 1
                signature = _signature(event)
                if signature:
                    history = self._recent_action_history.get(identity)
                    if history is None:
                        history = deque(maxlen=self._history_size)
                        self._recent_action_history[identity] = history
                    eligible_no_effect = (
                        status == "no_effect"
                        and event.get("mask_permitted") is True
                        and event.get("preflight_accepted") is True
                        and reason not in _BLOCK_REASONS
                        and reason != "player_eliminated"
                        and action[0] != 6
                    )
                    if eligible_no_effect:
                        previous_repeats = 0
                        for previous_signature, previous_no_effect, previous_reason in reversed(history):
                            if previous_signature != signature:
                                continue
                            if not previous_no_effect or previous_reason != reason:
                                break
                            previous_repeats += 1
                        counts["no_effect"] += 1
                        if previous_repeats:
                            counts["repeated_no_op"] += 1
                        history.append((signature, True, reason))
                    else:
                        history.append((signature, False, reason))
                    self._recent_action_history.move_to_end(identity)
                    while len(self._recent_action_history) > self._max_players:
                        self._recent_action_history.popitem(last=False)
                self._remember(
                    self._actions_by_id, event["event_id"],
                    {"engine": engine_id, "episode": episode_id, "player": player_id,
                     "sequence": sequence, "family": event.get("action_family", "")},
                    self._max_players * self._history_size,
                )

            for event in delayed:
                if not isinstance(event, Mapping) or event.get("event_type") not in _DELAYED_TYPES:
                    continue
                event_id = event.get("event_id")
                if not isinstance(event_id, str) or not event_id or event_id in self._seen_delayed:
                    continue
                self._remember(self._seen_delayed, event_id, True, self._max_players * self._history_size * 2)
                causal_id = event.get("causal_event_id")
                source = self._actions_by_id.get(causal_id)
                if (
                    source is None
                    or source["engine"] != engine_id
                    or source["episode"] != episode_id
                    or source["player"] != event.get("player_id")
                    or source["sequence"] != event.get("source_player_decision_sequence")
                    or not _integer(event.get("observed_player_decision_sequence"))
                    or event["observed_player_decision_sequence"] <= source["sequence"]
                ):
                    if context.get("temporal_history_complete", True):
                        counts["delayed_consequence_unmatched"] += 1
                    continue
                counts["delayed_consequence_linked"] += 1

    @staticmethod
    def _native_contexts(carrier):
        # C++ validates packed offsets and emits fixed-width action rows plus only
        # delayed, causally tagged consequence facts. No full to_dict/snapshot.
        batches = carrier.action_efficiency_rows()
        contexts = []
        for engine_id, episode_id, rows, delayed_rows, history_complete in batches:
            outcomes = []
            for row in rows:
                (player_id, sequence, event_id, family, action_type, status, reason,
                 mask_ok, preflight_ok, handler_applied, decision_advanced, action,
                 champion_id, candidates, affected, item_kind, item_id, first_component,
                 second_component, gold_before, gold_after, xp_before, xp_after,
                 level_before, level_after, action_cost, sale_proceeds, auto_merge,
                 board_changed, shop_before, shop_after, source_slot, target_slot,
                 source_before, target_before, source_after, target_after,
                 efficiency_contract, efficiency_version, efficiency_evidence,
                 efficiency_prior_repeats, efficiency_reward) = row
                outcomes.append({
                    "contract_id": "tft.engine.action-outcome-event",
                    "engine_instance_id": engine_id, "episode_id": episode_id,
                    "player_id": player_id, "source_player_decision_sequence": sequence,
                    "event_id": event_id, "action_family": family, "action_type": action_type,
                    "execution_status": status, "status_reason": reason,
                    "mask_permitted": mask_ok, "preflight_accepted": preflight_ok,
                    "handler_applied": handler_applied, "decision_advanced": decision_advanced,
                    "effective_action": action, "catalog_champion_id": champion_id,
                    "candidate_unit_uuids": candidates, "affected_unit_uuids": affected,
                    "item_action_kind": item_kind, "item_id": item_id,
                    "first_component_id": first_component, "second_component_id": second_component,
                    "gold_before": gold_before, "gold_after": gold_after,
                    "xp_before": xp_before, "xp_after": xp_after,
                    "level_before": level_before, "level_after": level_after,
                    "action_cost": action_cost, "sale_proceeds": sale_proceeds,
                    "auto_merge": auto_merge, "strategic_board_changed": board_changed,
                    "shop_offer_uuids_before": shop_before, "shop_offer_uuids_after": shop_after,
                    "positioning_source_slot": source_slot, "positioning_target_slot": target_slot,
                    "positioning_source_uuid_before": source_before,
                    "positioning_target_uuid_before": target_before,
                    "positioning_source_uuid_after": source_after,
                    "positioning_target_uuid_after": target_after,
                    "action_efficiency_contract_id": efficiency_contract,
                    "action_efficiency_contract_version": efficiency_version,
                    "action_efficiency_evidence_available": efficiency_evidence,
                    "action_efficiency_prior_repeats": efficiency_prior_repeats,
                    "action_efficiency_reward": efficiency_reward,
                })
            delayed = []
            for row in delayed_rows:
                (event_id, causal_id, event_type, player_id, source_sequence,
                 observed_sequence, round_id, fact_source, transition_kind, unit_uuid,
                 related_uuid, resource, delta, identity_before, identity_after, is_delayed) = row
                delayed.append({
                    "event_id": event_id, "causal_event_id": causal_id,
                    "event_type": event_type, "player_id": player_id,
                    "source_player_decision_sequence": source_sequence,
                    "observed_player_decision_sequence": observed_sequence,
                    "round": round_id, "fact_source": fact_source,
                    "transition_kind": transition_kind, "unit_uuid": unit_uuid,
                    "related_unit_uuid": related_uuid, "resource": resource,
                    "delta": delta, "identity_before": identity_before,
                    "identity_after": identity_after, "delayed": is_delayed,
                })
            contexts.append({"engine_instance_id": engine_id, "episode_id": episode_id,
                             "action_outcome_events": outcomes, "delayed_consequences": delayed,
                             "temporal_history_complete": history_complete})
        return contexts

    def observe(self, action_contexts) -> dict[str, int]:
        counts = {name: 0 for name in _COUNTERS}
        native_rows = getattr(action_contexts, "action_efficiency_rows", None)
        if callable(native_rows):
            self._observe_contexts(self._native_contexts(action_contexts), counts)
            return counts
        native_validator = getattr(action_contexts, "validate_for_rollout", None)
        if callable(native_validator):
            native_validator()
            counts["native_carrier_uninspected"] = len(action_contexts) * 8
            return counts
        if not _sequence(action_contexts):
            raise TypeError("action_contexts must be a sequence")
        self._observe_contexts(action_contexts, counts)
        return counts


def summarize_action_efficiency(action_contexts) -> dict[str, int]:
    return ActionEfficiencyAuditor().observe(action_contexts)
