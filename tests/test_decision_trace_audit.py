from unittest.mock import patch

from viewer.decision_trace_audit import (
    _decode_outcome_rows,
    build_end_to_end_decision_trace,
    format_end_to_end_decision_trace,
)
from semantic_observation import (
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_STATE_CONTRACT_ID,
    SEMANTIC_STATE_CONTRACT_VERSION,
)


def test_outcome_rows_decode_each_payload_exactly_once():
    import json

    rows = [(12, '{"placement": 2}'), (13, '{"placement": 1}')]

    with patch("viewer.decision_trace_audit.json.loads", wraps=json.loads) as decode:
        decoded = _decode_outcome_rows(rows)

    assert decoded == [(12, {"placement": 2}), (13, {"placement": 1})]
    assert decode.call_count == len(rows)


def _context():
    return {
        "record_type": "policy_decision_context",
        "match_id": "session-a",
        "player_id": 0,
        "round": 3,
        "player_round": 3,
        "player_decision_sequence": 7,
        "decision_sequence": 101,
        "engine_match_id": 42,
        "composition_id": "comp-a",
        "composition_version": 2,
        "timestamp": "2026-12-04T12:00:00+00:00",
        "evaluator_input_delivery": {
            "status": "delivered",
            "recommendation_output_passed_to_policy": False,
        },
        "policy_semantic_contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "policy_semantic_contract_version": SEMANTIC_STATE_CONTRACT_VERSION,
        "policy_semantic_numeric_dim": SEMANTIC_NUMERIC_DIM,
        "native_player_state": {
            "gold": 20, "level": 5, "xp": 2, "win_streak": 3, "loss_streak": 0,
            "gold_before_interest": 20, "interest_if_resolved_now": 4,
            "hp": 100, "damage_taken": 0,
            "board": [{"occupied": True, "champion_id": 10}],
            "bench": [], "shop": [],
            "item_components": [], "item_inventory": [], "equipped_items": [],
            "strategic_state": {
                "active_composition_valid": True,
                "active_composition_id": "comp-a",
                "active_composition_version": 2,
                "active_unit_ids": [10],
                "active_core_unit_ids": [10],
                "direction_valid": True,
                "direction_identity": "Bruiser",
                "direction_reference_unit_ids": [10],
                "pivot_candidate_valid": False,
                "pivot_candidate_identity": "",
                "pivot_reference_unit_ids": [],
                "pivot_target_composition_identity": "",
                "planner_outputs_valid": True,
                "unit_priorities": [{"champion_internal_id": 10, "priority": 80}],
                "opportunity_cost_available": True,
                "opportunity_costs": [{"champion_internal_id": 10, "value": 0.2}],
                "lineup_selected_unit_ids": [10],
                "lineup_entry_unit_ids": [],
                "lineup_exit_unit_ids": [],
                "lineup_deferred_unit_ids": [],
            },
            "board_quality_score": 0.8,
            "board_positional_score": 0.8,
            "board_structural_score": 0.8,
            "board_exposed_carries": 0,
            "board_frontline_count": 1,
            "board_isolated_frontline_count": 0,
            "board_important_bench_units_unplayed": 0,
            "board_frontline_lane_count": 1,
            "board_exposed_main_carries": 0,
            "board_fragile_frontline_count": 0,
            "board_missing_frontline_count": 0,
            "board_missing_backline_count": 0,
            "board_active_trait_count": 1,
            "board_strategic_fit_score": 0.8,
            "board_unit_quality_score": 0.8,
            "board_trait_coherence_score": 0.8,
        },
        "native_provenance": {"producer": "native-engine", "contract_id": "state-v2"},
        "policy_input": {
            "observation": [0.1, 0.2],
            "action_masks": {"action": [True, False]},
            "hierarchical": {
                "previous_strategy_id": 1,
                "active_strategy_id": 2,
                "strategy_context": [0.25, 0.1],
                "strategy_boundary": True,
            },
            "semantic_state": {
                "contract_id": SEMANTIC_STATE_CONTRACT_ID,
                "contract_hash": "a" * 64,
                "numeric": [0.0] * SEMANTIC_NUMERIC_DIM,
                "hashes": ["sha256:abc"],
            },
        },
        "composition_plan_context": {
            "source": "native_strategic_owner_snapshot",
            "composition": {"status": "available", "identity": "comp-a", "version": 2},
            "target_level": {
                "status": "available", "selected": 8, "previous": 7,
                "plan_version": 3, "selected_round": 3,
                "reason": "target_level_raised_after_material_evidence_improvement",
                "revision_reason": "target_level_raised_after_material_evidence_improvement",
                "evidence_current": True,
            },
            "policy_delivery": {
                "semantic_contract_id": SEMANTIC_STATE_CONTRACT_ID,
                "composition_validity_in_semantic_encoder": True,
                "composition_membership_in_semantic_encoder": True,
                "composition_identity_in_policy_input": False,
                "target_level_in_semantic_encoder": True,
                "target_level_normalized_feature": 0.8,
            },
        },
        "ppo_strategy_decision": {
            "decision_valid": True, "boundary": True,
            "boundary_reason": "initial_identity",
            "previous_strategy": None, "sampled_strategy": "ACCUMULATE_RESOURCES",
            "active_strategy": "ACCUMULATE_RESOURCES", "transition": True,
            "strategy_log_probability": -0.4, "strategy_entropy": 1.2,
            "action_policy_conditioning": True,
        },
        "policy_output": {"value": 0.3},
        "shadow_evaluator_at_decision": {
            "status": "available",
            "diagnostic_identity": {
                "engine_match_id": 42, "player_id": 0, "round": 3,
                "sequence": 7, "player_sequence": 7, "global_sequence": 901,
                "composition_id": "comp-a", "composition_version": 2,
            },
        },
    }


