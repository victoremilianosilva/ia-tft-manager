from viewer.contextual_ppo_evaluator_audit import (
    build_contextual_ppo_evaluator_audit,
    format_contextual_ppo_evaluator_audit,
)
from viewer.integrated_audit import build_action_evaluator_decision_audit


def _record(*, ppo_valid=True, evaluator_valid=True, ppo_action="BUY", evaluator_action=1):
    return {
        "identity_scope": "native-v2",
        "action_match_status": "matched",
        "action_source": "policy",
        "evaluator_status": "available",
        "diagnostic_identity": {
            "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
            "composition_id": "comp-a", "composition_version": 4,
        },
        "evaluator_identity": {
            "match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
            "composition_id": "comp-a", "composition_version": 4,
        },
        "action_composition_id": "comp-a",
        "action_composition_version": 4,
        "player_id": 0, "round": 3, "player_decision_sequence": 20,
        "decision_sequence": 20, "action_name": ppo_action, "strategy": "STABILIZE_BOARD",
        "legal_action_audit": {
            "chosen_action_fully_validated": ppo_valid,
            "chosen_type_enabled": ppo_valid,
        },
        "contextual": {
            "recommended_action": evaluator_action,
            "candidates": [{"kind": evaluator_action, "eligible": evaluator_valid}],
        },
        "reward_components": {"returned_reward": 0.4},
        "state_after": {"hp": 32, "placement": 4},
    }


def test_same_state_legal_divergence_is_inconclusive_not_evaluator_truth():
    audit = build_contextual_ppo_evaluator_audit({
        "records": [_record(ppo_action="BUY", evaluator_action=3)]
    })
    assert audit["assessment_counts"] == {"legal_action_kind_divergence_inconclusive": 1}
    assert "Evaluator" in audit["limitations"][0]
    assert audit["examples"][0]["outcome_interpretation"] == "observed_after_ppo_action_only_not_counterfactual"


def test_ppo_legality_advantage_is_reported_without_claiming_strategic_superiority():
    audit = build_contextual_ppo_evaluator_audit({
        "records": [_record(ppo_valid=True, evaluator_valid=False)]
    })
    assert audit["assessment_counts"] == {"ppo_legality_advantage": 1}


def test_evaluator_legality_advantage_is_reported_without_claiming_strategic_superiority():
    audit = build_contextual_ppo_evaluator_audit({
        "records": [_record(ppo_valid=False, evaluator_valid=True)]
    })
    assert audit["assessment_counts"] == {"evaluator_legality_advantage": 1}


def test_stale_or_misaligned_state_is_inconclusive_and_never_compared():
    record = _record()
    record["evaluator_status"] = "stale"
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["assessment_counts"] == {"inconclusive_state_or_identity": 1}
    assert audit["evaluator_status_counts"] == {"stale": 1}
    assert audit["stale_evaluator_context_count"] == 1
    assert audit["alignment_reason_counts"] == {
        "evaluator_snapshot_unavailable_or_stale": 1
    }


def test_composition_version_mismatch_is_not_compared():
    record = _record()
    record["action_composition_version"] = 3
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["assessment_counts"] == {"inconclusive_state_or_identity": 1}


def test_missing_masks_are_inconclusive_and_ex_post_is_separate():
    record = _record()
    record["legal_action_audit"] = {}
    record["contextual"]["candidates"] = []
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["assessment_counts"] == {"inconclusive_legality_evidence": 1}
    markdown = format_contextual_ppo_evaluator_audit(audit)
    assert "Resultados ex-post observados" in markdown
    assert "não são contrafactuais" in markdown



