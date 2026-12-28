"""Decision-level economic alternatives audit; diagnostic-only and PPO-independent."""
from __future__ import annotations

from math import isfinite
from typing import Any

# IDs are owned by action_contract.py (tft.ppo-action.v1).
_ACTION_IDS = {"BUY": 0, "REROLL": 1, "BUY_XP": 2, "SELL": 5, "PASS": 6}
_COSTS = {"BUY": None, "REROLL": 2.0, "BUY_XP": 4.0, "SELL": None, "PASS": 0.0}


def _finite(value: Any) -> float | None:
    if isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if isfinite(number) else None


def _mask_enabled(mask: Any, index: int) -> bool | None:
    if not isinstance(mask, (list, tuple)) or index >= len(mask):
        return None
    return bool(mask[index])


def _first(mapping: dict, *keys: str) -> Any:
    for key in keys:
        if key in mapping and mapping[key] is not None:
            return mapping[key]
    return None


def audit_economic_alternatives(
    *, gold: Any, hp: Any, level: Any, target_level: Any, xp: Any, stage: Any,
    action_masks: dict | None, shop_candidates: list[dict] | None,
    selected_action: str | None, action_source: str | None,
    execution_status: str | None, strategy: str | None,
    measured_strength_delta: Any = None, opportunity_cost_evidence: Any = None,
    economic_context: dict | None = None,
) -> dict:
    """Describe only decision-time legal options and explicitly captured evidence."""
    g, health, lvl, target, xp_value = map(_finite, (gold, hp, level, target_level, xp))
    stage_value = stage
    context = economic_context if isinstance(economic_context, dict) else {}
    masks = action_masks if isinstance(action_masks, dict) else {}
    type_mask = masks.get("type_mask")
    legal = {}
    gaps = []
    for name, action_id in _ACTION_IDS.items():
        enabled = _mask_enabled(type_mask, action_id)
        legal[name] = bool(enabled) if enabled is not None else False
    if type_mask is None:
        gaps.append("type_mask_unavailable")
    elif len(type_mask) <= max(_ACTION_IDS.values()):
        gaps.append("type_mask_incomplete_for_action_contract")
    if g is None:
        return {
            "status": "economic_state_unavailable", "alternatives": [],
            "evidence_gaps": ["gold", *gaps], "legal_action_types": [],
            "policy_action_confirmed": False, "evaluator_used_as_target": False,
        }

    urgent = health is not None and health <= 40
    candidates = shop_candidates if isinstance(shop_candidates, list) else []
    if shop_candidates is None:
        gaps.append("shop_candidates_unavailable")
    shop_mask = masks.get("shop_mask")
    alternatives = []
    useful_candidate_count = 0
    for slot, item in enumerate(candidates):
        if not isinstance(item, dict):
            gaps.append(f"malformed_shop_candidate_slot_{slot}")
            continue
        slot_legal = _mask_enabled(shop_mask, slot)
        if slot_legal is False:
            continue
        cost = _finite(item.get("cost"))
        if cost is None:
            gaps.append(f"shop_cost_missing_slot_{slot}")
            continue
        if not legal["BUY"] or cost > g + 1e-6:
            continue
        usefulness = _first(item, "priority", "intent", "composition_fit", "unit_intent", "upgrade_evidence")
        gain = _finite(_first(item, "expected_gain", "expected_strength_gain", "strength_delta", "measured_strength_delta"))
        risk = _first(item, "risk", "risk_evidence", "investment_risk")
        reason = _first(item, "reason", "reason_code", "selection_reason")
        opportunity = _finite(item.get("opportunity_cost"))
        has_context = usefulness is not None or gain is not None or reason is not None
        useful_candidate_count += int(has_context)
        alternatives.append({
            "action": "BUY", "slot": slot, "unit_id": _first(item, "unit_id", "champion_id", "apiName"),
            "cost": cost, "affordable": True, "usefulness_evidence": usefulness,
            "expected_gain": gain, "risk": risk, "reason": reason,
            "opportunity_cost": opportunity,
            "status": "candidate_with_context" if has_context else "candidate_usefulness_unproven",
        })
    if legal["BUY"] and shop_candidates is not None and not alternatives:
        gaps.append("no_legal_affordable_shop_candidate")

    if legal["REROLL"]:
        alternatives.append({
            "action": "REROLL", "cost": 2.0, "affordable": g >= 2,
            "expected_gain": _finite(_first(context, "reroll_expected_gain", "expected_reroll_gain")),
            "risk": _first(context, "reroll_risk", "investment_risk"),
            "reason": _first(context, "reroll_reason", "reason_code"),
            "status": "candidate_with_context" if _first(context, "reroll_expected_gain", "expected_reroll_gain") is not None else "shop_value_unmeasured",
        })
    if legal["BUY_XP"]:
        target_known = lvl is not None and target is not None
        xp_option = {
            "action": "BUY_XP", "cost": 4.0, "affordable": g >= 4,
            "level": lvl, "xp": xp_value, "target_level": target,
            "target_reached": bool(target_known and lvl >= target),
            "expected_gain": _finite(_first(context, "xp_expected_gain", "expected_level_gain")),
            "risk": _first(context, "xp_risk", "investment_risk"),
            "reason": _first(context, "xp_reason", "reason_code"),
            "status": "target_level_context_available" if target_known else "target_level_evidence_missing",
        }
        alternatives.append(xp_option)
        if not target_known:
            gaps.append("target_level_evidence_missing")
    if legal["SELL"]:
        bench_mask = masks.get("bench_source_mask")
        sell_slots = [i for i, enabled in enumerate(bench_mask) if enabled] if isinstance(bench_mask, (list, tuple)) else []
        alternatives.append({
            "action": "SELL", "cost": None, "affordable": True,
            "legal_bench_slots": sell_slots or None,
            "expected_gain": _finite(_first(context, "sell_expected_gain", "expected_sell_gain")),
            "risk": _first(context, "sell_risk", "investment_risk"),
            "reason": _first(context, "sell_reason", "reason_code"),
            "status": "legal_with_bench_targets" if sell_slots else "legal_target_evidence_missing",
        })
        if not sell_slots:
            gaps.append("sell_bench_target_mask_unavailable_or_empty")
    if legal["PASS"]:
        alternatives.append({"action": "PASS", "cost": 0.0, "affordable": True, "status": "legal_no_spend_option"})

    selected = str(selected_action or "UNKNOWN").upper()
    selected_cost = _COSTS.get(selected)
    if selected == "BUY":
        selected_cost = _finite(_first(context, "selected_action_cost", "action_cost"))
    reserve = max(0.0, g - 50.0)
    confirmed = str(action_source or "").casefold() in {"policy", "ppo"} and str(execution_status or "").casefold() == "executed"
    streak = _first(context, "streak", "current_streak", "win_loss_streak")
    posture = "win_streak" if (isinstance(streak, dict) and _first(streak, "type", "kind") == "win") else (
        "loss_streak" if isinstance(streak, dict) and _first(streak, "type", "kind") == "loss" else None
    )
    if posture is None and isinstance(streak, str):
        posture = "win_streak" if "WIN" in streak.upper() else ("loss_streak" if "LOSS" in streak.upper() else None)
    round_transition = _first(context, "round_transition", "is_round_transition", "stage_transition", "is_stage_transition")
    future = _first(context, "future_estimate", "future_projection", "future_state_estimate")
    composition = _first(context, "composition", "composition_state", "active_composition", "team_composition")
    pairs = _first(context, "pairs", "pair_progress", "upgrade_pairs", "unit_pairs")
    remaining_lives = _finite(_first(context, "remaining_lives", "lives", "player_lives", "health_remaining"))
    interest = _finite(_first(context, "interest", "interest_income", "current_interest"))
    expected_gain = _finite(_first(context, "expected_gain", "expected_strength_gain", "measured_strength_delta"))
    risk = _first(context, "investment_risk", "risk_evidence", "risk")
    reason = _first(context, "decision_reason", "reason_code", "selection_reason")
    opportunity = opportunity_cost_evidence
    if opportunity is None:
        opportunity = _first(context, "opportunity_cost", "lost_interest_cost", "deferred_investment_cost")
    useful_affordable = [x for x in alternatives if x.get("affordable") and x.get("status") == "candidate_with_context"]
    retained = reserve > 0 and selected not in {"BUY", "REROLL", "BUY_XP"} and bool(useful_affordable)
    if shop_candidates is not None and legal["BUY"] and not useful_affordable and not any(x["action"] == "BUY" for x in alternatives):
        gaps.append("no_useful_buy_option_evidenced")
    if round_transition is None:
        gaps.append("round_transition_context_missing")
    if posture is None:
        gaps.append("streak_context_missing")
    if future is None:
        gaps.append("future_estimate_unavailable")
    if composition is None:
        gaps.append("composition_context_unavailable")
    if pairs is None:
        gaps.append("pair_context_unavailable")
    if remaining_lives is None:
        gaps.append("remaining_lives_unavailable")
    if interest is None:
        gaps.append("interest_context_unavailable")
    if expected_gain is None:
        gaps.append("decision_expected_gain_unavailable")
    if risk is None:
        gaps.append("decision_risk_unavailable")
    if reason is None:
        gaps.append("decision_reason_unavailable")

    return {
        "status": "audited" if not gaps else "partial_evidence",
        "identity_scope": "single_decision_context",
        "policy_action_confirmed": confirmed, "selected_action": selected,
        "strategy": strategy, "streak_posture": posture, "streak_evidence": streak,
        "gold": g, "gold_above_interest_cap": reserve, "hp": health,
        "hp_urgency": "critical" if urgent else ("not_critical" if health is not None else "not_evidenced"),
        "level": lvl, "target_level": target, "xp": xp_value, "stage": stage_value,
        "round_transition": round_transition, "future_estimate": future,
        "composition_evidence": composition, "pair_evidence": pairs,
        "remaining_lives": remaining_lives, "interest_evidence": interest,
        "legal_action_types": [name for name, enabled in legal.items() if enabled],
        "alternatives": alternatives, "selected_action_cost_reference": selected_cost,
        "retained_gold_with_alternatives": retained,
        "measured_strength_delta": _finite(measured_strength_delta),
        "expected_gain": expected_gain, "risk": risk, "decision_reason": reason,
        "opportunity_cost_evidence": opportunity, "evidence_gaps": sorted(set(gaps)),
        "interpretation": "diagnostic_only_no_reward_or_policy_change",
        "evaluator_used_as_target": False,
        "learning_eligibility": "policy_executed_only" if confirmed else "excluded_forced_or_unconfirmed",
        "legal_mask_contract": "tft.ppo-action.v1",
    }
