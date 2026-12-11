"""Versioned PPO reward contract with native, evidence-backed reward components."""
from __future__ import annotations

import hashlib
import json

import numpy as np
from collections.abc import Mapping, Sequence

REWARD_CONTRACT_ID = "tft.ppo.outcome-reward.v9"
REWARD_CONTRACT_VERSION = 9

_REWARD_CONTRACT_PAYLOAD = {
    "contract_id": REWARD_CONTRACT_ID,
    "version": REWARD_CONTRACT_VERSION,
    "action_reward": {
        "mode": "native_board_quality_plus_contextual_economy_plus_strategic_coherence_plus_opportunity_cost_plus_action_efficiency_plus_item_assignment",
        "owner": "RewardManager",
        "components": {
            "board_quality": {
                "source": "native_board_evaluation_without_strategy_context",
                "formula": "0.10*tanh((score_after-score_before)*stage_factor)/(1+action_cost/20)",
                "bounds": [-0.10, 0.10],
            },
            "opportunity_cost": {
                "contract_id": "tft.ppo.opportunity-cost-native",
                "contract_version": 1,
                "source": "same_snapshot_legal_shop_offers_and_physical_copy_progress",
                "formula": "0.01*tanh(2*(selected_copy_progress-best_forgone_copy_progress))",
                "candidate_scope": "successful BUY only; selected legal shop offer versus best other legal BUY offer",
                "copy_progress": "1/3 for first copy; 1/(3-owned_1star_copies) for 1-star progression; 1/(3*(3-owned_1star_copies)) when progressing toward another 2-star",
                "bounds": [-0.01, 0.01],
                "neutral_when": ["no competing legal BUY", "no measurable copy progression", "failed purchase", "invalid native evidence"],
                "no_double_counting": ["direct gold/interest belongs to economy", "realized board quality belongs to board reward", "reroll shop opportunity remains owned by economy"],
                "evaluator_independent": True,
            },
            "item_assignment": {
                "contract_id": "tft.ppo.item-assignment",
                "contract_version": 1,
                "source": "native_ItemEngine_catalog_item_stats_and_target_unit_profile",
                "actions": ["successful inventory equip", "successful craft-and-equip"],
                "formula": "0.012*tanh(2*(0.45*immediate_strength+0.35*composition_fit+0.20*role_alignment-0.45)*stage_factor)",
                "stage_factor": "clamp(0.90+0.04*(stage-1),0.90,1.20)",
                "bounds": [-0.012, 0.012],
                "neutral_when": ["anvil grant/selection", "failed or partial item operation", "missing or invalid native evidence", "non-item action"],
                "no_double_counting": ["crafting receives no second bonus", "combat and placement remain responsible for realized outcomes", "board quality remains independently owned"],
                "evaluator_independent": True,
            },
            "action_efficiency": {
                "contract_id": "tft.ppo.action-efficiency",
                "contract_version": 1,
                "source": "native_exact_action_identity_and_repeated_no_effect_status",
                "window": "last_8_player_decisions_within_engine_episode",
                "trigger": "third_or_later_exact_same_action_no_effect; excludes blocked_partial_pass_overridden_and_not_processed",
                "formula": "-0.002*min(prior_exact_no_effect_repeats-1,3)",
                "bounds": [-0.006, 0.0],
                "neutral_when": ["fewer_than_two_prior_exact_no_effects", "changed_action_parameters_or_candidate_identity", "changed_gold_xp_or_level_state", "action_applied", "blocked_or_partial_action", "PASS", "invalid_native_evidence"],
                "no_double_counting": ["no-effect actions have no applied board/economy effect", "combat and placement remain separately owned"],
                "evaluator_independent": True,
            },
            "strategic_coherence": {
                "contract_id": "tft.ppo.strategic-coherence",
                "contract_version": 1,
                "source": "native_deployed_board_catalog_traits",
                "inputs": ["active_trait_identity_before", "active_trait_identity_after", "units_and_upgrades", "equipped_items", "shop_and_bench_alternatives", "gold_and_level", "hp_and_stage", "causally_matched_board_change"],
                "components": ["continuity", "justified_pivot", "confirmed_unproductive_pivot", "confirmed_nonviable_persistence"],
                "bounds": [-0.01, 0.01],
                "evaluator_independent": True,
            },
            "temporal_coherence_transfer": {
                "source": "existing_native_strategic_coherence_reward_in_ActionOutcomeEvent",
                "trigger": "exclusively_attributable_native_composition_transition",
                "credit": "original_source_transition_before_GAE_and_PPO_optimization",
                "fallback": "restore_original_immediate_contribution_before_GAE_when_no_exclusive_consequence_arrives",
                "bounds": [-0.01, 0.01],
                "additional_reward": False,
                "exactly_once": True,
            },
            "economy": {
                "contract_id": "tft.ppo.economic-contextual",
                "contract_version": 1,
                "source": "native_economy_engine_and_actionable_shop_state",
                "components": ["next_resolution_interest_potential_delta", "productive_xp_level_progress", "actionable_shop_opportunity_delta"],
                "formula": {
                    "interest": "clamp(0.01*(interest_after-interest_before), -0.025, 0.025); applied to buy/sell, useful rerolls, or capacity-pressured XP",
                    "xp": "0.015*tanh((level_progress_after-level_progress_before)*capacity_pressure*stabilization_pressure*stage_factor)",
                    "shop_opportunity": "0.02*tanh((actionable_upgrade_score_after-actionable_upgrade_score_before)*stabilization_pressure*stage_factor)",
                    "total": "clamp(interest + xp + shop_opportunity, -0.05, 0.05)",
                },
                "context": {
                    "capacity_pressure": "1 only when board_count >= level and a native bench reserve or actionable shop reserve exists",
                    "stabilization_pressure": "clamp(1+(100-hp)/200+max(0,-board_quality_before)*0.10+0.02*min(loss_streak,5)-0.01*min(win_streak,5),1,1.5)",
                    "stage_factor": "clamp(0.90+0.04*(stage-1),0.90,1.20)",
                    "actionable_upgrade_score": "affordable shop copies that advance owned native copy progress toward the next star; no planner/Evaluator score",
                },
                "bounds": [-0.05, 0.05],
                "credit": "same_action_transition",
                "evaluator_independent": True,
            },
        },
        "bounds": [-0.188, 0.182],
        "credit": "same_action_transition",
    },
    "combat_reward": {
        "contract_id": "tft.ppo.combat-native",
        "contract_version": 1,
        "owner": "TFTLobby::step",
        "source": "resolved_native_pvp_outcome",
        "components": ["outcome", "damage_dealt", "damage_taken", "own_survivors", "enemy_survivors"],
        "formula": "outcome=(won?2:-2); damage_dealt=min(tanh(damage/10),1); damage_taken=-min(tanh(damage_taken/15),0.75); own_survivors=min(own_alive*0.05,0.25); enemy_survivors=-min(enemy_alive*0.05,0.25)",
        "bounds": [-3.0, 3.25],
        "neutral_when": ["missing or invalid native combat evidence"],
        "credit": "once_per_player_per_resolved_pvp_round",
    },
    "placement_reward": {
        "owner": "TFTLobby::step",
        "source": "validated_final_placement",
        "credit": "once_per_player_when_placement_becomes_known",
        "formula": "1 - 2 * (placement - 1) / (lobby_size - 1)",
    },
    "invalid_transition": "contract_failure_not_player_reward",
    "temporal_credit": {
        "algorithm": "per_agent_gae",
        "validity_boundary": "invalid_transition_breaks_recursion",
    },
}


