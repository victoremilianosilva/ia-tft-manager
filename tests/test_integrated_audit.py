from viewer.integrated_audit import (
    build_integrated_audit_index, format_integrated_audit_markdown,
    normalize_ppo_action, normalize_evaluator_action, classify_semantic_pair,
    build_action_evaluator_decision_audit, format_action_evaluator_decision_audit,
    reconcile_integrated_evaluator_comparisons,
    build_economic_controller_decision_audit, format_economic_controller_decision_audit,
    build_strategic_planner_decision_audit, format_strategic_planner_decision_audit,
    _event_native_identity_fields, _event_ppo_strategy_phase,
    _action_decision_identity_key, _nearest_timestamp_record,
)


def test_action_evaluator_report_includes_combat_threat_assessments():
    report = format_action_evaluator_decision_audit({
        "records": [
            {"combat_start_threat_assessment": {"status": "threatened", "reason": "slot_in_complete_combat_start_threat_map"}},
            {"combat_start_threat_assessment": {"status": "clear", "reason": "slot_absent_from_complete_combat_start_threat_map"}},
            {"combat_start_threat_assessment": {"status": "inconclusive", "reason": "combat_snapshot_not_available_for_player"}},
        ],
    })
    assert "Evidência tática de combate" in report
    assert "Ameaçadas: 1" in report
    assert "Livres na cobertura observada: 1" in report
    assert "Inconclusivas: 1" in report
    assert "Ameaça no destino" in report


def _decision(action="BUY", player="Jogador 1", round_number=3, timestamp="2026-11-11T12:00:00+00:00"):
    return {
        "player": player, "round": round_number, "step": 20, "sequence_id": 7,
        "timestamp": timestamp, "action_name": action,
        "state_after": {"shadow_planning": {
            "strategic_decision_name": "KEEP",
            "decision_path_reason": "current_direction_still_viable",
        }},
        "economic_diagnostics": {"gold": 30, "interest": 3},
        "decision_context": {"gold": 30},
        "legal_action_audit": {"action_source": "policy"},
    }


def _composition(match_id="match-a", player_id=0, round_number=3, sequence=10, timestamp=1794398400000):
    return {
        "schema_version": 1, "match_id": match_id, "player_id": player_id,
        "round": round_number, "sequence": sequence,
        "timestamp_unix_ms": timestamp, "composition_id": "comp-a",
        "composition_version": 4, "engine_match_id": 42, "stale": False,
        "context_bridge": {
            "metadata": {
                "match_id": 42, "player_id": player_id, "round": round_number,
                "composition_id": "comp-a", "composition_version": 4,
                "timestamp_unix_ms": timestamp,
            },
            "recommended": {
            "economic_posture": {"value": "ACCUMULATE_RESOURCES", "quality": "valid", "origin": "recommended"},
        }},
        "action_evaluator_comparison": {
            "baseline": {"recommended_action": 1, "recommended_champion_id": 10, "stale": False},
            "contextual": {"recommended_action": 3, "recommended_champion_id": 20, "stale": False},
            "comparison": {"comparison_available": True, "diverged": True},
        },
        "diagnostics": {
            "composition_decision": {"decision": "KEEP"},
            "unit_intentions": [],
            "lineup_plan": {"status": "ready"},
            "evidence": {
                "economy": {"metadata": {"available": True, "quality_name": "valid", "quality": 2}},
                "board": {"metadata": {"available": True, "quality_name": "valid", "quality": 2}},
                "items": {"metadata": {"available": False, "quality_name": "stale", "quality": 1}},
            },
        },
    }


def test_integrated_index_correlates_same_match_player_round_and_compares_categories():
    index = build_integrated_audit_index(
        [_decision()], [], [_composition()], match_id="match-a"
    )

    assert index["group_count"] == 1
    group = index["groups"][0]
    assert group["correlation_key"] == {
        "match_id": "match-a", "player_id": 0, "round": 3,
    }
    assert group["strategic_review_count"] == 1
    assert group["ppo_action_count"] == 1
    assert group["composition_snapshot_count"] == 1
    comparison = index["recommendation_vs_ppo"]
    assert comparison["baseline"]["matches"] == 1
    assert comparison["contextual"]["divergences"] == 1
    assert index["evaluator_comparison_count"] == 1
    assert index["evaluator_divergence_count"] == 1
    assert index["source_presence"]["strategic_planner"] is True
    assert index["source_presence"]["contextual_action_evaluator"] is True
    assert index["source_presence"]["economic_controller"] is True
    assert index["source_presence"]["economy_evidence"] is True
    assert index["source_presence"]["economy_evidence_valid"] is True
    assert index["source_presence"]["board_evidence"] is True
    assert index["source_presence"]["board_evidence_valid"] is True
    assert index["source_presence"]["item_evidence"] is True
    assert index["source_presence"]["item_evidence_valid"] is False
    assert index["source_presence"]["unit_priority"] is True
    assert index["source_presence"]["lineup"] is True
    assert index["producer_counts"]["economy_evidence_valid"] == 1
    assert index["producer_counts"]["board_evidence_valid"] == 1
    assert index["producer_counts"].get("item_evidence_valid", 0) == 0
    assert index["bridge_identity_mismatch_count"] == 0


def test_integrated_index_never_joins_another_match_or_player():
    records = [
        _composition(match_id="other-match"),
        _composition(match_id="match-a", player_id=1, sequence=11),
    ]
    index = build_integrated_audit_index(
        [_decision()], [], records, match_id="match-a"
    )

    assert index["group_count"] == 2
    by_player = {group["player_id"]: group for group in index["groups"]}
    assert by_player[0]["composition_snapshot_count"] == 0
    assert by_player[1]["composition_snapshot_count"] == 1
    assert by_player[0]["ppo_action_count"] == 1
    assert by_player[1]["ppo_action_count"] == 0


def test_integrated_index_preserves_unavailable_legacy_envelopes_without_synthetic_records():
    legacy = {
        "schema_version": 1, "sequence": 2, "round": 3,
        "composition_id": "legacy-comp", "composition_version": 1,
        "diagnostics": {"composition_decision": {"decision": "KEEP"}},
    }
    index = build_integrated_audit_index(
        [_decision()], [], [legacy], match_id="match-a"
    )

    assert index["composition_envelope_missing_count"] == 1
    assert index["source_presence"]["composition_intelligence"] is False
    assert index["recommendation_vs_ppo"]["baseline"]["unavailable"] == 1
    assert index["groups"][0]["composition_snapshot_count"] == 0


def test_integrated_index_detects_duplicate_and_out_of_order_per_player_sequences():
    records = [
        _composition(sequence=4),
        _composition(sequence=4),
        _composition(sequence=3),
    ]
    index = build_integrated_audit_index([], [], records, match_id="match-a")

    assert index["composition_duplicate_count"] == 1
    assert index["duplicate_sequences"] == [{"player_id": 0, "sequence": 4}]
    assert index["out_of_order_sequences"] == [
        {"match_id": "match-a", "player_id": 0, "previous": 4, "current": 3}
    ]


def test_outcomes_are_linked_as_correlation_not_causality():
    outcome = {
        "player": "Jogador 1", "round": 3, "step": 30,
        "placement": 2, "combat_reward": 0.4,
    }
    index = build_integrated_audit_index(
        [_decision()], [outcome], [_composition()], match_id="match-a"
    )

    group = index["groups"][0]
    assert group["outcomes"][0]["placement"] == 2
    assert group["outcomes"][0]["interpretation"] == "correlation_only_not_causation"
    assert "não demonstra causalidade" in format_integrated_audit_markdown(index)


def test_player_id_normalization_handles_zero_based_and_viewer_labels():
    records = [_composition(player_id=0)]
    index = build_integrated_audit_index(
        [_decision(player="Jogador 1")], [], records, match_id="match-a"
    )
    assert index["groups"][0]["player_id"] == 0



def test_stage_round_labels_are_normalized_to_native_global_rounds():
    index = build_integrated_audit_index(
        [_decision(round_number="2-1")],
        [],
        [_composition(round_number=5)],
        match_id="match-a",
    )
    assert index["group_count"] == 1
    assert index["groups"][0]["round"] == 5
    assert index["groups"][0]["composition_snapshot_count"] == 1


def test_repeated_strategic_observations_are_deduplicated_without_dropping_actions():
    first = _decision()
    second = _decision()
    second["sequence_id"] = 8
    second["step"] = 21
    index = build_integrated_audit_index(
        [first, second], [], [], match_id="match-a"
    )
    group = index["groups"][0]
    assert group["ppo_action_count"] == 2
    assert group["strategic_review_observations"] == 2
    assert group["strategic_review_count"] == 1
    assert group["strategic_reviews"][0]["observations"] == 2


def test_player_log_duplicate_sequence_does_not_inflate_action_count():
    event = _decision()
    index = build_integrated_audit_index(
        [event, dict(event)], [], [], match_id="match-a"
    )
    assert index["player_log_duplicate_count"] == 1
    assert index["groups"][0]["ppo_action_count"] == 1


def test_sequence_gaps_are_reported_per_match():
    index = build_integrated_audit_index(
        [], [], [_composition(sequence=1), _composition(sequence=3)],
        match_id="match-a",
    )
    assert index["sequence_gaps"] == [
        {"match_id": "match-a", "count": 1, "missing": [2]}
    ]


def test_known_composition_version_mismatch_is_not_correlated_to_other_version():
    event = _decision()
    event["state_after"]["composition_id"] = "comp-a"
    event["state_after"]["composition_version"] = 99
    index = build_integrated_audit_index(
        [event], [], [_composition()], match_id="match-a"
    )
    assert index["recommendation_vs_ppo"]["baseline"]["unavailable"] == 1
    assert index["recommendation_vs_ppo"]["baseline"]["compared"] == 0



