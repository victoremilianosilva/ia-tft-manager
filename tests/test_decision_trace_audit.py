from viewer.decision_trace_audit import (
    build_end_to_end_decision_trace,
    format_end_to_end_decision_trace,
)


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
        "native_player_state": {
            "economy": {"gold": 20},
            "board": [{"champion_id": 10}],
            "items": ["item-a"],
            "composition": {"composition_id": "comp-a"},
            "strategic_state": {"direction": "Bruiser"},
            "unit_priorities": [{"champion_id": 10}],
            "lineup": {"planned_units": [10]},
            "board_quality": {"score": 0.8},
        },
        "native_provenance": {"producer": "native-engine", "contract_id": "state-v2"},
        "policy_input": {
            "observation": [0.1, 0.2],
            "action_masks": {"action": [True, False]},
            "semantic_state": {"hashes": ["sha256:abc"], "numeric": [0.2]},
        },
        "policy_output": {"value": 0.3},
        "shadow_evaluator_at_decision": {"status": "available"},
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
        "evaluator_input_delivery": {"status": "delivered", "recommendation_output_passed_to_policy": False},
        "baseline": {"recommended_action": "BUY_UNIT"},
        "contextual": {"recommended_action": "BUY_UNIT"},
    }


def test_trace_joins_exact_policy_context_action_composition_and_later_outcome():
    context = _context()
    action = _action()
    composition = {
        "engine_match_id": 42, "player_id": 0, "round": 3,
        "sequence": 101, "composition_id": "comp-a", "composition_version": 2,
        "diagnostics": {
            "composition_decision": {"decision": "KEEP"},
            "unit_intentions": [{"champion_id": 10}],
            "lineup_plan": {"quality": "valid", "status": "ready"},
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
        "outcome": "temporally_linked",
    }
    assert trace["ppo"]["action"] == "BUY"
    assert trace["ppo"]["policy_input"]["observation"] == [0.1, 0.2]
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
        "sequence": 102, "composition_id": "comp-a", "composition_version": 2,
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
        "sequence": 101, "composition_id": "comp-a", "composition_version": 2,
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
