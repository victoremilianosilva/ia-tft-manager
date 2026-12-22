"""Pure Viewer-side Shadow context and offline-label diagnostics."""

from collections.abc import Mapping, Sequence
from typing import Any


def shadow_evaluator_context_for_decision(player_context: Any) -> dict:
    """Return the evaluator result correlated to this exact native decision state."""
    if not isinstance(player_context, Mapping):
        return {"status": "unavailable", "reason": "player_context_unavailable"}
    shadow = player_context.get("shadow_composition")
    if not isinstance(shadow, Mapping):
        return {"status": "unavailable", "reason": "shadow_snapshot_unavailable"}
    comparison = shadow.get("action_evaluator_comparison")
    if not isinstance(comparison, Mapping):
        return {
            "status": "unavailable",
            "reason": "evaluator_comparison_unavailable",
            "diagnostic_identity": {
                "engine_match_id": shadow.get("engine_match_id"),
                "player_id": shadow.get("player_id"),
                "round": shadow.get("round"),
                "sequence": shadow.get("sequence"),
                "composition_id": shadow.get("composition_id"),
                "composition_version": shadow.get("composition_version"),
            },
        }
    contextual = comparison.get("contextual")
    if not isinstance(contextual, Mapping):
        return {"status": "unavailable", "reason": "contextual_evaluator_result_missing"}
    identity = contextual.get("identity")
    # Baseline and Contextual Evaluator have independent freshness contracts.
    # A stale baseline must never invalidate a current contextual evaluation.
    baseline = comparison.get("baseline")
    baseline = baseline if isinstance(baseline, Mapping) else None
    # The aggregate Shadow flag may reflect a stale baseline projection. Keep
    # baseline freshness independent: only propagate the aggregate stale bit
    # when no stale baseline explains it; contextual freshness is authoritative.
    aggregate_stale = bool(shadow.get("stale")) and not (
        baseline is not None and baseline.get("stale")
    )
    stale = bool(contextual.get("stale") or aggregate_stale)
    diagnostic_identity = {
        "engine_match_id": shadow.get("engine_match_id"),
        "player_id": shadow.get("player_id"),
        "round": shadow.get("round"),
        # CompositionDiagnostics.sequence is stream-global. Only
        # player_sequence belongs to the evaluator identity namespace;
        # PPO player_decision_sequence is a different stream and is never substituted.
        "sequence": shadow.get("player_sequence"),
        "player_sequence": shadow.get("player_sequence"),
        "global_sequence": shadow.get("sequence"),
        "composition_id": shadow.get("composition_id"),
        "composition_version": shadow.get("composition_version"),
    }
    return {
        "status": "stale" if stale else "available",
        "stale": stale,
        "stale_reason": (
            contextual.get("stale_reason") or shadow.get("stale_reason")
        ) if stale else None,
        "baseline_status": (
            "stale" if baseline is not None and baseline.get("stale") else
            "available" if baseline is not None else "unavailable"
        ),
        "baseline_stale_reason": baseline.get("stale_reason") if baseline is not None else None,
        "diagnostic_identity": diagnostic_identity,
        "evaluator_identity": identity,
        "contextual_evaluator": contextual,
        "baseline_evaluator": comparison.get("baseline"),
        "candidate_generation": comparison.get("candidate_generation"),
        "comparison": comparison.get("comparison"),
        "strategic_positioning": comparison.get("strategic_positioning"),
        "native_action_resolution": comparison.get("native_action_resolution"),
    }



def shadow_auxiliary_supervision_for_decision(evaluator_context: Any) -> dict:
    """Build an opt-in offline label only from a fully matched, resolved Shadow result.

    This is a dataset target, not an action override or PPO reward. The evaluator's
    confidence is retained as a score, never interpreted as a probability.
    """
    if not isinstance(evaluator_context, Mapping):
        return {"eligible": False, "reason": "evaluator_context_unavailable"}
    if evaluator_context.get("status") != "available":
        return {
            "eligible": False,
            "reason": evaluator_context.get("stale_reason")
            or evaluator_context.get("reason")
            or "evaluator_context_not_available",
        }
    contextual = evaluator_context.get("contextual_evaluator")
    if not isinstance(contextual, Mapping):
        return {"eligible": False, "reason": "contextual_evaluator_missing"}
    identity = evaluator_context.get("evaluator_identity")
    diagnostic = evaluator_context.get("diagnostic_identity")
    if not isinstance(identity, Mapping) or not isinstance(diagnostic, Mapping):
        return {"eligible": False, "reason": "evaluator_identity_missing"}
    identity_pairs = (
        ("match_id", "engine_match_id"),
        ("player_id", "player_id"),
        ("round", "round"),
        ("sequence", "sequence"),
        ("composition_id", "composition_id"),
        ("composition_version", "composition_version"),
    )
    if any(identity.get(left) != diagnostic.get(right)
           for left, right in identity_pairs):
        return {"eligible": False, "reason": "evaluator_identity_mismatch"}
    if contextual.get("stale"):
        return {"eligible": False, "reason": "contextual_evaluator_stale"}
    comparison = evaluator_context.get("comparison")
    if not isinstance(comparison, Mapping) or not comparison.get("comparison_available") \
            or not comparison.get("same_initial_candidate_set"):
        return {"eligible": False, "reason": "candidate_comparison_not_validated"}
    resolution = evaluator_context.get("native_action_resolution")
    if not isinstance(resolution, Mapping) or not resolution.get("accepted"):
        return {"eligible": False, "reason": "native_recommendation_not_resolved"}
    candidates = contextual.get("candidates")
    if not isinstance(candidates, Sequence) or isinstance(candidates, (str, bytes)):
        return {"eligible": False, "reason": "evaluator_candidates_missing"}
    selected = [
        candidate for candidate in candidates
        if isinstance(candidate, Mapping)
        and candidate.get("selected")
        and candidate.get("eligible")
        and candidate.get("source_sequence") == identity.get("sequence")
    ]
    if len(selected) != 1:
        return {"eligible": False, "reason": "no_unique_same_sequence_selected_candidate"}
    candidate = selected[0]
    target_action = contextual.get("recommended_action")
    target_champion = contextual.get("recommended_champion_id")
    if candidate.get("kind") != target_action or candidate.get("champion_id") != target_champion:
        return {"eligible": False, "reason": "selected_candidate_does_not_match_recommendation"}
    candidate_id = candidate.get("candidate_id")
    if not isinstance(candidate_id, str) or not candidate_id:
        return {"eligible": False, "reason": "selected_candidate_identity_missing"}
    return {
        "eligible": True,
        "label_source": "contextual_evaluator_shadow",
        "source_sequence": identity.get("sequence"),
        "target_action_kind": target_action,
        "target_champion_id": target_champion,
        "target_candidate_id": candidate_id,
        "evaluator_score_not_probability": contextual.get("confidence_not_probability"),
        "candidate_score": (candidate.get("components") or {}).get("total_score")
            if isinstance(candidate.get("components"), Mapping) else None,
        "native_resolution_accepted": True,
        "must_not_override_ppo_action": True,
    }
