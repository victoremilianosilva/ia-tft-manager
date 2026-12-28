"""Decision-level economic alternatives audit for Viewer traces.

This module is diagnostic only: it does not alter policy, rewards, masks, or training.
Evaluator/controller recommendations are intentionally not accepted as input.
"""
from __future__ import annotations

from math import isfinite
from typing import Any


def _finite(value: Any) -> float | None:
    if isinstance(value, bool):
        return None
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if isfinite(result) else None


def audit_economic_alternatives(
    *,
    gold: Any,
    hp: Any,
    level: Any,
    target_level: Any,
    xp: Any,
    stage: Any,
    action_masks: dict | None,
    shop_candidates: list[dict] | None,
    selected_action: str | None,
    action_source: str | None,
    execution_status: str | None,
    strategy: str | None,
    measured_strength_delta: Any = None,
    opportunity_cost_evidence: Any = None,
) -> dict:
    """Return legal, affordable alternatives and evidence gaps for one decision."""
    g, health, lvl, target, xp_value = map(_finite, (gold, hp, level, target_level, xp))
    stage_value = _finite(stage)
    strength_delta = _finite(measured_strength_delta)
    masks = action_masks if isinstance(action_masks, dict) else {}
    type_mask = masks.get("type_mask")
    shop_mask = masks.get("shop_mask")
    legal = {
        "BUY": bool(isinstance(type_mask, list) and len(type_mask) > 0 and type_mask[0]),
        "REROLL": bool(isinstance(type_mask, list) and len(type_mask) > 1 and type_mask[1]),
        "BUY_XP": bool(isinstance(type_mask, list) and len(type_mask) > 2 and type_mask[2]),
    }
    if not isinstance(g, (int, float)):
        return {"status": "economic_state_unavailable", "alternatives": [], "evidence_gaps": ["gold"]}
    urgent = health is not None and health <= 40
    alternatives = []
    gaps = []
    candidates = shop_candidates if isinstance(shop_candidates, list) else []
    if shop_candidates is None:
        gaps.append("shop_candidates_unavailable")
    for slot, item in enumerate(candidates):
        if not isinstance(item, dict):
            gaps.append("malformed_shop_candidate")
            continue
        if isinstance(shop_mask, list) and (slot >= len(shop_mask) or not shop_mask[slot]):
            continue
        cost = _finite(item.get("cost"))
        if cost is None:
            gaps.append(f"shop_cost_missing_slot_{slot}")
            continue
        affordability = cost <= g + 1e-6
        usefulness = item.get("priority") or item.get("intent") or item.get("composition_fit")
        if legal["BUY"] and affordability:
            alternatives.append({
                "action": "BUY", "slot": slot, "unit_id": item.get("unit_id"),
                "cost": cost, "affordable": True,
                "usefulness_evidence": usefulness,
                "opportunity_cost": _finite(item.get("opportunity_cost")),
                "status": "candidate_with_context" if usefulness else "candidate_usefulness_unproven",
            })
    if legal["REROLL"]:
        alternatives.append({
            "action": "REROLL", "cost": 2.0, "affordable": g >= 2,
            "status": "legal_but_shop_value_unmeasured",
        })
    if legal["BUY_XP"]:
        xp_affordable = g >= 4
        target_known = lvl is not None and target is not None
        alternatives.append({
            "action": "BUY_XP", "cost": 4.0, "affordable": xp_affordable,
            "level": lvl, "xp": xp_value, "target_level": target,
            "target_reached": bool(target_known and lvl >= target),
            "status": "target_level_context_available" if target_known else "target_level_evidence_missing",
        })
    reserve = max(0.0, g - 50.0)
    selected = str(selected_action or "UNKNOWN").upper()
    confirmed_policy = action_source in {"policy", "ppo"} and execution_status == "executed"
    cost_of_selected = {"BUY": 0, "REROLL": 2, "BUY_XP": 4}.get(selected)
    retained_above_cap = reserve > 0 and selected not in {"BUY", "REROLL", "BUY_XP"}
    evidence_complete = not gaps and shop_candidates is not None and type_mask is not None
    return {
        "status": "audited" if evidence_complete else "partial_evidence",
        "identity_scope": "single_decision_context",
        "policy_action_confirmed": confirmed_policy,
        "selected_action": selected,
        "strategy": strategy,
        "gold": g, "gold_above_interest_cap": reserve,
        "hp": health, "hp_urgency": "critical" if urgent else "not_evidenced",
        "level": lvl, "target_level": target, "xp": xp_value, "stage": stage_value,
        "legal_action_types": [name for name, enabled in legal.items() if enabled],
        "alternatives": alternatives,
        "selected_action_cost_reference": cost_of_selected,
        "retained_gold_with_alternatives": retained_above_cap and any(
            item.get("affordable") and item.get("status") != "candidate_usefulness_unproven"
            for item in alternatives
        ),
        "measured_strength_delta": strength_delta,
        "opportunity_cost_evidence": opportunity_cost_evidence,
        "evidence_gaps": gaps,
        "interpretation": "diagnostic_only_no_reward_or_policy_change",
        "evaluator_used_as_target": False,
    }
