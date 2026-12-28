import json

from viewer.partitioned_artifacts import finalize_partitioned_raw_jsonl

from viewer.composition_diagnostics import (
    audit_diagnostic_records, format_composition_vs_ppo, format_diagnostic_audit, load_diagnostic_jsonl,
    ReplayableDiagnosticRecords,
)


def _record(sequence=1, round_number=3, stale=False, version=2, player_id=0, player_sequence=None):
    return {
        "schema_version": 1, "sequence": sequence, "player_id": player_id,
        "player_sequence": sequence if player_sequence is None else player_sequence,
        "round": round_number,
        "composition_id": "comp-a", "composition_version": version, "stale": stale,
        "stale_reason": "version mismatch" if stale else "",
        "diagnostics": {
            "composition_decision": {"decision": "KEEP"},
            "unit_intentions": [{"intent": "KEEP"}, {"intent": "SEEK"}],
            "action_recommendation": {
                "recommended_action": 1,
                "candidates": [
                    {"disposition": "accepted", "selected": True},
                    {"disposition": "rejected", "selected": False},
                ],
            },
            "evidence": {
                "economy": {"metadata": {"quality": 2}},
                "board": {"metadata": {"quality": 3}},
                "items": {"metadata": {"quality": 0}},
            },
            "published_transition": None,
            "recommendation_to_later_outcome": {
                "recommendation_round": 3, "outcome_round": 6,
                "composition_version": 2, "interpretation": "correlation_only_not_causation",
            },
        },
    }


def test_load_jsonl_reports_invalid_lines_and_keeps_valid_records(tmp_path):
    path = tmp_path / "composition.jsonl"
    path.write_text(json.dumps(_record()) + "\nnot-json\n", encoding="utf-8")
    records, errors = load_diagnostic_jsonl(path)
    assert len(records) == 1
    assert len(errors) == 1
    assert "Linha 2" in errors[0]


def test_audit_counts_stale_intentions_candidates_evidence_and_correlations():
    records = [_record(), _record(2, 4, stale=True)]
    report = audit_diagnostic_records(records)
    assert report["record_count"] == 2
    assert report["stale_count"] == 1
    assert report["intent_counts"]["KEEP"] == 2
    assert report["intent_counts"]["SEEK"] == 2
    assert report["candidate_counts"]["accepted"] == 2
    assert report["candidate_counts"]["rejected"] == 2
    assert report["candidate_counts"]["selected"] == 2
    assert report["correlation_count"] == 2


def test_audit_detects_duplicate_and_out_of_order_sequences_and_version_regression():
    records = [_record(3, version=3), _record(3, version=2), _record(2, version=1)]
    report = audit_diagnostic_records(records)
    assert report["duplicate_sequences"] == [(0, 3)]
    assert report["out_of_order_sequences"] == 1
    assert report["version_regressions"] == 2



def test_interleaved_global_sequences_are_validated_in_per_player_namespaces():
    records = [
        _record(sequence=1, player_id=0, player_sequence=1),
        _record(sequence=2, player_id=1, player_sequence=1),
        _record(sequence=3, player_id=0, player_sequence=2),
        _record(sequence=4, player_id=1, player_sequence=2),
    ]

    report = audit_diagnostic_records(records)

    assert report["sequence_validation_scope"] == "per_player"
    assert report["duplicate_sequences"] == []
    assert report["out_of_order_sequences"] == 0
    assert report["global_duplicate_sequences"] == []
    assert report["global_out_of_order_sequences"] == 0


def test_report_labels_confidence_and_outcome_as_non_probabilistic_and_correlational():
    report = audit_diagnostic_records([_record()])
    rendered = format_diagnostic_audit([_record()], report)
    assert "não uma probabilidade" in rendered
    assert "não prova de causalidade" in rendered


def test_loader_recovers_legacy_literal_backslash_n_separators(tmp_path):
    path = tmp_path / "composition_diagnostics.jsonl"
    path.write_text(json.dumps(_record(1)) + r"\n" + json.dumps(_record(2)), encoding="utf-8")

    records, errors = load_diagnostic_jsonl(path)

    assert len(records) == 2
    assert errors == []


