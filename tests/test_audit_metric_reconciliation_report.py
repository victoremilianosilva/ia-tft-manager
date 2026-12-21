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
        evaluator_decisions={
            "decision_context_count": 536,
            "ppo_action_count": 536,
            "matched_action_count": 526,
            "identity_mismatch_count": 4,
            "reconciliation": {"matched": 526, "unmatched": 10},
        },
        contextual_evaluator={
            "evaluator_status_counts": {"available": 314, "stale": 212, "missing": 10},
            "stale_evaluator_context_count": 212,
            "alignment_reason_counts": {"evaluator_snapshot_unavailable_or_stale": 222},
        },
    )

    assert audit["decision_matching"]["unmatched_action_count"] == 10
    assert audit["evaluator_availability"]["stale_context_count"] == 212
    assert audit["evaluator_availability"]["contextual_status_counts"]["stale"] == 212
