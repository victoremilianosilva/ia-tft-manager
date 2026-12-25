from __future__ import annotations

import json

import pytest

# Keep the PPO unit-intent and checkpoint-migration regression suites in the
# unified audit CI command, which already executes this checkpoint-resume module.
from test_training_run_manifest_migration import *  # noqa: F401,F403
from test_unit_intent_comparison import *  # noqa: F401,F403

from viewer.audit_runtime import AuditCheckpointStore, AuditResourceMonitor
from scripts import audit_viewer_match as audit


def test_resource_monitor_persists_live_and_failed_stage_telemetry(tmp_path):
    telemetry_path = tmp_path / "audit_resource_metrics.json"
    monitor = AuditResourceMonitor(telemetry_path=telemetry_path)
    stage = monitor.start("player_logs")
    monitor.progress(stage, 256)

    # Progress snapshots are throttled; sub-threshold updates stay in memory.
    live = json.loads(telemetry_path.read_text(encoding="utf-8"))
    assert live["stages"][0]["progress_records"] == 0

    monitor.progress(stage, 1024)
    live = json.loads(telemetry_path.read_text(encoding="utf-8"))
    assert live["complete"] is False
    assert live["stages"][0]["status"] == "running"
    assert live["stages"][0]["progress_records"] == 1024
    assert live["stages"][0]["duration_seconds"] >= 0

    with pytest.raises(RuntimeError, match="fixture failure"):
        with monitor.measure("integrated_correlation") as failed_stage:
            raise RuntimeError("fixture failure")

    failed = json.loads(telemetry_path.read_text(encoding="utf-8"))
    assert failed["complete"] is False
    assert failed["stages"][0]["status"] == "running"
    assert failed["stages"][1]["status"] == "failed"
    assert failed["stages"][1]["records_processed"] == 0
    assert failed["stages"][1]["error"] == "RuntimeError: fixture failure"


