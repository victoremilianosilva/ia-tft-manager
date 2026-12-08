"""Conservative native action-efficiency diagnostics for PPO rollouts.

Diagnostics only: missing or ambiguous effects are not negative rewards. Blocked
handlers, strategic waiting and delayed benefits must never be punished by absence
of immediate state change alone.
"""
from __future__ import annotations

from collections import OrderedDict, deque
from collections.abc import Mapping, Sequence


_COUNTERS = (
    "applied", "applied_without_observable_progress", "no_effect", "blocked",
    "partial", "not_processed", "neutral_pass", "inconclusive",
    "repeated_no_op", "observable_progress", "native_carrier_uninspected",
)
_BLOCK_REASONS = {
    "anti_loop_blocked", "board_capacity_limit", "action_mask_blocked",
    "preflight_rejected", "invalid_action",
}


def _integer(value):
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def _signature(event: Mapping) -> tuple:
    action = event.get("effective_action")
    if not isinstance(action, Sequence) or isinstance(action, (str, bytes)) or len(action) != 6:
        return ()
    return (
        tuple(action), event.get("catalog_champion_id", -1),
        event.get("item_action_kind", ""), event.get("item_id", ""),
        event.get("first_component_id", ""), event.get("second_component_id", ""),
    )


def _has_observable_progress(event: Mapping) -> bool:
    if any(event.get(before) != event.get(after) for before, after in (
        ("gold_before", "gold_after"), ("xp_before", "xp_after"),
        ("level_before", "level_after"),
    )):
        return True
    affected = event.get("affected_unit_uuids")
    if isinstance(affected, Sequence) and not isinstance(affected, (str, bytes)) and affected:
        return True
    if isinstance(event.get("item_action_kind"), str) and event["item_action_kind"].strip():
        return True
    return event.get("strategic_board_changed") is True


class ActionEfficiencyAuditor:
    """Bounded rolling diagnostics keyed by exact Engine/episode/player identity."""

    def __init__(self, *, history_size: int = 8, max_players: int = 4096):
        if not _integer(history_size) or history_size < 2 or not _integer(max_players) or max_players < 8:
            raise ValueError("history_size/max_players outside supported bounds")
        self._history_size = history_size
        self._max_players = max_players
        self._recent_no_ops = OrderedDict()

    def _observe_contexts(self, contexts, counts):
        for context in contexts:
            if not isinstance(context, Mapping):
                counts["inconclusive"] += 8
                continue
            engine_id, episode_id = context.get("engine_instance_id"), context.get("episode_id")
            outcomes = context.get("action_outcome_events")
            if (
                not isinstance(engine_id, str) or not engine_id.strip()
                or not _integer(episode_id)
                or not isinstance(outcomes, Sequence)
                or isinstance(outcomes, (str, bytes)) or len(outcomes) != 8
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
                    or event.get("engine_instance_id") != engine_id
                    or event.get("episode_id") != episode_id
                    or event.get("player_id") != player_id
                    or not _integer(sequence)
                    or event.get("event_id") != expected_id
                    or not isinstance(action, Sequence)
                    or isinstance(action, (str, bytes)) or len(action) != 6
                    or not isinstance(event.get("execution_status"), str)
                    or not isinstance(event.get("handler_applied"), bool)
                    or event.get("decision_advanced") is not True
                ):
                    counts["inconclusive"] += 1
                    continue
                reason, status = event.get("status_reason", ""), event["execution_status"]
                if event.get("mask_permitted") is False or event.get("preflight_accepted") is not True or reason in _BLOCK_REASONS:
                    counts["blocked"] += 1
                    continue
                if status == "not_processed" or reason == "player_eliminated":
                    counts["not_processed"] += 1
                    continue
                if status == "partial":
                    counts["partial"] += 1
                    continue
                if status == "no_effect":
                    counts["no_effect"] += 1
                    signature = _signature(event)
                    if signature:
                        key = (engine_id, episode_id, player_id)
                        previous = self._recent_no_ops.get(key)
                        if previous is not None and signature in previous:
                            counts["repeated_no_op"] += 1
                        if previous is None:
                            previous = deque(maxlen=self._history_size)
                            self._recent_no_ops[key] = previous
                        previous.append(signature)
                        self._recent_no_ops.move_to_end(key)
                        while len(self._recent_no_ops) > self._max_players:
                            self._recent_no_ops.popitem(last=False)
                    continue
                if status != "applied" or not event["handler_applied"]:
                    counts["inconclusive"] += 1
                    continue
                if int(action[0]) == 6:
                    counts["neutral_pass"] += 1
                    continue
                counts["applied"] += 1
                if _has_observable_progress(event):
                    counts["observable_progress"] += 1
                else:
                    counts["applied_without_observable_progress"] += 1

    @staticmethod
    def _native_contexts(carrier):
        # C++ validates packed identity/offset invariants and exports only 23 fixed
        # facts per player. No full to_dict(), traces, temporal vectors or snapshots.
        batches = carrier.action_efficiency_rows()
        contexts = []
        for engine_id, episode_id, rows in batches:
            outcomes = []
            for row in rows:
                (player_id, sequence, event_id, status, reason, mask_ok, preflight_ok,
                 handler_applied, decision_advanced, action, champion_id, item_kind,
                 item_id, first_component, second_component, gold_before, gold_after,
                 xp_before, xp_after, level_before, level_after, affected, board_changed) = row
                outcomes.append({
                    "contract_id": "tft.engine.action-outcome-event",
                    "engine_instance_id": engine_id, "episode_id": episode_id,
                    "player_id": player_id, "source_player_decision_sequence": sequence,
                    "event_id": event_id, "execution_status": status, "status_reason": reason,
                    "mask_permitted": mask_ok, "preflight_accepted": preflight_ok,
                    "handler_applied": handler_applied, "decision_advanced": decision_advanced,
                    "effective_action": action, "catalog_champion_id": champion_id,
                    "item_action_kind": item_kind, "item_id": item_id,
                    "first_component_id": first_component, "second_component_id": second_component,
                    "gold_before": gold_before, "gold_after": gold_after,
                    "xp_before": xp_before, "xp_after": xp_after,
                    "level_before": level_before, "level_after": level_after,
                    "affected_unit_uuids": ("native",) if affected else (),
                    "strategic_board_changed": board_changed,
                })
            contexts.append({"engine_instance_id": engine_id, "episode_id": episode_id,
                             "action_outcome_events": outcomes})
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
        if not isinstance(action_contexts, Sequence) or isinstance(action_contexts, (str, bytes)):
            raise TypeError("action_contexts must be a sequence")
        self._observe_contexts(action_contexts, counts)
        return counts


def summarize_action_efficiency(action_contexts) -> dict[str, int]:
    return ActionEfficiencyAuditor().observe(action_contexts)
