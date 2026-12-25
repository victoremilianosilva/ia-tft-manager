import json
import os
from pathlib import Path

import pytest

from viewer.audit_runtime import AuditResourceMonitor


def test_stage_telemetry_tracks_input_bytes_records_duration_and_peak_rss(tmp_path):
    source = tmp_path / "input.jsonl"
    source.write_text('{"record":1}\\n{"record":2}\\n', encoding="utf-8")
    monitor = AuditResourceMonitor()
    stage = monitor.start("fixture", [source])
    monitor.progress(stage, 1)
    assert stage["progress_records"] == 1
    monitor.finish(stage, records_processed=2)
    player_stage = monitor.start("player_logs")
    player_stage["file_profiles"] = [{
        "player_key": "3",
        "duration_seconds": 12.5,
        "records_processed": 240,
        "records_per_second": 19.2,
        "input_bytes": 4096,
    }]
    monitor.finish(player_stage, records_processed=240)

    metrics = monitor.to_dict()
    measured = metrics["stages"][0]
    assert measured["input_bytes"] == source.stat().st_size
    assert measured["records_processed"] == 2
    assert measured["progress_records"] == 2
    assert measured["duration_seconds"] >= 0
    assert measured["records_per_second"] is not None
    assert measured["cpu_seconds"] is not None
    assert measured["cpu_to_wall_ratio"] is not None
    assert measured["status"] == "completed"
    assert "process_peak_rss_bytes" in measured
    assert metrics["complete"] is True
    from viewer.audit_runtime import format_audit_resource_metrics_markdown
    markdown = format_audit_resource_metrics_markdown(metrics)
    assert "| fixture | outras etapas | completed |" in markdown
    assert "Registros/s" in markdown
    assert "CPU/wall" in markdown
    assert "Etapas mais custosas" in markdown
    assert "Maiores footprints de entrada" in markdown
    assert "Perfil de processamento por log de jogador" in markdown
    assert "| 3 | 12.5 | 240 | 19.2 | 4096 |" in markdown


def test_failed_stage_preserves_last_live_progress_count():
    monitor = AuditResourceMonitor()
    stage = monitor.start("interrupted")
    monitor.progress(stage, 17)
    live_metrics = monitor.to_dict()["stages"][0]
    assert live_metrics["records_per_second"] is not None

    monitor.finish(stage, error=RuntimeError("interrupted"))

    measured = monitor.to_dict()["stages"][0]
    assert measured["status"] == "failed"
    assert measured["progress_records"] == 17
    assert measured["records_processed"] == 17


def test_failed_stage_makes_resource_metrics_incomplete(tmp_path):
    monitor = AuditResourceMonitor()
    stage = monitor.start("interrupted")
    monitor.finish(stage, records_processed=3, error=RuntimeError("interrupted"))

    metrics = monitor.to_dict()
    assert metrics["stages"][0]["status"] == "failed"
    assert metrics["complete"] is False