def _canonical_hash(payload: Mapping) -> str:
    encoded = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


REWARD_CONTRACT_HASH = _canonical_hash(_REWARD_CONTRACT_PAYLOAD)


def build_reward_checkpoint_contract() -> dict:
    return {
        "contract_id": REWARD_CONTRACT_ID,
        "version": REWARD_CONTRACT_VERSION,
        "sha256": REWARD_CONTRACT_HASH,
    }


def validate_reward_checkpoint_contract(manifest: Mapping) -> None:
    if not isinstance(manifest, Mapping):
        raise TypeError("reward_contract do checkpoint deve ser um mapping.")
    expected = build_reward_checkpoint_contract()
    if dict(manifest) != expected:
        raise ValueError(
            "reward_contract incompatível: "
            f"esperado {expected}, recebido {dict(manifest)}."
        )


def validate_reward_batch_components(
    rewards,
    action_rewards,
    combat_rewards,
    placement_rewards,
    *,
    expected_shape,
    tolerance: float = 1e-5,
) -> None:
    """Validate native PPO reward decomposition without rebuilding player rows."""
    if not np.isfinite(tolerance) or tolerance <= 0.0:
        raise ValueError("tolerance deve ser positivo e finito.")
    arrays = {
        "rewards": rewards,
        "action_rewards": action_rewards,
        "combat_rewards": combat_rewards,
        "placement_rewards": placement_rewards,
    }
    for name, values in arrays.items():
        if not isinstance(values, np.ndarray):
            raise TypeError(f"{name} deve permanecer no carrier NumPy nativo.")
        if values.dtype != np.float32 or values.shape != tuple(expected_shape):
            raise ValueError(
                f"{name} deve ser float32 com shape {tuple(expected_shape)}; "
                f"recebido {values.dtype} {values.shape}."
            )
        if not values.flags.c_contiguous:
            raise ValueError(f"{name} deve permanecer contíguo.")
        if not np.isfinite(values).all():
            raise ValueError(f"{name} contém valor não finito.")
    components = action_rewards + combat_rewards + placement_rewards
    if not np.allclose(rewards, components, rtol=0.0, atol=tolerance):
        raise ValueError("Reward total diverge da soma action + combat + placement.")