def test_context_bridge_identity_mismatches_are_reported():
    record = _composition()
    record["context_bridge"]["metadata"]["match_id"] = 99
    index = build_integrated_audit_index([], [], [record], match_id="match-a")
    assert index["bridge_identity_mismatch_count"] == 1
    assert index["bridge_identity_mismatches"][0]["field"] == "match_id"



def test_stale_evaluator_recommendations_are_unavailable_not_compared():
    record = _composition()
    record["action_evaluator_comparison"]["baseline"]["stale"] = True
    record["action_evaluator_comparison"]["contextual"]["stale"] = True
    index = build_integrated_audit_index(
        [_decision()], [], [record], match_id="match-a"
    )
    assert index["recommendation_vs_ppo"]["baseline"]["compared"] == 0
    assert index["recommendation_vs_ppo"]["baseline"]["unavailable"] == 1
    assert index["recommendation_vs_ppo"]["contextual"]["compared"] == 0
    assert index["recommendation_vs_ppo"]["contextual"]["unavailable"] == 1


def test_evaluator_snapshot_outside_timestamp_window_is_unavailable():
    record = _composition(timestamp=1794398460000)
    index = build_integrated_audit_index(
        [_decision()], [], [record], match_id="match-a"
    )
    assert index["recommendation_vs_ppo"]["baseline"]["compared"] == 0
    assert index["recommendation_vs_ppo"]["baseline"]["unavailable"] == 1



def test_same_player_sequence_with_different_payload_is_preserved_and_flagged():
    first = _decision(action="BUY")
    conflicting = _decision(action="SELL")
    index = build_integrated_audit_index(
        [first, conflicting], [], [], match_id="match-a"
    )
    assert index["player_log_duplicate_count"] == 1
    assert index["player_sequence_conflict_count"] == 1
    assert index["groups"][0]["ppo_action_count"] == 2


def test_same_composition_sequence_with_different_payload_is_preserved_and_flagged():
    first = _composition(sequence=1)
    conflicting = _composition(sequence=1)
    conflicting["composition_version"] = 5
    conflicting["context_bridge"]["metadata"]["composition_version"] = 5
    index = build_integrated_audit_index(
        [], [], [first, conflicting], match_id="match-a"
    )
    assert index["composition_duplicate_count"] == 1
    assert index["composition_sequence_conflict_count"] == 1
    assert index["groups"][0]["composition_snapshot_count"] == 2



def test_unrecognized_source_schema_is_reported_as_incompatible():
    record = _composition()
    record["schema_version"] = 4
    index = build_integrated_audit_index([], [], [record], match_id="match-a")
    assert index["incompatible_schemas"] == [
        {"schema_version": 4, "sequence": 10, "player_id": 0}
    ]


def test_composition_diagnostics_schema_v1_v2_and_v3_are_supported():
    records = [
        dict(_composition(sequence=10), schema_version=1),
        dict(_composition(sequence=11), schema_version=2),
        dict(_composition(sequence=12), schema_version=3),
    ]
    index = build_integrated_audit_index([], [], records, match_id="match-a")
    assert index["incompatible_schemas"] == []



def test_semantic_taxonomy_maps_direct_partial_and_unmapped_actions():
    direct_cases = {
        "BUY": "BUY_UNIT",
        "SELL": "SELL_UNIT",
        "BUY_XP": "BUY_XP",
        "REROLL": "REROLL",
    }
    for raw, expected in direct_cases.items():
        normalized = normalize_ppo_action(raw)
        assert normalized["original"] == raw
        assert normalized["semantic_category"] == expected
        assert normalized["mapping_quality"] == "direct"
        assert classify_semantic_pair(
            normalized, normalize_evaluator_action(expected)
        ) == "direct_match"

    partial_cases = {
        "MOVE_BOARD": "DEPLOY_OR_MOVE",
        "MOVE_BENCH": "DEPLOY_OR_MOVE",
        "PASS": "HOLD",
    }
    for raw, expected in partial_cases.items():
        normalized = normalize_ppo_action(raw)
        assert normalized["semantic_category"] == expected
        assert classify_semantic_pair(
            normalized, normalize_evaluator_action(expected)
        ) == "partial_compatibility"

    assert normalize_ppo_action("ITEM")["semantic_category"] is None
    assert classify_semantic_pair(
        normalize_ppo_action("ITEM"), normalize_evaluator_action("HOLD")
    ) == "not_comparable"
    assert classify_semantic_pair(
        normalize_ppo_action("BUY"), normalize_evaluator_action("SELL_UNIT")
    ) == "incompatible"


def test_integrated_report_preserves_original_and_normalized_taxonomies():
    record = _composition()
    record["action_evaluator_comparison"]["baseline"]["recommended_action"] = 6
    record["action_evaluator_comparison"]["contextual"]["recommended_action"] = 5
    index = build_integrated_audit_index(
        [_decision(action="PASS")], [], [record], match_id="match-a"
    )
    taxonomy = index["recommendation_vs_ppo"]["semantic_taxonomy"]
    assert taxonomy["baseline"]["partial_compatibility"] == 1
    assert taxonomy["contextual"]["incompatible"] == 1
    markdown = format_integrated_audit_markdown(index)
    assert "PPO original | PPO normalizado | Evaluator original | Evaluator normalizado" in markdown
    assert "| PASS | HOLD | HOLD | HOLD | partial_compatibility |" in markdown



def test_integrated_index_compares_inline_shadow_recommendation_without_temporal_snapshot():
    event = _decision(action="BUY")
    event["state_after"]["shadow_planning"].update({
        "action_recommendation_name": "BUY_UNIT",
        "action_recommended_champion_id": 42,
    })
    index = build_integrated_audit_index([event], [], [], match_id="match-a")

    comparison = index["recommendation_vs_ppo"]["shadow_action_evaluator"]
    assert comparison["compared"] == 1
    assert comparison["matches"] == 1
    assert comparison["divergences"] == 0
    assert comparison["unavailable"] == 0
    assert index["recommendation_vs_ppo"]["semantic_taxonomy"]["shadow_action_evaluator"]["direct_match"] == 1
    assert index["recommendation_vs_ppo"]["semantic_examples"]["shadow_action_evaluator"][0]["correlation"] == "same_decision_event"


def test_inline_shadow_recommendation_divergence_is_counted_semantically():
    event = _decision(action="BUY")
    event["state_after"]["shadow_planning"]["action_recommendation_name"] = "SELL_UNIT"
    index = build_integrated_audit_index([event], [], [], match_id="match-a")

    comparison = index["recommendation_vs_ppo"]["shadow_action_evaluator"]
    assert comparison["compared"] == 1
    assert comparison["matches"] == 0
    assert comparison["divergences"] == 1
    assert index["recommendation_vs_ppo"]["semantic_taxonomy"]["shadow_action_evaluator"]["incompatible"] == 1


def test_inline_shadow_recommendation_missing_is_explicitly_unavailable():
    index = build_integrated_audit_index([_decision(action="BUY")], [], [], match_id="match-a")

    comparison = index["recommendation_vs_ppo"]["shadow_action_evaluator"]
    assert comparison["compared"] == 0
    assert comparison["unavailable"] == 0
    assert comparison["legacy_schema_skipped"] == 1
    assert index["recommendation_vs_ppo"]["semantic_taxonomy"]["shadow_action_evaluator"]["not_comparable"] == 0


def test_evaluator_action_aliases_normalize_to_semantic_categories():
    assert normalize_evaluator_action("BUY_EXPERIENCE")["semantic_category"] == "BUY_XP"
    assert normalize_evaluator_action("REROLL_SHOP")["semantic_category"] == "REROLL"


def test_inline_shadow_with_unmapped_ppo_action_is_not_comparable():
    event = _decision(action="ITEM")
    event["state_after"]["shadow_planning"]["action_recommendation_name"] = "HOLD"
    index = build_integrated_audit_index([event], [], [], match_id="match-a")

    comparison = index["recommendation_vs_ppo"]["shadow_action_evaluator"]
    assert comparison["compared"] == 0
    assert comparison["unavailable"] == 1
    assert comparison["matches"] == 0
    assert comparison["divergences"] == 0
    assert index["recommendation_vs_ppo"]["semantic_taxonomy"]["shadow_action_evaluator"]["not_comparable"] == 1