def _action():
    return {
        "match_id": "session-a",
        "player_id": 0,
        "round": 3,
        "player_decision_sequence": 7,
        "step": 10,
        "sequence_id": 55,
        "timestamp": "2026-12-04T12:00:00+00:00",
        "decision_sequence": 101,
        "engine_match_id": 42,
        "composition_id": "comp-a",
        "composition_version": 2,
        "action_name": "BUY",
        "policy_diagnostics": {"log_probability": -0.2},
        "decision_context": {"gold": 20},
        "state_before": {"gold": 20},
        "state_after": {"gold": 17},
        "reward_components": {"action": 0.1},
        "legal_action_audit": {"action_source": "policy"},
    }


def _evaluator_record():
    return {
        "match_id": "session-a",
        "player_id": 0,
        "round": 3,
        "player_decision_sequence": 7,
        "action_match_status": "matched",
        "action_name": "BUY",
        "action_source": "policy",
        "evaluator_status": "available",
        "evaluator_identity": {"match_id": 42, "player_id": 0, "round": 3, "sequence": 101},
        "diagnostic_identity": {
            "engine_match_id": 42, "player_id": 0, "round": 3,
            "sequence": 7, "player_sequence": 7, "global_sequence": 901,
            "composition_id": "comp-a", "composition_version": 2,
        },
        "evaluator_input_delivery": {"status": "delivered", "recommendation_output_passed_to_policy": False},
        "baseline": {"recommended_action": "BUY_UNIT"},
        "contextual": {"recommended_action": "BUY_UNIT"},
    }



def test_evaluator_recommendation_changes_do_not_change_recorded_ppo_inputs_or_strategy():
    first = _evaluator_record()
    second = _evaluator_record()
    second["baseline"] = {"recommended_action": "REROLL"}
    second["contextual"] = {"recommended_action": "BUY_XP"}
    first_audit = build_end_to_end_decision_trace(
        {"records": [first]}, [_action()], [], [],
        decision_context_records=[_context()], match_id="session-a",
    )
    second_audit = build_end_to_end_decision_trace(
        {"records": [second]}, [_action()], [], [],
        decision_context_records=[_context()], match_id="session-a",
    )
    first_trace = first_audit["records"][0]
    second_trace = second_audit["records"][0]
    assert first_trace["ppo"]["policy_input"] == second_trace["ppo"]["policy_input"]
    assert first_trace["ppo"]["strategy_decision"] == second_trace["ppo"]["strategy_decision"]
    assert first_trace["ppo"]["action"] == second_trace["ppo"]["action"]