def test_exact_decision_audit_preserves_masks_and_ex_post_action_evidence():
    context = {
        "match_id": "viewer-session", "player_id": 0, "round": 3,
        "player_decision_sequence": 20, "decision_sequence": 20,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 4,
        "policy_output": {
            "combat_snapshot": {
                "match_id": 42, "player_id": 0, "round": 3,
                "engine_decision_sequence": 20,
                "schema_version": 2, "producer": "CombatSnapshotBuilder",
                "timestamp_unix_ms": 123456,
                "opponent_id": 1, "player_hp": 80.0, "opponent_hp": 70.0,
                "player_unit_ids": ["p-unit-1"], "opponent_unit_ids": ["o-unit-1"],
                "player_roster_complete": True, "opponent_roster_complete": True,
            },
            "positioning_policy_comparison": {
                "comparison_available": True,
                "status": "match",
                "reason": "ppo_move_matches_native_positioning_proposal",
                "identity": {
                    "match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
                    "composition_id": "comp-a", "composition_version": 4,
                },
            },
        },
        "shadow_evaluator_at_decision": {
            "status": "available",
            "diagnostic_identity": {
                "engine_match_id": 42, "player_id": 0, "round": 3,
                "sequence": 20, "composition_id": "comp-a",
                "composition_version": 4,
            },
            "evaluator_identity": {
                "match_id": 42, "player_id": 0, "round": 3,
                "sequence": 20, "composition_id": "comp-a",
                "composition_version": 4,
            },
            "contextual_evaluator": {
                "recommended_action": "BUY_UNIT",
                "candidates": [{"kind": 1, "eligible": True}],
            },
        },
    }
    action = {
        "match_id": "viewer-session", "player": "Jogador 1", "round": 3,
        "player_decision_sequence": 20, "decision_sequence": 20,
        "engine_match_id": 42, "step": 20, "action_name": "BUY",
        "action": [1, 0], "composition_id": "comp-a",
        "composition_version": 4, "strategy": "STABILIZE_BOARD",
        "legal_action_audit": {
            "action_source": "policy",
            "chosen_action_fully_validated": True,
            "chosen_type_enabled": True,
            "legal_action_types": [{"id": 1, "name": "BUY_UNIT"}],
        },
        "action_mask_before": {"BUY_UNIT": [1, 0]},
        "state_before": {"hp": 30, "gold": 20},
        "state_after": {"hp": 28, "placement": 5},
        "reward_components": {"returned_reward": 0.25},
    }
    evaluator_audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="viewer-session"
    )
    contextual = build_contextual_ppo_evaluator_audit(evaluator_audit)
    assert contextual["assessment_counts"] == {"legal_action_kind_agreement": 1}
    assert evaluator_audit["records"][0]["positioning_policy_comparison"]["status"] == "match"
    assert evaluator_audit["records"][0]["combat_snapshot"]["engine_decision_sequence"] == 20
    assert contextual["combat_snapshot_audit"]["status_counts"] == {"matched": 1}
    markdown = format_contextual_ppo_evaluator_audit(contextual)
    assert "Proveniência e identidade observada" in markdown
    assert "CombatSnapshotBuilder" in markdown
    assert "123456" in markdown
    assert contextual["positioning_comparison_counts"] == {"match": 1}
    example = contextual["examples"][0]
    assert example["observed_ppo_reward"]["returned_reward"] == 0.25
    assert example["observed_hp_after"] == 28



def test_evaluator_engine_identity_mismatch_is_inconclusive():
    record = _record()
    record["evaluator_identity"]["match_id"] = 99
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["assessment_counts"] == {"inconclusive_state_or_identity": 1}


def test_contextual_examples_keep_state_legal_alternatives_and_strategy():
    record = _record()
    record["strategy"] = "PRESERVE_WIN_STREAK"
    record["state_before"] = {"hp": 22, "gold": 38, "level": 6, "board_power": 0.42}
    record["legal_action_audit"]["legal_action_types"] = [
        {"id": 1, "name": "BUY_UNIT"}, {"id": 2, "name": "BUY_XP"}
    ]
    record["action_mask_before"] = {"buy_unit": [1, 0], "buy_xp": [1]}
    record["contextual"]["candidates"][0]["champion_id"] = 12
    record["contextual"]["candidates"][0]["components"] = {"total_score": 1.25}
    example = build_contextual_ppo_evaluator_audit({"records": [record]})["examples"][0]
    assert example["strategy"] == "PRESERVE_WIN_STREAK"
    assert example["state_before"]["gold"] == 38
    assert len(example["legal_action_types"]) == 2
    assert example["evaluator_candidates"][0]["champion_id"] == 12



def test_legal_action_sets_are_compared_only_with_same_state_evidence():
    record = _record()
    record["legal_action_audit"]["legal_action_types"] = [
        {"id": 1, "name": "BUY_UNIT"},
        {"id": 2, "name": "BUY_XP"},
    ]
    record["contextual"]["candidates"] = [
        {"kind": 1, "eligible": True},
        {"kind": 2, "eligible": False},
    ]
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["legal_action_set_relation_counts"] == {"ppo_superset": 1}
    record["evaluator_status"] = "stale"
    stale = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert stale["legal_action_set_relation_counts"] == {"state_not_aligned": 1}



def test_missing_identity_fields_are_inconclusive_instead_of_assumed_aligned():
    record = _record()
    del record["evaluator_identity"]["sequence"]
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["assessment_counts"] == {"inconclusive_state_or_identity": 1}
    assert audit["examples"][0]["state_alignment"] == "state_identity_incomplete:sequence"


def test_missing_action_composition_identity_is_inconclusive():
    record = _record()
    record["action_composition_version"] = None
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["assessment_counts"] == {"inconclusive_state_or_identity": 1}
    assert audit["examples"][0]["state_alignment"] == "ppo_action_composition_identity_incomplete"



def test_same_snapshot_positioning_comparison_is_reported_separately():
    record = _record(ppo_action="MOVE_BENCH", evaluator_action=5)
    record["positioning_policy_comparison"] = {
        "comparison_available": True,
        "status": "match",
        "reason": "ppo_move_matches_native_positioning_proposal",
        "identity": {
            "match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
            "composition_id": "comp-a", "composition_version": 4,
        },
    }
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["positioning_comparison_counts"] == {"match": 1}
    assert audit["examples"][0]["positioning_comparison"]["status"] == "match"
    assert "Comparação de posicionamento" in format_contextual_ppo_evaluator_audit(audit)