def test_action_evaluator_audit_joins_only_exact_native_player_sequence_identity():
    action = _decision()
    action["step"] = 20
    action["player_decision_sequence"] = 20
    action["decision_sequence"] = 20
    action["engine_match_id"] = 42
    action["composition_id"] = "comp-a"
    action["composition_version"] = 4
    action["match_id"] = "match-a"
    action["action_name"] = "BUY"
    action["legal_action_audit"] = {"action_source": "policy"}
    second_action = _decision(action="PASS", round_number=3)
    second_action["step"] = 22
    second_action["player_decision_sequence"] = 22
    second_action["decision_sequence"] = 22
    second_action["engine_match_id"] = 42
    second_action["composition_id"] = "comp-a"
    second_action["composition_version"] = 4
    second_action["match_id"] = "match-a"
    second_action["legal_action_audit"] = {"action_source": "forced_or_fallback"}

    identity = {
        "match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
        "composition_id": "comp-a", "composition_version": 4,
    }
    available = {
        "status": "available",
        "diagnostic_identity": {
            "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 20,
            "composition_id": "comp-a", "composition_version": 4,
        },
        "evaluator_identity": identity,
        "contextual_evaluator": {
            "recommended_action": "BUY_UNIT",
            "rationale": "validated_board_upgrade",
            "candidates": [{
                "selected": True, "kind": 1, "candidate_id": "candidate-1",
                "components": {
                    "total_score": 1.8,
                    "opportunity_cost_available": True,
                    "opportunity_cost": 2.5,
                },
            }],
        },
        "baseline_evaluator": {"recommended_action": "HOLD"},
        "comparison": {"comparison_available": True, "diverged": True},
        "native_action_resolution": {
            "resolution": {"accepted": True, "reason": "identity_and_mask_valid"},
            "validation": {"reason": "validated"},
            "execution": {"attempted": False, "status": "not_attempted_shadow_only"},
            "shadow_only": True,
        },
    }
    contexts = [
        {
            "match_id": "match-a", "player_id": 0, "round": 3,
            "player_decision_sequence": 20,
            "decision_sequence": 20, "engine_match_id": 42,
            "composition_id": "comp-a", "composition_version": 4,
            "shadow_evaluator_at_decision": available,
        },
        {
            "match_id": "match-a", "player_id": 0, "round": 3,
            "player_decision_sequence": 21,
            "decision_sequence": 21, "engine_match_id": 42,
            "composition_id": "comp-a", "composition_version": 4,
            "shadow_evaluator_at_decision": {
                "status": "stale", "stale_reason": "composition_version_changed",
            },
        },
        {
            "match_id": "match-a", "player_id": 0, "round": 3,
            "player_decision_sequence": 22,
            "decision_sequence": 22, "engine_match_id": 42,
            "composition_id": "comp-a", "composition_version": 4,
            "shadow_evaluator_at_decision": {
                **available,
                "evaluator_identity": {**identity, "sequence": 999},
            },
        },
    ]

    audit = build_action_evaluator_decision_audit(
        contexts, [action, second_action], match_id="match-a"
    )

    assert audit["decision_context_count"] == 3
    assert audit["ppo_action_count"] == 1
    # Both execution events remain correlated; only the policy event is a PPO action.
    assert audit["matched_action_count"] == 1
    assert audit["execution_event_context_match_count"] == 2
    assert audit["forced_or_fallback_context_match_count"] == 1
    forced_record = next(record for record in audit["records"] if record["player_decision_sequence"] == 22)
    assert forced_record["action_match_status"] == "forced_or_fallback_execution"
    assert forced_record["action_name"] is None
    assert forced_record["execution_action_name"] == "PASS"
    assert forced_record["execution_action_source"] == "forced_or_fallback"
    assert audit["evaluator_status_counts"] == {
        "available": 1, "stale": 1, "unavailable": 1,
    }
    assert audit["identity_mismatch_count"] == 1
    assert audit["reconciliation"]["inference_without_action"] == 1
    assert audit["reconciliation"]["action_without_context"] == 0
    assert audit["reconciliation"]["forced_or_fallback_actions"] == 1
    assert audit["reconciliation"]["policy_actions"] == 1

    markdown = format_action_evaluator_decision_audit(audit)
    assert "# Action Evaluator por decisão PPO" in markdown
    assert "Custo oportunidade" in markdown
    assert "1.8; opp=2.5" in markdown
    assert "validated_board_upgrade" in markdown
    assert "2.5" in markdown
    assert "composition_version_changed" in markdown
    assert "Execuções forçadas/fallback correlacionadas: 1" in markdown
    assert "| sem ação | PASS | — | forced_or_fallback |" in markdown
    assert "accepted: identity_and_mask_valid" in markdown



def test_action_evaluator_does_not_promote_unknown_execution_source_to_ppo_action():
    context = {
        "match_id": "match-a", "engine_match_id": 42, "player_id": 0,
        "round": 3, "player_decision_sequence": 4, "decision_sequence": 40,
        "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "offline"},
    }
    action = _decision(action="BUY")
    action.update({
        "match_id": "match-a", "engine_match_id": 42, "player_id": 0,
        "round": 3, "player_decision_sequence": 4, "decision_sequence": 40,
    })
    action.pop("legal_action_audit")

    audit = build_action_evaluator_decision_audit([context], [action], match_id="match-a")

    assert audit["ppo_action_count"] == 0
    assert audit["unverified_action_source_event_count"] == 1
    assert audit["matched_action_count"] == 0
    assert audit["execution_event_context_match_count"] == 1
    assert audit["action_source_unavailable_context_match_count"] == 1
    record = audit["records"][0]
    assert record["action_match_status"] == "action_source_unavailable"
    assert record["action_name"] is None
    assert record["execution_action_name"] == "BUY"
    assert record["execution_action_source"] == "unavailable"



def test_action_evaluator_audit_uses_episode_id_as_native_engine_identity():
    context = {
        "match_id": "viewer-session",
        "episode_id": 42,
        "player_id": 0,
        "round": 4,
        "player_round": 3,
        "player_decision_sequence": 9,
        "decision_sequence": 90,
        "composition_id": "comp-a",
        "composition_version": 2,
        "evaluator_input_delivery": {
            "status": "delivered",
            "recommendation_output_passed_to_policy": False,
        },
        "policy_input": {"semantic_state": {"contract_id": "tft.ppo.semantic-native-state.v8"}},
        "shadow_evaluator_at_decision": {
            "status": "available",
            "diagnostic_identity": {
                "engine_match_id": 42, "player_id": 0, "round": 3,
                "sequence": 9, "global_sequence": 900,
                "composition_id": "comp-a", "composition_version": 2,
            },
            "evaluator_identity": {
                "match_id": 42, "player_id": 0, "round": 3,
                "sequence": 9, "composition_id": "comp-a",
                "composition_version": 2,
            },
            "contextual_evaluator": {"recommended_action": "BUY_UNIT", "candidates": []},
        },
    }
    action = _decision()
    action.update({
        "match_id": "viewer-session", "step": 9,
        "player_decision_sequence": 9, "decision_sequence": 90,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 2,
    })

    audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="viewer-session"
    )

    assert audit["matched_action_count"] == 1
    assert audit["records"][0]["action_match_status"] == "matched"
    assert audit["identity_mismatch_count"] == 0
    assert audit["evaluator_input_delivery_counts"] == {"delivered": 1}
    assert audit["recommendation_output_leak_count"] == 0


def test_action_evaluator_audit_keeps_missing_context_and_ambiguous_actions_unavailable():
    contexts = [{
        "match_id": "match-a", "player_id": 0, "round": 3,
        "player_decision_sequence": 5,
        "decision_sequence": 5, "engine_match_id": 42,
        "composition_id": "comp-a", "composition_version": 4,
        "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "no_snapshot"},
    }]
    actions = [_decision(), _decision()]
    for action in actions:
        action["step"] = 5
        action["player_decision_sequence"] = 5
        action["decision_sequence"] = 5
        action["engine_match_id"] = 42
        action["match_id"] = "match-a"
    forced_without_inference = _decision(action="MOVE_BENCH")
    forced_without_inference["step"] = 6
    forced_without_inference["match_id"] = "match-a"
    forced_without_inference["legal_action_audit"] = {"action_source": "forced_or_fallback"}
    actions.append(forced_without_inference)

    audit = build_action_evaluator_decision_audit(contexts, actions, match_id="match-a")

    assert audit["matched_action_count"] == 0
    assert audit["reconciliation"]["ambiguous_action_identity"] == 1
    assert audit["reconciliation"]["inference_without_action"] == 0
    # Forced execution without a context is isolated from policy action gaps.
    assert audit["reconciliation"]["action_without_context"] == 0
    assert audit["reconciliation"]["action_identity_unavailable"] == 1
    assert audit["reconciliation"]["forced_or_fallback_without_context"] == 1



def test_action_evaluator_audit_rejects_action_with_mismatched_engine_sequence():
    context = {
        "match_id": "match-a", "player_id": 0, "round": 3,
        "player_decision_sequence": 9,
        "decision_sequence": 90, "engine_match_id": 42,
        "composition_id": "comp-a", "composition_version": 2,
        "shadow_evaluator_at_decision": {
            "status": "available",
            "diagnostic_identity": {
                "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 90,
                "composition_id": "comp-a", "composition_version": 2,
            },
            "evaluator_identity": {
                "match_id": 42, "player_id": 0, "round": 3, "sequence": 90,
                "composition_id": "comp-a", "composition_version": 2,
            },
            "contextual_evaluator": {"recommended_action": 1, "candidates": []},
        },
    }
    action = _decision()
    action.update({
        "match_id": "match-a", "step": 9,
        "player_decision_sequence": 9, "decision_sequence": 91,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 2,
    })

    audit = build_action_evaluator_decision_audit([context], [action], match_id="match-a")

    assert audit["matched_action_count"] == 0
    assert audit["reconciliation"]["action_context_identity_mismatch"] == 0
    assert audit["reconciliation"]["inference_without_action"] == 1
    assert audit["reconciliation"]["action_without_context"] == 1
    assert audit["inference_without_action_reason_counts"] == {
        "decision_sequence_mismatch": 1
    }
    assert audit["action_without_context_reason_counts"] == {
        "decision_sequence_mismatch": 1
    }
    assert audit["records"][0]["action_match_status"] == "unavailable"
    markdown = format_action_evaluator_decision_audit(audit)
    assert "identity_mismatch" in markdown