def test_stale_target_level_is_not_reported_as_delivered_to_policy():
    context = _context()
    context["composition_plan_context"]["target_level"] = {
        "status": "stale", "selected": None, "previous": 8,
        "evidence_current": False,
        "reason": "missing_or_invalid_gold_evidence",
    }
    context["composition_plan_context"]["policy_delivery"]["target_level_in_semantic_encoder"] = False
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [], [],
        decision_context_records=[context], match_id="session-a",
    )
    trace = audit["records"][0]
    assert trace["status"]["target_level"] == "stale"
    assert trace["ppo"]["composition_plan"]["target_level"]["selected"] is None
    assert trace["ppo"]["plan_delivery"]["target_level_in_semantic_encoder"] is False
    assert audit["composition_plan_metrics"]["target_level_status_reasons"] == {
        "stale:missing_or_invalid_gold_evidence": 1,
    }
    assert "stale:missing_or_invalid_gold_evidence: 1" in format_end_to_end_decision_trace(audit)

def test_trace_joins_exact_policy_context_action_composition_and_later_outcome():
    context = _context()
    action = _action()
    composition = {
        "engine_match_id": 42, "player_id": 0, "round": 3,
        "sequence": 901, "composition_id": "comp-a", "composition_version": 2,
        "economic_controller_decision": {
            "status": "available", "decision": {"posture": "save"},
        },
        "strategic_planner_decision": {
            "status": "available", "decision": {"composition_decision": "KEEP"},
        },
        "diagnostics": {
            "composition_decision": {"decision": "KEEP"},
            "unit_intentions": [{"champion_id": 10}],
            "lineup_plan": {"quality": "valid", "status": "ready"},
            "economic_controller_decision": {"posture": "save", "reason": "gold_threshold"},
            "strategic_planner_decision": {"direction": "Bruiser", "status": "available"},
            "evidence": {
                "economy": {"metadata": {"available": True, "quality_name": "valid"}},
                "board": {"metadata": {"available": True, "quality_name": "valid"}},
                "items": {"metadata": {"available": False, "quality_name": "stale"}},
            },
        },
    }
    outcome = {
        "match_id": "session-a", "engine_match_id": 42, "player": "Jogador 1", "round": 3,
        "step": 12, "placement": 2, "combat_reward": 0.4,
    }

    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]},
        [action], [composition], [outcome],
        decision_context_records=[context], match_id="session-a",
    )

    assert audit["decision_count"] == 1
    trace = audit["records"][0]
    assert trace["status"] == {
        "action_context": "matched",
        "evaluator": "available",
        "composition": "matched",
        "plan": "available",
        "target_level": "available",
        "strategy": "available",
        "controller_shadow": "available",
        "outcome": "temporally_linked",
    }
    assert trace["ppo"]["action"] == "BUY"
    assert trace["ppo"]["policy_input"]["observation"] == [0.1, 0.2]
    assert trace["ppo"]["strategy_decision"]["active_strategy"] == "ACCUMULATE_RESOURCES"
    assert trace["ppo"]["strategy_decision"]["transition"] is True
    assert trace["controller_shadow"]["economic_controller_decision"]["decision"]["posture"] == "save"
    assert trace["controller_shadow"]["strategic_planner_decision"]["decision"]["composition_decision"] == "KEEP"
    assert trace["controller_shadow"]["passed_to_ppo"] is False
    assert trace["ppo"]["hierarchical_policy_input"]["active_strategy_id"] == 2
    assert trace["ppo"]["composition_plan"]["target_level"]["selected"] == 8
    assert trace["ppo"]["plan_delivery"]["target_level_in_semantic_encoder"] is True
    assert trace["ppo"]["plan_delivery"]["composition_validity_in_semantic_encoder"] is True
    assert trace["ppo"]["plan_delivery"]["composition_membership_in_semantic_encoder"] is True
    assert trace["ppo"]["plan_delivery"]["composition_identity_in_policy_input"] is False
    assert trace["status"]["target_level"] == "available"
    assert audit["strategy_metrics"]["transition_counts"]["strategy_switches"] == 1
    assert audit["composition_plan_metrics"]["target_level_revisions"]
    assert "ACCUMULATE_RESOURCES" in format_end_to_end_decision_trace(audit)
    assert trace["evaluator"]["recommendation_is_diagnostic_only"] is True
    assert trace["evaluator"]["recommendation_output_passed_to_policy"] is False
    assert trace["evaluator_evidence_delivery"]["domains"]["economy_and_progression"]["status"] == "present"
    assert trace["evaluator_evidence_delivery"]["domains"]["economy_and_progression"]["evaluator_source"]["quality"] == "valid"
    assert trace["evaluator_evidence_delivery"]["domains"]["items_inventory_and_target_fit"]["evaluator_source"]["status"] == "stale"
    assert trace["evaluator"]["comparisons"]["baseline"] == "match"
    assert trace["outcomes"][0]["placement"] == 2
    assert trace["interpretation"]["outcome_relation"] == "temporal_correlation_only_not_causality"
    assert any(item["artifact"] == "player_log" for item in trace["evidence_references"])
    assert "não é ação-alvo" in format_end_to_end_decision_trace(audit)