def test_checkpoint_fingerprints_are_cached_and_invalidated_when_file_changes(tmp_path):
    from viewer.audit_runtime import AuditCheckpointStore

    source = tmp_path / "large-input.jsonl"
    source.write_text('{"value":"first"}\\n', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")

    first = store._fingerprints([source])
    initial_stats = store.fingerprint_stats()
    assert initial_stats["cache_misses"] == 1
    assert initial_stats["cache_hits"] == 0
    assert initial_stats["bytes_hashed"] == source.stat().st_size

    second = store._fingerprints([source])
    cached_stats = store.fingerprint_stats()
    assert second == first
    assert cached_stats["cache_hits"] == 1
    assert cached_stats["cache_misses"] == 1
    assert cached_stats["bytes_hashed"] == source.stat().st_size

    previous_mtime = source.stat().st_mtime_ns
    source.write_text('{"value":"changed"}\\n', encoding="utf-8")
    # Make invalidation deterministic even on filesystems with coarse clocks.
    import os
    os.utime(source, ns=(previous_mtime + 2_000_000_000, previous_mtime + 2_000_000_000))

    changed = store._fingerprints([source])
    changed_stats = store.fingerprint_stats()
    assert changed[0]["sha256"] != first[0]["sha256"]
    assert changed_stats["cache_misses"] == 2
    assert changed_stats["cache_hits"] == 1
    assert changed_stats["bytes_hashed"] == (
        first[0]["size_bytes"] + changed[0]["size_bytes"]
    )
    assert changed_stats["cached_file_count"] == 1
    file_metrics = changed_stats["files"][str(source.resolve())]
    assert file_metrics["cache_misses"] == 2
    assert file_metrics["cache_hits"] == 1
    assert file_metrics["bytes_hashed"] == changed_stats["bytes_hashed"]
    assert file_metrics["hash_duration_seconds"] >= 0


def test_player_log_audit_records_per_file_batch_profile(tmp_path):
    from unittest.mock import patch

    from scripts.audit_viewer_match import audit_session_inputs

    player_log = tmp_path / "player_1_log.tft"
    player_log.write_text("legacy player timeline", encoding="utf-8")
    report = {"entries_read": 0}

    def fake_audit_text(_path, current_report, max_actions=None):
        current_report["entries_read"] += 3

    with patch("scripts.audit_viewer_match.audit_text", side_effect=fake_audit_text):
        audit_session_inputs([player_log], [], report, loop_window=4, comp_window=8)

    assert report["player_log_profile"] == [
        {
            "batch_index": 1,
            "player_key": "1",
            "input_files": ["player_1_log.tft"],
            "input_bytes": player_log.stat().st_size,
            "records_processed": 3,
            "duration_seconds": report["player_log_profile"][0]["duration_seconds"],
            "records_per_second": report["player_log_profile"][0]["records_per_second"],
        }
    ]
    profile = report["player_log_profile"][0]
    assert profile["duration_seconds"] >= 0
    assert profile["records_per_second"] is None or profile["records_per_second"] > 0



def test_player_audit_consumes_sqlite_events_without_intermediate_disk_copy(tmp_path):
    from unittest.mock import patch

    from scripts.audit_viewer_match import (
        _active_entries_before_elimination,
        audit_session_inputs,
    )
    from viewer.sqlite_audit_reader import SQLitePlayerEventEntries
    from viewer.sqlite_store import ViewerSQLiteStore

    database = tmp_path / "viewer_session.sqlite3"
    store = ViewerSQLiteStore(database, match_id="player-stream-match")
    store.set_metadata({
        "termination_status": "completed",
        "finished": True,
    })
    store.append_player_events([{
        "player_id": 0,
        "sequence_id": 1,
        "step": 1,
        "event_type": "action",
        "payload": {"action_name": "PASS"},
    }])
    store.close()

    player_log = tmp_path / "player_1_log.tft"
    player_log.write_text("legacy text timeline", encoding="utf-8")
    report = {"entries_read": 0}

    def inspect_stream(_path, document, current_report, _loop_window, _comp_window):
        source_entries = document["entries"]
        assert isinstance(source_entries, SQLitePlayerEventEntries)
        assert len(source_entries) == 1
        assert [entry["sequence_id"] for entry in source_entries.iter_sorted()] == [1]
        active, ignored = _active_entries_before_elimination(
            source_entries, compact_in_place=True
        )
        assert len(active) == 1
        assert ignored == 0
        active.close()
        current_report["entries_read"] += 1

    with (
        patch("scripts.audit_viewer_match.audit_json", side_effect=inspect_stream),
        patch("scripts.audit_viewer_match.audit_text"),
    ):
        audit_session_inputs(
            [player_log], [], report, loop_window=4, comp_window=8
        )

    assert report["entries_read"] == 1
    assert report["player_log_profile"][0]["records_processed"] == 1


def test_atomic_json_write_retries_transient_windows_permission_error(tmp_path, monkeypatch):
    from viewer.audit_runtime import AuditCheckpointStore

    target = tmp_path / "telemetry.json"
    original_replace = os.replace
    attempts = []

    def flaky_replace(source, destination):
        attempts.append(1)
        if len(attempts) < 3:
            raise PermissionError("temporary Windows file lock")
        return original_replace(source, destination)

    monkeypatch.setattr("viewer.audit_runtime.os.replace", flaky_replace)
    monkeypatch.setattr("viewer.audit_runtime.time.sleep", lambda _delay: None)

    AuditCheckpointStore._atomic_write_json(target, {"complete": True, "records": 12})

    assert len(attempts) == 3
    assert json.loads(target.read_text(encoding="utf-8")) == {
        "complete": True, "records": 12,
    }


def test_telemetry_write_failure_does_not_mask_original_audit_exception(tmp_path, monkeypatch):
    from viewer.audit_runtime import AuditCheckpointStore

    monitor = AuditResourceMonitor(telemetry_path=tmp_path / "metrics.json")

    def denied_write(*_args, **_kwargs):
        raise PermissionError("telemetry file is temporarily locked")

    monkeypatch.setattr(AuditCheckpointStore, "_atomic_write_json", denied_write)

    with pytest.raises(ValueError, match="domain failure"):
        with monitor.measure("domain_stage"):
            raise ValueError("domain failure")

    metrics = monitor.to_dict()
    assert metrics["stages"][0]["status"] == "failed"
    assert metrics["stages"][0]["error"] == "ValueError: domain failure"
    assert metrics["telemetry_persistence"]["write_failures"] >= 2
    assert "PermissionError" in metrics["telemetry_persistence"]["last_error"]
    from viewer.audit_runtime import format_audit_resource_metrics_markdown
    assert "Falhas transitórias de persistência da telemetria" in (
        format_audit_resource_metrics_markdown(metrics)
    )


def test_progress_telemetry_is_throttled_by_record_count(monkeypatch):
    monkeypatch.setattr("viewer.audit_runtime.time.monotonic", lambda: 100.0)
    monitor = AuditResourceMonitor()
    stage = monitor.start("large_stage")
    writes = []
    monitor._persist = lambda: writes.append(stage["progress_records"]) or True

    for count in (256, 512, 768):
        monitor.progress(stage, count)
    assert writes == []

    monitor.progress(stage, 1024)
    assert writes == [1024]


def test_progress_telemetry_is_flushed_after_time_interval(monkeypatch):
    clock = [100.0]
    monkeypatch.setattr("viewer.audit_runtime.time.monotonic", lambda: clock[0])
    monitor = AuditResourceMonitor()
    stage = monitor.start("slow_stage")
    writes = []
    monitor._persist = lambda: writes.append(stage["progress_records"]) or True

    monitor.progress(stage, 256)
    assert writes == []
    clock[0] += 1.1
    monitor.progress(stage, 512)
    assert writes == [512]
