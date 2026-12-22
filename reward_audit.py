"""Causal provenance checks for native PPO reward components."""
from __future__ import annotations

import math
from typing import Any, Mapping, Sequence

import numpy as np
from reward_contract import REWARD_CONTRACT_HASH, build_reward_checkpoint_contract


REWARD_AUDIT_CONTRACT_ID = "tft.ppo.reward-audit.v6"
REWARD_AUDIT_CONTRACT_VERSION = 6
BOARD_QUALITY_SHADOW_CONTRACT_ID = "tft.ppo.board-quality-shadow"
BOARD_QUALITY_SHADOW_CONTRACT_VERSION = 1
OPPORTUNITY_COST_CONTRACT_ID = "tft.ppo.opportunity-cost-native"
OPPORTUNITY_COST_CONTRACT_VERSION = 1
ACQUISITION_REWARD_CONTRACT_ID = "tft.ppo.acquisition-native"
ACQUISITION_REWARD_CONTRACT_VERSION = 1
UNIT_PROGRESSION_CONTRACT_ID = "tft.ppo.unit-progression-native"
UNIT_PROGRESSION_CONTRACT_VERSION = 1


def _reward_component_status(evidence_available: bool, value: float, tolerance: float = 1e-6) -> str:
    """Distinguish an evidenced zero from a component with no usable evidence."""
    if evidence_available is not True:
        return "no_evidence"
    return "zero_with_evidence" if abs(float(value)) <= tolerance else "available"


def _board_quality_shadow_reward(
    score_before: float, score_after: float, action_cost: int, stage: int
) -> float:
    delta = score_after - score_before
    stage_factor = min(1.20, max(0.90, 0.90 + 0.04 * (stage - 1)))
    cost_factor = 1.0 / (1.0 + action_cost / 20.0)
    return min(0.10, max(-0.10, 0.10 * math.tanh(delta * stage_factor) * cost_factor))

def _native_opportunity_cost_components(
    *, action_type: int, evidence_available: bool, handler_applied: bool,
    selected_champion_id: int, selected_shop_slot: int,
    forgone_champion_id: int, forgone_shop_slot: int,
    alternatives_considered: int, selected_value: float,
    forgone_value: float, margin: float, reward: float,
) -> dict[str, float]:
    if not isinstance(evidence_available, bool) or not isinstance(handler_applied, bool):
        raise ValueError("Opportunity-cost evidence flags must be booleans.")
    numeric = (selected_value, forgone_value, margin, reward)
    if not all(math.isfinite(float(value)) for value in numeric):
        raise ValueError("Opportunity-cost values must be finite.")
    if (
        selected_value < 0.0 or selected_value > 1.0
        or forgone_value < 0.0 or forgone_value > 1.0
        or alternatives_considered < 0
    ):
        raise ValueError("Opportunity-cost values/count are outside contract bounds.")
    if not evidence_available:
        if (
            selected_champion_id != -1 or selected_shop_slot != -1
            or forgone_champion_id != -1 or forgone_shop_slot != -1
            or alternatives_considered != 0
            or any(abs(float(value)) > 1e-9 for value in numeric)
        ):
            raise ValueError("Unavailable opportunity-cost evidence must be completely neutral.")
        return {"selected_value": 0.0, "forgone_value": 0.0, "margin": 0.0, "total": 0.0}
    if (
        action_type != 0 or not handler_applied or alternatives_considered < 1
        or selected_champion_id < 0 or not 0 <= selected_shop_slot < 5
        or forgone_champion_id < 0 or not 0 <= forgone_shop_slot < 5
        or selected_shop_slot == forgone_shop_slot
        or (selected_value <= 0.0 and forgone_value <= 0.0)
    ):
        raise ValueError("Opportunity-cost evidence lacks a comparable legal BUY alternative.")
    expected_margin = selected_value - forgone_value
    expected_reward = 0.01 * math.tanh(2.0 * expected_margin)
    if abs(float(margin) - expected_margin) > 1e-6:
        raise ValueError("Opportunity-cost margin diverges from selected/forgone values.")
    if abs(float(reward) - expected_reward) > 1e-6:
        raise ValueError("Opportunity-cost reward diverges from the versioned formula.")
    return {
        "selected_value": float(selected_value),
        "forgone_value": float(forgone_value),
        "margin": expected_margin,
        "total": expected_reward,
    }


def _native_acquisition_reward_components(
    *, action_type: int, evidence_available: bool, handler_applied: bool,
    champion_id: int, shop_slot: int, selected_copy_value: float,
    composition_fit: float, intent_fit: float, board_contribution: float,
    synergy_contribution: float, effective_value: float, reward: float,
) -> dict[str, float]:
    flags = (evidence_available, handler_applied)
    if not all(isinstance(value, bool) for value in flags):
        raise ValueError("Acquisition evidence flags must be booleans.")
    values = (selected_copy_value, composition_fit, intent_fit, board_contribution,
              synergy_contribution, effective_value, reward)
    if not all(math.isfinite(float(value)) for value in values):
        raise ValueError("Acquisition reward values must be finite.")
    if (not 0.0 <= selected_copy_value <= 1.0 or
        any(not 0.0 <= value <= 1.0 for value in
            (composition_fit, intent_fit, board_contribution, synergy_contribution)) or
        not 0.0 <= effective_value <= 1.0 or not 0.0 <= reward <= 0.01):
        raise ValueError("Acquisition reward values are outside contract bounds.")
    if not evidence_available:
        if (champion_id != -1 or shop_slot != -1 or any(abs(float(v)) > 1e-9 for v in values)):
            raise ValueError("Unavailable acquisition evidence must be neutral.")
        return {"selected_copy_value": 0.0, "effective_value": 0.0, "total": 0.0}
    if action_type != 0 or not handler_applied or champion_id < 0 or not 0 <= shop_slot < 5 or selected_copy_value <= 0.0:
        raise ValueError("Acquisition evidence requires a successful legal BUY candidate.")
    contextual_fit = max(composition_fit, 0.20 * intent_fit +
                         0.20 * board_contribution + 0.20 * synergy_contribution)
    expected_effective = selected_copy_value * (0.35 + 0.65 * min(1.0, contextual_fit))
    expected_reward = 0.01 * math.tanh(2.0 * expected_effective)
    if abs(float(effective_value) - expected_effective) > 1e-6 or abs(float(reward) - expected_reward) > 1e-6:
        raise ValueError("Acquisition reward diverges from the versioned formula.")
    return {"selected_copy_value": float(selected_copy_value),
            "composition_fit": float(composition_fit), "intent_fit": float(intent_fit),
            "board_contribution": float(board_contribution),
            "synergy_contribution": float(synergy_contribution),
            "effective_value": expected_effective, "total": expected_reward}



def _validate_acquisition_progression_alignment(
    *, action_type: int, acquisition_evidence_available: bool,
    acquisition_champion_id: int, progression_evidence_available: bool,
    progression_champion_id: int, copies_before_by_star: Sequence[int],
    copies_after_by_star: Sequence[int], upgrade_completed: bool,
) -> None:
    """Reject acquisition credit that lacks a matching physical copy transition."""
    if not isinstance(acquisition_evidence_available, bool) or not isinstance(progression_evidence_available, bool):
        raise ValueError("Acquisition/progression evidence flags must be booleans.")
    if not isinstance(upgrade_completed, bool):
        raise ValueError("Upgrade completion evidence must be boolean.")
    if not acquisition_evidence_available:
        return
    before, after = list(copies_before_by_star), list(copies_after_by_star)
    if len(before) != 4 or len(after) != 4:
        raise ValueError("Acquisition credit requires complete physical star-count evidence.")
    if any(isinstance(value, bool) or not isinstance(value, (int, np.integer))
           or value < 0 or value > 99 for value in before[1:] + after[1:]):
        raise ValueError("Acquisition physical star counts are invalid.")
    if before[0] != 0 or after[0] != 0:
        raise ValueError("Acquisition physical star counts contain an invalid zero-star tier.")
    if (action_type != 0 or not progression_evidence_available
        or acquisition_champion_id < 0
        or acquisition_champion_id != progression_champion_id):
        raise ValueError("Acquisition reward lacks matching native progression identity.")
    equivalent_before = before[1] + 3 * before[2] + 9 * before[3]
    equivalent_after = after[1] + 3 * after[2] + 9 * after[3]
    if equivalent_after <= equivalent_before:
        raise ValueError("Acquisition reward requires a positive physical copy delta.")


