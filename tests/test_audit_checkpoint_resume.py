from __future__ import annotations

import json

from viewer.audit_runtime import AuditCheckpointStore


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


def test_checkpoint_rejects_corrupt_output_without_returning_partial_data(tmp_path):
    source = tmp_path / "composition_diagnostics.jsonl"
    source.write_text('{"sequence":1}\\n', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    checkpoint = store.save_json("integrated_correlation", [source], {"group_count": 1})

    metadata = json.loads(checkpoint.read_text(encoding="utf-8"))
    output_path = checkpoint.parent / metadata["output_path"]
    output_path.write_text('{"group_count":', encoding="utf-8")

    assert store.load_json("integrated_correlation", [source]) is None


def test_checkpoint_is_bound_to_path_as_well_as_content(tmp_path):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"
    first.write_text('{"same":true}', encoding="utf-8")
    second.write_text('{"same":true}', encoding="utf-8")
    store = AuditCheckpointStore(tmp_path / "checkpoints")
    store.save_json("player_logs", [first], {"entries_read": 4})

    assert store.load_json("player_logs", [second]) is None
