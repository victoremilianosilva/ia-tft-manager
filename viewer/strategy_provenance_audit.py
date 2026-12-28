"""Decision-time PPO strategy provenance classification for Viewer audits.

This module is diagnostic-only. It never selects a strategy, changes masks,
feeds Evaluator outputs into PPO, or participates in training.
"""
from __future__ import annotations
from typing import Any

CONTRACT_ID = "tft.viewer.strategy-provenance.v1"

def _mapping(value: Any) -> dict:
    return value if isinstance(value, dict) else {}

def _vector(value: Any) -> list | None:
    if not isinstance(value, (list, tuple)) or not value:
        return None
    return list(value)

def classify_strategy_provenance(decision: dict, identity: dict | None = None,
                                 recurrent_memory: dict | None = None) -> dict:
    """Validate recorded strategy evidence without inventing causal explanations."""
    decision, identity, memory = _mapping(decision), _mapping(identity), _mapping(recurrent_memory)
    boundary = decision.get("boundary") is True or decision.get("decision_valid") is True
    previous_id, sampled_id, active_id = (
        decision.get("previous_strategy_id"), decision.get("sampled_strategy_id"),
        decision.get("active_strategy_id"),
    )
    mask = _vector(decision.get("strategy_mask"))
    pre_logits = _vector(decision.get("strategy_pre_mask_logits"))
    logits = _vector(decision.get("strategy_logits"))
    probabilities = _vector(decision.get("strategy_probabilities"))
    head_input = _vector(decision.get("strategy_head_input"))
    identity_valid = bool(
        (identity.get("match_id") is not None or identity.get("episode_id") is not None)
        and all(identity.get(key) is not None for key in (
            "player_id", "round", "player_decision_sequence", "engine_instance_id"
        ))
    )
    lengths = [len(value) for value in (mask, pre_logits, logits, probabilities) if value is not None]
    shape_consistent = bool(lengths) and len(set(lengths)) == 1
    mask_valid = bool(mask is not None and all(isinstance(x, bool) for x in mask) and any(mask))
    head_valid = bool(head_input is not None and mask_valid and shape_consistent
                      and pre_logits is not None and logits is not None and probabilities is not None)
    reset_reason = decision.get("policy_memory_reset_reason") or memory.get("reset_reason")
    fallback_reason = decision.get("fallback_reason")
    if decision.get("selection_status") == "fallback" or fallback_reason:
        kind = "fallback"
    elif boundary and not mask_valid:
        kind = "invalid_mask"
    elif boundary and sampled_id is not None:
        kind = "selected_new"
    elif not boundary and previous_id is not None and active_id == previous_id:
        kind = "retained_previous"
    elif reset_reason and previous_id in (None, -1):
        kind = "reset_without_prior_strategy"
    else:
        kind = "inconclusive"
    if kind == "selected_new" and head_valid and identity_valid:
        status = "reconstructable"
    elif kind == "retained_previous" and identity_valid:
        status = "retained_with_identity"
    elif kind == "fallback":
        status = "fallback_excluded"
    elif kind == "invalid_mask":
        status = "invalid_mask"
    else:
        status = "inconclusive"
    context = _mapping(decision.get("strategy_context_evidence"))
    return {
        "contract_id": CONTRACT_ID, "kind": kind, "status": status,
        "identity_valid": identity_valid, "head_evidence_valid": head_valid,
        "mask_valid": mask_valid, "mask_shape_consistent": shape_consistent,
        "previous_strategy_id": previous_id, "sampled_strategy_id": sampled_id,
        "active_strategy_id": active_id, "boundary_reason": decision.get("boundary_reason"),
        "reset_reason": reset_reason, "fallback_reason": fallback_reason,
        "strategy_context": {
            "status": context.get("status") or "unavailable",
            "source": context.get("source"), "feature_names": context.get("feature_names"),
            "features": context.get("features"), "validity": context.get("validity"),
            "novelty": context.get("novelty"), "plan_transition": context.get("plan_transition"),
        },
        "recurrent_state": {
            "contract_id": memory.get("contract_id") or decision.get("policy_memory_contract"),
            "status": memory.get("status") or ("reset" if reset_reason else "continued" if identity_valid else "unavailable"),
            "state_scope": memory.get("state_scope"), "hidden_size": (
                memory.get("hidden_size") or decision.get("recurrent_state_hidden_size")
            ),
            "input_state_norm": decision.get("recurrent_input_state_norm"),
            "strategy_features_norm": decision.get("strategy_recurrent_features_norm"),
            "output_state_norm": decision.get("policy_memory_state_norm"),
            "reset_reason": reset_reason,
        },
        "interpretation": (
            "Decision-time evidence only; factors are not causal proof. Missing or invalid "
            "provenance remains inconclusive. Evaluator is not a teacher."
        ),
    }
