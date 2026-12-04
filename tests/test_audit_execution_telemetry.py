import json
from pathlib import Path

from viewer.audit_runtime import AuditResourceMonitor


def test_stage_telemetry_tracks_input_bytes_records_duration_and_peak_rss(tmp_path):
    source = tmp_path / "input.jsonl"
    source.write_text('{"record":1}\\n{"record":2}\\n', encoding="utf-8")
    monitor = AuditResourceMonitor()
    stage = monitor.start("fixture", [source])
    monitor.progress(stage, 1)
    assert stage["progress_records"] == 1
    monitor.finish(stage, records_processed=2)

    metrics = monitor.to_dict()
    measured = metrics["stages"][0]
    assert measured["input_bytes"] == source.stat().st_size
    assert measured["records_processed"] == 2
    assert measured["progress_records"] == 2
    assert measured["duration_seconds"] >= 0
    assert measured["status"] == "completed"
    assert "process_peak_rss_bytes" in measured
    assert metrics["complete"] is True


def test_failed_stage_preserves_last_live_progress_count():
    monitor = AuditResourceMonitor()
    stage = monitor.start("interrupted")
    monitor.progress(stage, 17)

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