def test_action_evaluator_reports_composition_mismatch_without_breaking_decision_pair():
    context = {
        "match_id": "match-a", "player_id": 0, "round": 3,
        "player_decision_sequence": 9, "decision_sequence": 90,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 2,
        "shadow_evaluator_at_decision": {
            "status": "stale",
            "diagnostic_identity": {
                "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 90,
                "composition_id": "comp-a", "composition_version": 2,
            },
            "reason": "composition_stale",
        },
    }
    action = _decision()
    action.update({
        "match_id": "match-a", "step": 9,
        "player_decision_sequence": 9, "decision_sequence": 90,
        "engine_match_id": 42, "composition_id": "comp-b",
        "composition_version": 2,
    })

    audit = build_action_evaluator_decision_audit([context], [action], match_id="match-a")

    assert audit["matched_action_count"] == 1
    assert audit["reconciliation"]["action_context_identity_mismatch"] == 0
    assert audit["reconciliation"]["composition_identity_mismatch"] == 1
    assert audit["records"][0]["action_match_status"] == "matched"



def test_action_context_is_not_counted_as_missing_when_evaluator_is_unavailable():
    context = {
        "match_id": "match-a", "player_id": 0, "round": 3,
        "player_decision_sequence": 12,
        "decision_sequence": 120, "engine_match_id": 42,
        "composition_id": "comp-a", "composition_version": 7,
        "shadow_evaluator_at_decision": {
            "status": "unavailable", "reason": "shadow_snapshot_unavailable",
        },
    }
    action = _decision()
    action.update({
        "match_id": "match-a", "step": 12,
        "player_decision_sequence": 12, "decision_sequence": 120,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 7,
        "legal_action_audit": {"action_source": "policy"},
    })

    audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="match-a"
    )

    assert audit["matched_action_count"] == 1
    assert audit["evaluator_status_counts"] == {"unavailable": 1}
    assert audit["reconciliation"]["action_without_context"] == 0
    assert audit["reconciliation"]["policy_action_without_context"] == 0
    assert audit["reconciliation"]["evaluator_available_for_action"] == 0



def test_action_evaluator_audit_does_not_choose_between_duplicate_contexts():
    context = {
        "match_id": "match-a", "player_id": 0, "round": 3,
        "player_decision_sequence": 14, "decision_sequence": 140,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 1,
        "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "no_snapshot"},
    }
    action = _decision()
    action.update({
        "match_id": "match-a", "step": 14,
        "player_decision_sequence": 14, "decision_sequence": 140,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 1,
    })

    audit = build_action_evaluator_decision_audit(
        [context, dict(context)], [action], match_id="match-a"
    )

    assert audit["reconciliation"]["ambiguous_context_identity"] == 2
    assert audit["matched_action_count"] == 0
    assert audit["records"][0]["action_match_status"] == "ambiguous_context"
    assert audit["records"][0]["action_name"] is None
    assert audit["reconciliation"]["action_without_context"] == 0


def test_economic_controller_audit_separates_execution_evidence_quality_and_posture_availability():
    contexts = []
    actions = []
    compositions = []

    def add_decision(sequence, evaluator_status, economic_context=None, evidence_consumed=None,
                     evidence_rejected=None, bridge_quality="valid", bridge_posture=None,
                     bridge_source="EconomicController", stale=False):
        identity = {
            "match_id": 42, "player_id": 0, "round": 3, "sequence": sequence,
            "composition_id": "comp-a", "composition_version": 4,
        }
        evaluator = {
            "status": evaluator_status,
            "diagnostic_identity": {
                "engine_match_id": 42, "player_id": 0, "round": 3,
                "sequence": sequence, "player_sequence": sequence,
                "global_sequence": sequence + 1000,
                "composition_id": "comp-a", "composition_version": 4,
            },
            "evaluator_identity": identity,
        }
        if economic_context is not None:
            evaluator["contextual_evaluator"] = {
                "economic_context": economic_context,
                "evidence_consumed": evidence_consumed or {"economy": False},
                "evidence_rejected": evidence_rejected or [],
            }
        contexts.append({
            "match_id": "match-a", "player_id": 0, "round": 3,
            "player_decision_sequence": sequence, "decision_sequence": sequence,
            "engine_match_id": 42, "composition_id": "comp-a",
            "composition_version": 4, "shadow_evaluator_at_decision": evaluator,
        })
        action = _decision(action="BUY")
        action.update({
            "match_id": "match-a", "player_id": 0, "round": 3, "step": sequence,
            "player_decision_sequence": sequence, "decision_sequence": sequence,
            "engine_match_id": 42, "composition_id": "comp-a",
            "composition_version": 4, "legal_action_audit": {"action_source": "policy"},
        })
        actions.append(action)
        if bridge_posture is not None or bridge_source is not None:
            posture_payload = {
                "value": bridge_posture, "source": bridge_source,
                "quality": "stale" if stale else (
                    "missing" if bridge_posture is None else "valid"
                ),
                "origin": "recommended",
                "reason": (
                    "economic_decision_insufficient_evidence"
                    if bridge_posture is None else "shadow_recommendation_only"
                ),
            }
            compositions.append({
                "match_id": 42, "engine_match_id": 42, "player_id": 0,
                "round": 3, "sequence": sequence + 1000, "composition_id": "comp-a",
                "composition_version": 4, "stale": stale,
                "context_bridge": {
                    "metadata": {"quality": bridge_quality, "reason": "fixture"},
                    "recommended": {
                        "economic_posture": posture_payload,
                        "economic_confidence": {
                            "value": 0.7, "origin": "recommended", "quality": "valid",
                        },
                    },
                },
            })

    add_decision(
        20, "available",
        {"posture_available": True, "posture": 3, "confidence_available": True,
         "confidence_not_probability": 0.7, "evidence_used": ["gold"],
         "evidence_missing": ["projected_next_round_income"], "evidence_invalid": []},
        {"economy": True}, bridge_posture="INVEST_EXPERIENCE",
    )
    add_decision(
        21, "available",
        {"posture_available": False, "posture": 0, "evidence_used": [],
         "evidence_missing": ["hp", "gold"], "evidence_invalid": []},
        {"economy": True}, bridge_posture=None,
    )
    add_decision(
        22, "stale",
        {"posture_available": True, "posture": 3, "evidence_used": ["gold"],
         "evidence_missing": [], "evidence_invalid": []},
        {"economy": True}, bridge_posture="INVEST_EXPERIENCE", stale=True,
    )
    add_decision(
        23, "available",
        {"posture_available": False, "posture": 0, "evidence_used": [],
         "evidence_missing": [], "evidence_invalid": ["hp"]},
        {"economy": True}, ["EconomicController:invalid_hp"],
        bridge_quality="incompatible", bridge_posture=None,
    )
    add_decision(24, "unavailable", economic_context=None, bridge_source=None)
    # A nearby sequence must never be joined to decision 24.
    compositions.append({
        "match_id": 42, "engine_match_id": 42, "player_id": 0,
        "round": 3, "sequence": 1025, "composition_id": "comp-a",
        "composition_version": 4,
        "context_bridge": {
            "metadata": {"quality": "valid"},
            "recommended": {
                "economic_posture": {
                    "value": "INVEST_EXPERIENCE", "source": "EconomicController",
                    "quality": "valid", "origin": "recommended",
                },
            },
        },
    })

    action_audit = build_action_evaluator_decision_audit(
        contexts, actions, match_id="match-a"
    )
    audit = build_economic_controller_decision_audit(action_audit, compositions)

    assert audit["decision_context_count"] == 5
    assert audit["correlated_action_count"] == 5
    assert audit["composition_identity_matched_count"] == 4
    assert audit["controller_execution_count"] == 4
    assert audit["correlated_controller_execution_count"] == 4
    assert audit["status_counts"] == {
        "available": 1, "insufficient_evidence": 1, "stale": 1,
        "invalid": 1, "not_evaluated": 1,
    }
    insufficient = next(item for item in audit["records"] if item["player_decision_sequence"] == 21)
    assert insufficient["status"] == "insufficient_evidence"
    assert insufficient["posture"] is None
    assert insufficient["controller_executed"] is True
    invalid = next(item for item in audit["records"] if item["player_decision_sequence"] == 23)
    assert invalid["status"] == "invalid"
    assert invalid["evidence_invalid"] == ["hp"]
    available = next(item for item in audit["records"] if item["player_decision_sequence"] == 20)
    assert available["posture"] == "INVEST_EXPERIENCE"
    assert available["composition_identity_status"] == "matched"
    assert available["confidence_not_probability"] == 0.7
    not_evaluated = next(item for item in audit["records"] if item["player_decision_sequence"] == 24)
    assert not_evaluated["composition_identity_status"] == "not_found"
    assert not_evaluated["controller_executed"] is False

    markdown = format_economic_controller_decision_audit(audit)
    assert "Execuções observadas do controller: 4" in markdown
    assert "insufficient_evidence" in markdown
    assert "INVEST_EXPERIENCE" in markdown
    assert "EconomicController:invalid_hp" in markdown
    assert "0 / 592" not in markdown


def test_economic_controller_does_not_claim_execution_without_execution_evidence():
    action = _decision()
    action.update({
        "match_id": "match-a", "player_id": 0, "round": 3, "step": 1,
        "player_decision_sequence": 1, "decision_sequence": 1,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 4,
    })
    context = {
        "match_id": "match-a", "player_id": 0, "round": 3,
        "player_decision_sequence": 1, "decision_sequence": 1,
        "engine_match_id": 42, "composition_id": "comp-a",
        "composition_version": 4,
        "shadow_evaluator_at_decision": {
            "status": "available",
            "diagnostic_identity": {
                "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 1,
                "composition_id": "comp-a", "composition_version": 4,
            },
            "evaluator_identity": {
                "match_id": 42, "player_id": 0, "round": 3, "sequence": 1,
                "composition_id": "comp-a", "composition_version": 4,
            },
            "contextual_evaluator": {
                "economic_context": {"posture_available": False, "posture": 0},
                "evidence_consumed": {"economy": False},
                "evidence_rejected": ["BoardEvaluation:identity_mismatch"],
            },
        },
    }
    action_audit = build_action_evaluator_decision_audit([context], [action], match_id="match-a")
    audit = build_economic_controller_decision_audit(action_audit, [])
    assert audit["controller_execution_count"] == 0
    assert audit["status_counts"]["not_evaluated"] == 1
    assert audit["records"][0]["posture"] is None



