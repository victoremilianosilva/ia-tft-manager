import json
from pathlib import Path

from viewer.coverage_audit import (
    build_artifact_coverage_audit,
    build_sqlite_session_coverage_audit,
    format_artifact_coverage_markdown,
)


def _root_manifest(root: Path, artifacts):
    (root / "viewer_artifacts.manifest.json").write_text(
        json.dumps({
            "schema_version": 1,
            "format": "viewer_session_artifacts",
            "artifact_count": len(artifacts),
            "artifacts": artifacts,
        }),
        encoding="utf-8",
    )


def test_profiles_nested_fields_types_nulls_and_candidate_destinations(tmp_path):
    (tmp_path / "metadata.json").write_text(
        json.dumps({"match_id": "m1", "termination_status": None}),
        encoding="utf-8",
    )
    _root_manifest(tmp_path, [
        {"name": "metadata.json", "format": "json", "complete": True, "parts": []},
        {"name": "viewer_artifacts.manifest.json", "format": "json", "complete": True, "parts": []},
    ])

    audit = build_artifact_coverage_audit(tmp_path)
    metadata = audit["artifacts"]["metadata.json"]

    assert metadata["parse_status"] == "parsed"
    assert metadata["record_count"] == 1
    assert metadata["fields"]["$.match_id"]["types"] == {"string": 1}
    assert metadata["fields"]["$.termination_status"]["null_count"] == 1
    assert metadata["fields"]["$.match_id"]["analysis_destination"]
    assert metadata["field_level_analysis_proven"] is False
    assert metadata["fields"]["$.match_id"]["field_level_analysis_proven"] is False


def test_reports_unindexed_files_and_missing_declared_artifacts(tmp_path):
    (tmp_path / "metadata.json").write_text('{"match_id":"m1"}', encoding="utf-8")
    (tmp_path / "unexpected.json").write_text('{"new_field":1}', encoding="utf-8")
    _root_manifest(tmp_path, [
        {"name": "metadata.json", "format": "json", "complete": True, "parts": []},
        {"name": "missing.json", "format": "json", "complete": True, "parts": []},
        {"name": "viewer_artifacts.manifest.json", "format": "json", "complete": True, "parts": []},
    ])

    audit = build_artifact_coverage_audit(tmp_path)

    assert "unexpected.json" in audit["undeclared_files"]
    assert "missing.json" in audit["missing_declared_artifacts"]
    assert audit["complete"] is False


def test_corrupt_json_is_reported_and_never_marked_complete(tmp_path):
    (tmp_path / "metadata.json").write_text('{"broken":', encoding="utf-8")
    _root_manifest(tmp_path, [
        {"name": "metadata.json", "format": "json", "complete": True, "parts": []},
        {"name": "viewer_artifacts.manifest.json", "format": "json", "complete": True, "parts": []},
    ])

    audit = build_artifact_coverage_audit(tmp_path)

    assert "metadata.json" in audit["parse_failures"]
    assert audit["complete"] is False


def test_markdown_explains_difference_between_mapping_and_proven_consumption(tmp_path):
    (tmp_path / "metadata.json").write_text('{"match_id":"m1"}', encoding="utf-8")
    _root_manifest(tmp_path, [
        {"name": "metadata.json", "format": "json", "complete": True, "parts": []},
        {"name": "viewer_artifacts.manifest.json", "format": "json", "complete": True, "parts": []},
    ])

    markdown = format_artifact_coverage_markdown(build_artifact_coverage_audit(tmp_path))

    assert "field_level_analysis_proven" in markdown
    assert "não prova" in markdown or "não afirma" in markdown


def test_profiles_partitioned_jsonl_stream_without_requiring_base_pointer(tmp_path):
    (tmp_path / "decision_context.part-000001.jsonl").write_text(
        '{"player_id":0,"observation":{"gold":12}}\n'
        '{"player_id":1,"observation":{"gold":null}}\n',
        encoding="utf-8",
    )
    (tmp_path / "decision_context.manifest.json").write_text(
        json.dumps({
            "format": "partitioned_jsonl",
            "parts": [{"path": "decision_context.part-000001.jsonl"}],
        }),
        encoding="utf-8",
    )
    (tmp_path / "decision_context.jsonl").write_text("", encoding="utf-8")
    (tmp_path / "metadata.json").write_text('{"match_id":"m1"}', encoding="utf-8")
    _root_manifest(tmp_path, [
        {"name": "metadata.json", "format": "json", "complete": True, "parts": []},
        {"name": "decision_context.jsonl", "format": "jsonl", "complete": True, "parts": []},
        {"name": "viewer_artifacts.manifest.json", "format": "json", "complete": True, "parts": []},
    ])

    audit = build_artifact_coverage_audit(tmp_path)
    context = audit["artifacts"]["decision_context.jsonl"]

    assert context["record_count"] == 2
    assert context["fields"]["$.observation.gold"]["types"] == {"integer": 1, "null": 1}
    assert context["fields"]["$.observation.gold"]["null_count"] == 1



