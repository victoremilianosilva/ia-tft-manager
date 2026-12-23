from semantic_observation import (
    SEMANTIC_STATE_CONTRACT_ID, SEMANTIC_NUMERIC_DIM,
    SEMANTIC_ENTITY_SLOTS, SEMANTIC_GLOBAL_FEATURES,
)
from viewer.planner_controller_audit import (
    build_planner_controller_coverage_audit,
    format_planner_controller_coverage_audit,
)


def _trace(composition=None, *, semantic_identity=True):
    identity = {
        "match_id": "match-a",
        "player_id": 0,
        "round": 3,
        "player_decision_sequence": 12,
        "decision_sequence": 44,
        "engine_match_id": 42,
        "composition_id": "comp-a",
        "composition_version": 4,
    }
    numeric = [0.0] * 7958
    numeric[0] = 0.75
    numeric[5] = 0.5
    numeric[6] = 0.3
    numeric[7] = 0.4
    numeric[8] = 0.1
    numeric[9] = 0.0
    numeric[10] = 0.5
    numeric[11] = 0.4
    numeric[15] = 4.0 / 7.0
    entity = 70
    numeric[entity + 39] = 0.6
    numeric[entity + 40] = 0.3
    numeric[entity + 41] = 1.0
    numeric[entity + 42] = 1.0
    numeric[entity + 43] = 0.2
    numeric[entity + 44] = 1.0
    semantic_row_identity = {
        "engine_instance_id": "engine-a",
        "episode_id": 42,
        "decision_sequence": 44,
        "player_decision_sequence": 12,
        "player_id": 0,
        "round": 3,
        "lobby_index": 0,
    }
    if not semantic_identity:
        semantic_row_identity["decision_sequence"] = 45
    trace = {
        "identity": identity,
        "ppo": {
            "policy_input": {
                "semantic_state": {
                    "contract_id": "tft.ppo.semantic-native-state.v8",
                    "contract_hash": "a" * 64,
                    "identities": [semantic_row_identity],
                    "hashes": ["b" * 64],
                    "numeric": [numeric],
                    "champion_ids": [[1] + [0] * 41],
                }
            }
        },
        "composition_evidence": composition,
        "evidence_references": [{"artifact": "composition_diagnostics.jsonl", "line": 7}],
    }
    return trace


def _composition():
    return {
        "engine_match_id": 42,
        "player_id": 0,
        "round": 3,
        "sequence": 44,
        "composition_id": "comp-a",
        "composition_version": 4,
        "producer_lifecycle": {
            "strategic_planner": {
                "invoked": True, "emitted": True, "status": "available",
                "reason": "selected_best_candidate",
            },
            "economic_controller": {
                "invoked": True, "emitted": True, "available": False,
                "quality": "partial", "status": "insufficient_evidence",
                "reason": "missing_progression_plan",
            },
        },
        "strategic_planner_decision": {
            "status": "available",
            "evidence": {
                "quality": "complete",
                "quality_reason": "new_evidence_context_built",
                "provenance": [{"field": "board_bench", "source": "native", "reason": "observed"}],
            },
            "input_context": {
                "planner_context": {"gold": 100, "owned_units": [{"champion_id": 7}]},
            },
            "decision": {
                "composition_decision": "KEEP",
                "candidate_diagnostics": [
                    {"accepted": True, "score": 12.5, "evaluation_reason": "selected_best_candidate"},
                    {"accepted": False, "score": 8.0, "evaluation_reason": "not_best_scoring_candidate"},
                ],
            },
            "commitment_after_evaluation": {"composition_direction": "Example"},
        },
        "economic_controller_decision": {
            "status": "insufficient_evidence",
            "decision": {
                "posture": None,
                "sufficient_evidence": False,
                "evidence_used": ["gold", "level"],
                "evidence_missing": ["progression_plan"],
                "evidence_invalid": [],
                "confidence_not_probability": 0.0,
            },
            "input": {"gold": 100, "interest_if_resolved_now": 2, "progression_plan": None, "progression_plan_name": None, "stage": None, "evidence_availability": {"stage": False}},
            "input_sources": {"projected_next_round_income": {"source": "StrategicSharedContext", "horizon_rounds": 1}},
        },
        "context_bridge": {
            "metadata": {"quality": "partial", "reason": "progression_plan_missing"},
            "observed": {
                "hp": {"value": 75, "origin": "observed", "quality": "valid"},
                "gold": {"value": 100, "origin": "observed", "quality": "valid"},
                "level": {"value": 3, "origin": "observed", "quality": "valid"},
                "xp": {"value": 4, "origin": "observed", "quality": "valid"},
                "win_streak": {"value": 1, "origin": "observed", "quality": "valid"},
                "loss_streak": {"value": 0, "origin": "observed", "quality": "valid"},
            },
            "derived": {
                "stage": {"value": 4, "origin": "derived", "quality": "valid"},
                "progression_plan": {"value": None, "origin": "observed", "quality": "missing"},
            },
            "recommended": {
                "economic_posture": {
                    "value": None, "origin": "recommended", "quality": "missing",
                    "reason": "economic_decision_insufficient_evidence",
                },
            },
        },
        "diagnostics": {
            "evidence": {
                "economy": {
                    "evidence_used": ["gold", "level"],
                    "evidence_missing": ["progression_plan"],
                    "evidence_invalid": [],
                    "metadata": {"quality_name": "partial", "source": "EconomicController"},
                }
            }
        },
        "runtime_execution": {"stages": []},
    }