def _native_purchase_context_components(action_event: Mapping[str, Any]) -> dict[str, Any]:
    """Build causal composition/synergy and purchase execution facts from native events."""
    action_type = int(action_event.get("action_type", -1))
    handler_applied = action_event.get("handler_applied")
    rolled_back = action_event.get("purchase_rolled_back", False)
    if not isinstance(handler_applied, bool) or not isinstance(rolled_back, bool):
        raise ValueError("Purchase execution flags must be booleans.")
    attempted_cost = int(action_event.get("purchase_attempted_cost", 0))
    refund = int(action_event.get("purchase_refund", 0))
    action_cost = int(action_event.get("action_cost", 0))
    gold_before = int(action_event.get("gold_before", 0))
    gold_after = int(action_event.get("gold_after", 0))
    if min(attempted_cost, refund, action_cost, gold_before, gold_after) < 0:
        raise ValueError("Purchase execution gold values must be non-negative.")
    net_gold_spent = max(0, gold_before - gold_after)
    status_reason = str(action_event.get("status_reason", ""))

    if rolled_back:
        if (action_type != 0 or handler_applied or attempted_cost <= 0
            or refund != attempted_cost or net_gold_spent != 0 or action_cost != 0
            or status_reason != "purchase_rolled_back"):
            raise ValueError("Purchase rollback requires explicit native refund evidence.")
        execution_classification = "reverted"
        execution_reason = "shop_take_failed_and_gold_refunded"
    elif handler_applied and action_type == 0:
        if attempted_cost <= 0 or refund != 0 or net_gold_spent != attempted_cost:
            execution_classification = "inconclusive"
            execution_reason = "applied_purchase_cost_not_reconciled"
        else:
            execution_classification = "applied"
            execution_reason = "purchase_handler_applied"
    elif (action_type == 0 and not handler_applied
          and status_reason == "purchase_not_completed"
          and attempted_cost == 0 and refund == 0
          and net_gold_spent == 0 and action_cost == 0):
        execution_classification = "not_applied"
        execution_reason = "purchase_rejected_without_state_cost"
    elif action_type == 0:
        execution_classification = "inconclusive"
        execution_reason = "purchase_execution_evidence_incomplete"
    else:
        execution_classification = "not_applicable"
        execution_reason = "not_a_purchase"

    strategic_evidence = action_event.get("strategic_coherence_evidence_available") is True
    before_traits = action_event.get("strategic_traits_before", ())
    after_traits = action_event.get("strategic_traits_after", ())
    if not isinstance(before_traits, (list, tuple)) or not isinstance(after_traits, (list, tuple)):
        raise ValueError("Native strategic trait snapshots must be sequences.")
    if any(not isinstance(value, str) or not value for value in list(before_traits) + list(after_traits)):
        raise ValueError("Native strategic trait identities must be non-empty strings.")
    before_set, after_set = set(before_traits), set(after_traits)
    gained = sorted(after_set - before_set) if strategic_evidence else []
    lost = sorted(before_set - after_set) if strategic_evidence else []
    composition_transition = {
        "evidence_available": strategic_evidence,
        "board_changed": bool(action_event.get("strategic_board_changed", False)) if strategic_evidence else False,
        "traits_before": sorted(before_set) if strategic_evidence else [],
        "traits_after": sorted(after_set) if strategic_evidence else [],
        "traits_gained": gained,
        "traits_lost": lost,
        "causal_action_event_id": str(action_event.get("event_id", "")),
    }
    synergy_action = action_type in (0, 3)
    synergy_activation = {
        "classification": (
            "inconclusive" if not strategic_evidence
            else "activated" if synergy_action and gained
            else "no_activation_observed" if synergy_action
            else "not_applicable"
        ),
        "activated_traits": gained if synergy_action else [],
        "deactivated_traits": lost if synergy_action else [],
        "evidence_source": "native_active_board_traits_and_trait_milestones",
        "causal_action_event_id": str(action_event.get("event_id", "")),
    }
    acquisition_evidence = action_event.get("acquisition_reward_evidence_available") is True
    synergy_contribution = float(action_event.get("acquisition_reward_synergy_contribution", 0.0))
    composition_fit = float(action_event.get("acquisition_reward_composition_fit", 0.0))
    if (not math.isfinite(synergy_contribution) or not 0.0 <= synergy_contribution <= 1.0
        or not math.isfinite(composition_fit) or not 0.0 <= composition_fit <= 1.0):
        raise ValueError("Native acquisition synergy evidence is outside contract bounds.")
    purchase_synergy_potential = {
        "classification": (
            "inconclusive" if action_type == 0 and not acquisition_evidence
            else "candidate_synergy_support" if action_type == 0 and synergy_contribution > 0.0
            else "no_synergy_support_observed" if action_type == 0
            else "not_applicable"
        ),
        "synergy_contribution": synergy_contribution if acquisition_evidence else 0.0,
        "composition_fit": composition_fit if acquisition_evidence else 0.0,
        "selected_champion_id": int(action_event.get("acquisition_reward_champion_id", -1)),
        "evidence_source": "native_unit_priority_planner",
        "is_activation": False,
        "causal_action_event_id": str(action_event.get("event_id", "")),
    }

    relation = int(action_event.get("acquisition_unit_relation", -1))
    relation_names = {
        -1: "unknown", 0: "active_core", 1: "active_flex",
        2: "shared_core", 3: "shared_flex", 4: "bridge",
        5: "outside_target", 6: "missing_target",
    }
    if relation not in relation_names:
        raise ValueError("Native acquisition strategic relation is outside contract bounds.")
    unit_role = {
        "classification": relation_names[relation] if action_type == 0 else "not_applicable",
        "is_composition_bridge": action_type == 0 and relation == 4,
        "evidence_source": "native_unit_priority_relation",
        "causal_action_event_id": str(action_event.get("event_id", "")),
    }
    purchase_execution = {
        "classification": execution_classification,
        "reason": execution_reason,
        "attempted_cost": attempted_cost,
        "refunded_gold": refund,
        "net_gold_spent": net_gold_spent,
        "handler_applied": handler_applied,
        "explicit_rollback_evidence": rolled_back,
        "status_reason": status_reason,
        "causal_action_event_id": str(action_event.get("event_id", "")),
    }
    return {
        "composition_transition": composition_transition,
        "synergy_activation": synergy_activation,
        "purchase_synergy_potential": purchase_synergy_potential,
        "unit_composition_role": unit_role,
        "purchase_execution": purchase_execution,
    }