def test_stream_record_count_mismatch_is_reported_as_incomplete(tmp_path):
    (tmp_path / "decision_context.part-000001.jsonl").write_text(
        '{"player_id":0,"action":"HOLD"}\n'
        '{"player_id":1,"action":"BUY"}\n',
        encoding="utf-8",
    )
    (tmp_path / "decision_context.manifest.json").write_text(
        json.dumps({
            "format": "partitioned_jsonl",
            "record_count": 3,
            "parts": [{"path": "decision_context.part-000001.jsonl"}],
        }),
        encoding="utf-8",
    )
    (tmp_path / "decision_context.jsonl").write_text("", encoding="utf-8")
    (tmp_path / "metadata.json").write_text('{"match_id":"m1"}', encoding="utf-8")
    _root_manifest(tmp_path, [
        {"name": "metadata.json", "format": "json", "complete": True, "parts": []},
        {"name": "decision_context.jsonl", "manifest": "decision_context.manifest.json",
         "format": "jsonl", "complete": True, "parts": []},
        {"name": "viewer_artifacts.manifest.json", "format": "json", "complete": True, "parts": []},
    ])

    audit = build_artifact_coverage_audit(tmp_path)

    assert audit["record_count_mismatches"] == [{
        "artifact": "decision_context.jsonl", "expected": 3, "observed": 2,
    }]
    assert audit["complete"] is False



def test_unreferenced_partition_file_is_reported_as_orphan(tmp_path):
    (tmp_path / "metadata.json").write_text('{"match_id":"m1"}', encoding="utf-8")
    (tmp_path / "player_1_log.abc.part-000001.jsonl").write_text(
        '{"record_type":"entry"}\\n', encoding="utf-8"
    )
    _root_manifest(tmp_path, [
        {"name": "metadata.json", "format": "json", "complete": True, "parts": []},
        {"name": "viewer_artifacts.manifest.json", "format": "json", "complete": True, "parts": []},
    ])

    audit = build_artifact_coverage_audit(tmp_path)

    assert audit["orphaned_part_files"] == ["player_1_log.abc.part-000001.jsonl"]
    assert audit["complete"] is False

def test_coverage_audit_reports_incremental_artifact_progress(tmp_path):
    (tmp_path / "metadata.json").write_text('{"match_id":"m1"}', encoding="utf-8")
    _root_manifest(tmp_path, [
        {"name": "metadata.json", "format": "json", "complete": True, "parts": []},
        {"name": "viewer_artifacts.manifest.json", "format": "json", "complete": True, "parts": []},
    ])
    progress = []

    audit = build_artifact_coverage_audit(tmp_path, progress_callback=progress.append)

    assert audit["summary"]["logical_json_artifact_count"] == 1
    assert progress == [1, 2, 3]


def test_sqlite_coverage_can_reuse_prior_integrity_verification(tmp_path, monkeypatch):
    from viewer import sqlite_audit_reader
    from viewer.sqlite_store import ViewerSQLiteStore

    database = tmp_path / "viewer_session.sqlite3"
    store = ViewerSQLiteStore(database, match_id="coverage-match")
    store.set_metadata({
        "termination_status": "completed",
        "finished": True,
        "seed": 123,
    })
    store.append_player_events([{
        "player_id": 0,
        "sequence_id": 1,
        "step": 1,
        "event_type": "action",
        "payload": {"action_name": "PASS"},
    }])
    store.close()
    for player in range(1, 9):
        (tmp_path / f"player_{player}_log.tft").write_text(
            "log\n", encoding="utf-8"
        )

    original_reader = sqlite_audit_reader.ViewerSQLiteAuditReader
    verification_arguments = []

    class TrackingReader(original_reader):
        def __init__(self, *args, **kwargs):
            verification_arguments.append(kwargs.get("verify_integrity", True))
            super().__init__(*args, **kwargs)

        def counts(self):
            raise AssertionError("coverage should count rows while streaming, not run redundant COUNT(*) scans")

    monkeypatch.setattr(
        sqlite_audit_reader, "ViewerSQLiteAuditReader", TrackingReader
    )

    audit = build_sqlite_session_coverage_audit(
        tmp_path,
        player_log_paths=[tmp_path / f"player_{player}_log.tft" for player in range(1, 9)],
        verify_integrity=False,
    )

    assert audit["source"] == "viewer_session.sqlite3"
    assert audit["summary"]["player_event_count"] == 1
    assert verification_arguments == [False]