def test_strategic_planner_audit_preserves_native_output_and_requires_exact_identity():
    identity = {
        "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 90,
        "composition_id": "comp-a", "composition_version": 4,
    }
    payload = {
        "schema_version": 1, "status": "available", "identity": identity,
        "evidence": {
            "quality": "complete", "quality_reason": "new_evidence_context_built",
            "direction": "challenger", "direction_source": "native_commitment",
        },
        "decision": {
            "composition_decision": 2, "target_composition_direction": "challenger",
            "confidence_not_probability": 0.82, "best_anchor_score": 2.4,
            "alternative_advantage": 1.1,
            "decision_path_reason": "pivot_thresholds_and_persistence_satisfied",
            "candidate_diagnostics": [{"champion_id": 10, "score": 2.4, "accepted": True}],
        },
        "commitment_after_evaluation": {
            "consecutive_reviews": 3, "candidate_composition_direction": "challenger",
            "candidate_score": 2.4,
        },
    }
    composition = {
        "engine_match_id": 42, "match_id": 42, "player_id": 0, "round": 3,
        "sequence": 900, "composition_id": "comp-a", "composition_version": 4,
        "strategic_planner_decision": payload,
    }
    action_audit = {"records": [{
        "player_id": 0, "round": 3, "diagnostic_identity": identity,
        "action_name": "BUY", "evaluator_status": "available",
    }]}

    audit = build_strategic_planner_decision_audit([composition], action_audit)

    assert audit["record_count"] == 1
    assert audit["status_counts"] == {"available": 1}
    assert audit["correlated_record_count"] == 1
    record = audit["records"][0]
    assert record["decision"] == payload["decision"]
    assert record["commitment_after_evaluation"]["consecutive_reviews"] == 3
    assert record["action_match_status"] == "matched"
    assert record["ppo_action"] == "BUY"
    markdown = format_strategic_planner_decision_audit(audit)
    assert "pivot_thresholds_and_persistence_satisfied" in markdown
    assert "vantagem alternativa=1.1" in markdown



def test_strategic_planner_uses_player_sequence_not_global_diagnostic_sequence():
    identity = {
        "engine_match_id": 42, "player_id": 2, "round": 5,
        "sequence": 17, "composition_id": "comp-c",
        "composition_version": 6,
    }
    source = {
        "engine_match_id": 42, "player_id": 2, "round": 5,
        "sequence": 1200, "player_sequence": 17,
        "composition_id": "comp-c", "composition_version": 6,
        "strategic_planner_decision": {
            "status": "available", "identity": identity,
            "evidence": {"quality_reason": "complete"},
            "decision": {"composition_decision": "KEEP"},
            "commitment_after_evaluation": {},
        },
    }
    decision_audit = {"records": [{
        "player_id": 2, "round": 5, "diagnostic_identity": {
            **identity, "global_sequence": 1200,
        },
        "action_name": "BUY",
    }]}

    audit = build_strategic_planner_decision_audit([source], decision_audit)

    assert audit["correlated_record_count"] == 1
    assert audit["records"][0]["action_match_status"] == "matched"
    assert audit["records"][0]["ppo_action"] == "BUY"


def test_strategic_planner_audit_keeps_insufficient_evidence_and_rejects_near_sequence():
    payload = {
        "schema_version": 1, "status": "insufficient_evidence",
        "identity": {
            "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 90,
            "composition_id": "comp-a", "composition_version": 4,
        },
        "evidence": {"quality": "partial", "quality_reason": "direction_not_established"},
        "decision": {"decision_path_reason": "no_initial_anchor_available"},
        "commitment_after_evaluation": {},
    }
    composition = {
        "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 900,
        "composition_id": "comp-a", "composition_version": 4,
        "strategic_planner_decision": payload,
    }
    action_audit = {"records": [{
        "player_id": 0, "round": 3,
        "diagnostic_identity": {
            "engine_match_id": 42, "player_id": 0, "round": 3, "sequence": 91,
            "composition_id": "comp-a", "composition_version": 4,
        },
        "action_name": "HOLD",
    }]}

    audit = build_strategic_planner_decision_audit([composition], action_audit)

    assert audit["status_counts"] == {"insufficient_evidence": 1}
    assert audit["correlated_record_count"] == 0
    assert audit["records"][0]["action_match_status"] == "not_found"
    assert audit["records"][0]["ppo_action"] is None


def test_strategic_planner_audit_marks_absent_native_payload_not_evaluated():
    source = {
        "engine_match_id": 42, "player_id": 1, "round": 4, "sequence": 12,
        "composition_id": "comp-b", "composition_version": 2,
        "context_bridge": {"metadata": {"quality": "valid"}},
    }
    audit = build_strategic_planner_decision_audit([source], {"records": []})
    assert audit["status_counts"] == {"not_evaluated": 1}
    assert audit["records"][0]["identity"] is None
    assert audit["records"][0]["source_identity"]["composition_id"] == "comp-b"
    assert audit["records"][0]["action_match_status"] == "identity_unavailable"

def test_integrated_index_accepts_one_pass_iterables_without_changing_semantics():
    decisions = [_decision(), _decision(action="SELL", round_number=4)]
    decisions[1]["sequence_id"] = 8
    outcomes = [{
        "player": "Jogador 1", "round": 3, "step": 30,
        "placement": 2, "combat_reward": 0.4,
    }]
    compositions = [_composition(), _composition(sequence=11, round_number=4)]

    expected = build_integrated_audit_index(
        decisions, outcomes, compositions, match_id="match-a"
    )
    actual = build_integrated_audit_index(
        (item for item in decisions),
        (item for item in outcomes),
        (item for item in compositions),
        match_id="match-a",
    )

    assert actual == expected
    assert actual["group_count"] == 2
    assert sum(group["ppo_action_count"] for group in actual["groups"]) == 2
    assert sum(group["composition_snapshot_count"] for group in actual["groups"]) == 2
    assert sum(group["outcome_count"] for group in actual["groups"]) == 1

def test_integrated_audit_reports_live_progress_across_all_input_streams():
    decisions = [_decision(), _decision(action="SELL", round_number=4)]
    outcomes = [
        {"player": "Jogador 1", "round": 3, "step": 30},
        {"player": "Jogador 1", "round": 4, "step": 40},
    ]
    compositions = [_composition(), _composition(sequence=11, round_number=4)]
    progress = []

    build_integrated_audit_index(
        iter(decisions), iter(outcomes), iter(compositions),
        match_id="match-a", progress_callback=progress.append,
    )

    assert progress == [1, 2, 3, 4, 5, 6]


def test_integrated_groups_spill_beyond_lru_cache_without_losing_mutations():
    decisions = []
    outcomes = []
    for player_id in range(130):
        event = _decision()
        event.update({
            "player_id": player_id, "match_id": "match-a",
            "sequence_id": player_id + 1,
        })
        decisions.append(event)
        outcomes.append({
            "player": player_id, "match_id": "match-a",
            "round": 3, "step": player_id, "placement": player_id % 8 + 1,
        })

    index = build_integrated_audit_index(
        iter(decisions), iter(outcomes), iter(()), match_id="match-a"
    )

    assert index["group_count"] == 130
    assert index["players"] == list(range(130))
    assert sum(group["ppo_action_count"] for group in index["groups"]) == 130
    assert sum(group["outcome_count"] for group in index["groups"]) == 130
    assert all(group["strategic_review_count"] == 1 for group in index["groups"])


def test_composition_sequence_duplicate_identity_remains_match_wide():
    first = _composition(player_id=0, sequence=12)
    second = _composition(player_id=1, sequence=12)
    second["composition_version"] = 5
    second["context_bridge"]["metadata"]["player_id"] = 1
    second["context_bridge"]["metadata"]["composition_version"] = 5

    index = build_integrated_audit_index(
        [], [], [first, second], match_id="match-a"
    )

    assert index["composition_duplicate_count"] == 1
    assert index["composition_sequence_conflict_count"] == 1
    assert sum(group["composition_snapshot_count"] for group in index["groups"]) == 2

def test_integrated_diagnostic_samples_are_bounded_but_total_counts_are_exact():
    missing = [
        {"sequence": index, "round": None, "player_id": None}
        for index in range(150)
    ]
    index = build_integrated_audit_index([], [], missing, match_id="match-a")

    assert index["composition_envelope_missing_count"] == 150
    assert len(index["composition_envelope_missing"]) == 100



def test_action_evaluator_audit_reports_incremental_context_progress():
    contexts = [
        {"player_id": 0, "round": 3, "player_decision_sequence": 1},
        {"player_id": 0, "round": 3, "player_decision_sequence": 2},
    ]
    progress = []

    audit = build_action_evaluator_decision_audit(
        contexts, [], match_id="match-a", progress_callback=progress.append
    )

    assert progress == [1, 2]
    assert audit["decision_context_count"] == 2
    assert audit["ppo_action_count"] == 0