def test_trace_does_not_match_composition_by_round_or_nearby_sequence():
    composition = {
        "engine_match_id": 42, "player_id": 0, "round": 3,
        "sequence": 902, "composition_id": "comp-a", "composition_version": 2,
    }
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [composition], [],
        decision_context_records=[_context()], match_id="session-a",
    )
    assert audit["records"][0]["status"]["composition"] == "unmatched"


def test_trace_marks_ambiguous_later_outcomes_instead_of_guessing():
    outcomes = [
        {"match_id": "session-a", "engine_match_id": 42, "player": "Jogador 1", "round": 3, "step": 12, "placement": 2},
        {"match_id": "session-a", "engine_match_id": 42, "player": "Jogador 1", "round": 3, "step": 12, "placement": 3},
    ]
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [], outcomes,
        decision_context_records=[_context()], match_id="session-a",
    )
    assert audit["records"][0]["status"]["outcome"] == "ambiguous"
    assert audit["records"][0]["outcomes"] == []


def test_trace_marks_duplicate_contexts_ambiguous():
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [], [],
        decision_context_records=[_context(), _context()], match_id="session-a",
    )
    assert audit["records"][0]["evaluator_evidence_delivery"]["context_record_status"] == "ambiguous"
    assert audit["records"][0]["ppo"]["policy_input"] == {}

def test_trace_does_not_attach_ambiguous_action_or_downstream_outcome():
    ambiguous = _evaluator_record()
    ambiguous["action_match_status"] = "ambiguous"
    outcome = {
        "match_id": "session-a", "player": "Jogador 1", "round": 3,
        "step": 12, "placement": 2,
    }
    audit = build_end_to_end_decision_trace(
        {"records": [ambiguous]}, [_action(), _action()], [], [outcome],
        decision_context_records=[_context()], match_id="session-a",
    )
    trace = audit["records"][0]
    assert trace["status"]["action_context"] == "ambiguous"
    assert trace["ppo"]["state_before"] is None
    assert trace["status"]["outcome"] == "identity_unavailable"
    assert trace["outcomes"] == []

def test_trace_classifies_stale_and_out_of_window_exact_composition_snapshots():
    stale = {
        "engine_match_id": 42, "player_id": 0, "round": 3,
        "sequence": 901, "composition_id": "comp-a", "composition_version": 2,
        "stale": True,
    }
    stale_audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [stale], [],
        decision_context_records=[_context()], match_id="session-a",
    )
    assert stale_audit["records"][0]["status"]["composition"] == "stale"

    outside = dict(stale, stale=False, timestamp_unix_ms=1794398460000)
    outside_audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [outside], [],
        decision_context_records=[_context()], match_id="session-a",
    )
    assert outside_audit["records"][0]["status"]["composition"] == "out_of_window"


def test_trace_does_not_cross_engine_episode_when_player_sequence_repeats():
    wrong_episode = _action()
    wrong_episode["engine_match_id"] = 43
    wrong_episode["decision_sequence"] = 101
    right_episode = _action()
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]},
        [wrong_episode, right_episode], [], [],
        decision_context_records=[_context()], match_id="session-a",
    )

    trace = audit["records"][0]
    assert trace["status"]["action_context"] == "matched"
    assert trace["ppo"]["state_before"] == {"gold": 20}
    assert trace["identity"]["engine_match_id"] == 42


def test_trace_refuses_outcome_from_another_engine_episode():
    wrong_episode_outcome = {
        "match_id": "session-a", "engine_match_id": 43,
        "player": "Jogador 1", "round": 3, "step": 12, "placement": 2,
    }
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [], [wrong_episode_outcome],
        decision_context_records=[_context()], match_id="session-a",
    )

    trace = audit["records"][0]
    assert trace["status"]["outcome"] == "unmatched"
    assert trace["outcomes"] == []