def validate_native_action_event_contexts(contexts, *, expected_lobbies: int) -> None:
    """Validate native event carriers without materializing Python event mappings."""
    native_validator = getattr(contexts, "validate_for_rollout", None)
    if callable(native_validator):
        if len(contexts) != expected_lobbies:
            raise ValueError("Native rollout action contexts must contain one row per lobby.")
        native_validator()
        return
    if (
        isinstance(contexts, (str, bytes))
        or not hasattr(contexts, "__len__")
        or not hasattr(contexts, "__getitem__")
        or len(contexts) != expected_lobbies
    ):
        raise ValueError("Native rollout action contexts must contain one row per lobby.")

    for lobby_index, context in enumerate(contexts):
        if not isinstance(context, Mapping):
            raise TypeError(f"Native action context {lobby_index} must be a mapping.")
        engine_id = context.get("engine_instance_id")
        episode_id = context.get("episode_id")
        decision_sequence = context.get("decision_sequence")
        player_sequences = context.get("player_decision_sequences")
        if (
            context.get("contract_id") != "tft.engine.action-context"
            or context.get("contract_version") != 1
            or not isinstance(engine_id, str) or not engine_id.strip()
            or isinstance(episode_id, bool) or not isinstance(episode_id, int) or episode_id < 0
            or isinstance(decision_sequence, bool) or not isinstance(decision_sequence, int) or decision_sequence <= 0
            or not isinstance(player_sequences, Sequence)
            or isinstance(player_sequences, (str, bytes))
            or len(player_sequences) != 8
        ):
            raise ValueError(f"Native action context {lobby_index} has invalid identity/contract.")
        traces = context.get("action_traces")
        outcomes = context.get("action_outcome_events")
        temporal_events = context.get("temporal_events")
        temporal_history_complete = context.get("temporal_history_complete")
        if (
            not isinstance(traces, Sequence) or isinstance(traces, (str, bytes)) or len(traces) != 8
            or not isinstance(outcomes, Sequence) or isinstance(outcomes, (str, bytes)) or len(outcomes) != 8
            or not isinstance(temporal_events, Sequence) or isinstance(temporal_events, (str, bytes))
            or not isinstance(temporal_history_complete, bool)
        ):
            raise ValueError(f"Native action context {lobby_index} has incomplete event rows.")

        action_ids = set()
        for player_id, (trace, event) in enumerate(zip(traces, outcomes, strict=True)):
            if not isinstance(trace, Mapping) or not isinstance(event, Mapping):
                raise TypeError(f"Native action event row {lobby_index}/{player_id} must be mappings.")
            source_sequence = event.get("source_player_decision_sequence")
            outcome_sequence = event.get("outcome_player_decision_sequence")
            expected_id = (
                f"{engine_id}/episode/{episode_id}/decision/{source_sequence}/"
                f"player/{player_id}/action"
            )
            affected = event.get("affected_unit_uuids")
            if (
                event.get("contract_id") != "tft.engine.action-outcome-event"
                or event.get("contract_version") != 1
                or event.get("engine_instance_id") != engine_id
                or event.get("episode_id") != episode_id
                or event.get("player_id") != player_id
                or isinstance(source_sequence, bool) or not isinstance(source_sequence, int) or source_sequence < 0
                or isinstance(outcome_sequence, bool) or not isinstance(outcome_sequence, int)
                or outcome_sequence <= source_sequence
                or outcome_sequence != player_sequences[player_id]
                or event.get("event_id") != expected_id
                or not isinstance(event.get("mask_permitted"), bool)
                or event.get("preflight_accepted") is not True
                or event.get("decision_advanced") is not True
                or not isinstance(event.get("handler_applied"), bool)
                or not isinstance(event.get("status_reason"), str) or not event["status_reason"].strip()
                or not isinstance(event.get("execution_status"), str) or not event["execution_status"].strip()
                or event.get("requested_action") != trace.get("requested_action")
                or event.get("effective_action") != trace.get("effective_action")
                or event.get("normalized_action") != event.get("requested_action")
                or not isinstance(affected, Sequence) or isinstance(affected, (str, bytes))
            ):
                raise ValueError(f"Native ActionOutcomeEvent {lobby_index}/{player_id} is misaligned.")
            expected_status = (
                "applied" if event["handler_applied"] else
                ("not_processed" if event["status_reason"] == "player_eliminated" else
                 ("partial" if len(affected) else "no_effect"))
            )
            if event["execution_status"] != expected_status:
                raise ValueError(f"Native ActionOutcomeEvent {lobby_index}/{player_id} has inconsistent execution status.")

            efficiency_reward = event.get("action_efficiency_reward")
            efficiency_repeats = event.get("action_efficiency_prior_repeats")
            efficiency_evidence = event.get("action_efficiency_evidence_available")
            if (
                event.get("action_efficiency_contract_id") != "tft.ppo.action-efficiency"
                or event.get("action_efficiency_contract_version") != 1
                or not isinstance(efficiency_evidence, bool)
                or isinstance(efficiency_repeats, bool) or not isinstance(efficiency_repeats, int)
                or not 0 <= efficiency_repeats <= 8
                or isinstance(efficiency_reward, bool)
                or not isinstance(efficiency_reward, (int, float))
                or not np.isfinite(float(efficiency_reward))
                or not -0.006 <= float(efficiency_reward) <= 0.0
            ):
                raise ValueError(f"Native action-efficiency contract {lobby_index}/{player_id} is invalid.")
            expected_efficiency_reward = (
                -0.002 * min(efficiency_repeats - 1, 3) if efficiency_repeats >= 2 else 0.0
            )
            if efficiency_evidence:
                if (
                    event["execution_status"] != "no_effect"
                    or event["handler_applied"]
                    or event.get("action_type") == 6
                    or not event["mask_permitted"]
                    or not event["preflight_accepted"]
                    or event.get("status_reason") in {
                        "anti_loop_blocked", "board_capacity_limit", "action_mask_blocked",
                        "preflight_rejected", "invalid_action", "player_eliminated",
                    }
                    or efficiency_repeats < 2
                    or abs(float(efficiency_reward) - expected_efficiency_reward) > 1e-9
                ):
                    raise ValueError(f"Native action-efficiency evidence {lobby_index}/{player_id} is inconsistent.")
            elif abs(float(efficiency_reward)) > 1e-12:
                raise ValueError(f"Unavailable action-efficiency evidence {lobby_index}/{player_id} is not neutral.")

            opportunity_fields = (
                "opportunity_cost_selected_value", "opportunity_cost_forgone_value",
                "opportunity_cost_margin", "opportunity_cost_reward",
            )
            opportunity_values = [event.get(key) for key in opportunity_fields]
            opportunity_contract_valid = (
                event.get("opportunity_cost_contract_id") == "tft.ppo.opportunity-cost-native"
                and event.get("opportunity_cost_contract_version") == 1
                and isinstance(event.get("opportunity_cost_evidence_available"), bool)
                and all(
                    isinstance(value, (int, float)) and not isinstance(value, bool)
                    and np.isfinite(float(value))
                    for value in opportunity_values
                )
            )
            if not opportunity_contract_valid:
                raise ValueError(f"Native opportunity-cost contract {lobby_index}/{player_id} is invalid.")
            selected_value, forgone_value, margin, opportunity_reward = map(float, opportunity_values)
            if not event["opportunity_cost_evidence_available"]:
                if (
                    event.get("opportunity_cost_selected_champion_id") != -1
                    or event.get("opportunity_cost_selected_shop_slot") != -1
                    or event.get("opportunity_cost_forgone_champion_id") != -1
                    or event.get("opportunity_cost_forgone_shop_slot") != -1
                    or event.get("opportunity_cost_alternatives_considered") != 0
                    or any(abs(value) > 1e-9 for value in opportunity_values)
                ):
                    raise ValueError(f"Unavailable opportunity-cost evidence {lobby_index}/{player_id} is not neutral.")
            else:
                selected_slot = event.get("opportunity_cost_selected_shop_slot")
                forgone_slot = event.get("opportunity_cost_forgone_shop_slot")
                alternatives = event.get("opportunity_cost_alternatives_considered")
                expected_margin = selected_value - forgone_value
                expected_reward = 0.01 * float(np.tanh(2.0 * expected_margin))
                if (
                    event.get("action_type") != 0 or not event["handler_applied"]
                    or event.get("opportunity_cost_selected_champion_id", -1) < 0
                    or event.get("opportunity_cost_forgone_champion_id", -1) < 0
                    or isinstance(selected_slot, bool) or not isinstance(selected_slot, int)
                    or not 0 <= selected_slot < 5
                    or isinstance(forgone_slot, bool) or not isinstance(forgone_slot, int)
                    or not 0 <= forgone_slot < 5 or selected_slot == forgone_slot
                    or isinstance(alternatives, bool) or not isinstance(alternatives, int)
                    or alternatives < 1
                    or not 0.0 <= selected_value <= 1.0
                    or not 0.0 <= forgone_value <= 1.0
                    or (selected_value <= 0.0 and forgone_value <= 0.0)
                    or abs(margin - expected_margin) > 1e-6
                    or abs(opportunity_reward - expected_reward) > 1e-6
                ):
                    raise ValueError(f"Native opportunity-cost evidence {lobby_index}/{player_id} is inconsistent.")
            progression_evidence = event.get("unit_progression_evidence_available")
            progression_before = event.get("unit_progression_copies_before_by_star")
            progression_after = event.get("unit_progression_copies_after_by_star")
            progression_numeric = (
                event.get("unit_progression_progress_before"),
                event.get("unit_progression_progress_after"),
                event.get("unit_progression_progress_delta"),
                event.get("unit_progression_sale_context_multiplier"),
                event.get("unit_progression_reward"),
            )
            progression_flags = (
                event.get("unit_progression_pair_formed"),
                event.get("unit_progression_pair_broken"),
                event.get("unit_progression_upgrade_completed"),
                event.get("unit_progression_upgraded_unit_removed"),
                event.get("unit_progression_sale_restricted"),
                event.get("unit_progression_bench_capacity_relieved"),
            )
            if (
                event.get("unit_progression_contract_id") != "tft.ppo.unit-progression-native"
                or event.get("unit_progression_contract_version") != 1
                or not isinstance(progression_evidence, bool)
                or not isinstance(progression_before, Sequence)
                or isinstance(progression_before, (str, bytes)) or len(progression_before) != 4
                or not isinstance(progression_after, Sequence)
                or isinstance(progression_after, (str, bytes)) or len(progression_after) != 4
                or any(isinstance(v, bool) or not isinstance(v, int) or not 0 <= v <= 99
                       for v in list(progression_before[1:]) + list(progression_after[1:]))
                or progression_before[0] != 0 or progression_after[0] != 0
                or not all(isinstance(v, bool) for v in progression_flags)
                or not all(isinstance(v, (int, float)) and not isinstance(v, bool)
                           and np.isfinite(float(v)) for v in progression_numeric)
                or not 0.5 <= float(progression_numeric[3]) <= 1.5
                or not -0.01 <= float(progression_numeric[4]) <= 0.004
            ):
                raise ValueError(f"Native unit-progression contract {lobby_index}/{player_id} is invalid.")
            if progression_evidence:
                before_equiv = progression_before[1] + 3 * progression_before[2] + 9 * progression_before[3]
                after_equiv = progression_after[1] + 3 * progression_after[2] + 9 * progression_after[3]
                pair_formed = (
                    progression_before[1] % 3 == 1 and progression_after[1] % 3 == 2
                ) or (
                    progression_before[2] % 3 == 1 and progression_after[2] % 3 == 2
                )
                pair_broken = (
                    progression_before[1] % 3 == 2 and progression_after[1] % 3 == 1
                ) or (
                    progression_before[2] % 3 == 2 and progression_after[2] % 3 == 1
                )
                upgrade = progression_after[2] > progression_before[2] or progression_after[3] > progression_before[3]
                upgraded_removed = progression_after[2] < progression_before[2] or progression_after[3] < progression_before[3]
                expected_progress_reward = 0.0
                if event.get("action_type") == 5:
                    severity = (1.0 if pair_broken else 0.0)
                    if progression_after[2] < progression_before[2]:
                        severity += 1.5
                    if progression_after[3] < progression_before[3]:
                        severity += 2.0
                    if severity > 0.0:
                        expected_progress_reward = -0.002 * severity * float(progression_numeric[3]) * (
                            1.5 if progression_flags[4] else 1.0
                        )
                    if progression_flags[5]:
                        expected_progress_reward += 0.001
                    expected_progress_reward = min(0.004, max(-0.01, expected_progress_reward))
                if (
                    not event.get("handler_applied")
                    or event.get("action_type") not in (0, 5)
                    or (progression_flags[5] and event.get("action_type") != 5)
                    or int(event.get("unit_progression_champion_id", -1)) < 0
                    or abs(float(progression_numeric[0]) - before_equiv / 9.0) > 1e-6
                    or abs(float(progression_numeric[1]) - after_equiv / 9.0) > 1e-6
                    or abs(float(progression_numeric[2]) - (after_equiv - before_equiv) / 9.0) > 1e-6
                    or progression_flags[0] != pair_formed
                    or progression_flags[1] != pair_broken
                    or progression_flags[2] != upgrade
                    or progression_flags[3] != upgraded_removed
                    or abs(float(progression_numeric[4]) - expected_progress_reward) > 1e-6
                ):
                    raise ValueError(f"Native unit-progression evidence {lobby_index}/{player_id} is inconsistent.")
            elif (
                int(event.get("unit_progression_champion_id", -1)) != -1
                or list(progression_before) != [0, 0, 0, 0]
                or list(progression_after) != [0, 0, 0, 0]
                or any(abs(float(v)) > 1e-12 for v in progression_numeric[:3] + (progression_numeric[4],))
                or abs(float(progression_numeric[3]) - 1.0) > 1e-12
                or any(progression_flags)
            ):
                raise ValueError(f"Unavailable unit-progression evidence {lobby_index}/{player_id} is not neutral.")

            action_ids.add(event["event_id"])

        temporal_ids = set()
        previous_sequence = 0
        for event in temporal_events:
            if not isinstance(event, Mapping):
                raise TypeError(f"Native TemporalEvent in lobby {lobby_index} must be a mapping.")
            sequence = event.get("global_sequence")
            event_id = event.get("event_id")
            if (
                event.get("contract_id") != "tft.engine.temporal-event"
                or event.get("contract_version") != 1
                or event.get("engine_instance_id") != engine_id
                or event.get("episode_id") != episode_id
                or not isinstance(event_id, str) or not event_id.strip()
                or isinstance(sequence, bool) or not isinstance(sequence, int)
                or sequence <= previous_sequence
                or event_id in temporal_ids
            ):
                raise ValueError(f"Native TemporalEvent in lobby {lobby_index} has invalid identity/order.")
            previous_sequence = sequence
            temporal_ids.add(event_id)
            if event.get("delayed") and event.get("causal_event_id"):
                source_sequence = event.get("source_player_decision_sequence")
                observed_sequence = event.get("observed_player_decision_sequence")
                if (
                    isinstance(source_sequence, bool) or not isinstance(source_sequence, int)
                    or isinstance(observed_sequence, bool) or not isinstance(observed_sequence, int)
                    or source_sequence >= observed_sequence
                ):
                    raise ValueError(f"Delayed TemporalEvent in lobby {lobby_index} has invalid causal sequence.")
        if not action_ids.issubset(temporal_ids):
            raise ValueError(f"Temporal history in lobby {lobby_index} omits ActionOutcomeEvents.")


