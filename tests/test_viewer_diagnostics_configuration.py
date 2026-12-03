"""Viewer must enable Shadow engine diagnostics before native engine construction."""

from viewer.session import (
    _configure_viewer_shadow_diagnostics,
    _shadow_evaluator_context_for_decision,
)


def test_viewer_forces_shadow_engine_diagnostics(monkeypatch):
    monkeypatch.setenv("TFT_COMPOSITION_INTELLIGENCE_ENABLED", "0")
    monkeypatch.setenv("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "0")
    monkeypatch.setenv("TFT_COMPOSITION_DIAGNOSTICS_MODE", "off")

    _configure_viewer_shadow_diagnostics()

    assert __import__("os").environ["TFT_COMPOSITION_INTELLIGENCE_ENABLED"] == "1"
    assert __import__("os").environ["TFT_COMPOSITION_INTELLIGENCE_SHADOW"] == "1"
    assert __import__("os").environ["TFT_COMPOSITION_DIAGNOSTICS_MODE"] == "debug"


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