def _audit(trace, *, artifact_found=True, parse_errors=()):
    return build_planner_controller_coverage_audit(
        {"records": [trace]},
        {"record_count": 1 if trace.get("composition_evidence") else 0},
        composition_artifact_found=artifact_found,
        parse_errors=parse_errors,
    )


def _first_record(audit):
    return next(audit["records"].iter_json_items())


def test_planner_and_controller_lifecycle_separates_invocation_from_quality_and_persistence():
    audit = _audit(_trace(_composition()))
    record = _first_record(audit)

    assert record["planner_lifecycle"]["invoked"] is True
    assert record["planner_lifecycle"]["emitted"] is True
    assert record["planner_lifecycle"]["persisted"] is True
    assert record["planner_lifecycle"]["parsed"] is True
    assert record["planner"]["candidate_count"] == 2
    assert record["planner"]["accepted_candidate_count"] == 1
    assert record["planner"]["rejection_reason_counts"] == {
        "not_best_scoring_candidate": 1
    }
    assert record["planner_lifecycle"]["consumed_by_ppo"] is False
    assert record["planner_lifecycle"]["recommendation_consumed_by_ppo"] is False
    assert record["planner_lifecycle"]["recommendation_excluded_from_policy_input"] is True
    assert record["planner_lifecycle"]["composition_features_consumed_by_ppo"] is True
    assert "unit_intent" in record["planner_lifecycle"]["composition_features_consumed_by_ppo_fields"]
    assert record["planner_lifecycle"]["consumed"] is False
    assert audit["planner"]["lifecycle_counts"]["consumed_by_ppo:False"] == 1
    assert audit["planner"]["lifecycle_counts"]["composition_features_consumed_by_ppo:True"] == 1

    assert record["economic_controller_lifecycle"]["invoked"] is True
    assert record["economic_controller_lifecycle"]["emitted"] is True
    assert record["economic_controller"]["status"] == "insufficient_evidence"
    assert record["economic_controller"]["posture"] is None
    assert record["economic_controller"]["evidence_missing"] == ["progression_plan"]
    assert record["economic_controller"]["evidence_usage_gaps"] == []
    assert record["economic_controller_lifecycle"]["posture_consumed_by_ppo"] is False
    assert record["economic_controller_lifecycle"]["consumed_by_ppo"] is False
    assert audit["economic_controller"]["lifecycle_counts"]["posture_consumed_by_ppo:False"] == 1
    assert audit["economic_controller"]["lifecycle_counts"]["factual_evidence_consumed_by_ppo:True"] == 1
    assert record["economic_controller_lifecycle"]["posture_excluded_from_policy_input"] is True
    assert record["economic_controller_lifecycle"]["factual_evidence_consumed_by_ppo"] is True
    assert record["economic_controller"]["input_sources"]["projected_next_round_income"]["horizon_rounds"] == 1
    assert record["economic_controller_lifecycle"]["consumed_by_ppo"] is False


def test_observed_stage_is_recorded_as_controller_input_but_posture_stays_shadow_only():
    composition = _composition()
    decision = composition["economic_controller_decision"]["decision"]
    decision["evidence_used"] = ["gold", "level", "stage"]
    decision["evidence_missing"] = ["progression_plan"]
    composition["economic_controller_decision"]["input"]["stage"] = 4
    composition["economic_controller_decision"]["input"]["evidence_availability"]["stage"] = True
    record = _first_record(_audit(_trace(composition)))

    lifecycle = record["economic_controller_lifecycle"]
    assert "stage" in lifecycle["consumed_by_ppo_fields"]
    assert lifecycle["factual_evidence_consumed_by_ppo"] is True
    assert lifecycle["posture_consumed_by_ppo"] is False
    assert lifecycle["consumed_by_ppo"] is False
    assert lifecycle["posture_excluded_from_policy_input"] is True