def _native_unit_progression_components(
    *, action_type: int, evidence_available: bool, handler_applied: bool,
    champion_id: int, copies_before_by_star: Sequence[int],
    copies_after_by_star: Sequence[int], progress_before: float,
    progress_after: float, progress_delta: float, pair_formed: bool,
    pair_broken: bool, upgrade_completed: bool,
    upgraded_unit_removed: bool, sale_restricted: bool,
    bench_capacity_relieved: bool, sale_context_multiplier: float, reward: float,
) -> dict[str, Any]:
    flags = (evidence_available, handler_applied, pair_formed, pair_broken,
             upgrade_completed, upgraded_unit_removed, sale_restricted, bench_capacity_relieved)
    if not all(isinstance(value, bool) for value in flags):
        raise ValueError("Unit progression evidence flags must be booleans.")
    before, after = list(copies_before_by_star), list(copies_after_by_star)
    if len(before) != 4 or len(after) != 4:
        raise ValueError("Unit progression requires four star-count slots.")
    if any(isinstance(v, bool) or not isinstance(v, (int, np.integer)) for v in before + after):
        raise ValueError("Unit progression star counts must be integers.")
    numeric = (progress_before, progress_after, progress_delta,
               sale_context_multiplier, reward)
    if not all(math.isfinite(float(value)) for value in numeric):
        raise ValueError("Unit progression numeric evidence must be finite.")
    if (before[0] != 0 or after[0] != 0
        or any(v < 0 or v > 99 for v in before[1:] + after[1:])
        or not 0.5 <= sale_context_multiplier <= 1.5
        or abs(reward) > 0.01):
        raise ValueError("Unit progression evidence is outside contract bounds.")
    result = {
        "progress_before": 0.0, "progress_after": 0.0, "progress_delta": 0.0,
        "pair_formed": False, "pair_broken": False, "upgrade_completed": False,
        "upgraded_unit_removed": False, "sale_restricted": False,
        "bench_capacity_relieved": False,
        "sale_context_multiplier": 1.0, "total": 0.0,
        "copies_before_by_star": [0, 0, 0, 0],
        "copies_after_by_star": [0, 0, 0, 0], "champion_id": -1,
        "equivalent_copy_delta": 0.0,
        "outcome_classification": "inconclusive",
        "outcome_reason": "native_unit_progression_evidence_unavailable",
    }
    if not evidence_available:
        if (champion_id != -1 or before != [0, 0, 0, 0] or after != [0, 0, 0, 0]
            or any(abs(float(v)) > 1e-9 for v in (progress_before, progress_after, progress_delta, reward))
            or abs(float(sale_context_multiplier) - 1.0) > 1e-9
            or pair_formed or pair_broken or upgrade_completed
            or upgraded_unit_removed or sale_restricted or bench_capacity_relieved):
            raise ValueError("Unavailable unit progression evidence must be neutral.")
        return result
    if (not handler_applied or action_type not in (0, 5) or champion_id < 0
        or (bench_capacity_relieved and action_type != 5)):
        raise ValueError("Unit progression evidence requires a successful BUY or SELL.")
    equivalent_before = before[1] + 3 * before[2] + 9 * before[3]
    equivalent_after = after[1] + 3 * after[2] + 9 * after[3]
    expected_before, expected_after = equivalent_before / 9.0, equivalent_after / 9.0
    expected_pair_formed = (
        before[1] % 3 == 1 and after[1] % 3 == 2
    ) or (before[2] % 3 == 1 and after[2] % 3 == 2)
    expected_pair_broken = (
        before[1] % 3 == 2 and after[1] % 3 == 1
    ) or (before[2] % 3 == 2 and after[2] % 3 == 1)
    expected_upgrade = after[2] > before[2] or after[3] > before[3]
    expected_removed = after[2] < before[2] or after[3] < before[3]
    if (abs(progress_before - expected_before) > 1e-6
        or abs(progress_after - expected_after) > 1e-6
        or abs(progress_delta - (expected_after - expected_before)) > 1e-6
        or pair_formed != expected_pair_formed
        or pair_broken != expected_pair_broken
        or upgrade_completed != expected_upgrade
        or upgraded_unit_removed != expected_removed):
        raise ValueError("Unit progression facts diverge from physical star counts.")
    # BUY value is owned by acquisition_reward; this contract records
    # copy/merge milestones without paying for the same transition twice.
    expected_reward = 0.0
    if action_type == 5:
        severity = (1.0 if expected_pair_broken else 0.0)
        if after[2] < before[2]:
            severity += 1.5
        if after[3] < before[3]:
            severity += 2.0
        if severity > 0.0:
            expected_reward = -0.002 * severity * sale_context_multiplier * (1.5 if sale_restricted else 1.0)
        if bench_capacity_relieved:
            expected_reward += 0.001
    expected_reward = min(0.004, max(-0.01, expected_reward))
    if abs(float(reward) - expected_reward) > 1e-6:
        raise ValueError("Unit progression reward diverges from the versioned formula.")
    return {
        "progress_before": expected_before, "progress_after": expected_after,
        "progress_delta": expected_after - expected_before,
        "pair_formed": expected_pair_formed, "pair_broken": expected_pair_broken,
        "upgrade_completed": expected_upgrade, "upgraded_unit_removed": expected_removed,
        "sale_restricted": sale_restricted,
        "bench_capacity_relieved": bench_capacity_relieved,
        "sale_context_multiplier": float(sale_context_multiplier),
        "copies_before_by_star": before, "copies_after_by_star": after,
        "champion_id": int(champion_id),
        "equivalent_copy_delta": (equivalent_after - equivalent_before) / 9.0,
        "outcome_classification": (
            "useful" if (
                (action_type == 0 and (expected_pair_formed or expected_upgrade))
                or (action_type == 5 and bench_capacity_relieved and not sale_restricted
                    and equivalent_after < equivalent_before)
            ) else (
                "inconclusive" if action_type == 0 and equivalent_after == equivalent_before
                else (
                    "wasted" if action_type == 5 and (
                        expected_pair_broken or expected_removed or sale_restricted
                    ) else "neutral"
                )
            )
        ),
        "outcome_reason": (
            "pair_formed" if action_type == 0 and expected_pair_formed
            else "upgrade_completed" if action_type == 0 and expected_upgrade
            else "purchase_without_observed_copy_progress" if action_type == 0 and equivalent_after == equivalent_before
            else "bench_capacity_relieved_without_strategic_loss" if action_type == 5 and bench_capacity_relieved and not sale_restricted
            else "pair_broken" if action_type == 5 and expected_pair_broken
            else "upgraded_unit_removed" if action_type == 5 and expected_removed
            else "sale_restricted_unit_removed" if action_type == 5 and sale_restricted
            else "partial_copy_progress" if action_type == 0 and equivalent_after > equivalent_before
            else "unprotected_copy_sale" if action_type == 5 and equivalent_after < equivalent_before
            else "no_material_progress"
        ),
        "total": expected_reward,
    }


def _strategic_coherence_components(traits_before, traits_after, evidence_available, board_changed, unproductive_pivot_confirmed, persistent_nonviable_confirmed):
    if not all(isinstance(value, bool) for value in (evidence_available, board_changed, unproductive_pivot_confirmed, persistent_nonviable_confirmed)):
        raise ValueError("Strategic coherence flags must be booleans.")
    before, after = list(traits_before), list(traits_after)
    if any(not isinstance(value, str) or not value for value in before + after):
        raise ValueError("Strategic coherence trait identities must be non-empty strings.")
    if before != sorted(set(before)) or after != sorted(set(after)):
        raise ValueError("Strategic coherence traits must be sorted and unique.")
    result = {"continuity": 0.0, "justified_pivot": 0.0, "unproductive_pivot": 0.0, "nonviable_persistence": 0.0, "total": 0.0}
    if unproductive_pivot_confirmed and persistent_nonviable_confirmed:
        raise ValueError("Unproductive pivot and persistent nonviability cannot be confirmed together.")
    if not evidence_available or not board_changed:
        if unproductive_pivot_confirmed or persistent_nonviable_confirmed:
            raise ValueError("Strategic negative signal requires changed-board evidence.")
        return result
    gained, lost = len(set(after) - set(before)), len(set(before) - set(after))
    if (unproductive_pivot_confirmed or persistent_nonviable_confirmed) and after:
        raise ValueError("Strategic negative signal requires no active trait milestone.")
    if persistent_nonviable_confirmed and not after:
        result["nonviable_persistence"] = -0.004
    elif unproductive_pivot_confirmed and not after:
        result["unproductive_pivot"] = -0.006
    elif gained == 0 and lost == 0 and after:
        result["continuity"] = 0.002
    elif gained > 0 and lost > 0 and len(after) >= len(before):
        result["justified_pivot"] = 0.006
    result["total"] = min(0.01, max(-0.01, sum(result[k] for k in ("continuity", "justified_pivot", "unproductive_pivot", "nonviable_persistence"))))
    return result