def test_economic_and_strategic_audits_report_incremental_progress():
    from viewer.integrated_audit import (
        build_economic_controller_decision_audit,
        build_strategic_planner_decision_audit,
    )

    economic_progress = []
    economic = build_economic_controller_decision_audit(
        {"records": [], "decision_context_count": 0, "reconciliation": {}},
        iter([{}, {}]),
        progress_callback=economic_progress.append,
    )
    assert economic["records_with_identity"] == 0
    assert economic_progress == [1, 2]

    strategic_progress = []
    strategic = build_strategic_planner_decision_audit(
        iter([{}, {}]),
        {"records": []},
        progress_callback=strategic_progress.append,
    )
    assert strategic["record_count"] == 2
    assert strategic_progress == [1, 2]

def test_integrated_groups_remain_disk_backed_through_json_publication(tmp_path):
    import json

    from viewer.audit_runtime import AuditCheckpointStore

    index = build_integrated_audit_index(
        [_decision()],
        [{"player": "Jogador 1", "round": 3, "step": 30, "placement": 2}],
        [_composition()],
        match_id="match-a",
    )
    groups = index["groups"]
    assert callable(getattr(groups, "iter_json_items", None))
    assert index["group_count"] == len(groups) == 1

    output = tmp_path / "integrated-index.json"
    AuditCheckpointStore._atomic_write_json(output, index)
    persisted = json.loads(output.read_text(encoding="utf-8"))

    assert persisted["group_count"] == 1
    assert persisted["groups"][0]["player_id"] == 0
    assert persisted["groups"][0]["ppo_action_count"] == 1
    groups.close()

def test_integrated_group_checkpoint_restores_disk_backed_records(tmp_path):
    from viewer.audit_runtime import AuditCheckpointStore
    from viewer.integrated_audit import _DiskBackedAuditGroups

    index = build_integrated_audit_index(
        [_decision(), _decision(action="SELL", round_number=4)],
        [],
        [],
        match_id="match-a",
    )
    source = tmp_path / "session.source"
    source.write_text("same source", encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    store.save_json("integrated", [source], index)

    restored = store.load_json(
        "integrated",
        [source],
        disk_backed_arrays={("groups",): _DiskBackedAuditGroups},
    )
    assert restored is not None
    assert isinstance(restored["groups"], _DiskBackedAuditGroups)

    assert len(restored["groups"]) == index["group_count"] == 2
    assert [
        (group["player_id"], group["round"])
        for group in restored["groups"]
    ] == [(0, 3), (0, 4)]
    assert sum(group["ppo_action_count"] for group in restored["groups"]) == 2
    index["groups"].close()
    restored["groups"].close()

def test_integrated_correlation_resumes_after_completed_decision_stream(tmp_path):
    import gc
    import pytest

    source = tmp_path / "correlation-input.json"
    source.write_text('{"version":1}', encoding="utf-8")
    checkpoint_dir = tmp_path / "correlation-checkpoints"
    decisions = [_decision()]
    compositions = [_composition(sequence=10), _composition(sequence=11, round_number=4)]
    outcomes = [{"player": "Jogador 1", "round": 3, "step": 30, "placement": 2}]

    def interrupted_compositions():
        yield compositions[0]
        raise RuntimeError("interrupted during composition stream")

    with pytest.raises(RuntimeError, match="interrupted during composition stream"):
        build_integrated_audit_index(
            decisions,
            outcomes,
            interrupted_compositions(),
            match_id="match-a",
            checkpoint_dir=checkpoint_dir,
            checkpoint_inputs=[source],
        )
    gc.collect()

    resumed = build_integrated_audit_index(
        decisions,
        outcomes,
        compositions,
        match_id="match-a",
        checkpoint_dir=checkpoint_dir,
        checkpoint_inputs=[source],
    )
    uninterrupted = build_integrated_audit_index(
        decisions,
        outcomes,
        compositions,
        match_id="match-a",
    )

    assert resumed["groups"] == uninterrupted["groups"]
    assert resumed["producer_counts"] == uninterrupted["producer_counts"]
    assert resumed["player_log_duplicate_count"] == uninterrupted["player_log_duplicate_count"]
    assert resumed["composition_duplicate_count"] == uninterrupted["composition_duplicate_count"]
    assert resumed["evaluator_comparison_count"] == uninterrupted["evaluator_comparison_count"]
    resumed["groups"].close()
    uninterrupted["groups"].close()


def test_integrated_checkpoint_closes_sqlite_snapshot_handles_before_publish(tmp_path, monkeypatch):
    import sqlite3

    import viewer.integrated_audit as integrated_module
    from viewer.integrated_audit import _IntegratedCorrelationCheckpoint

    source = tmp_path / "correlation-input.json"
    source.write_text('{"version":1}', encoding="utf-8")
    checkpoint = _IntegratedCorrelationCheckpoint(
        tmp_path / "checkpoints", [source]
    )

    groups = sqlite3.connect(":memory:")
    groups.execute(
        "CREATE TABLE groups (group_key TEXT PRIMARY KEY, player_id INTEGER, "
        "round_number INTEGER, payload TEXT)"
    )
    groups.execute(
        "INSERT INTO groups VALUES ('[42,0,3]', 0, 3, '{\"player_id\":0}')"
    )
    sequences = sqlite3.connect(":memory:")
    sequences.execute(
        "CREATE TABLE global_sequences (match_id TEXT, sequence INTEGER)"
    )
    sequences.execute(
        "CREATE TABLE seen_payloads (namespace TEXT, match_id TEXT, player_id INTEGER, "
        "sequence INTEGER, digest TEXT)"
    )

    real_connect = sqlite3.connect
    opened_destinations = []

    class TrackingConnection(sqlite3.Connection):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.was_closed = False

        def close(self):
            self.was_closed = True
            return super().close()

    def tracked_connect(*args, **kwargs):
        kwargs["factory"] = TrackingConnection
        connection = real_connect(*args, **kwargs)
        opened_destinations.append(connection)
        return connection

    monkeypatch.setattr(integrated_module.sqlite3, "connect", tracked_connect)
    checkpoint.save(
        groups,
        sequences,
        {"match_id": "match-a", "processed_records": 1},
        phase_next="composition",
    )

    assert len(opened_destinations) == 2
    assert all(connection.was_closed for connection in opened_destinations)
    assert checkpoint.manifest_path.is_file()
    assert not list(checkpoint.root.glob(".*.tmp"))

    groups.close()
    sequences.close()



def _exact_evaluator_audit_record(
    *,
    match_id="session-a",
    player_id=0,
    round_number=3,
    player_sequence=7,
    engine_match_id=42,
    decision_sequence=90,
    action_status="matched",
    evaluator_status="available",
    action_name="BUY",
    baseline_action=1,
    contextual_action=1,
):
    return {
        "match_id": match_id,
        "player_id": player_id,
        "round": round_number,
        "player_decision_sequence": player_sequence,
        "engine_match_id": engine_match_id,
        "decision_sequence": decision_sequence,
        "action_match_status": action_status,
        "evaluator_status": evaluator_status,
        "action_name": action_name,
        "baseline_status": "available",
        "baseline": {"recommended_action": baseline_action, "stale": False},
        "contextual": {"recommended_action": contextual_action, "stale": False},
    }


def test_integrated_reconciliation_uses_exact_action_evaluator_decision_identity():
    index = build_integrated_audit_index(
        [_decision(timestamp=None)], [], [], match_id="session-a"
    )
    evaluator_audit = {
        "decision_context_count": 1,
        "ppo_action_count": 1,
        "matched_action_count": 1,
        "identity_mismatch_count": 0,
        "reconciliation": {"matched_context_action": 1},
        "records": [_exact_evaluator_audit_record(contextual_action=3)],
    }

    reconciliation = reconcile_integrated_evaluator_comparisons(index, evaluator_audit)
    comparison = index["recommendation_vs_ppo"]

    assert reconciliation["exact_context_action_matches"] == 1
    assert reconciliation["evaluator_available_on_exact_action"] == 1
    assert comparison["contextual"]["compared"] == 1
    assert comparison["contextual"]["divergences"] == 1
    assert comparison["contextual"]["unavailable"] == 0
    assert comparison["contextual"]["exact_action_matches"] == 1
    assert comparison["composition_snapshot_temporal"]["contextual"]["compared"] == 0
    assert "player_decision_sequence" in comparison["method"]


def test_integrated_reconciliation_never_falls_back_to_same_player_round():
    index = build_integrated_audit_index([], [], [], match_id="session-a")
    evaluator_audit = {
        "decision_context_count": 1,
        "ppo_action_count": 1,
        "matched_action_count": 0,
        "identity_mismatch_count": 0,
        "reconciliation": {"inference_without_action": 1},
        "records": [
            _exact_evaluator_audit_record(
                action_status="action_reference_missing",
                contextual_action=1,
            )
        ],
    }

    reconciliation = reconcile_integrated_evaluator_comparisons(index, evaluator_audit)

    assert reconciliation["exact_context_action_matches"] == 0
    assert index["recommendation_vs_ppo"]["contextual"]["compared"] == 0
    assert index["recommendation_vs_ppo"]["contextual"]["unavailable"] == 1
    assert index["recommendation_vs_ppo"]["contextual"]["unavailable_reasons"] == {
        "action_reference_missing": 1
    }


def test_integrated_reconciliation_rejects_duplicate_exact_decision_identities():
    index = build_integrated_audit_index([], [], [], match_id="session-a")
    duplicate = _exact_evaluator_audit_record()
    evaluator_audit = {
        "decision_context_count": 2,
        "ppo_action_count": 1,
        "matched_action_count": 1,
        "identity_mismatch_count": 0,
        "reconciliation": {},
        "records": [duplicate, dict(duplicate)],
    }

    reconciliation = reconcile_integrated_evaluator_comparisons(index, evaluator_audit)

    assert reconciliation["duplicate_identity_count"] == 1
    assert index["recommendation_vs_ppo"]["baseline"]["compared"] == 0
    assert index["recommendation_vs_ppo"]["baseline"]["unavailable"] == 2
    assert index["recommendation_vs_ppo"]["baseline"]["unavailable_reasons"] == {
        "ambiguous_identity": 2
    }


def test_action_evaluator_identity_scopes_reused_player_sequences_by_engine_episode():
    contexts = []
    actions = []
    for episode_id, decision_sequence in ((41, 1001), (42, 1)):
        contexts.append({
            "match_id": "viewer-session", "engine_match_id": episode_id,
            "episode_id": episode_id, "player_id": 0, "round": 3,
            "player_round": 3, "player_decision_sequence": 1,
            "decision_sequence": decision_sequence,
            "composition_id": "comp-a", "composition_version": 1,
            "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "offline"},
        })
        action = _decision()
        action.update({
            "match_id": "viewer-session", "player_id": 0, "round": 3,
            "player_decision_sequence": 1, "decision_sequence": decision_sequence,
            "engine_match_id": episode_id,
            "composition_id": "comp-a", "composition_version": 1,
            "legal_action_audit": {"action_source": "policy"},
        })
        actions.append(action)

    audit = build_action_evaluator_decision_audit(
        contexts, actions, match_id="viewer-session"
    )

    assert audit["matched_action_count"] == 2
    assert audit["reconciliation"]["inference_without_action"] == 0
    assert audit["reconciliation"]["action_without_context"] == 0
    assert audit["reconciliation"]["native_v2_identity_contexts"] == 2
    assert audit["reconciliation"]["native_v2_identity_actions"] == 2
    assert {record["engine_match_id"] for record in audit["records"]} == {41, 42}
    assert all(record["identity_scope"] == "native-v2" for record in audit["records"])



def test_first_round_move_bench_matches_for_all_players_without_active_composition():
    contexts = []
    actions = []
    for player_id in range(8):
        contexts.append({
            "match_id": "viewer-session", "engine_match_id": 41, "episode_id": 41,
            "player_id": player_id, "round": 1, "player_round": 1,
            "player_decision_sequence": 0, "decision_sequence": 0,
            "composition_id": None, "composition_version": None,
            "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "offline"},
        })
        action = _decision(action="MOVE_BENCH", round_number=1)
        action.update({
            "match_id": "viewer-session", "player_id": player_id, "round": 1,
            "player_decision_sequence": 0, "decision_sequence": 0,
            "engine_match_id": 41, "composition_id": None, "composition_version": None,
            "legal_action_audit": {"action_source": "policy"},
        })
        actions.append(action)

    audit = build_action_evaluator_decision_audit(
        contexts, actions, match_id="viewer-session"
    )

    assert audit["matched_action_count"] == 8
    assert audit["native_v2_matched_action_count"] == 8
    assert audit["reconciliation"]["action_context_identity_unavailable"] == 0
    assert audit["reconciliation"]["composition_identity_unavailable"] == 8
    assert audit["reconciliation"]["composition_identity_mismatch"] == 0
    assert audit["reconciliation"]["inference_without_action"] == 0


def test_action_evaluator_keeps_decision_pair_exact_but_reports_composition_metadata_mismatch():
    context = {
        "match_id": "viewer-session", "engine_match_id": 41, "episode_id": 41,
        "player_id": 0, "round": 1, "player_round": 1,
        "player_decision_sequence": 1, "decision_sequence": 10,
        "composition_id": "comp-before", "composition_version": 1,
        "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "offline"},
    }
    action = _decision()
    action.update({
        "match_id": "viewer-session", "player_id": 0, "round": 1,
        "player_decision_sequence": 1, "decision_sequence": 10,
        "engine_match_id": 41, "composition_id": "comp-after", "composition_version": 2,
        "legal_action_audit": {"action_source": "policy"},
    })

    audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="viewer-session"
    )

    assert audit["matched_action_count"] == 1
    assert audit["reconciliation"]["action_context_identity_mismatch"] == 0
    assert audit["reconciliation"]["composition_identity_mismatch"] == 1