def test_adjacent_stage_mismatch_is_classified_as_boundary_lag():
    composition = _composition()
    composition["context_bridge"]["derived"]["stage"]["value"] = 3
    composition["economic_controller_decision"]["input"]["stage"] = 3
    composition["economic_controller_decision"]["input"]["evidence_availability"]["stage"] = True
    record_audit = _audit(_trace(composition))
    record = _first_record(record_audit)
    stage = record["ppo_delivery"]["global_fields"]["stage"]

    assert stage["status"] == "delivered_value_mismatch"
    assert stage["decoded_value"] == 4.0
    assert stage["reference_value"] == 3
    assert stage["decoded_minus_reference"] == 1.0
    assert stage["mismatch_classification"] == "adjacent_stage_boundary_lag"
    assert record_audit["ppo_delivery_status_counts"][
        "stage:mismatch:adjacent_stage_boundary_lag"
    ] == 1


def test_null_evidence_remains_missing_and_is_never_converted_to_zero():
    record = _first_record(_audit(_trace(_composition())))
    controller = record["economic_controller"]
    bridge = record["context_bridge"]

    assert controller["input"]["progression_plan"] is None
    assert bridge["derived"]["progression_plan"]["value"] is None
    assert "progression_plan" in controller["evidence_missing"]


def test_semantic_v8_delivery_decodes_factual_economy_and_unit_features():
    record = _first_record(_audit(_trace(_composition())))
    delivery = record["ppo_delivery"]

    assert delivery["carrier_status"] == "matched"
    assert delivery["numeric_dimension"] == 7958
    assert delivery["global_fields"]["gold"]["status"] == "delivered_and_value_matched"
    assert delivery["global_fields"]["hp"]["status"] == "delivered_and_value_matched"
    assert delivery["global_fields"]["stage"]["status"] == "delivered_and_value_matched"
    assert delivery["global_fields"]["interest_if_resolved_now"]["status"] == "delivered_and_value_matched"
    assert delivery["global_fields"]["gold_before_interest"]["status"] == "carrier_field_present_reference_unavailable"
    assert delivery["unit_features"]["priority_count"] == 1
    assert delivery["unit_features"]["lineup_selected_count"] == 1
    assert delivery["unit_features"]["opportunity_cost_available_count"] == 1
    assert "economic_controller.economic_posture" in delivery["recommendations_excluded"]
    assert record["economic_controller_lifecycle"]["posture_consumed_by_ppo"] is False
    assert "projected_next_round_income" in delivery["not_delivered_fields"]


def test_absent_producer_payload_is_not_assumed_not_invoked():
    composition = _composition()
    composition.pop("strategic_planner_decision")
    composition["producer_lifecycle"].pop("strategic_planner")
    record = _first_record(_audit(_trace(composition)))

    assert record["planner_lifecycle"]["invoked"] is None
    assert record["planner_lifecycle"]["emitted"] is False
    assert record["planner_lifecycle"]["status"] == "not_observable"
    assert record["planner_lifecycle"]["persisted"] is True
    assert record["planner_lifecycle"]["parsed"] is True


def test_persistence_failure_missing_artifact_is_not_misreported_as_producer_not_invoked():
    record = _first_record(_audit(_trace(None), artifact_found=False))

    assert record["planner_lifecycle"]["invoked"] is None
    assert record["planner_lifecycle"]["emitted"] is False
    assert record["planner_lifecycle"]["persisted"] is False
    assert record["planner_lifecycle"]["parsed"] is False
    assert record["persistence"]["status"] == "artifact_missing"


def test_no_exact_record_with_existing_artifact_stays_unknown_not_assumed_failed():
    record = _first_record(_audit(_trace(None), artifact_found=True))

    assert record["planner_lifecycle"]["persisted"] is None
    assert record["planner_lifecycle"]["parsed"] is None
    assert record["planner_lifecycle"]["persistence_status"] == "no_exact_composition_record"
    assert record["planner_lifecycle"]["invoked"] is None


