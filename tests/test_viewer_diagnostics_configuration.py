"""Viewer must enable Shadow engine diagnostics before native engine construction."""

import os

from viewer.diagnostics_config import (
    configure_viewer_shadow_diagnostics as _configure_viewer_shadow_diagnostics,
    restore_viewer_shadow_diagnostics as _restore_viewer_shadow_diagnostics,
)
from viewer.shadow_diagnostics import (
    shadow_evaluator_context_for_decision as _shadow_evaluator_context_for_decision,
    shadow_auxiliary_supervision_for_decision as _shadow_auxiliary_supervision_for_decision,
)


def test_viewer_forces_shadow_engine_diagnostics(monkeypatch):
    monkeypatch.setenv("TFT_VIEWER_DIAGNOSTICS", "0")
    monkeypatch.setenv("TFT_COMPOSITION_INTELLIGENCE_ENABLED", "0")
    monkeypatch.setenv("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "0")
    monkeypatch.setenv("TFT_COMPOSITION_DIAGNOSTICS_MODE", "off")

    previous = _configure_viewer_shadow_diagnostics()

    assert os.environ["TFT_VIEWER_DIAGNOSTICS"] == "1"
    assert os.environ["TFT_COMPOSITION_INTELLIGENCE_ENABLED"] == "1"
    assert os.environ["TFT_COMPOSITION_INTELLIGENCE_SHADOW"] == "1"
    assert __import__("os").environ["TFT_COMPOSITION_DIAGNOSTICS_MODE"] == "debug"

    _restore_viewer_shadow_diagnostics(previous)
    assert os.environ["TFT_VIEWER_DIAGNOSTICS"] == "0"
    assert os.environ["TFT_COMPOSITION_INTELLIGENCE_ENABLED"] == "0"
    assert os.environ["TFT_COMPOSITION_INTELLIGENCE_SHADOW"] == "0"
    assert os.environ["TFT_COMPOSITION_DIAGNOSTICS_MODE"] == "off"


def test_decision_context_captures_only_the_correlated_evaluator_result():
    player_context = {
        "shadow_composition": {
            "engine_match_id": 77,
            "player_id": 2,
            "round": 9,
            "sequence": 15,
            "composition_id": "comp-a",
            "composition_version": 4,
            "stale": False,
            "action_evaluator_comparison": {
                "contextual": {
                    "identity": {
                        "match_id": 77, "player_id": 2, "round": 9,
                        "sequence": 15, "composition_id": "comp-a",
                        "composition_version": 4,
                    },
                    "recommended_action": 1,
                    "recommended_champion_id": 42,
                    "stale": False,
                },
                "baseline": {"recommended_action": 6},
                "comparison": {"comparison_available": True, "diverged": True},
            },
        }
    }

    result = _shadow_evaluator_context_for_decision(player_context)

    assert result["status"] == "available"
    assert result["evaluator_identity"]["sequence"] == 15
    assert result["contextual_evaluator"]["recommended_action"] == 1
    assert result["baseline_evaluator"]["recommended_action"] == 6
    assert result["comparison"]["diverged"] is True


def test_decision_context_marks_unmatched_evaluator_snapshot_stale():
    player_context = {
        "shadow_composition": {
            "engine_match_id": 77,
            "player_id": 2,
            "round": 9,
            "sequence": 15,
            "stale": True,
            "stale_reason": "diagnostic_sequence_does_not_match_current_native_player_state",
            "action_evaluator_comparison": {"contextual": {"stale": False}},
        }
    }

    result = _shadow_evaluator_context_for_decision(player_context)

    assert result["status"] == "stale"
    assert result["stale"] is True
    assert result["stale_reason"] == "diagnostic_sequence_does_not_match_current_native_player_state"


def test_auxiliary_label_requires_exact_identity_and_accepted_resolution():
    evaluator_context = {
        "status": "available",
        "diagnostic_identity": {
            "engine_match_id": 77, "player_id": 2, "round": 9,
            "sequence": 15, "composition_id": "comp-a",
            "composition_version": 4,
        },
        "evaluator_identity": {
            "match_id": 77, "player_id": 2, "round": 9,
            "sequence": 15, "composition_id": "comp-a",
            "composition_version": 4,
        },
        "contextual_evaluator": {
            "stale": False, "recommended_action": 1,
            "recommended_champion_id": 42,
            "confidence_not_probability": 0.73,
            "candidates": [{
                "selected": True, "eligible": True, "kind": 1,
                "champion_id": 42, "source_sequence": 15,
                "candidate_id": "buy:42:shop-1",
                "components": {"total_score": 0.81},
            }],
        },
        "comparison": {
            "comparison_available": True,
            "same_initial_candidate_set": True,
        },
        "native_action_resolution": {"accepted": True},
    }

    result = _shadow_auxiliary_supervision_for_decision(evaluator_context)

    assert result["eligible"] is True
    assert result["target_action_kind"] == 1
    assert result["target_champion_id"] == 42
    assert result["target_candidate_id"] == "buy:42:shop-1"
    assert result["evaluator_score_not_probability"] == 0.73
    assert result["must_not_override_ppo_action"] is True


def test_auxiliary_label_rejects_stale_or_unresolved_recommendations():
    stale = _shadow_auxiliary_supervision_for_decision({"status": "stale"})
    assert stale["eligible"] is False

    unresolved = {
        "status": "available",
        "diagnostic_identity": {
            "engine_match_id": 77, "player_id": 2, "round": 9,
            "sequence": 15, "composition_id": "comp-a",
            "composition_version": 4,
        },
        "evaluator_identity": {
            "match_id": 77, "player_id": 2, "round": 9,
            "sequence": 15, "composition_id": "comp-a",
            "composition_version": 4,
        },
        "contextual_evaluator": {
            "stale": False, "recommended_action": 1,
            "recommended_champion_id": 42,
            "candidates": [{
                "selected": True, "eligible": True, "kind": 1,
                "champion_id": 42, "source_sequence": 15,
                "candidate_id": "buy:42:shop-1",
            }],
        },
        "comparison": {
            "comparison_available": True,
            "same_initial_candidate_set": True,
        },
        "native_action_resolution": {"accepted": False},
    }
    result = _shadow_auxiliary_supervision_for_decision(unresolved)
    assert result["eligible"] is False
    assert result["reason"] == "native_recommendation_not_resolved"