class RewardOutcomeLedger:
    """Cross-step deduplication for native combat and terminal-placement credits."""

    def __init__(self, lobby_count: int, *, players_per_lobby: int = 8, tolerance: float = 1e-5):
        if isinstance(lobby_count, bool) or lobby_count <= 0:
            raise ValueError("lobby_count deve ser positivo.")
        if players_per_lobby != 8:
            raise ValueError("Reward Contract v1 exige oito jogadores por lobby.")
        if not np.isfinite(tolerance) or tolerance <= 0.0:
            raise ValueError("tolerance deve ser positivo e finito.")
        self._lobby_count = int(lobby_count)
        self._players_per_lobby = int(players_per_lobby)
        self._tolerance = float(tolerance)
        self._scopes = [None] * self._lobby_count
        self._last_combat_round = np.full(
            (self._lobby_count, self._players_per_lobby), -1, dtype=np.int64
        )
        self._placement_credited = np.zeros(
            (self._lobby_count, self._players_per_lobby), dtype=np.bool_
        )

    def validate_and_record(self, contexts, combat_rewards, placement_rewards) -> None:
        expected_shape = (self._lobby_count, self._players_per_lobby)
        for name, values in (("combat_rewards", combat_rewards), ("placement_rewards", placement_rewards)):
            if (
                not isinstance(values, np.ndarray)
                or values.dtype != np.float32
                or values.shape != expected_shape
                or not values.flags.c_contiguous
                or not np.isfinite(values).all()
            ):
                raise ValueError(f"{name} must be a finite contiguous float32 native carrier {expected_shape}.")
        if (
            isinstance(contexts, (str, bytes))
            or not hasattr(contexts, "__len__")
            or not hasattr(contexts, "__getitem__")
            or len(contexts) != self._lobby_count
        ):
            raise ValueError("Reward outcome contexts must contain one indexed row per lobby.")

        native_identity = (
            callable(getattr(contexts, "engine_instance_id", None))
            and callable(getattr(contexts, "episode_id", None))
            and (
                callable(getattr(contexts, "combat_reward_round", None))
                or callable(getattr(contexts, "round", None))
            )
        )
        if native_identity and len(contexts) != self._lobby_count:
            raise ValueError("Reward outcome contexts must contain one row per lobby.")
        if native_identity:
            # Native carriers own validation of their packed rows. Do not use
            # __getitem__ here: it is the cold mapping materializer and would
            # rebuild every lobby's event dictionaries on the PPO hot path.
            # The Trainer validates the carrier once at the native PPO input
            # boundary. Revalidating here would duplicate a full native scan
            # for every reward-ledger update on the hot path.
            completeness_accessor = getattr(contexts, "temporal_history_complete", None)
            if callable(completeness_accessor):
                for lobby_index in range(self._lobby_count):
                    if not isinstance(completeness_accessor(lobby_index), bool):
                        raise ValueError("Native temporal history completeness must be boolean.")
        for lobby_index in range(self._lobby_count):
            if native_identity:
                engine_id = contexts.engine_instance_id(lobby_index)
                episode_id = contexts.episode_id(lobby_index)
                round_accessor = getattr(contexts, "combat_reward_round", None)
                if not callable(round_accessor):
                    round_accessor = contexts.round
                round_number = round_accessor(lobby_index)
            else:
                context = contexts[lobby_index]
                if not isinstance(context, Mapping):
                    raise TypeError(f"Reward outcome context {lobby_index} must be a mapping.")
                engine_id = context.get("engine_instance_id")
                episode_id = context.get("episode_id")
                round_number = context.get("combat_reward_round", context.get("round"))
            if (
                not isinstance(engine_id, str) or not engine_id.strip()
                or isinstance(episode_id, bool) or not isinstance(episode_id, int) or episode_id < 0
                or isinstance(round_number, bool) or not isinstance(round_number, int) or round_number <= 0
            ):
                raise ValueError(f"Reward outcome context {lobby_index} has invalid episode/round identity.")
            scope = (engine_id, episode_id)
            if self._scopes[lobby_index] != scope:
                self._scopes[lobby_index] = scope
                self._last_combat_round[lobby_index].fill(-1)
                self._placement_credited[lobby_index].fill(False)

            combat_players = np.flatnonzero(
                np.abs(combat_rewards[lobby_index]) > self._tolerance
            )
            if combat_players.size:
                if np.any(self._last_combat_round[lobby_index, combat_players] == round_number):
                    raise ValueError(
                        f"Combat reward duplicated in round {round_number} for lobby {lobby_index}."
                    )
                self._last_combat_round[lobby_index, combat_players] = round_number

            placement_players = np.flatnonzero(
                np.abs(placement_rewards[lobby_index]) > self._tolerance
            )
            if placement_players.size:
                if self._placement_credited[lobby_index, placement_players].any():
                    raise ValueError(
                        f"Terminal placement reward duplicated in episode {episode_id} for lobby {lobby_index}."
                    )
                self._placement_credited[lobby_index, placement_players] = True