def test_legacy_action_identity_can_pair_without_native_engine_fields():
    context = {
        "match_id": "viewer-session", "player_id": 0, "round": 2,
        "player_round": 2, "player_decision_sequence": 3,
        "composition_id": None, "composition_version": None,
        "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "offline"},
    }
    action = _decision()
    action.update({
        "match_id": "viewer-session", "player_id": 0, "round": 2,
        "player_decision_sequence": 3,
        "legal_action_audit": {"action_source": "policy"},
    })

    audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="viewer-session"
    )

    assert audit["matched_action_count"] == 1
    assert audit["native_v2_matched_action_count"] == 0
    assert audit["legacy_matched_action_count"] == 1
    assert audit["reconciliation"]["action_context_identity_unavailable"] == 0



def test_action_evaluator_partial_native_identity_never_falls_back_to_legacy_key():
    context = {
        "match_id": "viewer-session", "engine_match_id": 41,
        "player_id": 0, "round": 3, "player_round": 3,
        "player_decision_sequence": 1,
        "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "offline"},
    }
    action = _decision()
    action.update({
        "match_id": "viewer-session", "player_id": 0, "round": 3,
        "player_decision_sequence": 1,
        "legal_action_audit": {"action_source": "policy"},
    })

    audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="viewer-session"
    )

    assert audit["matched_action_count"] == 0
    assert audit["reconciliation"]["context_identity_unavailable"] == 1
    assert audit["reconciliation"]["partial_native_identity_contexts"] == 1
    assert audit["reconciliation"]["action_without_context"] == 1
    assert audit["action_without_context_reason_counts"] == {
        "counterpart_identity_incomplete": 1
    }


def test_action_evaluator_classifies_episode_mismatch_without_cross_joining():
    context = {
        "match_id": "viewer-session", "engine_match_id": 41,
        "player_id": 0, "round": 3, "player_round": 3,
        "player_decision_sequence": 8, "decision_sequence": 100,
        "composition_id": "comp-a", "composition_version": 1,
        "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "offline"},
    }
    action = _decision()
    action.update({
        "match_id": "viewer-session", "player_id": 0, "round": 3,
        "player_decision_sequence": 8, "decision_sequence": 100,
        "engine_match_id": 42,
        "composition_id": "comp-a", "composition_version": 1,
        "legal_action_audit": {"action_source": "policy"},
    })

    audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="viewer-session"
    )

    assert audit["matched_action_count"] == 0
    assert audit["reconciliation"]["inference_without_action"] == 1
    assert audit["reconciliation"]["action_without_context"] == 1
    assert audit["inference_without_action_reason_counts"] == {
        "engine_episode_mismatch": 1
    }
    assert audit["action_without_context_reason_counts"] == {
        "engine_episode_mismatch": 1
    }
    assert audit["records"][0]["action_match_status"] == "unavailable"


def test_action_evaluator_classifies_global_sequence_mismatch_without_joining():
    context = {
        "match_id": "viewer-session", "engine_match_id": 41,
        "player_id": 0, "round": 3, "player_round": 3,
        "player_decision_sequence": 8, "decision_sequence": 100,
        "composition_id": "comp-a", "composition_version": 1,
        "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "offline"},
    }
    action = _decision()
    action.update({
        "match_id": "viewer-session", "player_id": 0, "round": 3,
        "player_decision_sequence": 8, "decision_sequence": 101,
        "engine_match_id": 41,
        "composition_id": "comp-a", "composition_version": 1,
        "legal_action_audit": {"action_source": "policy"},
    })

    audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="viewer-session"
    )

    assert audit["matched_action_count"] == 0
    assert audit["inference_without_action_reason_counts"] == {
        "decision_sequence_mismatch": 1
    }
    assert audit["action_without_context_reason_counts"] == {
        "decision_sequence_mismatch": 1
    }


def test_action_evaluator_rejects_engine_instance_mismatch_when_both_records_have_it():
    context = {
        "match_id": "viewer-session", "engine_match_id": 41,
        "engine_instance_id": "engine-a",
        "player_id": 0, "round": 3, "player_round": 3,
        "player_decision_sequence": 8, "decision_sequence": 100,
        "composition_id": "comp-a", "composition_version": 1,
        "shadow_evaluator_at_decision": {"status": "unavailable", "reason": "offline"},
    }
    action = _decision()
    action.update({
        "match_id": "viewer-session", "player_id": 0, "round": 3,
        "player_decision_sequence": 8, "decision_sequence": 100,
        "engine_match_id": 41, "engine_instance_id": "engine-b",
        "composition_id": "comp-a", "composition_version": 1,
        "legal_action_audit": {"action_source": "policy"},
    })

    audit = build_action_evaluator_decision_audit(
        [context], [action], match_id="viewer-session"
    )

    assert audit["matched_action_count"] == 0
    assert audit["reconciliation"]["action_context_identity_mismatch"] == 1
    assert audit["records"][0]["action_match_status"] == "identity_mismatch"


def test_integrated_evaluator_reconciliation_does_not_count_legacy_identity_as_exact():
    index = {"recommendation_vs_ppo": {}}
    legacy_record = {
        "identity_scope": "legacy-v1",
        "match_id": "viewer-session", "player_id": 0, "round": 3,
        "player_decision_sequence": 5,
        "action_match_status": "matched", "evaluator_status": "available",
        "action_name": "BUY",
        "baseline": {"recommended_action": "BUY"},
        "contextual": {"recommended_action": "BUY"},
    }
    evaluator_audit = {
        "records": [legacy_record], "decision_context_count": 1,
        "ppo_action_count": 1, "matched_action_count": 1,
        "native_v2_matched_action_count": 0,
    }

    reconciliation = reconcile_integrated_evaluator_comparisons(index, evaluator_audit)

    assert reconciliation["exact_context_action_matches"] == 0
    assert reconciliation["legacy_identity_count"] == 1
    assert index["recommendation_vs_ppo"]["baseline"]["compared"] == 0
    assert index["recommendation_vs_ppo"]["baseline"]["unavailable_reasons"] == {
        "legacy_identity_unverified": 1
    }