def test_trace_counts_duplicate_exact_action_references_as_ambiguous():
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action(), _action()], [], [],
        decision_context_records=[_context()], match_id="session-a",
    )

    trace = audit["records"][0]
    assert trace["status"]["action_context"] == "ambiguous_action_reference"
    assert trace["ppo"]["state_before"] is None


def test_trace_normalizes_stage_round_without_weakening_episode_identity():
    action = _action()
    action["round"] = "1-3"
    context = _context()
    context["round"] = 3
    context["player_round"] = 3
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [action], [], [],
        decision_context_records=[context], match_id="session-a",
    )

    trace = audit["records"][0]
    assert trace["status"]["action_context"] == "matched"
    assert trace["identity"]["round"] == 3


def test_trace_disambiguates_reused_episode_identity_by_engine_instance():
    source = _evaluator_record()
    source["engine_instance_id"] = "engine-a"
    wrong_instance = _action()
    wrong_instance["engine_instance_id"] = "engine-b"
    wrong_instance["state_before"] = {"gold": 99}
    right_instance = _action()
    right_instance["engine_instance_id"] = "engine-a"
    context = _context()
    context["engine_instance_id"] = "engine-a"
    audit = build_end_to_end_decision_trace(
        {"records": [source]}, [wrong_instance, right_instance], [], [],
        decision_context_records=[context], match_id="session-a",
    )

    trace = audit["records"][0]
    assert trace["status"]["action_context"] == "matched"
    assert trace["ppo"]["state_before"] == {"gold": 20}
    assert trace["identity"]["engine_instance_id"] == "engine-a"


def test_trace_never_treats_legacy_player_sequence_as_exact_identity():
    legacy = _evaluator_record()
    legacy["identity_scope"] = "legacy-v1"
    legacy["evaluator_identity"] = {}
    legacy.pop("engine_match_id", None)
    legacy.pop("decision_sequence", None)
    audit = build_end_to_end_decision_trace(
        {"records": [legacy]}, [_action()], [], [],
        decision_context_records=[_context()], match_id="session-a",
    )

    trace = audit["records"][0]
    assert trace["status"]["action_context"] == "legacy_identity_unverified"
    assert trace["ppo"]["state_before"] is None


def test_legacy_no_active_composition_is_not_reported_as_stale():
    legacy = {
        "engine_match_id": 42, "player_id": 0, "round": 3,
        "sequence": 901, "composition_id": "", "composition_version": 0,
        "stale": True, "stale_reason": "no active composition",
    }
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [legacy], [],
        decision_context_records=[_context()], match_id="session-a",
    )
    assert audit["records"][0]["status"]["composition"] == "not_evaluated"


def test_eight_player_contexts_share_batch_sequence_without_cross_player_join():
    actions = []
    contexts = []
    evaluators = []
    for player_id in range(8):
        action = _action()
        action["player_id"] = player_id
        actions.append(action)
        context = _context()
        context["player_id"] = player_id
        context["shadow_evaluator_at_decision"]["diagnostic_identity"]["player_id"] = player_id
        contexts.append(context)
        evaluator = _evaluator_record()
        evaluator["player_id"] = player_id
        evaluator["evaluator_identity"]["player_id"] = player_id
        evaluator["diagnostic_identity"]["player_id"] = player_id
        evaluators.append(evaluator)

    audit = build_end_to_end_decision_trace(
        {"records": evaluators}, actions, [], [],
        decision_context_records=contexts, match_id="session-a",
    )
    assert audit["decision_count"] == 8
    assert all(
        record["status"]["action_context"] == "matched"
        and record["evaluator_evidence_delivery"]["context_record_status"] == "matched"
        for record in audit["records"]
    )



def test_trace_preserves_policy_delivery_and_native_economic_evidence_for_excess_gold_audit():
    action = _action()
    action["economic_diagnostics"] = {
        "action_cost": 4,
        "potential_interest_delta": -1,
        "measurable_improvement": True,
    }
    action["legal_action_audit"] = {
        "chosen_type_enabled": True,
        "chosen_action_fully_validated": True,
    }
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]},
        [action], [], [],
        decision_context_records=[_context()],
        match_id="session-a",
    )
    ppo = audit["records"][0]["ppo"]
    assert ppo["semantic_input"]["valid"] is True
    native_facts = ppo["strategy_context_native_facts"]
    assert native_facts["source"] == "native_player_state"
    assert native_facts["hp"] == 100
    assert native_facts["win_streak"] == 3
    assert native_facts["loss_streak"] == 0
    assert native_facts["identity"]["match_id"] == "session-a"
    assert native_facts["identity"]["player_decision_sequence"] == 7
    assert native_facts["identity"]["engine_round"] == 3
    assert native_facts["identity"]["player_round"] == 3
    assert ppo["semantic_input"]["contract_version"] == SEMANTIC_STATE_CONTRACT_VERSION
    assert ppo["economic_diagnostics"]["action_cost"] == 4
    assert ppo["legal_action_audit"]["chosen_action_fully_validated"] is True


