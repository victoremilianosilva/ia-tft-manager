from viewer.audit_metric_reconciliation import build_metric_reconciliation, format_metric_reconciliation


def test_sequence_gaps_keep_distinct_counter_scopes():
    audit = build_metric_reconciliation(
        decision_context={"player_sequence_gap_count": 51},
        integrated={"sequence_gap_count": 0},
        session_events={"sequence_gap_count": 2},
    )

    assert audit["sequence_reconciliation_status"] == "distinct_scopes_not_expected_to_match"
    assert [item["count"] for item in audit["sequence_scopes"]] == [51, 0, 2]
    markdown = format_metric_reconciliation(audit)
    assert "não devem ser somados" in markdown
    assert "player_decision_sequence" in markdown


def test_unmatched_actions_and_stale_contexts_are_explicit():
    audit = build_metric_reconciliation(
        decision_context={"record_count": 540},
        evaluator_decisions={
            "decision_context_count": 536,
            "ppo_action_count": 536,
            "matched_action_count": 526,
            "native_v2_matched_action_count": 520,
            "legacy_matched_action_count": 6,
            "identity_mismatch_count": 4,
            "evaluator_status_counts": {"available": 314, "stale": 212},
            "evaluator_reason_counts": {"stale_snapshot": 212},
            "reconciliation": {"matched": 526, "unmatched": 10, "context_identity_unavailable": 3},
            "inference_without_action_reason_counts": {"action_not_emitted": 3},
            "action_without_context_reason_counts": {"context_missing": 10},
        },
        contextual_evaluator={
            "evaluator_status_counts": {"available": 314, "stale": 212, "missing": 10},
            "stale_evaluator_context_count": 212,
            "alignment_reason_counts": {"evaluator_snapshot_unavailable_or_stale": 222},
        },
    )

    assert audit["decision_matching"]["unmatched_action_count"] == 10
    assert audit["decision_matching"]["context_stream_minus_policy_context_delta"] == 4
    assert audit["decision_matching"]["native_v2_matched_action_count"] == 520
    assert audit["decision_matching"]["legacy_matched_action_count"] == 6
    assert audit["decision_matching"]["reconciliation_categories"]["context_identity_unavailable"] == 3
    assert audit["evaluator_availability"]["stale_context_count"] == 212
    assert audit["evaluator_availability"]["contextual_status_counts"]["stale"] == 212
    assert audit["evaluator_availability"]["source_status_counts"]["stale"] == 212
    assert audit["evaluator_availability"]["source_reason_counts"]["stale_snapshot"] == 212


def test_reconciliation_does_not_hide_more_matches_than_actions():
    audit = build_metric_reconciliation(
        evaluator_decisions={
            "ppo_action_count": 5,
            "matched_action_count": 7,
        }
    )

    assert audit["decision_matching"]["action_minus_matched_delta"] == -2
    assert audit["decision_matching"]["unmatched_action_count"] == 0
    assert audit["decision_matching"]["overmatched_action_count"] == 2



def test_missing_reconciliation_evidence_remains_unknown_not_zero():
    audit = build_metric_reconciliation(
        evaluator_decisions={"ppo_action_count": 4, "matched_action_count": 2},
        contextual_evaluator={},
    )

    assert audit["evaluator_availability"]["stale_context_count"] is None
    assert audit["decision_matching"]["forced_or_fallback_action_count"] is None
    assert audit["decision_matching"]["action_source_unavailable_count"] is None


def test_boolean_values_are_not_accepted_as_numeric_metrics():
    audit = build_metric_reconciliation(
        decision_context={"player_sequence_gap_count": True},
    )

    assert audit["sequence_scopes"][0]["count"] is None



def test_missing_stale_count_is_rendered_as_unavailable_not_none_or_zero():
    markdown = format_metric_reconciliation(
        build_metric_reconciliation(contextual_evaluator={})
    )

    assert "Contextos stale explicitamente identificados: indisponível." in markdown
    assert "Contextos stale explicitamente identificados: None." not in markdown
