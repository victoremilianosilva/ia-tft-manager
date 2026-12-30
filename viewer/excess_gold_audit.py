"""Viewer-only audit of PPO excess-gold investment decisions.

Consumes the existing identity-bound end-to-end decision trace. It never runs
inside training and never treats Evaluator/Controller recommendations as labels.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from math import isfinite
from typing import Any, Iterable

try:
    from hierarchical_rollout_contract import STRATEGY_CHOICES
    from semantic_observation import (
        SEMANTIC_ENTITY_FEATURES,
        SEMANTIC_ENTITY_SLOTS,
        SEMANTIC_GLOBAL_FEATURES,
        SEMANTIC_NUMERIC_DIM,
        SEMANTIC_STATE_CONTRACT_ID,
        SEMANTIC_STATE_CONTRACT_VERSION,
    )
except ImportError:
    from ..hierarchical_rollout_contract import STRATEGY_CHOICES
    from ..semantic_observation import (
        SEMANTIC_ENTITY_FEATURES,
        SEMANTIC_ENTITY_SLOTS,
        SEMANTIC_GLOBAL_FEATURES,
        SEMANTIC_NUMERIC_DIM,
        SEMANTIC_STATE_CONTRACT_ID,
        SEMANTIC_STATE_CONTRACT_VERSION,
    )

INTEREST_CAP_GOLD = 50
SHOP_SLOTS = 5
BOARD_SLOTS = 28
BENCH_SLOTS = 9
SHOP_ENTITY_START = SEMANTIC_GLOBAL_FEATURES + (BOARD_SLOTS + BENCH_SLOTS) * SEMANTIC_ENTITY_FEATURES
FEATURE_OCCUPIED = 0
FEATURE_COST = 2
FEATURE_CHAMPION_VALID = 5
FEATURE_COMPOSITION_MEMBER = 6
FEATURE_COMPOSITION_CORE = 7
FEATURE_PRIORITY = 39
FEATURE_INTENT = 40
FEATURE_LINEUP_TARGET = 42
FEATURE_OPPORTUNITY_COST = 43
FEATURE_OPPORTUNITY_AVAILABLE = 44
ACTION_TYPE_NAMES = (
    "BUY", "REROLL", "BUY_XP", "MOVE_BENCH", "MOVE_BOARD",
    "SELL", "PASS", "EQUIP_FROM_INVENTORY", "CRAFT_AND_EQUIP",
)


def _mapping(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _number(value: Any) -> float | None:
    if isinstance(value, bool):
        return None
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if isfinite(result) else None


def _strategy_selection_audit(strategy: dict, policy_active_strategy_id=None) -> dict:
    """Validate PPO strategy selection/persistence from its own decision trace."""
    active_id = _number(strategy.get("active_strategy_id"))
    previous_id = _number(strategy.get("previous_strategy_id"))
    sampled_id = _number(strategy.get("sampled_strategy_id"))
    active_name = strategy.get("active_strategy")
    boundary = strategy.get("boundary")
    transition = strategy.get("transition")
    log_probability = _number(strategy.get("strategy_log_probability"))
    context = strategy.get("strategy_context")
    context_valid = (
        isinstance(context, list) and len(context) == 2
        and all(_number(value) is not None for value in context)
    )
    valid_active_id = (
        active_id is not None and active_id.is_integer()
        and 0 <= int(active_id) < len(STRATEGY_CHOICES)
    )
    active_matches_catalog = (
        valid_active_id and active_name == STRATEGY_CHOICES[int(active_id)]
    )
    if not active_matches_catalog:
        status = "invalid_or_missing_active_strategy"
    elif boundary is True:
        sampled_valid = (
            sampled_id is not None and sampled_id.is_integer()
            and int(sampled_id) == int(active_id)
        )
        previous_valid = (
            previous_id is not None and previous_id.is_integer()
            and -1 <= int(previous_id) < len(STRATEGY_CHOICES)
        )
        expected_transition = previous_valid and int(previous_id) != int(active_id)
        if (
            strategy.get("decision_valid") is True
            and sampled_valid and previous_valid
            and transition is expected_transition
            and log_probability is not None
            and context_valid
        ):
            status = "valid_ppo_selection_at_boundary"
        else:
            status = "invalid_or_incomplete_boundary_selection"
    elif boundary is False:
        if (
            previous_id is not None and previous_id.is_integer()
            and int(previous_id) == int(active_id)
            and sampled_id is None
            and transition is False
            and context_valid
        ):
            status = "valid_strategy_persistence"
        else:
            status = "invalid_or_incomplete_strategy_persistence"
    else:
        status = "strategy_boundary_evidence_unavailable"
    policy_active_id = _number(policy_active_strategy_id)
    policy_active_matches = (
        policy_active_id is not None and policy_active_id.is_integer()
        and valid_active_id and int(policy_active_id) == int(active_id)
    )
    conditioned = (
        active_matches_catalog
        and policy_active_matches
        and strategy.get("action_policy_conditioning") is True
    )
    if status.startswith("valid_") and not policy_active_matches:
        status = "active_strategy_not_delivered_to_action_policy"
    elif status.startswith("valid_") and not conditioned:
        status = "active_strategy_not_confirmed_as_action_conditioning"
    return {
        "status": status,
        "active_strategy_id": int(active_id) if valid_active_id else None,
        "policy_active_strategy_id": int(policy_active_id) if policy_active_id is not None and policy_active_id.is_integer() else None,
        "previous_strategy_id": int(previous_id) if previous_id is not None and previous_id.is_integer() else None,
        "sampled_strategy_id": int(sampled_id) if sampled_id is not None and sampled_id.is_integer() else None,
        "boundary": boundary if isinstance(boundary, bool) else None,
        "transition": transition if isinstance(transition, bool) else None,
        "strategy_log_probability": log_probability,
        "strategy_context": context if context_valid else None,
        "action_policy_conditioning": conditioned,
    }


def _strategy_economic_assessment(
    strategy: str | None,
    action: str,
    action_source: str | None,
    execution_evidence: str,
    gold: float,
    hp: float | None,
    win_streak: float | None,
    loss_streak: float | None,
    urgency_evidence: list[str],
    has_actionable_opportunity: bool,
    opportunity_evidence_complete: bool,
    immediate_benefit_evidence: str,
) -> dict:
    """Classify only evidence-backed posture/action coherence; never emits reward."""
    spend_action = action in {"BUY", "BUY_XP", "REROLL"}
    preserve_action = action in {"PASS", "HOLD"}
    if action_source not in {"policy", "ppo"} or execution_evidence != "executed":
        return {"status": "not_a_confirmed_policy_action", "evidence": []}
    if strategy not in STRATEGY_CHOICES:
        return {"status": "strategy_unavailable", "evidence": []}
    urgent = bool(urgency_evidence)
    benefit = immediate_benefit_evidence == "present"
    if strategy == "ACCUMULATE_RESOURCES":
        if preserve_action and gold > INTEREST_CAP_GOLD and not urgent:
            if has_actionable_opportunity:
                return {"status": "retention_with_confirmed_opportunity", "evidence": ["actionable_opportunity_not_taken"]}
            if not opportunity_evidence_complete:
                return {"status": "resource_preservation_opportunity_evidence_incomplete", "evidence": ["shop_or_target_level_evidence_incomplete"]}
            return {"status": "consistent_resource_preservation", "evidence": ["gold_above_interest_cap", "no_actionable_opportunity", "no_hp_urgency"]}
        if spend_action and (urgent or has_actionable_opportunity or benefit):
            return {"status": "investment_supported_by_context", "evidence": ["investment_has_opportunity_or_urgency_or_measured_benefit"]}
        if spend_action and not opportunity_evidence_complete and not urgent and not benefit:
            return {"status": "investment_opportunity_evidence_incomplete", "evidence": ["shop_or_target_level_evidence_incomplete"]}
        if spend_action:
            return {"status": "investment_without_supporting_evidence", "evidence": ["no_urgency_opportunity_or_measured_benefit"]}
    elif strategy == "EMERGENCY_INVESTMENT":
        if urgent and spend_action and (has_actionable_opportunity or benefit):
            return {"status": "supported_emergency_investment", "evidence": ["hp_critical", "investment_executed", "opportunity_or_benefit"]}
        if urgent and preserve_action and has_actionable_opportunity:
            return {"status": "potential_emergency_underinvestment", "evidence": ["hp_critical", "actionable_opportunity_not_taken"]}
        if urgent and not opportunity_evidence_complete:
            return {"status": "emergency_opportunity_evidence_incomplete", "evidence": ["hp_critical", "shop_or_target_level_evidence_incomplete"]}
        if urgent:
            return {"status": "emergency_context_established_no_actionable_opportunity", "evidence": ["hp_critical", "no_actionable_opportunity"]}
        if hp is None:
            return {"status": "emergency_context_unavailable", "evidence": ["hp_unavailable"]}
        return {"status": "emergency_context_not_established", "evidence": ["hp_above_critical_threshold"]}
    elif strategy == "STABILIZE_BOARD":
        if spend_action and benefit:
            return {"status": "supported_board_stabilization", "evidence": ["investment_executed", "measured_immediate_benefit"]}
        if preserve_action and urgent and has_actionable_opportunity:
            return {"status": "potential_stabilization_gap", "evidence": ["hp_critical", "actionable_opportunity_not_taken"]}
        if preserve_action and urgent and not opportunity_evidence_complete:
            return {"status": "stabilization_opportunity_evidence_incomplete", "evidence": ["hp_critical", "shop_or_target_level_evidence_incomplete"]}
        return {"status": "board_stabilization_evidence_inconclusive", "evidence": []}
    elif strategy == "PRESERVE_WIN_STREAK":
        if win_streak is None:
            return {"status": "win_streak_context_unavailable", "evidence": ["win_streak_not_persisted"]}
        if win_streak >= 2:
            if preserve_action and not urgent and not has_actionable_opportunity and opportunity_evidence_complete:
                return {"status": "consistent_win_streak_preservation", "evidence": ["active_win_streak", "no_urgent_opportunity"]}
            if spend_action and benefit:
                return {"status": "supported_win_streak_protection", "evidence": ["active_win_streak", "measured_immediate_benefit"]}
            return {"status": "win_streak_decision_inconclusive", "evidence": ["active_win_streak"]}
        return {"status": "win_streak_not_active", "evidence": ["win_streak_below_activation_threshold"]}
    elif strategy == "PRESERVE_LOSS_STREAK":
        if loss_streak is None:
            return {"status": "loss_streak_context_unavailable", "evidence": ["loss_streak_not_persisted"]}
        if loss_streak < 2:
            return {"status": "loss_streak_not_active", "evidence": ["loss_streak_below_activation_threshold"]}
        if hp is None:
            return {"status": "loss_streak_hp_context_unavailable", "evidence": ["hp_not_persisted"]}
        if hp <= 40:
            return {"status": "loss_streak_strategy_under_health_pressure", "evidence": ["hp_critical", "active_loss_streak"]}
        if preserve_action and not has_actionable_opportunity and opportunity_evidence_complete:
            return {"status": "consistent_controlled_loss_preservation", "evidence": ["active_loss_streak", "hp_above_critical_threshold", "no_actionable_opportunity"]}
        if preserve_action and not opportunity_evidence_complete:
            return {"status": "loss_streak_opportunity_evidence_incomplete", "evidence": ["active_loss_streak", "shop_or_target_level_evidence_incomplete"]}
        if spend_action:
            return {"status": "investment_requires_loss_streak_review", "evidence": ["active_loss_streak", "spending_during_controlled_loss"]}
        return {"status": "loss_streak_decision_inconclusive", "evidence": ["active_loss_streak"]}
    return {"status": "strategy_action_inconclusive", "evidence": []}


def _first_row(value: Any) -> list | None:
    if not isinstance(value, list):
        return None
    if value and isinstance(value[0], list):
        return value[0]
    return value


# v9 semantic global feature offsets: HP/100, win_streak/10, loss_streak/10.
STRATEGY_FACT_FEATURES = {"hp": 0, "win_streak": 8, "loss_streak": 9}
STRATEGY_FACT_TOLERANCE = 1e-6


def _strategy_context_reconciliation(ppo: dict, identity: dict, before: dict,
                                     economy: dict, strategy: dict) -> dict:
    """Compare same-decision native facts with the exact v9 semantic policy input.

    This validates projection integrity; it does not prescribe which strategy
    should be selected or attribute a decision causally to any raw feature.
    """
    semantic_input = _mapping(ppo.get("semantic_input"))
    policy_input = _mapping(ppo.get("policy_input"))
    semantic = _mapping(policy_input.get("semantic_state"))
    numeric = _first_row(semantic.get("numeric"))
    contract_id = semantic_input.get("contract_id") or semantic.get("contract_id")
    contract_version = semantic_input.get("contract_version")
    if contract_version is None:
        contract_version = semantic.get("contract_version")
    declared_dim = semantic_input.get("numeric_dim_declared")
    observed_dim = semantic_input.get("numeric_dim_observed")
    contract_valid = (
        semantic_input.get("valid") is True
        and contract_id == SEMANTIC_STATE_CONTRACT_ID
        and contract_version == SEMANTIC_STATE_CONTRACT_VERSION
        and declared_dim in (None, SEMANTIC_NUMERIC_DIM)
        and observed_dim in (None, SEMANTIC_NUMERIC_DIM)
        and isinstance(numeric, list) and len(numeric) == SEMANTIC_NUMERIC_DIM
        and all(_number(value) is not None for value in numeric)
    )
    native_context = _mapping(ppo.get("strategy_context_native_facts"))
    native_context_present = native_context.get("source") == "native_player_state"
    native_context_identity = _mapping(native_context.get("identity"))
    if native_context_present:
        raw_native = {
            "hp": native_context.get("hp"),
            "win_streak": native_context.get("win_streak"),
            "loss_streak": native_context.get("loss_streak"),
        }
        native_fact_source = "native_player_state_same_policy_context"
    else:
        # Legacy traces retain a useful fallback, but cannot prove same-snapshot delivery.
        raw_native = {
            "hp": before.get("hp"),
            "win_streak": economy.get("win_streak") if economy.get("win_streak") is not None else before.get("win_streak"),
            "loss_streak": economy.get("loss_streak") if economy.get("loss_streak") is not None else before.get("loss_streak"),
        }
        native_fact_source = "legacy_player_log_fallback_not_same_policy_snapshot"
    native = {name: _number(value) for name, value in raw_native.items()}
    valid = {
        "hp": native["hp"] is not None and 0.0 <= native["hp"] <= 100.0,
        "win_streak": native["win_streak"] is not None and native["win_streak"] >= 0 and native["win_streak"].is_integer(),
        "loss_streak": native["loss_streak"] is not None and native["loss_streak"] >= 0 and native["loss_streak"].is_integer(),
    }
    normalized = {
        "hp": native["hp"] / 100.0 if valid["hp"] else None,
        "win_streak": native["win_streak"] / 10.0 if valid["win_streak"] else None,
        "loss_streak": native["loss_streak"] / 10.0 if valid["loss_streak"] else None,
    }
    facts, mismatches, missing = {}, [], []
    for name, offset in STRATEGY_FACT_FEATURES.items():
        projected = _number(numeric[offset]) if contract_valid else None
        expected = normalized[name]
        delta = projected - expected if projected is not None and expected is not None else None
        matches = abs(delta) <= STRATEGY_FACT_TOLERANCE if delta is not None else None
        if matches is False:
            mismatches.append(name)
        if matches is None:
            missing.append(name)
        facts[name] = {
            "native_value": native[name], "native_normalized": expected,
            "semantic_value": projected, "delta": delta, "matches": matches,
            "valid": valid[name], "semantic_feature_index": offset,
        }

    head_identity = _mapping(strategy.get("head_identity"))
    identity_fields = {
        "player_id": "player_id",
        "player_decision_sequence": "player_decision_sequence",
        "engine_instance_id": "engine_instance_id",
        "decision_sequence": "decision_sequence",
        "engine_match_id": "episode_id",
    }
    identity_checks, identity_mismatches, identity_missing = {}, [], []
    for trace_key, head_key in identity_fields.items():
        expected, observed = identity.get(trace_key), head_identity.get(head_key)
        if expected is None:
            continue
        if observed is None:
            identity_missing.append(head_key)
            identity_checks[head_key] = "not_persisted"
        elif str(expected) != str(observed):
            identity_mismatches.append(head_key)
            identity_checks[head_key] = "mismatch"
        else:
            identity_checks[head_key] = "match"
    native_identity_fields = {
        "match_id": "match_id",
        "player_id": "player_id",
        "player_decision_sequence": "player_decision_sequence",
        "engine_instance_id": "engine_instance_id",
        "engine_match_id": "engine_match_id",
        "decision_sequence": "decision_sequence",
    }
    for trace_key, native_key in native_identity_fields.items():
        expected, observed = identity.get(trace_key), native_context_identity.get(native_key)
        if expected is None:
            continue
        if observed is None:
            identity_missing.append("native_" + native_key)
            identity_checks["native_" + native_key] = "not_persisted"
        elif str(expected) != str(observed):
            identity_mismatches.append("native_" + native_key)
            identity_checks["native_" + native_key] = "mismatch"
        else:
            identity_checks["native_" + native_key] = "match"
    player_round = identity.get("round")
    native_player_round = native_context_identity.get("player_round")
    if player_round is not None:
        if native_player_round is None:
            identity_missing.append("native_player_round")
            identity_checks["native_player_round"] = "not_persisted"
        elif str(player_round) != str(native_player_round):
            identity_mismatches.append("native_player_round")
            identity_checks["native_player_round"] = "mismatch"
        else:
            identity_checks["native_player_round"] = "match"
    engine_round = native_context_identity.get("engine_round")
    head_round = head_identity.get("round")
    if engine_round is None or head_round is None:
        identity_missing.append("native_engine_round_or_head_round")
        identity_checks["engine_round"] = "not_persisted"
    elif str(engine_round) != str(head_round):
        identity_mismatches.append("native_engine_round")
        identity_checks["engine_round"] = "mismatch"
    else:
        identity_checks["engine_round"] = "match"
    native_to_head_fields = {
        "player_id": "player_id",
        "player_decision_sequence": "player_decision_sequence",
        "engine_instance_id": "engine_instance_id",
        "engine_match_id": "episode_id",
        "decision_sequence": "decision_sequence",
    }
    for native_key, head_key in native_to_head_fields.items():
        expected, observed = native_context_identity.get(native_key), head_identity.get(head_key)
        if expected is None or observed is None:
            identity_missing.append("native_head_" + native_key)
            identity_checks["native_head_" + native_key] = "not_persisted"
        elif str(expected) != str(observed):
            identity_mismatches.append("native_head_" + native_key)
            identity_checks["native_head_" + native_key] = "mismatch"
        else:
            identity_checks["native_head_" + native_key] = "match"
    head_required = ("player_id", "player_decision_sequence", "engine_instance_id", "episode_id", "decision_sequence", "round")
    native_required = ("match_id", "player_id", "player_decision_sequence", "engine_instance_id", "engine_match_id", "decision_sequence", "engine_round", "player_round")
    identity_complete = (
        all(head_identity.get(key) is not None for key in head_required)
        and native_context_present
        and all(native_context_identity.get(key) is not None for key in native_required)
    )
    freshness = semantic_input.get("freshness_status") or semantic_input.get("status") or semantic.get("freshness_status")
    semantic_vector_present = isinstance(numeric, list)
    semantic_contract_declared = contract_id is not None or contract_version is not None
    semantic_invalid = (
        semantic_vector_present and (
            (contract_id is not None and contract_id != SEMANTIC_STATE_CONTRACT_ID)
            or (contract_version is not None and contract_version != SEMANTIC_STATE_CONTRACT_VERSION)
            or (semantic_input.get("valid") is False)
            or (declared_dim is not None and declared_dim != SEMANTIC_NUMERIC_DIM)
            or (observed_dim is not None and observed_dim != SEMANTIC_NUMERIC_DIM)
            or len(numeric) != SEMANTIC_NUMERIC_DIM
            or any(_number(value) is None for value in numeric)
        )
    )
    native_invalid = any(
        raw_native[name] is not None and (
            native[name] is None or not valid[name]
        )
        for name in native
    )
    if str(freshness or "").casefold() == "stale" or identity_mismatches:
        status = "stale"
    elif semantic_invalid or native_invalid:
        status = "invalid"
    elif mismatches:
        status = "contradiction_confirmed"
    elif (
        missing or not identity_complete or identity_missing
        or not semantic_vector_present or not semantic_contract_declared
        or contract_id is None or contract_version is None
        or semantic_input.get("valid") is not True
        or any(raw_native[name] is None for name in raw_native)
    ):
        status = "context_missing"
    else:
        status = "consistent"

    mask, logits = strategy.get("strategy_mask"), strategy.get("strategy_logits")
    probabilities = strategy.get("strategy_probabilities")
    selected_id = strategy.get("sampled_strategy_id")
    if selected_id is None and strategy.get("boundary") is not True:
        selected_id = strategy.get("active_strategy_id")
    selected_id = selected_id if isinstance(selected_id, int) and not isinstance(selected_id, bool) else None
    head_status = "not_a_new_boundary" if strategy.get("boundary") is False else "boundary_status_unavailable"
    legal_ids = []
    selected_logit = competitor_logit = margin = None
    if strategy.get("boundary") is True:
        mask_valid = (
            isinstance(mask, list) and len(mask) == len(STRATEGY_CHOICES)
            and all(type(value) is bool for value in mask)
        )
        logits_shape_valid = isinstance(logits, list) and len(logits) == len(STRATEGY_CHOICES)
        if not mask_valid or not logits_shape_valid:
            head_status = "missing_or_invalid_mask_logits"
        elif selected_id is None or not 0 <= selected_id < len(STRATEGY_CHOICES):
            head_status = "invalid_selected_strategy"
        else:
            legal_ids = [i for i, allowed in enumerate(mask) if allowed]
            if not legal_ids or selected_id not in legal_ids:
                head_status = "selected_strategy_not_legal"
            elif any(_number(logits[i]) is None for i in legal_ids):
                head_status = "invalid_legal_strategy_logits"
            else:
                selected_logit = _number(logits[selected_id])
                competitors = [_number(logits[i]) for i in legal_ids if i != selected_id]
                if competitors:
                    competitor_logit = max(competitors)
                    margin = selected_logit - competitor_logit
                    head_status = "validated"
                else:
                    head_status = "single_legal_strategy"
    context = strategy.get("strategy_context")
    context_valid = isinstance(context, list) and len(context) == 2 and all(_number(x) is not None for x in context)
    head_input = strategy.get("strategy_head_input")
    recurrent = strategy.get("strategy_recurrent_features")
    previous_strategy_input = strategy.get("strategy_previous_id_input")
    hierarchical_input = _mapping(policy_input.get("hierarchical"))
    policy_active_strategy_id = hierarchical_input.get("active_strategy_id")
    head_input_valid = (
        strategy.get("strategy_head_input_contract") == "tft.ppo.strategy-head-input.v1"
        and isinstance(head_input, list) and all(_number(x) is not None for x in head_input)
        and isinstance(recurrent, list) and all(_number(x) is not None for x in recurrent)
        and len(head_input) == len(recurrent) + len(STRATEGY_CHOICES)
        and context_valid and isinstance(previous_strategy_input, int)
        and -1 <= previous_strategy_input < len(STRATEGY_CHOICES)
    )
    return {
        "status": status, "semantic_contract_valid": contract_valid,
        "identity_status": "mismatch" if identity_mismatches else "complete" if identity_complete and not identity_missing else "incomplete",
        "identity_checks": identity_checks, "identity_mismatches": identity_mismatches,
        "identity_missing_fields": identity_missing,
        "native_fact_source": native_fact_source,
        "native_facts": native,
        "facts": facts, "missing_facts": missing, "mismatched_facts": mismatches,
        "strategy_head": {
            "status": head_status, "sampling_status": strategy.get("sampling_status"),
            "boundary": strategy.get("boundary"), "active_strategy": strategy.get("active_strategy"),
            "sampled_strategy": strategy.get("sampled_strategy"),
            "mask": mask if isinstance(mask, list) else None, "legal_strategy_ids": legal_ids,
            "logits": logits if isinstance(logits, list) else None,
            "pre_mask_logits": strategy.get("strategy_pre_mask_logits"),
            "probabilities": probabilities if isinstance(probabilities, list) else None,
            "selected_logit": selected_logit, "strongest_legal_competitor_logit": competitor_logit,
            "selected_minus_best_legal_logit": margin,
            "margin_semantics": "logit_score_difference_not_probability_or_causal_attribution",
            "head_input_contract": strategy.get("strategy_head_input_contract"),
            "head_input_status": (
                "not_a_new_boundary" if strategy.get("boundary") is False
                else "boundary_status_unavailable" if strategy.get("boundary") is not True
                else "complete" if head_input_valid else "missing_or_invalid"
            ),
            "head_input": head_input if head_input_valid else None,
            "head_input_length": len(head_input) if isinstance(head_input, list) else None,
            "recurrent_features": recurrent if isinstance(recurrent, list) else None,
            "recurrent_features_length": len(recurrent) if isinstance(recurrent, list) else None,
            "previous_strategy_id_input": previous_strategy_input,
            "policy_active_strategy_id": policy_active_strategy_id,
            "action_policy_conditioning": strategy.get("action_policy_conditioning"),
            "strategy_context": context if context_valid else None,
            "strategy_context_feature_names": ["normalized_strategy_age", "recent_reward_ema"],
        },
        "interpretation": (
            "Native/semantic agreement validates fact delivery only. The strategy head "
            "consumes recurrent features and prior-strategy/context inputs; raw streak/HP "
            "values are not direct causal attributions or mandatory strategy rules."
        ),
    }


def _mask_values(masks: dict, name: str) -> list | None:
    values = masks.get(name)
    if not isinstance(values, list):
        return None
    if values and isinstance(values[0], list):
        return values[0]
    return values


def _policy_delivery(ppo: dict) -> dict:
    policy_input = _mapping(ppo.get("policy_input"))
    semantic = _mapping(policy_input.get("semantic_state"))
    semantic_input = _mapping(ppo.get("semantic_input"))
    numeric = _first_row(semantic.get("numeric"))
    valid = (
        semantic_input.get("valid") is True
        and semantic.get("contract_id") == SEMANTIC_STATE_CONTRACT_ID
        and semantic_input.get("contract_version") == SEMANTIC_STATE_CONTRACT_VERSION
        and semantic_input.get("numeric_dim_declared") == SEMANTIC_NUMERIC_DIM
        and semantic_input.get("numeric_dim_observed") == SEMANTIC_NUMERIC_DIM
        and len(numeric or ()) == SEMANTIC_NUMERIC_DIM
        and isinstance(numeric, list)
        and all(_number(item) is not None for item in numeric)
    )
    gold_normalized = _number(numeric[5]) if valid else None
    interest_normalized = _number(numeric[11]) if valid else None
    excess_feature = (
        max(0.0, gold_normalized - INTEREST_CAP_GOLD / 200.0)
        if gold_normalized is not None else None
    )
    hierarchical = _mapping(policy_input.get("hierarchical"))
    policy_active_strategy_id = _number(hierarchical.get("active_strategy_id"))
    strategy = _mapping(ppo.get("strategy_decision"))
    plan = _mapping(ppo.get("composition_plan"))
    plan_delivery = _mapping(plan.get("policy_delivery"))
    decision_active_strategy_id = _number(strategy.get("active_strategy_id"))
    strategy_delivered = (
        strategy.get("action_policy_conditioning") is True
        and policy_active_strategy_id is not None
        and policy_active_strategy_id.is_integer()
        and 0 <= policy_active_strategy_id < len(STRATEGY_CHOICES)
        and decision_active_strategy_id is not None
        and decision_active_strategy_id.is_integer()
        and int(policy_active_strategy_id) == int(decision_active_strategy_id)
        and strategy.get("active_strategy") == STRATEGY_CHOICES[int(policy_active_strategy_id)]
    )
    return {
        "semantic_contract_id": semantic.get("contract_id"),
        "semantic_contract_version": semantic_input.get("contract_version"),
        "semantic_numeric_dim": len(numeric or ()),
        "reserve_features_status": "delivered" if valid and excess_feature is not None and interest_normalized is not None else "unavailable",
        "gold_above_50_normalized": excess_feature,
        "interest_if_resolved_now": interest_normalized * 5.0 if interest_normalized is not None else None,
        "gold_feature_normalized": gold_normalized,
        "strategy_context_status": "delivered" if strategy_delivered else "unavailable",
        "active_strategy": strategy.get("active_strategy"),
        "active_strategy_id": int(policy_active_strategy_id) if policy_active_strategy_id is not None and policy_active_strategy_id.is_integer() else None,
        "composition_membership_status": (
            "delivered" if plan_delivery.get("composition_membership_in_semantic_encoder") is True
            else "unavailable"
        ),
        "target_level_status": (
            "delivered" if plan_delivery.get("target_level_in_semantic_encoder") is True
            else "unavailable"
        ),
        "composition_identity": (_mapping(plan.get("composition"))).get("identity"),
        "target_level": (_mapping(plan.get("target_level"))).get("selected"),
    }


def _shop_opportunities(ppo: dict, gold: float) -> tuple[list[dict], str]:
    policy_input = _mapping(ppo.get("policy_input"))
    masks = _mapping(policy_input.get("action_masks"))
    type_mask = _mask_values(masks, "type_mask")
    shop_mask = _mask_values(masks, "shop_mask")
    semantic = _mapping(policy_input.get("semantic_state"))
    semantic_input = _mapping(ppo.get("semantic_input"))
    numeric = _first_row(semantic.get("numeric"))
    champion_ids = _first_row(semantic.get("champion_ids"))
    if (
        semantic_input.get("valid") is not True
        or semantic.get("contract_id") != SEMANTIC_STATE_CONTRACT_ID
        or semantic_input.get("contract_version") != SEMANTIC_STATE_CONTRACT_VERSION
        or not isinstance(numeric, list)
        or len(numeric) != SEMANTIC_NUMERIC_DIM
    ):
        return [], "semantic_candidates_unavailable"
    if type_mask is None or len(type_mask) <= 0 or shop_mask is None:
        return [], "legal_shop_masks_unavailable"
    if not bool(type_mask[0]):
        return [], "buy_not_legal"
    candidates = []
    incomplete_candidate_evidence = False
    for slot in range(min(SHOP_SLOTS, len(shop_mask))):
        if not bool(shop_mask[slot]):
            continue
        offset = SHOP_ENTITY_START + slot * SEMANTIC_ENTITY_FEATURES
        row = numeric[offset:offset + SEMANTIC_ENTITY_FEATURES]
        if len(row) != SEMANTIC_ENTITY_FEATURES:
            incomplete_candidate_evidence = True
            continue
        occupied = _number(row[FEATURE_OCCUPIED])
        champion_valid = _number(row[FEATURE_CHAMPION_VALID])
        cost_normalized = _number(row[FEATURE_COST])
        priority = _number(row[FEATURE_PRIORITY])
        intent = _number(row[FEATURE_INTENT])
        opportunity_cost = _number(row[FEATURE_OPPORTUNITY_COST])
        opportunity_available = _number(row[FEATURE_OPPORTUNITY_AVAILABLE])
        if None in (occupied, champion_valid, cost_normalized, priority, intent, opportunity_cost, opportunity_available):
            incomplete_candidate_evidence = True
            continue
        champion_id = (
            champion_ids[BOARD_SLOTS + BENCH_SLOTS + slot]
            if isinstance(champion_ids, list) and len(champion_ids) > BOARD_SLOTS + BENCH_SLOTS + slot
            else None
        )
        if occupied > 0.5 and (champion_valid <= 0.5 or champion_id in (None, 0)):
            incomplete_candidate_evidence = True
        cost = max(0.0, cost_normalized * 5.0)
        useful = (
            occupied > 0.5 and champion_valid > 0.5 and champion_id not in (None, 0)
            and (
                priority > 0.0 or intent > 0.0
                or _number(row[FEATURE_COMPOSITION_MEMBER]) == 1.0
                or _number(row[FEATURE_COMPOSITION_CORE]) == 1.0
                or _number(row[FEATURE_LINEUP_TARGET]) == 1.0
                or (opportunity_available > 0.5 and opportunity_cost > 0.0)
            )
        )
        if useful and cost <= gold + 1e-6:
            candidates.append({
                "slot": slot,
                "champion_id": champion_id,
                "cost_estimate": round(cost, 3),
                "priority": priority,
                "intent": intent,
                "opportunity_cost": opportunity_cost,
            })
    return candidates, "candidate_evidence_incomplete" if incomplete_candidate_evidence else "available"


def _decision_record(record: dict) -> dict | None:
    identity = _mapping(record.get("identity"))
    ppo = _mapping(record.get("ppo"))
    if (
        not identity.get("match_id")
        or type(identity.get("player_id")) is not int
        or type(identity.get("round")) is not int
        or type(identity.get("player_decision_sequence")) is not int
    ):
        return None
    before = _mapping(ppo.get("state_before"))
    after = _mapping(ppo.get("state_after"))
    economy = _mapping(ppo.get("economy_context"))
    gold = _number(economy.get("gold"))
    if gold is None:
        gold = _number(before.get("gold"))
    if gold is None:
        return None
    gold_after = _number(after.get("gold"))
    diagnostics = _mapping(ppo.get("economic_diagnostics"))
    gold_before_interest = _number(diagnostics.get("gold_before_interest"))
    if gold_before_interest is None:
        gold_before_interest = _number(economy.get("gold_before_interest"))
    interest_before = _number(diagnostics.get("interest_if_resolved_before"))
    if interest_before is None:
        interest_before = _number(economy.get("interest_if_resolved_now"))
    interest_after = _number(diagnostics.get("interest_if_resolved_after"))
    reward_trace = _mapping(ppo.get("reward_trace"))
    reward_components = _mapping(reward_trace.get("raw_components"))
    reward_presence = _mapping(reward_trace.get("component_presence"))
    reward_sources = _mapping(reward_trace.get("component_sources"))
    economic_reward = _mapping(ppo.get("economic_contextual_reward"))
    economic_reward_record = {
        "contract_id": economic_reward.get("contract_id"),
        "contract_version": economic_reward.get("contract_version"),
        "evidence_available": economic_reward.get("evidence_available"),
        "evaluator_independent": economic_reward.get("evaluator_independent"),
        "ppo_reward_applied": economic_reward.get("ppo_reward_applied"),
        "interest": _number(economic_reward.get("interest")),
        "xp": _number(economic_reward.get("xp")),
        "shop_opportunity": _number(economic_reward.get("shop_opportunity")),
        "total": _number(economic_reward.get("total")),
        "causal_action_event_id": economic_reward.get("causal_action_event_id"),
    } if economic_reward else None
    reward_trace_link = {
        "contract_id": reward_trace.get("contract_id"),
        "contract_version": reward_trace.get("contract_version"),
        "source_action_event_id": reward_trace.get("source_action_event_id"),
        "economy": _number(reward_components.get("economy")),
        "economy_status": reward_presence.get("economy"),
        "economy_source_event_id": reward_sources.get("economy"),
        "opportunity_cost": _number(reward_components.get("opportunity_cost")),
        "opportunity_cost_status": reward_presence.get("opportunity_cost"),
        "opportunity_cost_source_event_id": reward_sources.get("opportunity_cost"),
        "reconciliation_delta": _number(reward_trace.get("reconciliation_delta")),
        "ppo_received_reward": _number(reward_trace.get("ppo_received_reward")),
    } if reward_trace else None
    if economic_reward_record is not None:
        trace_economy = _number(reward_components.get("economy"))
        detailed_total = economic_reward_record["total"]
        trace_event_id = reward_sources.get("economy")
        detailed_event_id = economic_reward_record["causal_action_event_id"]
        economic_reward_record["reward_trace_consistent"] = (
            abs(trace_economy - detailed_total) <= 1e-6
            and trace_event_id == detailed_event_id
            if trace_economy is not None and detailed_total is not None
            and trace_event_id is not None and detailed_event_id is not None
            else None
        )
    proposed_action = str(ppo.get("proposed_action") or ppo.get("action") or "UNKNOWN").upper()
    executed_action_raw = ppo.get("executed_action")
    action = str(executed_action_raw).upper() if executed_action_raw is not None else "UNKNOWN"
    execution_evidence = "executed" if executed_action_raw is not None else "unavailable"
    cost = _number(diagnostics.get("action_cost"))
    if cost is None and gold_after is not None:
        cost = max(0.0, gold - gold_after)
    if cost is None:
        cost = 0.0
    delivery = _policy_delivery(ppo)
    opportunities, opportunity_status = _shop_opportunities(ppo, gold)
    strategy = _mapping(ppo.get("strategy_decision"))
    strategy_context_reconciliation = _strategy_context_reconciliation(
        ppo, identity, before, economy, strategy
    )
    strategy_selection = _strategy_selection_audit(
        strategy, delivery.get("active_strategy_id")
    )
    legal_audit = _mapping(ppo.get("legal_action_audit"))
    policy_diagnostics = _mapping(ppo.get("policy_diagnostics"))
    execution_status = ppo.get("execution_status") or policy_diagnostics.get("status")
    action_source = ppo.get("action_source") or legal_audit.get("action_source")
    if action_source is None and execution_status == "policy_selected":
        action_source = "policy"
    target_level = delivery.get("target_level")
    level = _number(economy.get("level"))
    if level is None:
        level = _number(before.get("level"))
    type_mask = _mask_values(_mapping(_mapping(ppo.get("policy_input")).get("action_masks")), "type_mask")
    legal_action_types = (
        [ACTION_TYPE_NAMES[index] for index, enabled in enumerate(type_mask)
         if index < len(ACTION_TYPE_NAMES) and bool(enabled)]
        if type_mask is not None else []
    )
    xp_legal = bool(type_mask is not None and len(type_mask) > 2 and type_mask[2])
    xp_opportunity = bool(
        xp_legal and level is not None and isinstance(target_level, (int, float))
        and level < float(target_level)
        and delivery["target_level_status"] == "delivered"
    )
    hp = _number(before.get("hp"))
    loss_streak = _number(economy.get("loss_streak"))
    urgency_reasons = []
    if hp is not None and hp <= 40.0:
        urgency_reasons.append("low_hp")
    urgency = bool(urgency_reasons)
    eliminated_before_decision = (
        (hp is not None and hp <= 0.0)
        or before.get("alive") is False
        or ppo.get("player_eliminated") is True
        or execution_status in {"post_elimination", "player_eliminated"}
    )
    below_interest_cap_spend = (
        action_source in {"policy", "ppo"}
        and action in {"BUY", "BUY_XP", "REROLL"}
        and cost > 0
        and gold <= INTEREST_CAP_GOLD
    )
    outcomes = record.get("outcomes") if isinstance(record.get("outcomes"), list) else []
    outcome = _mapping(outcomes[0]) if outcomes else {}
    outcome_state = _mapping(outcome.get("state_after"))
    level_after = _number(after.get("level"))
    xp_before = _number(before.get("xp"))
    xp_after = _number(after.get("xp"))
    board_power_before = _number(before.get("board_power"))
    board_power_after = _number(after.get("board_power"))
    measurable_improvement = diagnostics.get("measurable_improvement")
    immediate_benefit = (
        measurable_improvement is True
        or (
            board_power_before is not None and board_power_after is not None
            and board_power_after > board_power_before
        )
        or (
            level is not None and level_after is not None and level_after > level
        )
        or (xp_before is not None and xp_after is not None and xp_after > xp_before)
    )
    immediate_benefit_evidence = (
        "present" if immediate_benefit
        else "absent" if measurable_improvement is False
        else "unavailable"
    )
    win_streak = _number(economy.get("win_streak"))
    strategy_economic_assessment = _strategy_economic_assessment(
        strategy.get("active_strategy"), action, action_source, execution_evidence,
        gold, hp, win_streak, loss_streak, urgency_reasons,
        bool(
            xp_opportunity
            or (opportunities and opportunity_status == "available")
        ),
        opportunity_status in {"available", "buy_not_legal"} and (
            not xp_legal or delivery["target_level_status"] == "delivered"
        ),
        immediate_benefit_evidence,
    )
    return {
        "identity": {
            "match_id": str(identity["match_id"]),
            "player_id": identity["player_id"],
            "round": identity["round"],
            "stage": identity.get("stage"),
            "player_decision_sequence": identity["player_decision_sequence"],
            "engine_match_id": identity.get("engine_match_id"),
            "engine_instance_id": identity.get("engine_instance_id"),
        },
        "action_context_status": _mapping(record.get("status")).get("action_context", "not_reported"),
        "action": action,
        "proposed_action": proposed_action,
        "executed_action": action if execution_evidence == "executed" else None,
        "execution_evidence": execution_evidence,
        "eliminated_before_decision": eliminated_before_decision,
        "gold_before": gold,
        "gold_after": gold_after,
        "gold_before_interest": gold_before_interest,
        "interest_if_resolved_before": interest_before,
        "interest_if_resolved_after": interest_after,
        "excess_before": max(0.0, gold - INTEREST_CAP_GOLD),
        "gold_spent": max(0.0, cost),
        "reward_trace": reward_trace_link,
        "hp_before": hp,
        "board_power_before": board_power_before,
        "board_power_after": board_power_after,
        "immediate_benefit_evidence": immediate_benefit_evidence,
        "loss_streak": loss_streak,
        "win_streak": win_streak,
        "strategy": strategy.get("active_strategy"),
        "strategy_selection": strategy_selection,
        "strategy_context_reconciliation": strategy_context_reconciliation,
        "strategy_economic_assessment": strategy_economic_assessment,
        "future_projection_metadata": _mapping(ppo.get("future_projection_delivery")),
        "future_projection_policy_status": (
            "target_level_semantic_feature_delivered"
            if delivery["target_level_status"] == "delivered"
            else "target_level_semantic_feature_unavailable"
        ),
        "economic_reward": economic_reward_record,
        "strategic_coherence_reward": _mapping(ppo.get("strategic_coherence_reward")),
        "composition": delivery.get("composition_identity"),
        "composition_version": (_mapping(_mapping(ppo.get("composition_plan")).get("composition"))).get("version"),
        "target_level": target_level,
        "level_before": level,
        "legal_action_types": legal_action_types,
        "action_source": action_source,
        "execution_status": execution_status,
        "chosen_action_fully_validated": legal_audit.get("chosen_action_fully_validated"),
        "delivery": delivery,
        "shop_opportunities": opportunities,
        "shop_opportunity_status": opportunity_status,
        "xp_opportunity": xp_opportunity,
        "urgency_evidence": urgency_reasons,
        "below_interest_cap_spend": bool(below_interest_cap_spend),
        "below_interest_cap_spend_status": (
            "urgent" if below_interest_cap_spend and urgency
            else "urgency_not_evidenced" if below_interest_cap_spend
            else "not_applicable"
        ),
        "outcome": {
            "placement": outcome.get("placement", outcome_state.get("placement")),
            "hp_after": _number(outcome_state.get("hp")),
            "board_power_after": _number(outcome_state.get("board_power")),
            "gold_after": _number(outcome_state.get("gold")),
            "level_after": _number(outcome_state.get("level")),
            "round": outcome.get("round"),
        } if outcome else None,
    }


def build_excess_gold_audit(decision_trace: dict | Iterable[dict]) -> dict:
    """Build match/player/round metrics from already identity-validated PPO traces."""
    if isinstance(decision_trace, dict):
        records = decision_trace.get("records", ())
    else:
        records = []
        for item in decision_trace or ():
            if isinstance(item, dict) and "records" in item:
                records.extend(item.get("records") or ())
            else:
                records.append(item)
    decisions = []
    seen_identities = set()
    input_record_count = 0
    invalid_identity_record_count = 0
    unclassified_record_count = 0
    duplicate_record_count = 0
    action_context_status_counts = Counter()
    for record in records or ():
        input_record_count += 1
        if not isinstance(record, dict):
            invalid_identity_record_count += 1
            continue
        record_status = _mapping(record.get("status"))
        action_context_status_counts[str(record_status.get("action_context") or "not_reported")] += 1
        identity_candidate = _mapping(record.get("identity"))
        if (
            not identity_candidate.get("match_id")
            or type(identity_candidate.get("player_id")) is not int
            or type(identity_candidate.get("round")) is not int
            or type(identity_candidate.get("player_decision_sequence")) is not int
        ):
            invalid_identity_record_count += 1
            continue
        item = _decision_record(record)
        if item is None:
            unclassified_record_count += 1
            continue
        identity = item["identity"]
        identity_key = (
            identity["match_id"], identity["engine_instance_id"],
            str(identity["engine_match_id"]), identity["player_id"],
            identity["round"], identity["player_decision_sequence"],
        )
        if identity_key in seen_identities:
            duplicate_record_count += 1
            continue
        seen_identities.add(identity_key)
        decisions.append(item)
    decisions.sort(key=lambda item: (
        item["identity"]["match_id"], item["identity"]["player_id"],
        item["identity"]["round"], item["identity"]["player_decision_sequence"],
    ))

    status_counts = Counter()
    groups: dict[tuple[str, int, str | None, str | None], list[dict]] = defaultdict(list)
    for item in decisions:
        gold = item["gold_before"]
        action = item["action"]
        if item["eliminated_before_decision"]:
            status = "post_elimination_action_excluded"
        elif item["execution_evidence"] != "executed":
            status = "execution_evidence_unavailable"
        elif item["action_source"] == "forced_or_fallback":
            status = "non_policy_action"
        elif item["action_source"] not in {"policy", "ppo"}:
            status = "partial_evidence"
        elif gold > INTEREST_CAP_GOLD and action in {"BUY", "BUY_XP", "REROLL"} and item["gold_spent"] > 0:
            status = "excess_available_and_invested"
        elif gold > INTEREST_CAP_GOLD and action in {"PASS", "HOLD"}:
            if item["delivery"]["reserve_features_status"] != "delivered":
                status = "partial_evidence"
            elif item["xp_opportunity"] or (
                item["shop_opportunities"]
                and item["shop_opportunity_status"] not in {
                    "legal_shop_masks_unavailable", "semantic_candidates_unavailable",
                    "candidate_evidence_incomplete",
                }
            ):
                status = "excess_retained_with_evidenced_opportunity"
            elif item["shop_opportunity_status"] in {
                "legal_shop_masks_unavailable", "semantic_candidates_unavailable",
                "candidate_evidence_incomplete",
            }:
                status = "partial_evidence"
            elif (
                item["strategy"] == "ACCUMULATE_RESOURCES"
                and item["target_level"] is not None
                and item["level_before"] is not None
                and float(item["target_level"]) > item["level_before"]
                and item["delivery"]["target_level_status"] == "delivered"
                and not item["urgency_evidence"]
            ):
                status = "retention_aligned_with_future_target_level"
            else:
                status = "no_legal_or_useful_opportunity_evidenced"
        elif gold <= INTEREST_CAP_GOLD and item["gold_spent"] > 0 and action in {"BUY", "BUY_XP", "REROLL"}:
            status = (
                "spend_below_interest_cap_with_urgency"
                if item["below_interest_cap_spend_status"] == "urgent"
                else "spend_below_interest_cap_without_urgency_evidence"
            )
        elif gold > INTEREST_CAP_GOLD and action == "SELL":
            status = "gold_recovered_not_spend_down"
        elif gold > INTEREST_CAP_GOLD:
            status = "excess_retained_non_economic_action"
        else:
            status = "no_excess_available"
        item["classification"] = status
        assessment = "not_applicable"
        assessment_evidence = []
        if gold > INTEREST_CAP_GOLD and action in {"PASS", "HOLD"}:
            assessment = "inconclusive"
            if status == "excess_retained_with_evidenced_opportunity":
                assessment = "opportunity_confirmed"
                if item["xp_opportunity"]:
                    assessment_evidence.append("legal_buy_xp_with_delivered_future_target")
                if item["shop_opportunities"]:
                    assessment_evidence.append("affordable_actionable_shop_candidate")
            elif status == "retention_aligned_with_future_target_level":
                assessment = "justified_by_explicit_future_plan"
                assessment_evidence.extend([
                    "active_strategy_ACCUMULATE_RESOURCES",
                    "target_level_above_current_level",
                    "target_level_delivered_to_policy",
                    "no_urgency_evidence",
                ])
            else:
                if item["delivery"]["reserve_features_status"] != "delivered":
                    assessment_evidence.append("reserve_feature_delivery_unavailable")
                if item["shop_opportunity_status"] in {
                    "legal_shop_masks_unavailable", "semantic_candidates_unavailable",
                    "candidate_evidence_incomplete",
                }:
                    assessment_evidence.append("shop_opportunity_evidence_incomplete")
                if not item["xp_opportunity"] and not item["shop_opportunities"]:
                    assessment_evidence.append("no_opportunity_confirmed_from_available_evidence")
                if item["urgency_evidence"]:
                    assessment_evidence.extend(
                        "urgency_" + reason for reason in item["urgency_evidence"]
                    )
        item["retention_assessment"] = assessment
        item["retention_assessment_evidence"] = assessment_evidence
        status_counts[status] += 1
        key = (
            item["identity"]["match_id"],
            item["identity"]["player_id"],
            item["identity"]["engine_instance_id"],
            str(item["identity"]["engine_match_id"])
            if item["identity"]["engine_match_id"] is not None else None,
        )
        groups[key].append(item)

    strategy_aggregates = defaultdict(lambda: {
        "decision_count": 0,
        "valid_selection_count": 0,
        "boundary_selection_count": 0,
        "conditioned_decision_count": 0,
        "action_counts": Counter(),
        "assessment_counts": Counter(),
        "context_status_counts": Counter(),
        "fact_pattern_counts": Counter(),
        "logit_margin_sum": 0.0,
        "logit_margin_count": 0,
        "logit_margin_min": None,
        "logit_margin_max": None,
        "reconciliation_examples": [],
        "gold_over_50_spend_count": 0,
        "gold_over_50_retention_count": 0,
        "urgency_count": 0,
        "win_streak_context_count": 0,
        "loss_streak_context_count": 0,
        "actionable_opportunity_count": 0,
        "economic_reward_sum": 0.0,
        "economic_reward_count": 0,
        "strategic_coherence_reward_sum": 0.0,
        "strategic_coherence_reward_count": 0,
    })
    strategy_selection_status_counts = Counter()
    for row in decisions:
        strategy_name = row.get("strategy") or "UNKNOWN"
        aggregate = strategy_aggregates[strategy_name]
        selection = row.get("strategy_selection") or {}
        selection_status = selection.get("status", "strategy_evidence_unavailable")
        strategy_selection_status_counts[selection_status] += 1
        aggregate["decision_count"] += 1
        aggregate["action_counts"][row["action"]] += 1
        aggregate["assessment_counts"][
            row["strategy_economic_assessment"]["status"]
        ] += 1
        reconciliation = row.get("strategy_context_reconciliation") or {}
        reconciliation_status = str(reconciliation.get("status") or "context_missing")
        aggregate["context_status_counts"][reconciliation_status] += 1
        facts = reconciliation.get("native_facts") or {}
        fact_checks = reconciliation.get("facts") or {}
        identity_exact = reconciliation.get("identity_status") == "complete"
        def matched_native_fact(name):
            item = fact_checks.get(name) or {}
            return _number(facts.get(name)) if identity_exact and item.get("matches") is True else None
        win_value = matched_native_fact("win_streak")
        loss_value = matched_native_fact("loss_streak")
        hp_value = matched_native_fact("hp")
        if win_value is not None and win_value >= 2:
            aggregate["fact_pattern_counts"]["win_streak_ge_2"] += 1
        elif win_value is not None:
            aggregate["fact_pattern_counts"]["win_streak_lt_2"] += 1
        if loss_value is not None and loss_value >= 2:
            aggregate["fact_pattern_counts"]["loss_streak_ge_2"] += 1
        elif loss_value is not None:
            aggregate["fact_pattern_counts"]["loss_streak_lt_2"] += 1
        if hp_value is not None and hp_value <= 40:
            aggregate["fact_pattern_counts"]["hp_critical_le_40"] += 1
        elif hp_value is not None:
            aggregate["fact_pattern_counts"]["hp_above_40"] += 1
        if win_value is not None and loss_value is not None and win_value < 2 and loss_value >= 2:
            aggregate["fact_pattern_counts"]["no_active_win_streak_loss_streak_ge_2"] += 1
        head_evidence = reconciliation.get("strategy_head") or {}
        margin = _number(head_evidence.get("selected_minus_best_legal_logit"))
        if margin is not None:
            aggregate["logit_margin_sum"] += margin
            aggregate["logit_margin_count"] += 1
            aggregate["logit_margin_min"] = margin if aggregate["logit_margin_min"] is None else min(aggregate["logit_margin_min"], margin)
            aggregate["logit_margin_max"] = margin if aggregate["logit_margin_max"] is None else max(aggregate["logit_margin_max"], margin)
        if len(aggregate["reconciliation_examples"]) < 12 and (
            reconciliation_status != "consistent" or head_evidence.get("status") == "validated"
        ):
            aggregate["reconciliation_examples"].append({
                "identity": row.get("identity"),
                "strategy": strategy_name,
                "status": reconciliation_status,
                "identity_status": reconciliation.get("identity_status"),
                "identity_mismatches": reconciliation.get("identity_mismatches"),
                "native_fact_source": reconciliation.get("native_fact_source"),
                "native_facts": facts,
                "strategy_head": head_evidence,
            })
        aggregate["valid_selection_count"] += int(selection_status in {
            "valid_ppo_selection_at_boundary", "valid_strategy_persistence",
        })
        aggregate["boundary_selection_count"] += int(
            selection_status == "valid_ppo_selection_at_boundary"
        )
        aggregate["conditioned_decision_count"] += int(
            selection.get("action_policy_conditioning") is True
        )
        aggregate["gold_over_50_spend_count"] += int(
            row["gold_before"] > INTEREST_CAP_GOLD
            and row["action"] in {"BUY", "BUY_XP", "REROLL"}
            and row["gold_spent"] > 0
        )
        aggregate["gold_over_50_retention_count"] += int(
            row["gold_before"] > INTEREST_CAP_GOLD
            and row["action"] in {"PASS", "HOLD"}
        )
        aggregate["urgency_count"] += int(bool(row["urgency_evidence"]))
        aggregate["win_streak_context_count"] += int(
            row.get("win_streak") is not None and row["win_streak"] >= 2
        )
        aggregate["loss_streak_context_count"] += int(
            row.get("loss_streak") is not None and row["loss_streak"] >= 2
        )
        aggregate["actionable_opportunity_count"] += int(
            bool(row["xp_opportunity"] or row["shop_opportunities"])
        )
        economic_total = _number(_mapping(row.get("economic_reward")).get("total"))
        if economic_total is not None:
            aggregate["economic_reward_sum"] += economic_total
            aggregate["economic_reward_count"] += 1
        strategic_components = _mapping(
            _mapping(row.get("strategic_coherence_reward")).get("components")
        )
        strategic_total = _number(strategic_components.get("total"))
        if strategic_total is not None:
            aggregate["strategic_coherence_reward_sum"] += strategic_total
            aggregate["strategic_coherence_reward_count"] += 1
    strategy_metrics = {}
    for name, aggregate in sorted(strategy_aggregates.items()):
        strategy_metrics[name] = {
            **{
                key: value for key, value in aggregate.items()
                if key not in {"action_counts", "assessment_counts", "context_status_counts", "fact_pattern_counts"}
            },
            "action_counts": dict(sorted(aggregate["action_counts"].items())),
            "assessment_counts": dict(sorted(aggregate["assessment_counts"].items())),
            "context_status_counts": dict(sorted(aggregate["context_status_counts"].items())),
            "fact_pattern_counts": dict(sorted(aggregate["fact_pattern_counts"].items())),
            "logit_margin_mean": (
                aggregate["logit_margin_sum"] / aggregate["logit_margin_count"]
                if aggregate["logit_margin_count"] else None
            ),
            "economic_reward_mean": (
                aggregate["economic_reward_sum"] / aggregate["economic_reward_count"]
                if aggregate["economic_reward_count"] else None
            ),
            "strategic_coherence_reward_mean": (
                aggregate["strategic_coherence_reward_sum"]
                / aggregate["strategic_coherence_reward_count"]
                if aggregate["strategic_coherence_reward_count"] else None
            ),
        }

    # Keep the familiar match:player key for the common single-engine case,
    # but never merge separate Engine instances/episodes inside one Viewer match.
    group_counts = Counter((key[0], key[1]) for key in groups)
    by_match_player = {}
    for (match_id, player_id, engine_instance_id, engine_match_id), rows in sorted(
        groups.items(), key=lambda entry: tuple("" if value is None else str(value) for value in entry[0])
    ):
        output_key = f"{match_id}:player-{player_id}"
        if group_counts[(match_id, player_id)] > 1:
            output_key += f":engine-{engine_instance_id or 'unknown'}:episode-{engine_match_id or 'unknown'}"
        rounds: dict[int, list[dict]] = defaultdict(list)
        for row in rows:
            rounds[row["identity"]["round"]].append(row)
        hoarding_rounds = []
        hp_loss_after_hoarding = 0
        board_power_declines = 0
        missed_upgrade_opportunities = 0
        missed_xp_opportunities = 0
        placements = []
        for round_number, round_rows in sorted(rounds.items()):
            retained = [
                row for row in round_rows
                if not row["eliminated_before_decision"]
                and row["action_source"] in {"policy", "ppo"}
                and row["gold_before"] > INTEREST_CAP_GOLD
                and row["action"] in {"PASS", "HOLD"}
                and (row["gold_after"] is None or row["gold_after"] > INTEREST_CAP_GOLD)
            ]
            if retained:
                hoarding_rounds.append(round_number)
                for row in retained:
                    if row["shop_opportunities"] and row["action"] not in {"BUY"}:
                        missed_upgrade_opportunities += 1
                    if row["xp_opportunity"] and row["action"] != "BUY_XP":
                        missed_xp_opportunities += 1
                    outcome = row.get("outcome") or {}
                    if (
                        row.get("hp_before") is not None
                        and outcome.get("hp_after") is not None
                        and outcome["hp_after"] < row["hp_before"]
                    ):
                        hp_loss_after_hoarding += 1
                    outcome_board_power = outcome.get("board_power_after")
                    if (
                        row.get("board_power_before") is not None
                        and outcome_board_power is not None
                        and outcome_board_power < row["board_power_before"]
                    ):
                        board_power_declines += 1
                    if outcome.get("placement") is not None:
                        placements.append(outcome["placement"])
        by_match_player[output_key] = {
            "match_id": match_id,
            "player_id": player_id,
            "decision_count": len(rows),
            "rounds_observed": len(rounds),
            "excess_invested_decisions": sum(r["classification"] == "excess_available_and_invested" for r in rows),
            "investments_with_immediate_benefit": sum(
                r["classification"] == "excess_available_and_invested"
                and r["immediate_benefit_evidence"] == "present" for r in rows
            ),
            "investments_without_immediate_benefit_evidence": sum(
                r["classification"] == "excess_available_and_invested"
                and r["immediate_benefit_evidence"] == "absent" for r in rows
            ),
            "investments_with_unavailable_benefit_evidence": sum(
                r["classification"] == "excess_available_and_invested"
                and r["immediate_benefit_evidence"] == "unavailable" for r in rows
            ),
            "spend_below_interest_cap_with_urgency": sum(
                not r["eliminated_before_decision"]
                and r["below_interest_cap_spend_status"] == "urgent" for r in rows
            ),
            "spend_below_interest_cap_without_urgency_evidence": sum(
                not r["eliminated_before_decision"]
                and r["below_interest_cap_spend_status"] == "urgency_not_evidenced" for r in rows
            ),
            "post_elimination_actions_excluded": sum(
                r["classification"] == "post_elimination_action_excluded" for r in rows
            ),
            "execution_evidence_unavailable": sum(
                r["classification"] == "execution_evidence_unavailable" for r in rows
            ),
            "excess_retained_decisions": sum(r["classification"] in {
                "excess_retained_with_evidenced_opportunity",
                "no_legal_or_useful_opportunity_evidenced",
                "retention_aligned_with_future_target_level",
            } for r in rows),
            "planned_retention_decisions": sum(
                r["classification"] == "retention_aligned_with_future_target_level" for r in rows
            ),
            "retention_opportunities_confirmed": sum(
                r["retention_assessment"] == "opportunity_confirmed" for r in rows
            ),
            "retention_justified_by_explicit_future_plan": sum(
                r["retention_assessment"] == "justified_by_explicit_future_plan" for r in rows
            ),
            "retention_inconclusive": sum(
                r["retention_assessment"] == "inconclusive" for r in rows
            ),
            "excess_non_economic_action_decisions": sum(
                r["classification"] == "excess_retained_non_economic_action" for r in rows
            ),
            "gold_recovery_decisions": sum(
                r["classification"] == "gold_recovered_not_spend_down" for r in rows
            ),
            "non_policy_action_decisions": sum(
                r["classification"] == "non_policy_action" for r in rows
            ),
            "hoarding_rounds": hoarding_rounds,
            "hp_loss_after_hoarding": hp_loss_after_hoarding,
            "board_power_declines_after_hoarding": board_power_declines,
            "missed_upgrade_opportunities": missed_upgrade_opportunities,
            "missed_xp_opportunities": missed_xp_opportunities,
            "placements_observed": placements,
            "decisions": rows,
        }
    return {
        "schema_version": 1,
        "interest_cap_reference": INTEREST_CAP_GOLD,
        "decision_count": len(decisions),
        "input_record_count": input_record_count,
        "invalid_identity_record_count": invalid_identity_record_count,
        "unclassified_record_count": unclassified_record_count,
        "duplicate_record_count": duplicate_record_count,
        "action_context_status_counts": dict(sorted(action_context_status_counts.items())),
        "match_count": len({row["identity"]["match_id"] for row in decisions}),
        "player_match_count": len(by_match_player),
        "status_counts": dict(sorted(status_counts.items())),
        "strategy_selection_status_counts": dict(sorted(strategy_selection_status_counts.items())),
        "strategy_metrics": strategy_metrics,
        "retention_assessment_counts": dict(sorted(Counter(
            row["retention_assessment"] for row in decisions
        ).items())),
        "by_match_player": by_match_player,
        "limitations": [
            "O recurso acima de 50 é uma feature factual, não um saldo-alvo ou recompensa.",
            "Oportunidades são reconhecidas apenas quando máscaras e evidências nativas estão disponíveis; ausência de evidência não prova ausência real de oportunidade.",
            "Retenção alinhada a ACCUMULATE_RESOURCES e target level futuro indica intenção/plano observável, não prova de que esperar foi a melhor decisão.",
            "Perda de HP, queda de força e colocação após retenção são associações temporais, não prova de causalidade.",
            "Gastos abaixo de 50 são descritos como gastos abaixo do teto de juros, nunca como quebra de reserva obrigatória.",
            "Urgência usa HP crítico como evidência; win/loss streaks são contexto estratégico e não urgência automática, especialmente sob PRESERVE_LOSS_STREAK.",
            "Ação proposta/selecionada permanece separada da ação executada; sem execução explícita, não há classificação de investimento.",
            "Ações após eliminação são explicitamente excluídas das métricas econômicas e da contagem de retenção/hoarding.",
            "Cobertura de action_context conta matched/ambiguous/unmatched nos registros recebidos; contextos sem qualquer evento de ação precisam ser contados pelo auditor de trilha, pois não existem nesta entrada.",
            "Registros inválidos, sem evidência suficiente e duplicados são contabilizados separadamente; não são silenciosamente tratados como decisões válidas.",
            "A entrega da feature é reconstruída do semantic v9 capturado e da fórmula do encoder; isso não prova que os pesos aprenderam a usá-la.",
            "Recomendações do Evaluator e Controller permanecem diagnósticos e nunca são usadas como alvo.",
            "Retenção justificada significa alinhamento observável com ACCUMULATE_RESOURCES e target level entregue; não prova que esperar foi a ação ótima. Ausência de oportunidade confirmada permanece inconclusiva, não justificativa.",
            "A recompensa econômica é factual e independente do rótulo de estratégia; o relatório cruza seus valores com a postura PPO sem criar bônus por estratégia.",
            "A feature de target level do plano futuro é entregue no semantic state e influencia o input do strategy head; outros campos de future_projection registrados no Viewer são metadados de auditoria, não prova de entrada direta no PPO.",
            "Strategic coherence mede continuidade/pivô de traits do board e não equivale, por si só, a aderência econômica à estratégia PPO. O cruzamento por estratégia é diagnóstico; não é target do Evaluator nem uma nova fórmula de reward.",
        ],
    }


def load_excess_gold_trace_records_from_sqlite_sessions(database_paths: Iterable[str]) -> list[dict]:
    """Load exact PPO action/context pairs from completed SQLite sessions.

    Joins require match, engine instance, engine episode, player and player
    decision sequence. Round proximity is never used to match an action to its
    policy input; later round outcomes are attached only within that same
    session/player/engine identity.
    """
    try:
        from viewer.sqlite_audit_reader import ViewerSQLiteAuditReader
    except ImportError:
        from sqlite_audit_reader import ViewerSQLiteAuditReader

    result = []
    for database_path in database_paths:
        with ViewerSQLiteAuditReader(database_path) as reader:
            contexts = {}
            for context in reader.iter_decision_context():
                if not isinstance(context, dict):
                    continue
                player_id = context.get("player_id")
                sequence = context.get("player_decision_sequence")
                engine_match_id = context.get("engine_match_id")
                engine_instance_id = context.get("engine_instance_id")
                if (
                    type(player_id) is not int
                    or type(sequence) is not int
                    or engine_match_id is None
                    or not isinstance(engine_instance_id, str)
                    or not engine_instance_id
                ):
                    continue
                key = (
                    reader.match_id, engine_instance_id, str(engine_match_id),
                    player_id, sequence,
                )
                contexts.setdefault(key, []).append(context)

            for player_id in reader.player_ids():
                action_events = []
                outcomes = []
                action_identity_counts = Counter()
                for event in reader.iter_player_events(player_id):
                    event_type = event.get("event_type")
                    if event_type == "round_finished" and isinstance(event.get("payload"), dict):
                        outcomes.append(event)
                        if _mapping(event.get("payload")).get("action_name"):
                            action_events.append(event)
                    elif event_type == "action":
                        action_events.append(event)
                    if event_type in {"action", "round_finished"} and event in action_events:
                        event_payload = _mapping(event.get("payload"))
                        event_policy = _mapping(event_payload.get("policy_diagnostics"))
                        event_match = event_payload.get("engine_match_id") or event_policy.get("engine_match_id")
                        event_instance = event_payload.get("engine_instance_id") or event_policy.get("engine_instance_id")
                        event_sequence = (
                            event_payload.get("player_decision_sequence")
                            or event_policy.get("player_decision_sequence")
                        )
                        if (
                            event_match is not None
                            and isinstance(event_instance, str)
                            and type(event_sequence) is int
                        ):
                            action_identity_counts[(
                                reader.match_id, event_instance, str(event_match),
                                int(player_id), event_sequence,
                            )] += 1
                for event in action_events:
                    payload = _mapping(event.get("payload"))
                    policy_diagnostics = _mapping(payload.get("policy_diagnostics"))
                    legal_audit = _mapping(payload.get("legal_action_audit"))
                    engine_match_id = (
                        payload.get("engine_match_id")
                        or policy_diagnostics.get("engine_match_id")
                    )
                    engine_instance_id = (
                        payload.get("engine_instance_id")
                        or policy_diagnostics.get("engine_instance_id")
                    )
                    sequence = (
                        payload.get("player_decision_sequence")
                        or policy_diagnostics.get("player_decision_sequence")
                    )
                    if (
                        engine_match_id is None
                        or not isinstance(engine_instance_id, str)
                        or type(sequence) is not int
                    ):
                        continue
                    key = (
                        reader.match_id, engine_instance_id, str(engine_match_id),
                        int(player_id), sequence,
                    )
                    if action_identity_counts.get(key) != 1:
                        continue
                    matched_contexts = contexts.get(key, ())
                    if len(matched_contexts) != 1:
                        continue
                    context = matched_contexts[0]
                    native_state = _mapping(context.get("native_player_state"))
                    policy_input = _mapping(context.get("policy_input"))
                    semantic = _mapping(policy_input.get("semantic_state"))
                    numeric = _first_row(semantic.get("numeric"))
                    semantic_input = {
                        "valid": (
                            context.get("policy_semantic_contract_id") == SEMANTIC_STATE_CONTRACT_ID
                            and context.get("policy_semantic_contract_version") == SEMANTIC_STATE_CONTRACT_VERSION
                            and context.get("policy_semantic_numeric_dim") == SEMANTIC_NUMERIC_DIM
                            and len(numeric or ()) == SEMANTIC_NUMERIC_DIM
                        ),
                        "contract_id": context.get("policy_semantic_contract_id"),
                        "contract_version": context.get("policy_semantic_contract_version"),
                        "numeric_dim_declared": context.get("policy_semantic_numeric_dim"),
                        "numeric_dim_observed": len(numeric or ()),
                    }
                    step = event.get("step")
                    linked_outcomes = []
                    if isinstance(step, int):
                        later = []
                        for outcome_event in outcomes:
                            outcome_payload = _mapping(outcome_event.get("payload"))
                            outcome_engine_match = (
                                outcome_payload.get("engine_match_id")
                                or outcome_payload.get("episode_id")
                            )
                            outcome_instance = outcome_payload.get("engine_instance_id")
                            outcome_step = outcome_event.get("step")
                            if (
                                outcome_engine_match is not None
                                and str(outcome_engine_match) == str(engine_match_id)
                                and outcome_instance == engine_instance_id
                                and isinstance(outcome_step, int)
                                and outcome_step > step
                            ):
                                later.append(outcome_event)
                        if later:
                            nearest_step = min(item.get("step") for item in later)
                            nearest = [item for item in later if item.get("step") == nearest_step]
                            if len(nearest) == 1:
                                outcome_event = nearest[0]
                                outcome_payload = _mapping(outcome_event.get("payload"))
                                linked_outcomes.append({
                                    "round": outcome_event.get("round"),
                                    "placement": (_mapping(outcome_payload.get("state_after"))).get("placement"),
                                    "state_after": outcome_payload.get("state_after") or {},
                                })
                    result.append({
                        "identity": {
                            "match_id": reader.match_id,
                            "player_id": int(player_id),
                            "round": int(context.get("round") or event.get("round") or 0),
                            "stage": context.get("stage") or event.get("stage"),
                            "player_decision_sequence": sequence,
                            "engine_match_id": engine_match_id,
                            "engine_instance_id": engine_instance_id,
                            "decision_sequence": context.get("decision_sequence"),
                            "step": step,
                        },
                        "status": {"action_context": "matched"},
                        "outcomes": linked_outcomes,
                        "ppo": {
                            "action": payload.get("action_name"),
                            "executed_action": payload.get("action_name"),
                            "action_source": (
                                legal_audit.get("action_source")
                                if legal_audit.get("action_source") is not None
                                else (
                                    "policy" if policy_diagnostics.get("status") == "policy_selected"
                                    else None
                                )
                            ),
                            "execution_status": policy_diagnostics.get("status"),
                            "policy_diagnostics": policy_diagnostics,
                            "policy_input": policy_input,
                            "semantic_input": semantic_input,
                            "strategy_decision": context.get("ppo_strategy_decision") or {},
                            "future_projection_delivery": context.get("future_projection_delivery") or {},
                            "composition_plan": context.get("composition_plan_context") or {},
                            "policy_output": context.get("policy_output") or policy_diagnostics,
                            "state_before": payload.get("state_before") or {},
                            "state_after": payload.get("state_after") or {},
                            "economic_diagnostics": payload.get("economic_diagnostics") or {},
                            "legal_action_audit": legal_audit,
                            "economy_context": {
                                name: native_state.get(name)
                                for name in (
                                    "gold", "level", "xp", "win_streak", "loss_streak",
                                    "gold_before_interest", "interest_if_resolved_now",
                                )
                            },
                            "reward_trace": _mapping(
                                _mapping(payload.get("reward_audit")).get("player_reward")
                            ).get("reward_trace"),
                            "economic_contextual_reward": _mapping(
                                _mapping(payload.get("reward_audit")).get("player_reward")
                            ).get("economic_contextual_reward"),
                            "strategic_coherence_reward": _mapping(
                                _mapping(payload.get("reward_audit")).get("player_reward")
                            ).get("strategic_coherence_reward"),
                        },
                    })
    return result


def format_excess_gold_audit(audit: dict) -> str:
    lines = [
        "# Auditoria PPO de investimento do ouro excedente",
        "",
        f"- Decisões correlacionadas: {audit.get('decision_count', 0)}.",
        f"- Partidas observadas: {audit.get('match_count', 0)}.",
        f"- Combinações partida/jogador: {audit.get('player_match_count', 0)}.",
        f"- Registros recebidos: {audit.get('input_record_count', 0)}; identidade inválida: {audit.get('invalid_identity_record_count', 0)}; sem classificação: {audit.get('unclassified_record_count', 0)}; duplicados: {audit.get('duplicate_record_count', 0)}.",
        f"- Status de correlação do contexto: {audit.get('action_context_status_counts', {})}.",
        f"- Status da seleção/persistência PPO: {audit.get('strategy_selection_status_counts', {})}.",
        f"- 50 gold é tratado como referência do teto de juros, não como meta obrigatória de saldo.",
        "",
        "## Classificação das decisões",
        "",
        "| Classificação | Decisões |",
        "|---|---:|",
    ]
    for name, count in sorted((audit.get("status_counts") or {}).items()):
        lines.append(f"| {name} | {count} |")
    lines.extend([
        "",
        "## Seleção PPO e comportamento econômico por estratégia",
        "",
        "| Estratégia ativa | Decisões | Seleção/persistência válida | Novas escolhas em boundary | Ação condicionada | Ações | Gastou >50 | Reteve >50 | HP crítico | Win streak ativo (>=2) | Loss streak ativo (>=2) | Oportunidades | Coerência econômica observada | Reward econômico médio | Strategic coherence médio |",
        "|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---:|",
    ])
    for name, metrics in sorted((audit.get("strategy_metrics") or {}).items()):
        action_counts = ", ".join(
            f"{action}:{count}" for action, count in metrics["action_counts"].items()
        ) or "—"
        economic_mean = metrics["economic_reward_mean"]
        coherence_mean = metrics["strategic_coherence_reward_mean"]
        economic_label = f"{economic_mean:.5f}" if economic_mean is not None else "—"
        coherence_label = f"{coherence_mean:.5f}" if coherence_mean is not None else "—"
        assessment_counts = ", ".join(
            f"{status}:{count}" for status, count in metrics["assessment_counts"].items()
        ) or "—"
        lines.append(
            f"| {name} | {metrics['decision_count']} | {metrics['valid_selection_count']} | "
            f"{metrics['boundary_selection_count']} | {metrics['conditioned_decision_count']} | "
            f"{action_counts} | {metrics['gold_over_50_spend_count']} | "
            f"{metrics['gold_over_50_retention_count']} | {metrics['urgency_count']} | "
            f"{metrics['win_streak_context_count']} | {metrics['loss_streak_context_count']} | "
            f"{metrics['actionable_opportunity_count']} | {assessment_counts} | "
            f"{economic_label} | {coherence_label} |"
        )

    lines.extend([
        "",
        "## Reconciliação da estratégia ativa com fatos entregues à policy",
        "",
        "A reconciliação compara HP e streaks do estado nativo da mesma decisão com os índices 0, 8 e 9 do vetor semântico v9 (HP/100, win_streak/10 e loss_streak/10). A identidade da cabeça estratégica é confrontada com a identidade exata do trace. Contexto ausente, stale, inválido e divergência numérica confirmada são estados distintos.",
        "",
        "O status 'consistent' nesta seção valida somente identidade e correspondência dos fatos nativos com a entrada semântica; não significa que a estratégia escolhida era economicamente adequada. A adequação é avaliada separadamente na classificação econômica acima.",
        "",
        "A cabeça estratégica recebe a projeção recorrente, a estratégia anterior e o contexto compacto de idade/reward EMA. Logits são scores, não probabilidades; a margem abaixo é o logit selecionado menos o maior logit de outra estratégia legal. Isso não é atribuição causal nem regra obrigatória de escolha.",
        "",
        "| Estratégia | Status da reconciliação | Fatos observados | Margem de logits (média; n; min..max) |",
        "|---|---|---|---|",
    ])
    for name, metrics in sorted((audit.get("strategy_metrics") or {}).items()):
        statuses = ", ".join(
            f"{status}={count}" for status, count in sorted(metrics.get("context_status_counts", {}).items())
        ) or "—"
        patterns = ", ".join(
            f"{pattern}={count}" for pattern, count in sorted(metrics.get("fact_pattern_counts", {}).items())
        ) or "—"
        margin = metrics.get("logit_margin_mean")
        margin_count = metrics.get("logit_margin_count", 0)
        margin_min, margin_max = metrics.get("logit_margin_min"), metrics.get("logit_margin_max")
        margin_label = (
            f"{margin:.6f}; n={margin_count}; "
            f"{margin_min:.6f}..{margin_max:.6f}"
            if margin is not None and margin_min is not None and margin_max is not None
            else "—"
        )
        lines.append(f"| {name} | {statuses} | {patterns} | {margin_label} |")
    lines.extend([
        "",
        "### Evidências individuais de identidade, máscara e margem",
        "",
        "| Partida/jogador/round/seq | Estratégia ativa/amostrada | Condicionamento | Reconciliação | Identidade | Fonte nativa | HP | Win streak | Loss streak | Contexto idade/EMA | Head input | Máscara | Logits pré-máscara | Logits pós-máscara | Probabilidades | Margem selecionado−melhor legal | Status da cabeça |",
        "|---|---|---|---|---|---|---:|---:|---:|---|---|---|---|---|---|---:|---|",
    ])
    for name, metrics in sorted((audit.get("strategy_metrics") or {}).items()):
        for example in metrics.get("reconciliation_examples", []):
            identity = example.get("identity") or {}
            facts = example.get("native_facts") or {}
            head = example.get("strategy_head") or {}
            identity_label = "/".join(str(identity.get(key, "—")) for key in (
                "match_id", "player_id", "round", "player_decision_sequence"
            ))
            hp_value, win_value, loss_value = facts.get("hp"), facts.get("win_streak"), facts.get("loss_streak")
            margin = head.get("selected_minus_best_legal_logit")
            margin_label = f"{margin:.6f}" if isinstance(margin, (int, float)) else "—"
            context_label = head.get("strategy_context")
            strategy_label = f"{head.get('active_strategy') or name}/{head.get('sampled_strategy') or '—'}"
            conditioning_label = (
                f"policy_id={head.get('policy_active_strategy_id', '—')}; "
                f"action={head.get('action_policy_conditioning', '—')}; "
                f"previous={head.get('previous_strategy_id_input', '—')}"
            )
            input_label = (
                f"{head.get('head_input_contract') or '—'}:"
                f"{head.get('head_input_length') if head.get('head_input_length') is not None else '—'}"
                f"/{head.get('head_input_status', '—')}"
            )
            lines.append(
                f"| {identity_label} | {strategy_label} | {conditioning_label} | {example.get('status')} | "
                f"{example.get('identity_status', '—')} | {example.get('native_fact_source', '—')} | "
                f"{hp_value if hp_value is not None else '—'} | "
                f"{win_value if win_value is not None else '—'} | "
                f"{loss_value if loss_value is not None else '—'} | "
                f"{context_label if context_label is not None else '—'} | {input_label} | "
                f"{head.get('mask') if head.get('mask') is not None else '—'} | "
                f"{head.get('pre_mask_logits') if head.get('pre_mask_logits') is not None else '—'} | "
                f"{head.get('logits') if head.get('logits') is not None else '—'} | "
                f"{head.get('probabilities') if head.get('probabilities') is not None else '—'} | "
                f"{margin_label} | {head.get('status', '—')} |"
            )
    lines.extend([
        "",
        "A classificação `contradiction_confirmed` significa que o fato nativo e sua projeção semântica divergiram na mesma identidade; não significa que a estratégia escolhida contrariou uma regra de negócio. `stale` exige marcador explícito de stale ou divergência de identidade. `context_missing` indica cobertura insuficiente. Nenhuma estratégia é declarada errada apenas por correlação agregada.",
    ])
    lines.extend([
        "",
        "Seleção válida exige sampled/active strategy, log-probability e boundary coerentes; entre boundaries, a estratégia deve persistir sem novo sample. A coerência econômica usa apenas sinais observáveis e inconclusivos permanecem explicitamente separados. A tabela cruza ações e rewards por postura, mas não presume que a reward econômica seja condicionada ao rótulo.",
        "",
        "Interpretação dos status: streak observado abaixo do limiar de ativação (0 ou 1) é `*_streak_not_active`, não contexto ausente. `*_context_unavailable` fica reservado a fato não persistido. Para emergência, HP acima de 40 significa contexto de emergência não estabelecido; HP ausente é `emergency_context_unavailable`. HP crítico continua sendo HP <= 40.",
        "",
        "## Avaliação da retenção de excesso",
        "",
        "| Avaliação | Decisões |",
        "|---|---:|",
    ])
    for name, count in sorted((audit.get("retention_assessment_counts") or {}).items()):
        lines.append(f"| {name} | {count} |")
    lines.extend([
        "",
        "Oportunidade confirmada exige evidência legal e acionável; retenção justificada exige plano futuro explícito entregue ao PPO. Ausência de oportunidade ou de evidência suficiente permanece inconclusiva.",
        "",
        "## Resultado por partida e jogador",
        "",
        "| Partida | Jogador | Decisões | Rodadas | Investiu excesso | Benefício imediato | Sem benefício evidenciado | Gastos abaixo de 50 com urgência | Gastos abaixo de 50 sem urgência evidenciada | Reteve excesso | Retenção planejada | Rodadas retendo | HP caiu depois | Força caiu depois | Upgrades ignorados | XP ignorado | Colocações observadas |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ])
    for _, metrics in sorted((audit.get("by_match_player") or {}).items()):
        lines.append(
            f"| {metrics['match_id']} | {metrics['player_id']} | {metrics['decision_count']} | "
            f"{metrics['rounds_observed']} | {metrics['excess_invested_decisions']} | "
            f"{metrics['investments_with_immediate_benefit']} | "
            f"{metrics['investments_without_immediate_benefit_evidence']} | "
            f"{metrics['spend_below_interest_cap_with_urgency']} | "
            f"{metrics['spend_below_interest_cap_without_urgency_evidence']} | "
            f"{metrics['excess_retained_decisions']} | {metrics['planned_retention_decisions']} | "
            f"{len(metrics['hoarding_rounds'])} | "
            f"{metrics['hp_loss_after_hoarding']} | {metrics['board_power_declines_after_hoarding']} | "
            f"{metrics['missed_upgrade_opportunities']} | {metrics['missed_xp_opportunities']} | "
            f"{', '.join(map(str, metrics['placements_observed'])) or '—'} |"
        )
    lines.extend([
        "",
        "## Entrega de features e proveniência por decisão",
        "",
        "| Partida | Jogador | Stage/round | Seq. jogador | Ouro | Ouro pré-juros | Juros antes→depois | Excesso | Feature excesso | Estratégia PPO | Seleção estratégia | Coerência econômica | Plano futuro PPO | Metadados future projection | Composição@versão | Nível-alvo | Ação | Ações legais | Oportunidade evidenciada | RewardTrace opp. cost/status | Origem | Validada | Benefício imediato | Gasto abaixo do teto de juros | Resultado posterior | Classificação | Avaliação retenção |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ])
    for _, metrics in sorted((audit.get("by_match_player") or {}).items()):
        relevant_decisions = [
            row for row in metrics["decisions"]
            if row["excess_before"] > 0
            or row["below_interest_cap_spend_status"] != "not_applicable"
            or row["action"] in {"BUY", "BUY_XP", "REROLL", "SELL"}
        ]
        for row in relevant_decisions:
            identity = row["identity"]
            delivery = row["delivery"]
            outcome = row.get("outcome") or {}
            outcome_parts = []
            if outcome.get("hp_after") is not None:
                outcome_parts.append(f"HP {outcome['hp_after']:.0f}")
            if outcome.get("board_power_after") is not None:
                outcome_parts.append(f"board {outcome['board_power_after']:.3f}")
            if outcome.get("placement") is not None:
                outcome_parts.append(f"place {outcome['placement']}")
            outcome_summary = ", ".join(outcome_parts) or "—"
            opportunity_parts = [
                f"loja[{candidate['slot']}] id={candidate['champion_id']} "
                f"custo≈{candidate['cost_estimate']:.0f} prio={candidate['priority']:.2f}"
                for candidate in row.get("shop_opportunities", [])
            ]
            if row.get("xp_opportunity"):
                opportunity_parts.append(f"XP→nível {row.get('target_level')}")
            opportunity_summary = "; ".join(opportunity_parts) or "—"
            lines.append(
                f"| {identity['match_id']} | {identity['player_id']} | {identity.get('stage') or '—'}/{identity['round']} | "
                f"{identity['player_decision_sequence']} | {row['gold_before']:.0f} | "
                f"{row.get('gold_before_interest') if row.get('gold_before_interest') is not None else '—'} | "
                f"{row.get('interest_if_resolved_before') if row.get('interest_if_resolved_before') is not None else '—'}→{row.get('interest_if_resolved_after') if row.get('interest_if_resolved_after') is not None else '—'} | "
                f"{row['excess_before']:.0f} | {delivery.get('gold_above_50_normalized') if delivery.get('gold_above_50_normalized') is not None else '—'} | "
                f"{row.get('strategy') or '—'} | "
                f"{(row.get('strategy_selection') or {}).get('status', '—')} | "
                f"{(row.get('strategy_economic_assessment') or {}).get('status', '—')} | "
                f"{row.get('future_projection_policy_status') or '—'} | "
                f"{_mapping(row.get('future_projection_metadata')).get('status') or '—'} | "
                f"{(str(row.get('composition')) + '@' + str(row.get('composition_version'))) if row.get('composition') else '—'} | "
                f"{row.get('target_level') or '—'} | {row.get('proposed_action') or '—'} → {row['action']} | "
                f"{', '.join(row.get('legal_action_types') or []) or '—'} | "
                f"{opportunity_summary} | "
                f"{(str(row['reward_trace'].get('opportunity_cost')) + '/' + str(row['reward_trace'].get('opportunity_cost_status'))) if row.get('reward_trace') and row['reward_trace'].get('opportunity_cost') is not None else '—'} | "
                f"{row.get('action_source') or '—'} | "
                f"{row.get('chosen_action_fully_validated') if row.get('chosen_action_fully_validated') is not None else '—'} | "
                f"{row['immediate_benefit_evidence']} | "
                f"{row['below_interest_cap_spend_status']} | {outcome_summary} | "
                f"{row['classification']} | {row['retention_assessment']} |"
            )
    lines.extend([
        "",
        "## Breakdown do reward econômico por decisão",
        "",
        "| Partida | Jogador | Rodada | Seq. jogador | Estratégia | Ação | Interest | XP | Shop opportunity | Total | Evidência | PPO aplicado | Trace consistente? | Evento causal |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ])
    for _, metrics in sorted((audit.get("by_match_player") or {}).items()):
        for row in metrics["decisions"]:
            reward = row.get("economic_reward")
            if not reward:
                continue
            identity = row["identity"]
            lines.append(
                f"| {identity['match_id']} | {identity['player_id']} | {identity['round']} | "
                f"{identity['player_decision_sequence']} | {row.get('strategy') or '—'} | "
                f"{row['action']} | {reward.get('interest') if reward.get('interest') is not None else '—'} | "
                f"{reward.get('xp') if reward.get('xp') is not None else '—'} | "
                f"{reward.get('shop_opportunity') if reward.get('shop_opportunity') is not None else '—'} | "
                f"{reward.get('total') if reward.get('total') is not None else '—'} | "
                f"{reward.get('evidence_available') if reward.get('evidence_available') is not None else '—'} | "
                f"{reward.get('ppo_reward_applied') if reward.get('ppo_reward_applied') is not None else '—'} | "
                f"{reward.get('reward_trace_consistent') if reward.get('reward_trace_consistent') is not None else '—'} | "
                f"{reward.get('causal_action_event_id') or '—'} |"
            )
    lines.extend(["", "## Limitações", ""])
    lines.extend(f"- {item}" for item in audit.get("limitations", []))
    lines.append("")
    return "\n".join(lines)