def test_audit_deduplicates_repeated_snapshots_into_strategic_reviews_and_unit_intents():
    first = _record(1, round_number=5, version=3)
    repeated = _record(2, round_number=5, version=3)
    for record in (first, repeated):
        record["player_id"] = 2
        record["diagnostics"]["unit_intentions"] = [{
            "champion_id": 44,
            "intent": "KEEP",
            "relation": "ACTIVE_CORE",
            "priority": 8,
            "confidence_not_probability": 0.75,
            "target_star": 2,
            "reasons": [{"code": 1, "message": "Core da composição ativa."}],
        }]

    repeated["diagnostics"]["unit_intentions"][0]["priority"] = 9
    repeated["diagnostics"]["unit_intentions"][0]["confidence_not_probability"] = 0.8
    report = audit_diagnostic_records([first, repeated])

    assert report["record_count"] == 2
    assert report["unique_review_count"] == 1
    assert report["reviews"][0]["observations"] == 2
    assert report["intent_counts"]["KEEP"] == 2
    assert report["observed_intent_counts"]["KEEP"] == 2
    assert report["unique_intent_count"] == 2
    assert {item["sequence"] for item in report["unique_intents"]} == {1, 2}
    assert all(item["observations"] == 1 for item in report["unique_intents"])
    assert {item["priority"] for item in report["unique_intents"]} == {8, 9}
    assert {item["confidence_not_probability"] for item in report["unique_intents"]} == {0.75, 0.8}


def test_composition_audit_reports_unique_unit_intentions_and_real_line_breaks():
    record = _record()
    record["player_id"] = 0
    record["diagnostics"]["unit_intentions"] = [{
        "champion_id": 10, "intent": "SEEK", "relation": "MISSING_TARGET",
        "priority": 4, "confidence_not_probability": 0.4,
        "reasons": [{"code": 2, "message": "Unidade alvo ainda não possuída."}],
    }]
    report = audit_diagnostic_records([record])
    rendered = format_diagnostic_audit([record], report)

    assert "Revisões estratégicas únicas" in rendered
    assert "| SEEK | 1 | 1 |" in rendered
    assert "Jogador 1" in rendered
    assert "Unidade alvo ainda não possuída." in rendered
    assert "\n" in rendered
    assert "\\n" not in rendered


def test_composition_vs_ppo_falls_back_to_text_log_action_counts():
    rendered = format_composition_vs_ppo(
        [],
        [],
        {"Jogador 1": {"action_counts": {"BUY": 3, "PASS": 2}}},
    )

    assert "**5** (reconstrução dos logs textuais)" in rendered
    assert "BUY: 3" in rendered
    assert "PASS: 2" in rendered


def test_composition_loader_reads_lossless_partitioned_session_sidecar(tmp_path):
    path = tmp_path / "composition_diagnostics.jsonl"
    expected = [_record(sequence=1), _record(sequence=2)]
    original = "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in expected)
    path.write_text(original, encoding="utf-8")
    manifest = finalize_partitioned_raw_jsonl(path, max_bytes=1024, max_records=1)

    records, errors = load_diagnostic_jsonl(path)

    assert manifest is not None and len(manifest["parts"]) == 2
    assert records == expected
    assert errors == []



def test_composition_audit_consumes_replayable_stream_without_source_list(tmp_path):
    source = tmp_path / "composition_diagnostics.jsonl"
    source.write_text(
        "".join(json.dumps(_record(sequence=index)) + "\n" for index in range(1, 301)),
        encoding="utf-8",
    )
    records = ReplayableDiagnosticRecords(source)
    report = audit_diagnostic_records(records, records.errors)

    assert report["record_count"] == 300
    assert report["unique_review_count"] == 1
    assert report["observed_intent_counts"]
    assert len(list(records)) == 300


def test_legacy_no_active_composition_is_not_counted_as_stale():
    from viewer.composition_diagnostics import audit_diagnostic_records

    report = audit_diagnostic_records([{
        "schema_version": 2,
        "player_id": 0,
        "round": 1,
        "stale": True,
        "stale_reason": "no active composition",
        "diagnostics": {},
    }])
    assert report["stale_count"] == 0
    assert report["availability_status_counts"]["not_evaluated"] == 1
    assert report["availability_reason_counts"]["no_active_composition"] == 1
    assert report["schema_version_counts"]["2"] == 1