def test_positioning_comparison_identity_mismatch_is_inconclusive():
    record = _record(ppo_action="MOVE_BENCH", evaluator_action=5)
    record["positioning_policy_comparison"] = {
        "comparison_available": True,
        "status": "match",
        "identity": {
            "match_id": 42, "player_id": 0, "round": 3, "sequence": 21,
            "composition_id": "comp-a", "composition_version": 4,
        },
    }
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["positioning_comparison_counts"] == {"inconclusive": 1}
    assert audit["examples"][0]["positioning_comparison"]["reason"] == (
        "positioning_identity_not_aligned_with_evaluator"
    )


def test_positioning_comparison_is_inconclusive_when_action_is_not_exactly_matched():
    record = _record(ppo_action="MOVE_BENCH", evaluator_action=5)
    record["action_match_status"] = "identity_mismatch"
    record["positioning_policy_comparison"] = {
        "comparison_available": True,
        "status": "match",
        "identity": {
            "match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
            "composition_id": "comp-a", "composition_version": 4,
        },
    }
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["positioning_comparison_counts"] == {"inconclusive": 1}



def test_non_movement_evaluator_recommendation_is_not_applicable_not_inconclusive():
    record = _record()
    record["positioning_policy_comparison"] = {
        "comparison_available": False,
        "status": "inconclusive",
        "reason": "no_selected_deploy_or_move_recommendation",
        "identity": {
            "match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
            "composition_id": "comp-a", "composition_version": 4,
        },
    }
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["positioning_comparison_counts"] == {"not_applicable": 1}


def test_buy_xp_candidate_coverage_distinguishes_present_legal_candidate():
    record = _record(ppo_action="BUY_XP", evaluator_action=2)
    record["action_composition_id"] = "comp-a"
    record["action_composition_version"] = 4
    record["legal_action_audit"]["legal_action_types"] = [
        {"id": 2, "name": "BUY_XP"}
    ]
    record["contextual"]["candidates"] = [{"kind": 2, "eligible": True}]
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["candidate_coverage_by_action"]["BUY_XP"] == {"candidate_eligible": 1}


def test_buy_xp_candidate_absence_is_not_misreported_as_illegal():
    record = _record(ppo_action="BUY_XP", evaluator_action=1)
    record["action_composition_id"] = "comp-a"
    record["action_composition_version"] = 4
    record["legal_action_audit"]["legal_action_types"] = [
        {"id": 2, "name": "BUY_XP"}
    ]
    record["contextual"]["candidates"] = []
    record["candidate_generation"] = {
        "buy_xp_coverage_reason": "candidate_present_legal_auxiliary_progression_context_incomplete"
    }
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["candidate_coverage_by_action"]["BUY_XP"] == {"candidate_absent": 1}
    assert audit["candidate_coverage_reason_counts"]["BUY_XP"] == {
        "candidate_present_legal_auxiliary_progression_context_incomplete": 1
    }


def test_hold_candidate_with_disabled_pass_is_classified_illegal_not_selected():
    record = _record(ppo_action="PASS", evaluator_action=6)
    record["action_composition_id"] = "comp-a"
    record["action_composition_version"] = 4
    record["legal_action_audit"]["legal_action_types"] = [
        {"id": 1, "name": "BUY_UNIT"}
    ]
    record["contextual"]["candidates"] = [{
        "kind": 6, "eligible": False, "selected": False,
        "rejection_reason": "candidate_unavailable"
    }]
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["candidate_coverage_by_action"]["HOLD"] == {"action_illegal": 1}


def test_buy_xp_coverage_keeps_stale_and_inconclusive_contexts_separate():
    stale = _record(ppo_action="BUY_XP", evaluator_action=2)
    stale["evaluator_status"] = "stale"
    stale["action_composition_id"] = "comp-a"
    stale["action_composition_version"] = 4
    inconclusive = _record(ppo_action="BUY_XP", evaluator_action=2)
    inconclusive["action_composition_id"] = "other-composition"
    inconclusive["action_composition_version"] = 4
    audit = build_contextual_ppo_evaluator_audit({"records": [stale, inconclusive]})
    assert audit["candidate_coverage_by_action"]["BUY_XP"] == {
        "comparison_inconclusive": 1, "stale_context": 1
    }


def test_candidate_present_but_ineligible_is_distinct_from_absence():
    record = _record(ppo_action="BUY_XP", evaluator_action=1)
    record["action_composition_id"] = "comp-a"
    record["action_composition_version"] = 4
    record["legal_action_audit"]["legal_action_types"] = [
        {"id": 2, "name": "BUY_XP"}
    ]
    record["contextual"]["candidates"] = [{
        "kind": 2, "eligible": False, "rejection_reason": "gold_evidence_unavailable"
    }]
    audit = build_contextual_ppo_evaluator_audit({"records": [record]})
    assert audit["candidate_coverage_by_action"]["BUY_XP"] == {
        "candidate_present_ineligible": 1
    }
    assert "Cobertura de BUY_XP e HOLD" in format_contextual_ppo_evaluator_audit(audit)