def test_integrated_audit_counts_reward_ledger_families_and_ppo_intent_streams_from_source_payload():
    decision = _decision()
    decision["source_payload"] = {
        "reward_components": {
            "action": 0.01,
            "combat": 0.02,
            "placement": 0.0,
            "economic_contextual": 0.003,
            "strategic_coherence": 0.002,
            "opportunity_cost": 0.001,
            "board_quality_shadow": -0.001,
            "item_assignment": 0.004,
            "action_efficiency": -0.002,
        },
        "reward_audit": {
            "contract_id": "tft.ppo.reward-audit.v5",
            "player_reward": {
                "player_id": 0,
                "economic_contextual_reward": {"total": 0.003},
                "strategic_coherence_reward": {"total": 0.002},
                "opportunity_cost_reward": {"total": 0.001},
                "board_quality_shadow": {"reward": -0.001},
                "action_decision": {"event": {
                    "item_assignment_reward": 0.004,
                    "action_efficiency_reward": -0.002,
                }},
            },
        },
        "unit_intent_diagnostics": {"labels": ["ECON", "STABILIZE"]},
        "unit_intent_comparison": {"compared_units": 2, "agreement": 0.5},
    }

    index = build_integrated_audit_index([decision], [], [], match_id="match-a")

    assert index["source_presence"]["reward_audit_ledger"] is True
    assert index["source_presence"]["reward_economic_contextual"] is True
    assert index["source_presence"]["reward_strategic_coherence"] is True
    assert index["source_presence"]["reward_opportunity_cost"] is True
    assert index["source_presence"]["reward_board_quality_shadow"] is True
    assert index["source_presence"]["reward_item_assignment"] is True
    assert index["source_presence"]["reward_action_efficiency"] is True
    assert index["source_presence"]["ppo_unit_intent_diagnostics"] is True
    assert index["source_presence"]["ppo_unit_intent_comparison"] is True
    assert index["producer_counts"]["reward_component:economic_contextual"] == 1
    assert index["producer_counts"]["reward_family:strategic_coherence_reward"] == 1

def test_integrated_index_rebuilds_comparison_when_resuming_finalize_checkpoint(tmp_path):
    checkpoint_dir = tmp_path / "integrated-checkpoint"
    decisions = [_decision()]
    compositions = [_composition()]

    initial = build_integrated_audit_index(
        decisions, [], compositions, match_id="match-a",
        checkpoint_dir=checkpoint_dir, checkpoint_inputs=[],
    )
    resumed = build_integrated_audit_index(
        [], [], [], match_id="match-a",
        checkpoint_dir=checkpoint_dir, checkpoint_inputs=[],
    )

    assert resumed["recommendation_vs_ppo"] == initial["recommendation_vs_ppo"]
    assert resumed["recommendation_vs_ppo"]["baseline"]["matches"] == 1
    assert resumed["recommendation_vs_ppo"]["contextual"]["divergences"] == 1


def test_integrated_audit_projects_native_identity_strategy_and_phase_from_ppo_diagnostics():
    event = {
        "player_id": 3,
        "round": 2,
        "action_name": "MOVE_BENCH",
        "source_payload": {
            "policy_diagnostics": {
                "engine_instance_id": "engine-x",
                "episode_id": 77,
                "engine_match_id": 77,
                "decision_sequence": 101,
                "player_decision_sequence": 12,
                "strategy_decision": {
                    "previous_strategy": "PRESERVE_WIN_STREAK",
                    "sampled_strategy": None,
                    "active_strategy": "ACCUMULATE_RESOURCES",
                    "boundary_reason": "strategy_persisted_without_new_boundary",
                    "transition": False,
                },
            },
            "decision_context": {
                "stage": 2,
                "round": 2,
                "strategy": "legacy-composition-label",
                "strategy_reason": "legacy-only-reason",
            },
            # Evaluator and shadow outputs are diagnostic-only and must not
            # replace the strategy selected and retained by the PPO.
            "evaluator": {"recommended_strategy": "EMERGENCY_INVESTMENT"},
        },
    }

    identity = _event_native_identity_fields(event)
    assert identity == {
        "player_id": 3,
        "round": 2,
        "player_decision_sequence": 12,
        "engine_match_id": 77,
        "episode_id": 77,
        "decision_sequence": 101,
        "engine_instance_id": "engine-x",
        "stage": 2,
    }
    assert _action_decision_identity_key(
        "match-a", identity["player_id"], identity["round"],
        identity["player_decision_sequence"], identity["engine_match_id"],
        identity["decision_sequence"], identity["engine_instance_id"],
    ) == ("native-v2", "match-a", "77", 3, 2, 12, 101)

    projected = _event_ppo_strategy_phase(event)
    assert projected["strategy"] == "ACCUMULATE_RESOURCES"
    assert projected["strategy_reason"] == "strategy_persisted_without_new_boundary"
    assert projected["strategy_source"] == "ppo_strategy_decision.active_strategy"
    assert projected["stage"] == 2
    assert projected["phase"] == 2
    assert projected["round"] == 2
    assert projected["ppo_strategy_decision"]["transition"] is False


def test_integrated_audit_does_not_invent_missing_native_identity():
    event = {
        "player_id": 0,
        "round": 1,
        "source_payload": {
            "policy_diagnostics": {
                "engine_match_id": 55,
                "player_decision_sequence": 1,
                # Missing decision_sequence is intentionally incomplete.
            },
        },
    }
    identity = _event_native_identity_fields(event)
    assert identity["engine_match_id"] == 55
    assert identity["decision_sequence"] is None
    assert _action_decision_identity_key(
        "match-a", identity["player_id"], identity["round"],
        identity["player_decision_sequence"], identity["engine_match_id"],
        identity["decision_sequence"], identity["engine_instance_id"],
    ) is None
    assert _action_decision_identity_key(
        "match-a", 0, 1, 1, None, None, "engine-only",
    ) is None

def test_integrated_index_persists_native_decision_identity_and_ppo_phase():
    event = _decision()
    event["player_id"] = 3
    event["source_payload"] = {
        "policy_diagnostics": {
            "engine_instance_id": "engine-x",
            "episode_id": 77,
            "engine_match_id": 77,
            "decision_sequence": 101,
            "player_decision_sequence": 12,
            "strategy_decision": {
                "active_strategy": "ACCUMULATE_RESOURCES",
                "boundary_reason": "strategy_persisted_without_new_boundary",
                "transition": False,
            },
        },
        "decision_context": {"stage": 2, "round": 2},
        "evaluator": {"recommended_strategy": "EMERGENCY_INVESTMENT"},
    }

    index = build_integrated_audit_index([event], [], [], match_id="match-a")
    projected = index["groups"][0]["ppo_actions"][0]

    assert projected["decision_identity"]["schema_id"] == "tft.viewer.decision-identity"
    assert projected["decision_identity"]["schema_version"] == 1
    assert projected["decision_identity"]["namespace"] == "native-v2"
    assert projected["decision_identity"]["status"] == "available"
    assert projected["decision_identity"]["engine_instance_id"] == "engine-x"
    assert projected["decision_identity"]["episode_id"] == 77
    assert projected["decision_id"] is not None
    assert projected["player_decision_sequence"] == 12
    assert projected["decision_sequence"] == 101
    assert projected["engine_match_id"] == 77
    assert projected["episode_id"] == 77
    assert projected["engine_instance_id"] == "engine-x"
    assert projected["stage"] == 2
    assert projected["phase"] == 2
    assert projected["strategy"] == "ACCUMULATE_RESOURCES"
    assert projected["strategy_reason"] == "strategy_persisted_without_new_boundary"
    assert projected["ppo_strategy_decision"]["transition"] is False


def test_integrated_index_does_not_create_decision_id_for_partial_native_identity():
    event = _decision()
    event["player_id"] = 0
    event["source_payload"] = {
        "policy_diagnostics": {
            "engine_match_id": 55,
            "player_decision_sequence": 1,
        },
    }

    index = build_integrated_audit_index([event], [], [], match_id="match-a")
    projected = index["groups"][0]["ppo_actions"][0]

    assert projected["decision_identity"]["status"] == "identity_unavailable"
    assert projected["decision_identity"]["namespace"] == "unavailable"
    assert projected["decision_identity"]["key"] is None
    assert projected["decision_id"] is None




def test_nearest_snapshot_index_matches_stable_linear_nearest_lookup():
    records = [
        (100, 0, {"id": "first"}),
        (200, 1, {"id": "second"}),
        (200, 2, {"id": "same-time-later"}),
        (400, 3, {"id": "last"}),
    ]
    # Exact and between timestamps; equal-distance ties keep original order.
    for target in (50, 100, 150, 199, 200, 300, 500):
        indexed = _nearest_timestamp_record(records, target)
        expected = min(records, key=lambda item: (abs(item[0] - target), item[1]))
        assert indexed == expected


def test_nearest_snapshot_index_handles_empty_and_duplicate_timestamp_buckets():
    assert _nearest_timestamp_record([], 10) is None
    records = [
        (5, 3, {"id": "later-source"}),
        (5, 1, {"id": "earlier-source"}),
        (5, 2, {"id": "middle-source"}),
    ]
    records.sort(key=lambda item: (item[0], item[1]))
    assert _nearest_timestamp_record(records, 5)[2]["id"] == "earlier-source"