def test_trace_exposes_compact_gru_continuity_and_ppo_unit_intent():
    first_context = _context()
    first_context["policy_memory"] = {
        "contract_id": "tft.ppo.gru-memory.v1", "version": 1,
        "hidden_size": 512, "state_scope": "engine-episode-player",
        "state_norm": 3.5, "reset_reason": "engine_or_episode_identity_changed",
    }
    second_context = _context()
    second_context["player_decision_sequence"] = 8
    second_context["decision_sequence"] = 102
    second_context["policy_memory"] = {
        "contract_id": "tft.ppo.gru-memory.v1", "version": 1,
        "hidden_size": 512, "state_scope": "engine-episode-player",
        "state_norm": 4.25, "reset_reason": None,
    }

    first_action = _action()
    first_action["policy_diagnostics"] = {
        "log_probability": -0.2,
        "unit_intent_diagnostics": {
            "contract_id": "tft.ppo.action-grounded-unit-intent.v1",
            "source": "ppo_sampled_action_and_native_semantic_state",
            "predicted_intent_counts": [1, 0, 0, 0, 0, 0, 27],
        },
        "unit_intent_comparison": {
            "contract_id": "tft.ppo.unit-intent-comparison.v1",
            "compared_count": 1, "match_count": 1,
        },
    }
    second_action = _action()
    second_action["player_decision_sequence"] = 8
    second_action["decision_sequence"] = 102
    second_action["step"] = 11
    second_action["policy_diagnostics"] = first_action["policy_diagnostics"]

    first_evaluator = _evaluator_record()
    second_evaluator = _evaluator_record()
    second_evaluator["player_decision_sequence"] = 8
    second_evaluator["evaluator_identity"] = {
        **second_evaluator["evaluator_identity"],
        "match_id": 42, "sequence": 102,
    }
    second_evaluator["diagnostic_identity"] = {
        **second_evaluator["diagnostic_identity"],
        "sequence": 8, "player_sequence": 8, "global_sequence": 902,
    }
    audit = build_end_to_end_decision_trace(
        {"records": [first_evaluator, second_evaluator]},
        [first_action, second_action], [], [],
        decision_context_records=[first_context, second_context],
        match_id="session-a",
    )

    first, second = audit["records"]
    assert first["ppo"]["recurrent_memory"]["status"] == "reset"
    assert first["ppo"]["recurrent_memory"]["reset_reason"] == "engine_or_episode_identity_changed"
    assert second["ppo"]["recurrent_memory"]["status"] == "continued"
    assert second["ppo"]["recurrent_memory"]["hidden_size"] == 512
    assert second["ppo"]["unit_intent"]["source"] == "ppo_sampled_action_and_native_semantic_state"
    assert second["ppo"]["unit_intent"]["diagnostics"]["contract_id"] == "tft.ppo.action-grounded-unit-intent.v1"
    assert audit["recurrent_memory_metrics"]["status_counts"] == {"reset": 1, "continued": 1}
    assert audit["recurrent_memory_metrics"]["reset_reason_counts"] == {
        "engine_or_episode_identity_changed": 1
    }
    assert audit["unit_intent_metrics"]["ppo_action_grounded"] == 2


