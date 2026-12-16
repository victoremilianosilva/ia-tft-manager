from collections import Counter

import pytest

from scripts.audit_viewer_match import _accumulate_positioning_comparison
from viewer.positioning_comparison import compare_ppo_positioning_action


def _identity(**overrides):
    value = {
        "engine_match_id": 91,
        "player_id": 2,
        "round": 7,
        "strategic_context_sequence": 144,
        "composition_id": "comp-azir",
        "composition_version": 3,
    }
    value.update(overrides)
    return value


def _shadow(**identity_overrides):
    identity = {
        "match_id": 91,
        "player_id": 2,
        "round": 7,
        "sequence": 144,
        "lineup_sequence": 144,
        "composition_id": "comp-azir",
        "composition_version": 3,
    }
    identity.update(identity_overrides)
    return {
        "action_evaluator_comparison": {
            "strategic_positioning": {
                "status": "positioning_proposal_available",
                "identity": identity,
                "unit": {"champion_id": 42},
                "source": {"zone": "bench", "slot": 2, "unit_uuid": "unit-42"},
                "target": {"zone": "board", "slot": 10},
                "positioning_evidence": {
                    "classification": "structural_positioning_only",
                    "enemy_threat_map": "unavailable",
                    "attack_range": "unavailable",
                    "phase_context": "unavailable",
                },
            }
        }
    }


def test_same_snapshot_bench_move_matches_proposal():
    result = compare_ppo_positioning_action([3, 0, 2, 10, 0, 0], _identity(), _shadow())
    assert result["comparison_available"] is True
    assert result["status"] == "match"
    assert result["policy_action_is_not_ground_truth"] is True
    assert result["recommendation_passed_to_policy"] is False
    assert result["evaluator_proposal"]["positioning_evidence"]["enemy_threat_map"] == "unavailable"


def test_same_snapshot_board_move_compares_source_and_target_slots():
    shadow = _shadow()
    proposal = shadow["action_evaluator_comparison"]["strategic_positioning"]
    proposal["source"] = {"zone": "board", "slot": 15, "unit_uuid": "unit-42"}
    proposal["target"]["slot"] = 22
    result = compare_ppo_positioning_action([4, 0, 0, 0, 15, 22], _identity(), shadow)
    assert result["status"] == "match"


def test_different_target_is_a_diagnostic_divergence_not_an_error():
    result = compare_ppo_positioning_action([3, 0, 2, 11, 0, 0], _identity(), _shadow())
    assert result["comparison_available"] is True
    assert result["status"] == "divergence"


def test_non_move_ppo_action_is_compared_as_divergence():
    result = compare_ppo_positioning_action([6, 0, 0, 0, 0, 0], _identity(), _shadow())
    assert result["status"] == "divergence"
    assert result["policy_action"]["name"] == "PASS"


@pytest.mark.parametrize("field,value", [
    ("sequence", 145),
    ("lineup_sequence", 143),
    ("composition_version", 4),
    ("player_id", 3),
])
def test_identity_mismatch_is_inconclusive(field, value):
    result = compare_ppo_positioning_action(
        [3, 0, 2, 10, 0, 0], _identity(), _shadow(**{field: value})
    )
    assert result["comparison_available"] is False
    assert result["status"] == "inconclusive"
    assert result["reason"] == f"same_snapshot_identity_mismatch:{field}"


def test_stale_shadow_snapshot_is_inconclusive():
    shadow = _shadow()
    shadow["stale"] = True
    shadow["stale_reason"] = "stale_round"
    result = compare_ppo_positioning_action([3, 0, 2, 10, 0, 0], _identity(), shadow)
    assert result["status"] == "inconclusive"
    assert result["reason"] == "stale_round"


def test_missing_proposal_is_inconclusive():
    shadow = _shadow()
    shadow["action_evaluator_comparison"]["strategic_positioning"]["status"] = "no_positioning_proposal"
    result = compare_ppo_positioning_action([3, 0, 2, 10, 0, 0], _identity(), shadow)
    assert result["status"] == "inconclusive"


def test_invalid_policy_action_is_inconclusive():
    result = compare_ppo_positioning_action([3, 0], _identity(), _shadow())
    assert result["status"] == "inconclusive"



def test_offline_audit_counts_positioning_comparison_outcomes_and_reasons():
    statuses = Counter()
    reasons = Counter()
    _accumulate_positioning_comparison({
        "positioning_policy_comparison": {
            "status": "match",
            "reason": "ppo_move_matches_native_positioning_proposal",
        }
    }, statuses, reasons)
    _accumulate_positioning_comparison({
        "positioning_policy_comparison": {
            "status": "divergence",
            "reason": "ppo_action_does_not_match_native_positioning_proposal",
        }
    }, statuses, reasons)
    _accumulate_positioning_comparison({
        "positioning_policy_comparison": {
            "status": "inconclusive",
            "reason": "same_snapshot_identity_mismatch:sequence",
        }
    }, statuses, reasons)
    _accumulate_positioning_comparison({}, statuses, reasons)

    assert statuses == {
        "match": 1,
        "divergence": 1,
        "inconclusive": 1,
        "not_recorded": 1,
    }
    assert reasons["same_snapshot_identity_mismatch:sequence"] == 1