def test_coverage_and_quality_metrics_are_separate():
    audit = _audit(_trace(_composition()))

    assert audit["planner"]["lifecycle_counts"]["invoked:True"] == 1
    assert audit["planner"]["quality_counts"]["complete"] == 1
    assert audit["economic_controller"]["quality_counts"]["partial"] == 1, audit["economic_controller"]
    record = _first_record(audit)
    assert record["economic_controller_lifecycle"]["quality"] == "partial"
    assert audit["economic_controller"]["evidence_usage_gap_counts"] == {}
    assert audit["economic_controller"]["recommendation_state_counts"]["insufficient_or_invalid_evidence"] == 1


def test_legacy_controller_quality_falls_back_to_diagnostic_evidence_metadata():
    composition = _composition()
    composition["producer_lifecycle"]["economic_controller"].pop("quality")
    audit = _audit(_trace(composition))

    assert audit["economic_controller"]["quality_counts"].get("partial") == 1, audit["economic_controller"]


def test_sufficient_evidence_without_posture_is_a_legitimate_no_recommendation():
    composition = _composition()
    decision = composition["economic_controller_decision"]["decision"]
    decision["sufficient_evidence"] = True
    decision["posture"] = None
    composition["producer_lifecycle"]["economic_controller"].update({
        "available": True,
        "quality": "partial",
        "status": "available",
    })
    record = _first_record(_audit(_trace(composition)))

    assert record["economic_controller"]["recommendation_state"] == "legitimate_no_recommendation"
    assert record["economic_controller_lifecycle"]["available"] is True


def test_parse_errors_without_recoverable_identity_are_reported_globally_not_guessed():
    audit = _audit(
        _trace(None),
        artifact_found=True,
        parse_errors=["line 9: malformed JSON"],
    )
    record = _first_record(audit)

    assert audit["composition_artifact"]["parse_error_count"] == 1
    assert record["persistence"]["status"] == "parse_errors_present_record_unattributed"
    assert record["planner_lifecycle"]["invoked"] is None


def test_explicit_not_invoked_is_distinct_from_unobservable():
    composition = _composition()
    composition["producer_lifecycle"]["strategic_planner"] = {
        "invoked": False, "emitted": False, "status": "not_invoked",
        "reason": "producer_disabled",
    }
    composition.pop("strategic_planner_decision")
    record = _first_record(_audit(_trace(composition)))

    assert record["planner_lifecycle"]["invoked"] is False
    assert record["planner_lifecycle"]["emitted"] is False
    assert record["planner_lifecycle"]["status"] == "not_invoked"
    assert record["planner_lifecycle"]["consumed_by_context_bridge"] is False
    assert record["planner_lifecycle"]["consumed_by_ppo"] is False


def test_semantic_delivery_requires_exact_decision_identity():
    record = _first_record(_audit(_trace(_composition(), semantic_identity=False)))

    assert record["ppo_delivery"]["carrier_status"] == "semantic_identity_unmatched"
    assert record["ppo_delivery"]["global_fields"] == {}


def test_report_explains_the_shadow_recommendation_boundary():
    audit = _audit(_trace(_composition()))
    markdown = format_planner_controller_coverage_audit(audit)

    assert "recomendações" in markdown.lower()
    assert "Strategic Planner" in markdown
    assert "Economic Controller" in markdown
    assert "PPO carrier" in markdown



def test_semantic_v9_delivery_decodes_current_contract_and_entity_offsets():
    trace = _trace(_composition())
    numeric = [0.0] * SEMANTIC_NUMERIC_DIM
    numeric[0], numeric[5], numeric[6], numeric[7] = 0.75, 0.5, 0.3, 0.4
    numeric[8], numeric[9], numeric[10], numeric[11] = 0.1, 0.0, 0.5, 0.4
    numeric[15] = 4.0 / 7.0
    entity = SEMANTIC_GLOBAL_FEATURES
    numeric[entity + 39:entity + 45] = [0.6, 0.3, 1.0, 1.0, 0.2, 1.0]
    trace["ppo"]["policy_input"]["semantic_state"].update({
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "numeric": [numeric],
        "champion_ids": [[1] + [0] * (SEMANTIC_ENTITY_SLOTS - 1)],
    })
    delivery = _first_record(_audit(trace))["ppo_delivery"]
    assert delivery["carrier_status"] == "matched"
    assert delivery["numeric_dimension"] == SEMANTIC_NUMERIC_DIM
    assert delivery["entity_slot_count"] == SEMANTIC_ENTITY_SLOTS
    assert delivery["semantic_contract_version"] == "v9"
    assert delivery["unit_features"]["priority_count"] == 1