def _economic_reward_components(
    action_type: int,
    interest_before: int,
    interest_after: int,
    gold_before: int,
    gold_after: int,
    xp_progress_before: float,
    xp_progress_after: float,
    xp_before: int,
    xp_after: int,
    level_before: int,
    level_after: int,
    xp_to_next_before: int,
    xp_to_next_after: int,
    shop_opportunity_before: float,
    shop_opportunity_after: float,
    capacity_pressure: float,
    board_count_before: int,
    board_level_before: int,
    bench_reserve_available: bool,
    hp_before: float,
    board_quality_score_before: float,
    win_streak_before: int,
    loss_streak_before: int,
    health_pressure: float,
    stage: int,
) -> dict[str, float]:
    if (
        action_type not in (0, 1, 2, 5, 6)
        or interest_before < 0 or interest_after < 0
        or gold_before < 0 or gold_after < 0 or stage < 1
        or xp_before < 0 or xp_after < 0
        or level_before < 2 or level_after < 2
        or xp_to_next_before < 0 or xp_to_next_after < 0
        or not all(math.isfinite(value) for value in (
            xp_progress_before, xp_progress_after,
            shop_opportunity_before, shop_opportunity_after,
            capacity_pressure, health_pressure,
        ))
        or not 0.0 <= shop_opportunity_before <= 1.0
        or not 0.0 <= shop_opportunity_after <= 1.0
        or not 0.0 <= capacity_pressure <= 1.0
        or board_count_before < 0 or board_level_before < 2
        or board_level_before != level_before
        or not isinstance(bench_reserve_available, bool)
        or not 0.0 <= hp_before <= 100.0
        or not -1.0 <= board_quality_score_before <= 1.0
        or win_streak_before < 0 or loss_streak_before < 0
        or not 1.0 <= health_pressure <= 1.5
    ):
        raise ValueError("Economic reward evidence is outside its contract bounds.")

    expected_xp_progress_before = (
        max(0, level_before - 2)
        + min(1.0, max(0.0, xp_before / xp_to_next_before))
        if xp_to_next_before > 0 else max(0, level_before - 2)
    )
    expected_xp_progress_after = (
        max(0, level_after - 2)
        + min(1.0, max(0.0, xp_after / xp_to_next_after))
        if xp_to_next_after > 0 else max(0, level_after - 2)
    )
    if (
        abs(xp_progress_before - expected_xp_progress_before) > 1e-6
        or abs(xp_progress_after - expected_xp_progress_after) > 1e-6
    ):
        raise ValueError("Economic XP progress diverges from native level/XP evidence.")

    expected_interest_before = min(gold_before // 10, 5)
    expected_interest_after = min(gold_after // 10, 5)
    if (
        interest_before != expected_interest_before
        or interest_after != expected_interest_after
    ):
        raise ValueError("Economic interest evidence diverges from native gold balances.")

    expected_capacity_pressure = (
        1.0
        if action_type == 2
        and board_count_before >= board_level_before
        and (bench_reserve_available or shop_opportunity_before > 0.0)
        else 0.0
    )
    if abs(capacity_pressure - expected_capacity_pressure) > 1e-6:
        raise ValueError("Economic capacity pressure diverges from native board/reserve evidence.")

    streak_pressure = (
        0.02 * min(loss_streak_before, 5)
        - 0.01 * min(win_streak_before, 5)
    )
    expected_health_pressure = min(
        1.5,
        max(1.0, 1.0 + (100.0 - hp_before) / 200.0
            + max(0.0, -board_quality_score_before) * 0.10
            + streak_pressure),
    )
    if abs(health_pressure - expected_health_pressure) > 1e-6:
        raise ValueError("Economic stabilization pressure diverges from native HP/board evidence.")

    stage_factor = min(1.20, max(0.90, 0.90 + 0.04 * (stage - 1)))
    interest_context = (
        action_type in (0, 5)
        or (action_type == 1 and (
            shop_opportunity_before > 0.0 or shop_opportunity_after > 0.0
        ))
        or action_type == 2
    )
    interest = (
        min(0.025, max(-0.025, 0.01 * (interest_after - interest_before)))
        if interest_context else 0.0
    )
    xp = (
        0.015 * math.tanh(
            (xp_progress_after - xp_progress_before)
            * capacity_pressure * health_pressure * stage_factor
        )
        if action_type == 2 and capacity_pressure > 0.0 else 0.0
    )
    shop = (
        0.02 * math.tanh(
            (shop_opportunity_after - shop_opportunity_before)
            * health_pressure * stage_factor
        )
        if action_type == 1 and (
            shop_opportunity_before > 0.0 or shop_opportunity_after > 0.0
        ) else (
            -0.01 * math.tanh(
                shop_opportunity_before * health_pressure * stage_factor
            )
            if action_type == 6 and shop_opportunity_before > 0.0 else 0.0
        )
    )
    total = min(0.05, max(-0.05, interest + xp + shop))
    return {
        "interest": interest,
        "xp": xp,
        "shop_opportunity": shop,
        "total": total,
    }


_PLAYERS_PER_LOBBY = 8


def _reward_vector(name: str, values: Any) -> np.ndarray:
    try:
        vector = np.asarray(values, dtype=np.float64).reshape(-1)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} deve ser um vetor numérico.") from exc
    if vector.shape != (_PLAYERS_PER_LOBBY,):
        raise ValueError(
            f"{name} deve conter {_PLAYERS_PER_LOBBY} valores; "
            f"recebido shape={vector.shape}."
        )
    if not np.isfinite(vector).all():
        raise ValueError(f"{name} contém valor não finito.")
    return vector


class RewardAuditLedger:
    """Validates reward decomposition and deduplicates native outcome events."""

    def __init__(self, tolerance: float = 1e-5) -> None:
        if not math.isfinite(tolerance) or tolerance <= 0.0:
            raise ValueError("tolerance deve ser positivo e finito.")
        self._tolerance = float(tolerance)
        self._scope: tuple[str, int] | None = None
        self._seen_outcome_event_ids: set[str] = set()

    def reset(self, engine_instance_id: str, episode_id: int) -> None:
        engine = str(engine_instance_id).strip()
        episode = int(episode_id)
        if not engine or episode < 0:
            raise ValueError("Identidade de Engine/episódio inválida para reward audit.")
        self._scope = (engine, episode)
        self._seen_outcome_event_ids.clear()

    def build_record(
        self,
        *,
        rewards: Any,
        action_rewards: Any,
        combat_rewards: Any,
        placement_rewards: Any,
        action_traces: Sequence[Mapping[str, Any]],
        action_outcome_events: Sequence[Mapping[str, Any]],
        players: Sequence[Mapping[str, Any]],
        decision_snapshot: Mapping[str, Any],
        source_decision_snapshot: Mapping[str, Any],
    ) -> dict[str, Any]:
        if self._scope is None:
            raise RuntimeError("RewardAuditLedger precisa ser resetado antes do step.")

        engine_id = str(decision_snapshot.get("engine_instance_id", "")).strip()
        episode_id = int(decision_snapshot.get("episode_id", -1))
        decision_sequence = int(decision_snapshot.get("decision_sequence", -1))
        player_sequences = decision_snapshot.get("player_decision_sequences")
        native = decision_snapshot.get("native_state_snapshot")
        if (engine_id, episode_id) != self._scope:
            raise RuntimeError("Reward audit recebeu identidade de outro episódio.")
        if decision_sequence <= 0 or not isinstance(native, Mapping):
            raise RuntimeError("Snapshot de reward sem identidade nativa válida.")
        if (
            str(native.get("engine_instance_id", "")) != engine_id
            or int(native.get("episode_id", -1)) != episode_id
            or int(native.get("snapshot_sequence", -1)) != decision_sequence
            or int(native.get("round", -1)) != int(decision_snapshot.get("round", -2))
        ):
            raise RuntimeError("Reward audit e snapshot nativo estão desalinhados.")
        if not isinstance(player_sequences, Sequence) or len(player_sequences) != _PLAYERS_PER_LOBBY:
            raise RuntimeError("Sequências de decisão por jogador inválidas.")
        native_player_sequences = native.get("player_decision_sequences")
        if (
            not isinstance(native_player_sequences, Sequence)
            or list(map(int, native_player_sequences)) != list(map(int, player_sequences))
        ):
            raise RuntimeError("Reward audit e sequências nativas por jogador estão desalinhados.")

        source_engine_id = str(source_decision_snapshot.get("engine_instance_id", "")).strip()
        source_episode_id = int(source_decision_snapshot.get("episode_id", -1))
        source_sequence = int(source_decision_snapshot.get("decision_sequence", -1))
        source_player_sequences = source_decision_snapshot.get("player_decision_sequences")
        source_native = source_decision_snapshot.get("native_state_snapshot")
        if (source_engine_id, source_episode_id) != (engine_id, episode_id):
            raise RuntimeError("Snapshot pré-ação pertence a outra Engine/episódio.")
        if (
            source_sequence < 0 or source_sequence >= decision_sequence
            or not isinstance(source_native, Mapping)
            or int(source_native.get("snapshot_sequence", -1)) != source_sequence
            or str(source_native.get("engine_instance_id", "")) != engine_id
            or int(source_native.get("episode_id", -1)) != episode_id
            or int(source_native.get("round", -1)) != int(source_decision_snapshot.get("round", -2))
        ):
            raise RuntimeError("Snapshot pré-ação sem identidade nativa correlacionada.")
        source_native_sequences = source_native.get("player_decision_sequences")
        if (
            not isinstance(source_player_sequences, Sequence)
            or len(source_player_sequences) != _PLAYERS_PER_LOBBY
            or not isinstance(source_native_sequences, Sequence)
            or list(map(int, source_native_sequences)) != list(map(int, source_player_sequences))
        ):
            raise RuntimeError("Sequências do snapshot pré-ação estão desalinhadas.")
        if not isinstance(action_traces, Sequence) or len(action_traces) != _PLAYERS_PER_LOBBY:
            raise RuntimeError("Action traces incompletos para reward audit.")
        if not isinstance(action_outcome_events, Sequence) or len(action_outcome_events) != _PLAYERS_PER_LOBBY:
            raise RuntimeError("ActionOutcomeEvent nativo incompleto para reward audit.")
        if not isinstance(players, Sequence) or len(players) != _PLAYERS_PER_LOBBY:
            raise RuntimeError("Player facts incompletos para reward audit.")

        total = _reward_vector("rewards", rewards)
        action = _reward_vector("action_rewards", action_rewards)
        combat = _reward_vector("combat_rewards", combat_rewards)
        placement = _reward_vector("placement_rewards", placement_rewards)
        if not np.allclose(total, action + combat + placement, rtol=0.0, atol=self._tolerance):
            raise ValueError("Reward total diverge da soma action + combat + placement.")
        combat_sequence = int(native.get("combat_sequence", 0))
        round_number = int(decision_snapshot.get("round", native.get("round", 0)))
        pending_event_ids: list[str] = []
        player_records: list[dict[str, Any]] = []
        reward_contract_manifest = build_reward_checkpoint_contract()

        for player_id in range(_PLAYERS_PER_LOBBY):
            trace = action_traces[player_id]
            action_event = action_outcome_events[player_id]
            player = players[player_id]
            if not isinstance(trace, Mapping) or int(trace.get("player_id", -1)) != player_id:
                raise RuntimeError(f"Action trace desalinhado para player_id={player_id}.")
            if not isinstance(player, Mapping) or int(player.get("player_id", -1)) != player_id:
                raise RuntimeError(f"Player facts desalinhados para player_id={player_id}.")
            if not isinstance(action_event, Mapping):
                raise RuntimeError(f"ActionOutcomeEvent inválido para player_id={player_id}.")
            if (
                action_event.get("contract_id") != "tft.engine.action-outcome-event"
                or int(action_event.get("contract_version", 0)) != 1
                or action_event.get("engine_instance_id") != engine_id
                or int(action_event.get("episode_id", -1)) != episode_id
                or int(action_event.get("player_id", -1)) != player_id
            ):
                raise RuntimeError(f"ActionOutcomeEvent sem identidade nativa para player_id={player_id}.")
            outcome_player_sequence = int(player_sequences[player_id])
            player_sequence = int(source_player_sequences[player_id])
            if player_sequence < 0 or outcome_player_sequence <= player_sequence:
                raise RuntimeError(f"Sequência pré/pós-ação inválida para player_id={player_id}.")
            expected_action_event_id = (
                f"{engine_id}/episode/{episode_id}/decision/{player_sequence}/player/{player_id}/action"
            )
            if (
                int(action_event.get("source_player_decision_sequence", -1)) != player_sequence
                or int(action_event.get("outcome_player_decision_sequence", -1)) != outcome_player_sequence
                or action_event.get("event_id") != expected_action_event_id
                or not isinstance(action_event.get("mask_permitted"), bool)
                or action_event.get("preflight_accepted") is not True
                or action_event.get("decision_advanced") is not True
                or not isinstance(action_event.get("execution_status"), str)
                or not action_event.get("execution_status", "").strip()
                or not isinstance(action_event.get("handler_applied"), bool)
                or not isinstance(action_event.get("status_reason"), str)
                or not action_event.get("status_reason", "").strip()
                or action_event.get("requested_action") != trace.get("requested_action")
                or action_event.get("effective_action") != trace.get("effective_action")
                or action_event.get("normalized_action") != action_event.get("requested_action")
                or not isinstance(action_event.get("effective_action"), Sequence)
                or len(action_event.get("effective_action", ())) != 6
                or int(action_event.get("action_type", -1)) != int(action_event["effective_action"][0])
            ):
                raise RuntimeError(f"ActionOutcomeEvent desalinhado ou incompleto para player_id={player_id}.")
            affected_entities = action_event.get("affected_unit_uuids")
            if not isinstance(affected_entities, Sequence) or isinstance(affected_entities, (str, bytes)):
                raise RuntimeError(f"ActionOutcomeEvent sem referências de entidade válidas para player_id={player_id}.")
            expected_execution_status = (
                "applied" if action_event["handler_applied"] else
                ("not_processed" if action_event["status_reason"] == "player_eliminated" else
                 ("partial" if len(affected_entities) else "no_effect"))
            )
            if action_event["execution_status"] != expected_execution_status:
                raise RuntimeError(f"Status de execução inconsistente para player_id={player_id}.")
            board_quality_shadow = None
            board_quality_value = 0.0
            board_quality_contract = action_event.get("board_quality_contract_id", "")
            if board_quality_contract:
                if (
                    board_quality_contract != BOARD_QUALITY_SHADOW_CONTRACT_ID
                    or int(action_event.get("board_quality_contract_version", 0))
                    != BOARD_QUALITY_SHADOW_CONTRACT_VERSION
                    or action_event.get("board_quality_evidence_available") is not True
                ):
                    raise RuntimeError(
                        f"Board quality shadow contract inválido para player_id={player_id}."
                    )
                score_before = float(action_event.get("board_quality_score_before", float("nan")))
                score_after = float(action_event.get("board_quality_score_after", float("nan")))
                shadow_value = float(action_event.get("board_quality_shadow_reward", float("nan")))
                action_cost = int(action_event.get("board_quality_action_cost", -1))
                stage = int(action_event.get("board_quality_stage", 0))
                if (
                    not math.isfinite(score_before) or not math.isfinite(score_after)
                    or not math.isfinite(shadow_value)
                    or not -1.0 <= score_before <= 1.0
                    or not -1.0 <= score_after <= 1.0
                    or action_cost < 0 or stage < 1
                ):
                    raise RuntimeError(
                        f"Board quality shadow contém evidência inválida para player_id={player_id}."
                    )
                expected_shadow = (
                    _board_quality_shadow_reward(score_before, score_after, action_cost, stage)
                    if action_event["handler_applied"] else 0.0
                )
                if abs(shadow_value - expected_shadow) > 1e-6:
                    raise RuntimeError(
                        f"Board quality shadow diverge da fórmula versionada para player_id={player_id}."
                    )
                board_quality_value = shadow_value
                board_quality_shadow = {
                    "contract_id": BOARD_QUALITY_SHADOW_CONTRACT_ID,
                    "contract_version": BOARD_QUALITY_SHADOW_CONTRACT_VERSION,
                    "source": "native_board_evaluation_without_strategy_context",
                    "evaluator_independent": True,
                    "ppo_reward_applied": True,
                    "score_before": score_before,
                    "score_after": score_after,
                    "score_delta": score_after - score_before,
                    "action_cost": action_cost,
                    "stage": stage,
                    "shadow_reward": shadow_value,
                    "causal_action_event_id": action_event["event_id"],
                }
            elif action_event.get("board_quality_evidence_available", False):
                raise RuntimeError(
                    f"Board quality evidence sem contrato para player_id={player_id}."
                )

            item_assignment_reward_value = 0.0
            item_contract = action_event.get("item_assignment_contract_id", "")
            if item_contract != "tft.ppo.item-assignment" or int(action_event.get("item_assignment_contract_version", 0)) != 1:
                raise RuntimeError(f"Item assignment contract inválido para player_id={player_id}.")
            item_evidence = action_event.get("item_assignment_evidence_available")
            item_reward = float(action_event.get("item_assignment_reward", float("nan")))
            item_strength = float(action_event.get("item_assignment_immediate_strength", float("nan")))
            item_fit = float(action_event.get("item_assignment_composition_fit", float("nan")))
            item_role = float(action_event.get("item_assignment_role_alignment", float("nan")))
            item_stage = int(action_event.get("item_assignment_stage", 0))
            if (
                not isinstance(item_evidence, bool)
                or not all(math.isfinite(value) for value in (item_reward, item_strength, item_fit, item_role))
                or not -0.012 <= item_reward <= 0.012
            ):
                raise RuntimeError(f"Item assignment evidence inválida para player_id={player_id}.")
            if item_evidence:
                if (
                    action_event.get("action_type") not in (7, 8)
                    or not action_event["handler_applied"]
                    or item_stage < 1
                    or any(not 0.0 <= value <= 1.0 for value in (item_strength, item_fit, item_role))
                ):
                    raise RuntimeError(f"Item assignment evidence inconsistente para player_id={player_id}.")
                stage_factor = min(1.20, max(0.90, 0.90 + 0.04 * (item_stage - 1)))
                quality = 0.45 * item_strength + 0.35 * item_fit + 0.20 * item_role
                expected_item_reward = 0.012 * math.tanh(2.0 * (quality - 0.45) * stage_factor)
                if abs(item_reward - expected_item_reward) > 1e-6:
                    raise RuntimeError(f"Item assignment reward diverge da fórmula versionada para player_id={player_id}.")
                item_assignment_reward_value = item_reward
            elif abs(item_reward) > self._tolerance:
                raise RuntimeError(f"Item assignment sem evidência não pode gerar reward para player_id={player_id}.")

            action_efficiency_reward_value = float(action_event.get("action_efficiency_reward", float("nan")))
            if (
                action_event.get("action_efficiency_contract_id") != "tft.ppo.action-efficiency"
                or int(action_event.get("action_efficiency_contract_version", 0)) != 1
                or not math.isfinite(action_efficiency_reward_value)
                or not -0.006 <= action_efficiency_reward_value <= 0.0
            ):
                raise RuntimeError(f"Action efficiency reward inválida para player_id={player_id}.")

            economic_reward_record = None
            economic_reward_value = 0.0
            strategic_contract = action_event.get("strategic_coherence_contract_id")
            if strategic_contract != "tft.ppo.strategic-coherence" or int(action_event.get("strategic_coherence_contract_version", 0)) != 1:
                raise RuntimeError(f"Strategic coherence contract inválido para player_id={player_id}.")
            strategic_components = _strategic_coherence_components(
                action_event.get("strategic_traits_before", ()), action_event.get("strategic_traits_after", ()),
                action_event.get("strategic_coherence_evidence_available"), action_event.get("strategic_board_changed"),
                action_event.get("strategic_unproductive_pivot_confirmed"),
                action_event.get("strategic_nonviable_persistence_confirmed"))
            strategic_context = {
                "gold_before": int(action_event.get("strategic_gold_before", -1)),
                "gold_after": int(action_event.get("strategic_gold_after", -1)),
                "level_before": int(action_event.get("strategic_level_before", -1)),
                "level_after": int(action_event.get("strategic_level_after", -1)),
                "hp_before": float(action_event.get("strategic_hp_before", float("nan"))),
                "hp_after": float(action_event.get("strategic_hp_after", float("nan"))),
                "stage": int(action_event.get("strategic_stage", 0)),
                "equipped_item_count": int(action_event.get("strategic_equipped_item_count", -1)),
                "upgraded_unit_count": int(action_event.get("strategic_upgraded_unit_count", -1)),
                "actionable_alternatives_before": int(action_event.get("strategic_actionable_trait_alternatives_before", -1)),
                "actionable_alternatives_after": int(action_event.get("strategic_actionable_trait_alternatives_after", -1)),
            }
            strategic_evidence_available = action_event["strategic_coherence_evidence_available"]
            if strategic_evidence_available:
                if (strategic_context["gold_before"] < 0 or strategic_context["gold_after"] < 0
                    or strategic_context["level_before"] < 1 or strategic_context["level_after"] < 1
                    or not math.isfinite(strategic_context["hp_before"]) or not math.isfinite(strategic_context["hp_after"])
                    or not 0.0 <= strategic_context["hp_before"] <= 100.0 or not 0.0 <= strategic_context["hp_after"] <= 100.0
                    or strategic_context["stage"] < 1 or strategic_context["equipped_item_count"] < 0
                    or strategic_context["upgraded_unit_count"] < 0 or strategic_context["actionable_alternatives_before"] < 0
                    or strategic_context["actionable_alternatives_after"] < 0):
                    raise RuntimeError(f"Strategic coherence factual context inválido para player_id={player_id}.")
                if ((action_event["strategic_unproductive_pivot_confirmed"] or action_event["strategic_nonviable_persistence_confirmed"])
                    and strategic_context["actionable_alternatives_after"] <= 0):
                    raise RuntimeError(f"Strategic negative signal lacks an actionable native alternative for player_id={player_id}.")
            else:
                # Missing/ambiguous native facts mean neutral reward, not an audit failure.
                strategic_context = {key: None for key in strategic_context}
            strategic_reward_value = float(action_event.get("strategic_coherence_reward", float("nan")))
            if not math.isfinite(strategic_reward_value) or abs(strategic_reward_value - strategic_components["total"]) > 1e-6:
                raise RuntimeError(f"Strategic coherence reward diverge das evidências nativas para player_id={player_id}.")
            for key, field in (("continuity","strategic_coherence_continuity"),("justified_pivot","strategic_coherence_justified_pivot"),("unproductive_pivot","strategic_coherence_unproductive_pivot"),("nonviable_persistence","strategic_coherence_nonviable_persistence")):
                if abs(float(action_event.get(field, float("nan"))) - strategic_components[key]) > 1e-6:
                    raise RuntimeError(f"Decomposição de strategic coherence inválida para player_id={player_id}.")
            strategic_reward_record = {
                "contract_id": strategic_contract, "contract_version": 1,
                "source": "native_deployed_board_catalog_traits", "evaluator_independent": True,
                "ppo_reward_applied": True, "evidence_available": action_event["strategic_coherence_evidence_available"],
                "traits_before": list(action_event["strategic_traits_before"]), "traits_after": list(action_event["strategic_traits_after"]),
                "board_changed": action_event["strategic_board_changed"],
                "unproductive_pivot_confirmed": action_event["strategic_unproductive_pivot_confirmed"],
                "nonviable_persistence_confirmed": action_event["strategic_nonviable_persistence_confirmed"],
                **strategic_context,
                "components": strategic_components, "causal_action_event_id": action_event["event_id"],
            }
            opportunity_contract = action_event.get("opportunity_cost_contract_id", "")
            opportunity_reward_record = None
            opportunity_reward_value = 0.0
            if opportunity_contract:
                if (
                    opportunity_contract != OPPORTUNITY_COST_CONTRACT_ID
                    or int(action_event.get("opportunity_cost_contract_version", 0))
                    != OPPORTUNITY_COST_CONTRACT_VERSION
                ):
                    raise RuntimeError(
                        f"Opportunity-cost contract inválido para player_id={player_id}."
                    )
                try:
                    opportunity_components = _native_opportunity_cost_components(
                        action_type=int(action_event.get("action_type", -1)),
                        evidence_available=action_event.get("opportunity_cost_evidence_available"),
                        handler_applied=action_event.get("handler_applied"),
                        selected_champion_id=int(action_event.get("opportunity_cost_selected_champion_id", -1)),
                        selected_shop_slot=int(action_event.get("opportunity_cost_selected_shop_slot", -1)),
                        forgone_champion_id=int(action_event.get("opportunity_cost_forgone_champion_id", -1)),
                        forgone_shop_slot=int(action_event.get("opportunity_cost_forgone_shop_slot", -1)),
                        alternatives_considered=int(action_event.get("opportunity_cost_alternatives_considered", -1)),
                        selected_value=float(action_event.get("opportunity_cost_selected_value", float("nan"))),
                        forgone_value=float(action_event.get("opportunity_cost_forgone_value", float("nan"))),
                        margin=float(action_event.get("opportunity_cost_margin", float("nan"))),
                        reward=float(action_event.get("opportunity_cost_reward", float("nan"))),
                    )
                except (TypeError, ValueError, OverflowError) as exc:
                    raise RuntimeError(
                        f"Opportunity-cost evidence inválida para player_id={player_id}."
                    ) from exc
                opportunity_reward_value = opportunity_components["total"]
                opportunity_reward_record = {
                    "contract_id": opportunity_contract,
                    "contract_version": OPPORTUNITY_COST_CONTRACT_VERSION,
                    "source": "same_snapshot_legal_shop_offers_and_physical_copy_progress",
                    "evaluator_independent": True,
                    "ppo_reward_applied": True,
                    "evidence_available": action_event["opportunity_cost_evidence_available"],
                    **opportunity_components,
                    "selected_champion_id": int(action_event.get("opportunity_cost_selected_champion_id", -1)),
                    "selected_shop_slot": int(action_event.get("opportunity_cost_selected_shop_slot", -1)),
                    "forgone_champion_id": int(action_event.get("opportunity_cost_forgone_champion_id", -1)),
                    "forgone_shop_slot": int(action_event.get("opportunity_cost_forgone_shop_slot", -1)),
                    "alternatives_considered": int(action_event.get("opportunity_cost_alternatives_considered", 0)),
                    "causal_action_event_id": action_event["event_id"],
                }
            elif abs(float(action_event.get("opportunity_cost_reward", 0.0))) > self._tolerance:
                raise RuntimeError(
                    f"Opportunity-cost reward sem contrato para player_id={player_id}."
                )

            acquisition_contract = action_event.get("acquisition_reward_contract_id", "")
            if action_event.get("acquisition_reward_evidence_available") is True and not acquisition_contract:
                raise RuntimeError(f"Acquisition evidence is missing its contract for player_id={player_id}.")
            acquisition_reward_value = 0.0
            if acquisition_contract:
                if acquisition_contract != ACQUISITION_REWARD_CONTRACT_ID or int(action_event.get("acquisition_reward_contract_version", 0)) != ACQUISITION_REWARD_CONTRACT_VERSION:
                    raise RuntimeError(f"Acquisition reward contract inválido para player_id={player_id}.")
                try:
                    acquisition_components = _native_acquisition_reward_components(
                        action_type=int(action_event.get("action_type", -1)),
                        evidence_available=action_event.get("acquisition_reward_evidence_available"),
                        handler_applied=action_event.get("handler_applied"),
                        champion_id=int(action_event.get("acquisition_reward_champion_id", -1)),
                        shop_slot=int(action_event.get("acquisition_reward_shop_slot", -1)),
                        selected_copy_value=float(action_event.get("acquisition_reward_selected_copy_value", float("nan"))),
                        composition_fit=float(action_event.get("acquisition_reward_composition_fit", float("nan"))),
                        intent_fit=float(action_event.get("acquisition_reward_intent_fit", float("nan"))),
                        board_contribution=float(action_event.get("acquisition_reward_board_contribution", float("nan"))),
                        synergy_contribution=float(action_event.get("acquisition_reward_synergy_contribution", float("nan"))),
                        effective_value=float(action_event.get("acquisition_reward_effective_value", float("nan"))),
                        reward=float(action_event.get("acquisition_reward", float("nan"))),
                    )
                except (TypeError, ValueError, OverflowError) as exc:
                    raise RuntimeError(f"Acquisition reward evidence inválida para player_id={player_id}.") from exc
                acquisition_reward_value = acquisition_components["total"]
                acquisition_reward_record = {
                    "contract_id": acquisition_contract, "contract_version": ACQUISITION_REWARD_CONTRACT_VERSION,
                    "source": "native_physical_copy_progress", "evaluator_independent": True,
                    "ppo_reward_applied": True, "evidence_available": action_event["acquisition_reward_evidence_available"],
                    **acquisition_components, "champion_id": int(action_event.get("acquisition_reward_champion_id", -1)),
                    "shop_slot": int(action_event.get("acquisition_reward_shop_slot", -1)),
                    "causal_action_event_id": action_event["event_id"],
                }
            elif abs(float(action_event.get("acquisition_reward", 0.0))) > self._tolerance:
                raise RuntimeError(f"Acquisition reward sem contrato para player_id={player_id}.")

            progression_contract = action_event.get("unit_progression_contract_id", "")
            if action_event.get("unit_progression_evidence_available") is True and not progression_contract:
                raise RuntimeError(f"Unit progression evidence is missing its contract for player_id={player_id}.")
            progression_reward_value = 0.0
            progression_reward_record = None
            if progression_contract:
                if (progression_contract != UNIT_PROGRESSION_CONTRACT_ID
                    or int(action_event.get("unit_progression_contract_version", 0))
                    != UNIT_PROGRESSION_CONTRACT_VERSION):
                    raise RuntimeError(f"Unit progression contract inválido para player_id={player_id}.")
                try:
                    progression_components = _native_unit_progression_components(
                        action_type=int(action_event.get("action_type", -1)),
                        evidence_available=action_event.get("unit_progression_evidence_available"),
                        handler_applied=action_event.get("handler_applied"),
                        champion_id=int(action_event.get("unit_progression_champion_id", -1)),
                        copies_before_by_star=action_event.get("unit_progression_copies_before_by_star", ()),
                        copies_after_by_star=action_event.get("unit_progression_copies_after_by_star", ()),
                        progress_before=float(action_event.get("unit_progression_progress_before", float("nan"))),
                        progress_after=float(action_event.get("unit_progression_progress_after", float("nan"))),
                        progress_delta=float(action_event.get("unit_progression_progress_delta", float("nan"))),
                        pair_formed=action_event.get("unit_progression_pair_formed"),
                        pair_broken=action_event.get("unit_progression_pair_broken"),
                        upgrade_completed=action_event.get("unit_progression_upgrade_completed"),
                        upgraded_unit_removed=action_event.get("unit_progression_upgraded_unit_removed"),
                        sale_restricted=action_event.get("unit_progression_sale_restricted"),
                        bench_capacity_relieved=action_event.get("unit_progression_bench_capacity_relieved"),
                        sale_context_multiplier=float(action_event.get("unit_progression_sale_context_multiplier", float("nan"))),
                        reward=float(action_event.get("unit_progression_reward", float("nan"))),
                    )
                except (TypeError, ValueError, OverflowError) as exc:
                    raise RuntimeError(f"Unit progression evidence inválida para player_id={player_id}.") from exc
                progression_reward_value = progression_components["total"]
                purchase_context = _native_purchase_context_components(action_event)
                progression_reward_record = {
                    "contract_id": progression_contract,
                    "contract_version": UNIT_PROGRESSION_CONTRACT_VERSION,
                    "source": "native_board_and_bench_physical_star_counts",
                    "evaluator_independent": True, "ppo_reward_applied": True,
                    "evidence_available": action_event["unit_progression_evidence_available"],
                    **progression_components,
                    "transaction_outcome": {
                        "classification": progression_components["outcome_classification"],
                        "reason": progression_components["outcome_reason"],
                        "equivalent_copy_delta": progression_components["equivalent_copy_delta"],
                        "evidence_source": "native_physical_star_counts",
                        "handler_applied": action_event["handler_applied"],
                        "action_cost": int(action_event.get("action_cost", 0)),
                        "gold_spent": max(0, int(action_event.get("gold_before", 0)) - int(action_event.get("gold_after", 0))),
                        "selected_champion_id": int(action_event.get("acquisition_reward_champion_id", -1)),
                        "composition_fit": float(action_event.get("acquisition_reward_composition_fit", 0.0)),
                        "synergy_contribution": float(action_event.get("acquisition_reward_synergy_contribution", 0.0)),
                        "opportunity_cost_reward": float(action_event.get("opportunity_cost_reward", 0.0)),
                        **purchase_context,
                    },
                    "causal_action_event_id": action_event["event_id"],
                }
            elif abs(float(action_event.get("unit_progression_reward", 0.0))) > self._tolerance:
                raise RuntimeError(f"Unit progression reward sem contrato para player_id={player_id}.")

            try:
                _validate_acquisition_progression_alignment(
                    action_type=int(action_event.get("action_type", -1)),
                    acquisition_evidence_available=action_event.get("acquisition_reward_evidence_available", False),
                    acquisition_champion_id=int(action_event.get("acquisition_reward_champion_id", -1)),
                    progression_evidence_available=action_event.get("unit_progression_evidence_available", False),
                    progression_champion_id=int(action_event.get("unit_progression_champion_id", -1)),
                    copies_before_by_star=action_event.get("unit_progression_copies_before_by_star", ()),
                    copies_after_by_star=action_event.get("unit_progression_copies_after_by_star", ()),
                    upgrade_completed=action_event.get("unit_progression_upgrade_completed", False),
                )
            except (TypeError, ValueError, OverflowError) as exc:
                raise RuntimeError(
                    f"Acquisition reward is not backed by matching physical progression for player_id={player_id}."
                ) from exc

            economic_contract = action_event.get("economic_reward_contract_id", "")
            if economic_contract:
                if (
                    economic_contract != "tft.ppo.economic-contextual"
                    or int(action_event.get("economic_reward_contract_version", 0)) != 1
                    or action_event.get("economic_reward_evidence_available") is not True
                    or action_event.get("handler_applied") is not True
                ):
                    raise RuntimeError(
                        f"Economic reward contract inválido para player_id={player_id}."
                    )
                try:
                    evidence = {
                        "action_type": int(action_event.get("action_type", -1)),
                        "interest_before": int(action_event.get("economic_interest_before", -1)),
                        "interest_after": int(action_event.get("economic_interest_after", -1)),
                        "gold_before": int(action_event.get("gold_before", -1)),
                        "gold_after": int(action_event.get("gold_after", -1)),
                        "xp_progress_before": float(action_event.get("economic_xp_progress_before", float("nan"))),
                        "xp_progress_after": float(action_event.get("economic_xp_progress_after", float("nan"))),
                        "xp_before": int(action_event.get("xp_before", -1)),
                        "xp_after": int(action_event.get("xp_after", -1)),
                        "level_before": int(action_event.get("level_before", -1)),
                        "level_after": int(action_event.get("level_after", -1)),
                        "xp_to_next_before": int(action_event.get("economic_xp_to_next_before", -1)),
                        "xp_to_next_after": int(action_event.get("economic_xp_to_next_after", -1)),
                        "shop_opportunity_before": float(action_event.get("economic_shop_opportunity_before", float("nan"))),
                        "shop_opportunity_after": float(action_event.get("economic_shop_opportunity_after", float("nan"))),
                        "capacity_pressure": float(action_event.get("economic_capacity_pressure", float("nan"))),
                        "board_count_before": int(action_event.get("economic_board_count_before", -1)),
                        "board_level_before": int(action_event.get("economic_level_before", -1)),
                        "bench_reserve_available": action_event.get("economic_bench_reserve_available"),
                        "hp_before": float(action_event.get("economic_hp_before", float("nan"))),
                        "board_quality_score_before": float(action_event.get("board_quality_score_before", float("nan"))),
                        "win_streak_before": int(action_event.get("economic_win_streak_before", -1)),
                        "loss_streak_before": int(action_event.get("economic_loss_streak_before", -1)),
                        "health_pressure": float(action_event.get("economic_health_pressure", float("nan"))),
                        "stage": int(action_event.get("economic_stage", 0)),
                    }
                    expected_economic = _economic_reward_components(**evidence)
                    actual_components = {
                        "interest": float(action_event.get("economic_interest_reward", float("nan"))),
                        "xp": float(action_event.get("economic_xp_reward", float("nan"))),
                        "shop_opportunity": float(action_event.get("economic_shop_opportunity_reward", float("nan"))),
                        "total": float(action_event.get("economic_reward", float("nan"))),
                    }
                except (TypeError, ValueError, OverflowError) as exc:
                    raise RuntimeError(
                        f"Economic reward evidence inválida para player_id={player_id}."
                    ) from exc
                if any(
                    not math.isfinite(actual_components[key])
                    or abs(actual_components[key] - expected_economic[key]) > 1e-6
                    for key in expected_economic
                ):
                    raise RuntimeError(
                        f"Economic reward diverge da fórmula versionada para player_id={player_id}."
                    )
                economic_reward_value = actual_components["total"]
                economic_reward_record = {
                    "contract_id": economic_contract,
                    "contract_version": 1,
                    "source": "native_economy_engine_and_actionable_shop_state",
                    "evaluator_independent": True,
                    "ppo_reward_applied": True,
                    **evidence,
                    **actual_components,
                    "causal_action_event_id": action_event["event_id"],
                }
            elif action_event.get("economic_reward_evidence_available", False):
                raise RuntimeError(
                    f"Economic reward evidence sem contrato para player_id={player_id}."
                )

            if (
                abs(float(action[player_id])) > self._tolerance
                and abs(board_quality_value) <= self._tolerance
                and abs(economic_reward_value) <= self._tolerance
                and abs(strategic_reward_value) <= self._tolerance
                and abs(opportunity_reward_value) <= self._tolerance
                and abs(acquisition_reward_value) <= self._tolerance
                and abs(progression_reward_value) <= self._tolerance
                and abs(item_assignment_reward_value) <= self._tolerance
                and abs(action_efficiency_reward_value) <= self._tolerance
            ):
                raise RuntimeError(
                    f"Action reward sem componente nativo validado para player_id={player_id}."
                )
            expected_action_reward = (
                board_quality_value + economic_reward_value
                + strategic_reward_value + opportunity_reward_value
                + acquisition_reward_value + progression_reward_value
                + item_assignment_reward_value + action_efficiency_reward_value
            )
            if abs(float(action[player_id]) - expected_action_reward) > self._tolerance:
                raise RuntimeError(
                    f"Action PPO reward diverge da soma dos componentes nativos para player_id={player_id}."
                )

            event_id = str(action_event["event_id"])
            if event_id in self._seen_outcome_event_ids:
                raise RuntimeError("Reward audit detectou ActionOutcomeEvent repetido: " + event_id)
            pending_event_ids.append(event_id)

            combat_value = float(combat[player_id])
            placement_value = float(placement[player_id])
            ppo_total_reward = float(total[player_id])
            expected_total_reward = float(action[player_id]) + combat_value + placement_value
            if (
                not math.isfinite(ppo_total_reward)
                or not math.isfinite(expected_total_reward)
                or abs(ppo_total_reward - expected_total_reward) > self._tolerance
            ):
                raise RuntimeError(
                    f"Total PPO reward diverge da soma action/combat/placement para player_id={player_id}."
                )
            combat_event = None
            placement_event = None

            if abs(combat_value) > self._tolerance:
                if combat_sequence <= 0:
                    raise RuntimeError("Combat reward sem combat_sequence autoritativa.")
                event_id = (
                    f"{engine_id}/episode/{episode_id}/combat/"
                    f"{combat_sequence}/player/{player_id}"
                )
                combat_event = {
                    "event_id": event_id,
                    "source": "native_pvp_resolution",
                    "combat_sequence": combat_sequence,
                    "round": round_number,
                    "reward": combat_value,
                }
                pending_event_ids.append(event_id)

            if abs(placement_value) > self._tolerance:
                raw_placement = player.get("placement")
                if raw_placement is None:
                    raise RuntimeError(
                        f"Placement reward sem colocação validada para player_id={player_id}."
                    )
                final_placement = int(raw_placement)
                if not 1 <= final_placement <= _PLAYERS_PER_LOBBY:
                    raise RuntimeError("Colocação fora do intervalo válido.")
                event_id = (
                    f"{engine_id}/episode/{episode_id}/placement/player/{player_id}"
                )
                placement_event = {
                    "event_id": event_id,
                    "source": "validated_terminal_placement",
                    "placement": final_placement,
                    "reward": placement_value,
                }
                pending_event_ids.append(event_id)

            component_values = {
                "board_quality": board_quality_value,
                "economy": economic_reward_value,
                "strategy_composition": strategic_reward_value,
                "opportunity_cost": opportunity_reward_value,
                "acquisition": acquisition_reward_value,
                "unit_progression": progression_reward_value,
                "item_assignment": item_assignment_reward_value,
                "action_efficiency": action_efficiency_reward_value,
                "combat": combat_value,
                "placement": placement_value,
            }
            component_presence = {
                "board_quality": _reward_component_status(board_quality_shadow is not None, board_quality_value),
                "economy": _reward_component_status(bool(economic_contract), economic_reward_value),
                "strategy_composition": _reward_component_status(strategic_evidence_available, strategic_reward_value),
                "opportunity_cost": _reward_component_status(
                    bool(opportunity_reward_record and opportunity_reward_record.get("evidence_available") is True),
                    opportunity_reward_value),
                "acquisition": _reward_component_status(action_event.get("acquisition_reward_evidence_available") is True, acquisition_reward_value),
                "unit_progression": _reward_component_status(action_event.get("unit_progression_evidence_available") is True, progression_reward_value),
                "item_assignment": _reward_component_status(item_evidence, item_assignment_reward_value),
                "action_efficiency": _reward_component_status(action_event.get("action_efficiency_evidence_available") is True, action_efficiency_reward_value),
                "combat": _reward_component_status(combat_event is not None, combat_value),
                "placement": _reward_component_status(placement_event is not None, placement_value),
                "temporal_consequence": "not_separate_additive_component",
            }
            reward_trace = {
                "contract_id": "tft.ppo.reward-trace",
                "contract_version": 1,
                "reward_contract": dict(reward_contract_manifest),
                "reward_contract_sha256": REWARD_CONTRACT_HASH,
                "source_action_event_id": action_event["event_id"],
                "raw_components": component_values,
                "component_presence": component_presence,
                "component_sources": {
                    "board_quality": action_event["event_id"] if board_quality_shadow is not None else None,
                    "economy": action_event["event_id"] if economic_contract else None,
                    "strategy_composition": action_event["event_id"] if strategic_evidence_available else None,
                    "opportunity_cost": action_event["event_id"] if component_presence["opportunity_cost"] != "no_evidence" else None,
                    "acquisition": action_event["event_id"] if action_event.get("acquisition_reward_evidence_available") is True else None,
                    "unit_progression": action_event["event_id"] if action_event.get("unit_progression_evidence_available") is True else None,
                    "item_assignment": action_event["event_id"] if item_evidence else None,
                    "action_efficiency": action_event["event_id"] if action_event.get("action_efficiency_evidence_available") is True else None,
                    "combat": combat_event["event_id"] if combat_event is not None else None,
                    "placement": placement_event["event_id"] if placement_event is not None else None,
                    "temporal_consequence": None,
                },
                "raw_action_reward": float(action[player_id]),
                "raw_combat_reward": combat_value,
                "raw_placement_reward": placement_value,
                "raw_aggregate_reward": expected_total_reward,
                "ppo_received_reward": ppo_total_reward,
                "reconciliation_delta": ppo_total_reward - expected_total_reward,
                "transformations": {
                    "engine_aggregation": {
                        "applied": True,
                        "formula": "action_reward + combat_reward + placement_reward",
                        "output": ppo_total_reward,
                    },
                    "reward_normalization": {"applied": False, "scope": "PPO reward carrier"},
                    "reward_clipping": {"applied": False, "scope": "PPO reward carrier"},
                    "discounting": {
                        "applied_to_reward_carrier": False,
                        "downstream": "per-agent GAE/return calculation applies gamma and lambda",
                    },
                    "advantage_normalization": {
                        "applied_to_reward": False,
                        "applied_downstream_to_advantages": True,
                    },
                },
                "temporal_consequence": {
                    "status": "credited_through_existing_component_or_gae",
                    "additional_reward": False,
                    "credit_owner": "per_player_gae",
                },
            }

            player_records.append({
                "player_id": player_id,
                "player_decision_sequence": player_sequence,
                "outcome_player_decision_sequence": outcome_player_sequence,
                "action_decision": {
                    "source": "native_action_outcome_event",
                    "event": dict(action_event),
                    "source_snapshot_sequence": source_sequence,
                    "player_decision_sequence": player_sequence,
                    "outcome_snapshot_sequence": decision_sequence,
                    "outcome_player_decision_sequence": outcome_player_sequence,
                    "trace": dict(trace),
                    "reward": float(action[player_id]),
                },
                "combat_outcome": combat_event,
                "terminal_placement": placement_event,
                "board_quality_shadow": board_quality_shadow,
                "economic_contextual_reward": economic_reward_record,
                "strategic_coherence_reward": strategic_reward_record,
                "opportunity_cost_reward": opportunity_reward_record,
                "acquisition_reward": acquisition_reward_record if acquisition_contract else None,
                "unit_progression_reward": progression_reward_record,
                "total_component_breakdown": {
                    "action": float(action[player_id]),
                    "combat": combat_value,
                    "placement": placement_value,
                    "component_sum": expected_total_reward,
                    "ppo_total_reward": ppo_total_reward,
                    "reconciliation_delta": ppo_total_reward - expected_total_reward,
                },
                "action_component_breakdown": {
                    "board_quality": board_quality_value,
                    "economic": economic_reward_value,
                    "strategic_coherence": strategic_reward_value,
                    "opportunity_cost": opportunity_reward_value,
                    "acquisition": acquisition_reward_value,
                    "unit_progression": progression_reward_value,
                    "item_assignment": item_assignment_reward_value,
                    "action_efficiency": action_efficiency_reward_value,
                    "component_sum": expected_action_reward,
                    "ppo_action_reward": float(action[player_id]),
                    "reconciliation_delta": float(action[player_id]) - expected_action_reward,
                    "causal_action_event_id": action_event["event_id"],
                },
                "reward_trace": reward_trace,
                "components": {
                    "action": float(action[player_id]),
                    "board_quality": board_quality_value,
                    "economic": economic_reward_value,
                    "strategic_coherence": strategic_reward_value,
                    "opportunity_cost": opportunity_reward_value,
                    "acquisition": acquisition_reward_value,
                    "unit_progression": progression_reward_value,
                    "item_assignment": item_assignment_reward_value,
                    "action_efficiency": action_efficiency_reward_value,
                    "combat": combat_value,
                    "placement": placement_value,
                    "total": float(total[player_id]),
                },
            })

        if len(pending_event_ids) != len(set(pending_event_ids)):
            raise RuntimeError("Reward audit encontrou evento duplicado no mesmo StepResult.")
        duplicates = self._seen_outcome_event_ids.intersection(pending_event_ids)
        if duplicates:
            raise RuntimeError(
                "Reward audit detectou crédito repetido para evento nativo: "
                + ", ".join(sorted(duplicates))
            )

        self._seen_outcome_event_ids.update(pending_event_ids)
        return {
            "contract_id": REWARD_AUDIT_CONTRACT_ID,
            "contract_version": REWARD_AUDIT_CONTRACT_VERSION,
            "engine_instance_id": engine_id,
            "episode_id": episode_id,
            "source_decision_sequence": source_sequence,
            "decision_sequence": decision_sequence,
            "source_round": int(source_decision_snapshot.get("round", 0)),
            "round": round_number,
            "temporal_credit_owner": "per_player_gae",
            "reward_contract": reward_contract_manifest,
            "reward_contract_sha256": REWARD_CONTRACT_HASH,
            "player_rewards": player_records,
        }
