from viewer.session import _shadow_evaluator_context_for_decision


def test_baseline_staleness_does_not_invalidate_contextual_evaluator():
    player_context = {
        "shadow_composition": {
            "engine_match_id": 42,
            "player_id": 0,
            "round": 3,
            "sequence": 1000,
            "player_decision_sequence": 20,
            "composition_id": "comp-a",
            "composition_version": 4,
            "stale": True,
            "stale_reason": "baseline_has_no_active_composition",
            "action_evaluator_comparison": {
                "baseline": {
                    "stale": True,
                    "stale_reason": "no_active_composition",
                },
                "contextual": {
                    "stale": False,
                    "identity": {
                        "match_id": 42,
                        "player_id": 0,
                        "round": 3,
                        "sequence": 20,
                        "composition_id": "comp-a",
                        "composition_version": 4,
                    },
                    "recommended_action": 1,
                    "candidates": [],
                },
                "comparison": {"comparison_available": False},
                "native_action_resolution": {"accepted": False},
            },
        }
    }

    result = _shadow_evaluator_context_for_decision(player_context)

    assert result["status"] == "available"
    assert result["stale"] is False
    assert result["baseline_status"] == "stale"
    assert result["diagnostic_identity"]["sequence"] == 20
    assert result["diagnostic_identity"]["global_sequence"] == 1000
    assert result["evaluator_identity"]["sequence"] == 20