def test_temporal_outcomes_cover_round_horizons_and_report_compact_deltas():
    outcomes = [
        {"match_id": "session-a", "engine_match_id": 42, "player_id": 0, "round": 3, "step": 12,
         "state_after": {"hp": 96, "gold": 17, "level": 5, "xp": 2, "board_quality_score": 0.85}},
        {"match_id": "session-a", "engine_match_id": 42, "player_id": 0, "round": 4, "step": 13,
         "state_after": {"hp": 90, "gold": 21, "level": 6, "xp": 0}},
        {"match_id": "session-a", "engine_match_id": 42, "player_id": 0, "round": 6, "step": 14,
         "state_after": {"hp": 72, "gold": 30, "level": 7, "xp": 4}},
        {"match_id": "session-a", "engine_match_id": 42, "player_id": 0, "round": 9, "step": 15,
         "placement": 1, "match_finished": True, "state_after": {"hp": 0, "gold": 5, "level": 8, "xp": 0}},
    ]
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [], outcomes,
        decision_context_records=[_context()], match_id="session-a",
    )
    temporal = audit["records"][0]["temporal_outcomes"]
    assert temporal["status"] == "observed"
    assert temporal["horizons"]["immediate"]["delta_from_decision_state"]["hp"] == -4
    assert temporal["horizons"]["immediate"]["delta_from_decision_state"]["gold"] == -3
    assert temporal["horizons"]["next_round"]["round_distance"] == 1
    assert temporal["horizons"]["medium_term"]["round_distance"] == 3
    assert temporal["horizons"]["match_end"]["placement"] == 1
    assert temporal["terminal_status"] == "match_finished"
    assert temporal["interpretation"] == "temporal_correlation_only_not_causality"


def test_temporal_outcome_does_not_cross_engine_episode_and_marks_missing_window():
    wrong_episode = {
        "match_id": "session-a", "engine_match_id": 43,
        "player_id": 0, "round": 4, "step": 12, "placement": 2,
        "state_after": {"hp": 80},
    }
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [], [wrong_episode],
        decision_context_records=[_context()], match_id="session-a",
    )
    temporal = audit["records"][0]["temporal_outcomes"]
    assert temporal["status"] == "unobserved"
    assert temporal["terminal_status"] == "window_incomplete"
    assert temporal["coverage"]["missing"] == ["immediate", "next_round", "medium_term", "match_end"]


def test_composition_intents_are_correlated_only_with_exact_ppo_decision_identity():
    composition = {
        "engine_match_id": 42, "player_id": 0, "round": 3,
        "sequence": 901, "composition_id": "comp-a", "composition_version": 2,
        "diagnostics": {"unit_intentions": [
            {"champion_id": 10, "intent": "UPGRADE", "relation": "CORE",
             "copies_owned": 2, "highest_star": 1, "target_star": 2},
            {"champion_id": 22, "intent": "SEEK", "relation": "MISSING_TARGET"},
        ]},
    }
    action = _action()
    action["reward_components"] = {"action": 0.15}
    action["unit_changes"] = {"added": [{"champion_id": 22, "uuid": "new-copy"}], "removed": []}
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [action], [composition], [],
        decision_context_records=[_context()], match_id="session-a",
    )
    metrics = audit["composition_intent_action_metrics"]
    assert metrics["intent_observation_count"] == 2
    assert metrics["intent_counts"] == {"UPGRADE": 1, "SEEK": 1}
    assert metrics["by_intent_and_ppo_action"] == {"UPGRADE": {"BUY": 1}, "SEEK": {"BUY": 1}}
    examples = {item["champion_id"]: item for item in metrics["correlated_examples"]}
    assert examples[10]["action_relation"] == "purchase_action"
    assert examples[10]["observed_unit_change"] == "no_matching_add_or_remove_delta_observed"
    assert examples[22]["observed_unit_change"] == "unit_added"
    assert examples[22]["action_reward"] == 0.15
    assert examples[22]["interpretation"] == "exact_decision_correlation_not_causality"
    rendered = format_end_to_end_decision_trace(audit)
    assert "Intenção da composição × ação PPO" in rendered
    assert "SEEK: BUY=1" in rendered
    assert "não a realização da intenção de unidade" in rendered


def test_composition_intent_correlation_does_not_guess_when_exact_snapshot_is_missing():
    composition = {
        "engine_match_id": 42, "player_id": 0, "round": 3,
        "sequence": 902, "composition_id": "comp-a", "composition_version": 2,
        "diagnostics": {"unit_intentions": [{"champion_id": 10, "intent": "UPGRADE"}]},
    }
    audit = build_end_to_end_decision_trace(
        {"records": [_evaluator_record()]}, [_action()], [composition], [],
        decision_context_records=[_context()], match_id="session-a",
    )
    metrics = audit["composition_intent_action_metrics"]
    assert metrics["intent_observation_count"] == 0
    assert metrics["correlated_examples"] == []
    assert metrics["decision_status_counts"] == {"composition_not_exactly_matched": 1}