def test_checkpoint_resumes_only_for_identical_source_fingerprints(tmp_path):
    source = tmp_path / "player_1_log.json"
    source.write_text('{"entries":[{"sequence_id":1}]}', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    inputs = [source]
    expected = {"entries_read": 1, "players_seen": ["1"], "decision_timeline": [{"step": 1}]}

    store.save_json("player_logs", inputs, expected)

    assert store.load_json("player_logs", inputs) == expected

    source.write_text('{"entries":[{"sequence_id":1},{"sequence_id":2}]}', encoding="utf-8")
    assert store.load_json("player_logs", inputs) is None


def test_checkpoint_restores_nested_text_evidence_arrays_to_disk(tmp_path):
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    source = tmp_path / "player_1_log.tft"
    source.write_text("legacy log", encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    expected = {
        "text_log_metrics": {
            "Jogador 1": {
                "gold_observations": [{"gold": 10}, {"gold": 20}],
                "rounds": [{"round": "2-1"}],
            }
        }
    }
    store.save_json("player_logs_nested", [source], expected)

    restored = store.load_json(
        "player_logs_nested",
        [source],
        disk_backed_arrays={
            ("text_log_metrics", "*", "gold_observations"): DiskBackedJsonEntries,
            ("text_log_metrics", "*", "rounds"): DiskBackedJsonEntries,
        },
    )

    gold = restored["text_log_metrics"]["Jogador 1"]["gold_observations"]
    rounds = restored["text_log_metrics"]["Jogador 1"]["rounds"]
    assert isinstance(gold, DiskBackedJsonEntries)
    assert isinstance(rounds, DiskBackedJsonEntries)
    assert list(gold) == expected["text_log_metrics"]["Jogador 1"]["gold_observations"]
    assert list(rounds) == expected["text_log_metrics"]["Jogador 1"]["rounds"]
    gold.close()
    rounds.close()


def test_checkpoint_rejects_corrupt_output_without_returning_partial_data(tmp_path):
    source = tmp_path / "composition_diagnostics.jsonl"
    source.write_text('{"sequence":1}\n', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    checkpoint = store.save_json("integrated_correlation", [source], {"group_count": 1})

    metadata = json.loads(checkpoint.read_text(encoding="utf-8"))
    output_path = checkpoint.parent / metadata["output_path"]
    output_path.write_text('{"group_count":', encoding="utf-8")

    assert store.load_json("integrated_correlation", [source]) is None


def test_issue_deduplication_is_disk_backed_and_preserves_first_seen_order():
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    issues = [
        {"severity": "HIGH", "code": "A", "player": "Jogador 1", "round": "2-1", "step": 1, "message": "first"},
        {"severity": "LOW", "code": "B", "player": "Jogador 1", "round": "2-1", "step": 2, "message": "second"},
        {"severity": "HIGH", "code": "A", "player": "Jogador 1", "round": "2-1", "step": 1, "message": "first"},
    ]
    progress = []
    unique, summary, processed = audit.deduplicate_issues_disk_backed(
        issues, progress_callback=progress.append
    )

    assert isinstance(unique, DiskBackedJsonEntries)
    assert list(unique) == issues[:2]
    assert summary == {"HIGH": 1, "LOW": 1}
    assert processed == 3
    assert progress[-1] == 3
    unique.close()


def test_checkpoint_invalidates_same_size_source_changes_by_sha256(tmp_path):
    source = tmp_path / "source.jsonl"
    source.write_text('{"value":1}', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    store.save_json("integrated_correlation", [source], {"records": [1]})

    source.write_text('{"value":2}', encoding="utf-8")

    assert source.stat().st_size == len('{"value":1}')
    assert store.load_json("integrated_correlation", [source]) is None


def test_checkpoint_rejects_output_tampering_even_when_json_remains_valid(tmp_path):
    source = tmp_path / "source.jsonl"
    source.write_text('{"sequence":1}', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    checkpoint = store.save_json("integrated_correlation", [source], {"records": [1]})
    metadata = json.loads(checkpoint.read_text(encoding="utf-8"))
    output = checkpoint.parent / metadata["output_path"]
    output.write_text('{"records":[2]}\n', encoding="utf-8")

    assert store.load_json("integrated_correlation", [source]) is None


def test_checkpoint_repeated_resume_returns_one_canonical_result_without_appending(tmp_path):
    source = tmp_path / "player_1_log.json"
    source.write_text('{"entries":[{"sequence_id":1}]}', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    result = {
        "entries_read": 1,
        "decision_timeline": [{"sequence_id": 1}],
        "round_outcome_timeline": [],
    }
    store.save_json("player_logs", [source], result)

    first_resume = store.load_json("player_logs", [source])
    second_resume = store.load_json("player_logs", [source])

    assert first_resume == second_resume == result
    assert len(second_resume["decision_timeline"]) == 1


def test_checkpoint_is_bound_to_path_as_well_as_content(tmp_path):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"
    first.write_text('{"same":true}', encoding="utf-8")
    second.write_text('{"same":true}', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    store.save_json("player_logs", [first], {"entries_read": 4})

    assert store.load_json("player_logs", [second]) is None


def test_player_log_checkpoint_resume_replays_only_unfinished_players(tmp_path, monkeypatch):
    first = tmp_path / "player_1_log.tft"
    second = tmp_path / "player_2_log.tft"
    first.write_text("legacy one", encoding="utf-8")
    second.write_text("legacy two", encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    inputs = [first, second]
    snapshot = {
        "issues": [],
        "players_seen": ["1"],
        "log_files": [],
        "processed_players": [first.name],
        "_audit_resume_player_index": 1,
    }
    store.save_json("player_logs_incremental", inputs, snapshot)

    resumed = store.load_json("player_logs_incremental", inputs)
    resume_after = resumed.pop("_audit_resume_player_index")
    resumed["players_seen"] = set(resumed["players_seen"])

    def record_text(path, report, max_actions=None):
        report.setdefault("processed_players", []).append(path.name)

    progress = []
    monkeypatch.setattr(audit, "audit_text", record_text)
    processed = audit.audit_session_inputs(
        [first, second], [], resumed, 20, 10,
        start_after=resume_after, on_player_complete=progress.append,
    )

    assert processed == 2
    assert resumed["processed_players"] == [first.name, second.name]
    assert progress == [2]

def test_checkpoint_json_writer_streams_utf8_with_matching_size_and_digest(tmp_path):
    import hashlib

    payload = {
        "records": [{"sequence": index, "evidence": "ação econômica"} for index in range(25)],
        "complete": True,
    }
    output = tmp_path / "streamed-output.json"

    size_bytes, digest = AuditCheckpointStore._atomic_write_json(output, payload)

    encoded = output.read_bytes()
    assert encoded.endswith(b"\n")
    assert size_bytes == len(encoded)
    assert digest == hashlib.sha256(encoded).hexdigest()
    assert json.loads(encoded.decode("utf-8")) == payload

def test_main_failure_keeps_execution_status_incomplete_without_report_json(tmp_path, monkeypatch):
    import sys
    import pytest

    source = tmp_path / "session"
    source.mkdir()
    monkeypatch.setattr(sys, "argv", ["audit_viewer_match.py", str(source)])

    def fail_audit():
        raise RuntimeError("simulated audit interruption")

    monkeypatch.setattr(audit, "_run_main", fail_audit)

    with pytest.raises(RuntimeError, match="simulated audit interruption"):
        audit.main()

    output = source / ".audit_internal"
    status = json.loads((output / "audit_execution_status.json").read_text(encoding="utf-8"))
    assert status["status"] == "incomplete"
    assert status["complete"] is False
    assert status["error"] == "RuntimeError: simulated audit interruption"
    assert not (output / "audit_report.json").exists()
    assert not (source / "audit" / "audit_report.json").exists()


def test_checkpoint_load_spills_large_timeline_arrays_directly_to_sqlite(tmp_path):
    from viewer.partitioned_artifacts import DiskBackedJsonEntries

    source = tmp_path / "player.source"
    source.write_text("unchanged", encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    expected = {
        "decision_timeline": [
            {"player": "Jogador 1", "step": index, "sequence_id": index}
            for index in range(1, 1500)
        ],
        "round_outcome_timeline": [{"player": "Jogador 1", "round": 3}],
        "records": [{"sequence": index} for index in range(1, 40)],
    }
    store.save_json("player_logs", [source], expected)

    restored = store.load_json(
        "player_logs",
        [source],
        disk_backed_arrays={
            ("decision_timeline",): DiskBackedJsonEntries,
            ("round_outcome_timeline",): DiskBackedJsonEntries,
            ("records",): DiskBackedJsonEntries,
        },
    )

    assert isinstance(restored["decision_timeline"], DiskBackedJsonEntries)
    assert isinstance(restored["round_outcome_timeline"], DiskBackedJsonEntries)
    assert isinstance(restored["records"], DiskBackedJsonEntries)
    assert len(restored["records"]) == 39
    assert restored["records"][-1]["sequence"] == 39
    assert len(restored["decision_timeline"]) == 1499
    assert restored["decision_timeline"][0]["step"] == 1
    assert restored["decision_timeline"][-1]["step"] == 1499
    assert restored["round_outcome_timeline"][0]["round"] == 3
    restored["decision_timeline"].close()
    restored["round_outcome_timeline"].close()
    restored["records"].close()
