import sqlite3

import pytest

from viewer.sqlite_store import ViewerSQLiteStore
from viewer.sqlite_audit_reader import SQLitePlayerEventEntries, ViewerSQLiteAuditReader


def _session(path):
    store = ViewerSQLiteStore(path, match_id="match-706")
    store.set_metadata({
        "termination_status": "completed",
        "finished": True,
        "seed": 123,
    })
    store.append_player_events([
        {"player_id": 0, "sequence_id": 2, "step": 2, "event_type": "action",
         "payload": {"action_name": "BUY"}},
        {"player_id": 0, "sequence_id": 1, "step": 1, "event_type": "action",
         "payload": {"action_name": "REROLL"}},
    ])
    store.append_session_events([
        {"sequence_id": 2, "step": 2, "event_type": "round_end", "round": 1},
        {"sequence_id": 1, "step": 1, "event_type": "match_started", "round": 1},
    ])
    store.append_decision_context([
        {"player_id": 0, "decision_sequence": 2, "player_decision_sequence": 2,
         "engine_match_id": 17, "engine_instance_id": "engine-a",
         "record_type": "policy_decision_context"},
        {"player_id": 0, "decision_sequence": 1, "player_decision_sequence": 1,
         "engine_match_id": 17, "engine_instance_id": "engine-a",
         "record_type": "policy_decision_context"},
    ])
    store.append_composition_diagnostics_batch([
        ({"player_id": 0, "engine_match_id": 17, "sequence": 1, "kind": "review"}, None)
    ])
    store.append_strategic_pivots([
        {"player_id": 0, "sequence": 1, "round": 2, "kind": "pivot"}
    ])
    store.record_persistence_error("composition", "bad native payload", source_sequence=9)
    store.close()
    return path


def test_reader_validates_completed_session_and_streams_all_evidence(tmp_path):
    path = _session(tmp_path / "viewer_session.sqlite3")

    with ViewerSQLiteAuditReader(path, expected_match_id="match-706", batch_size=1) as reader:
        assert reader.match_id == "match-706"
        assert reader.session_metadata["seed"] == 123
        assert reader.integrity == "ok"
        assert reader.counts() == {
            "player_events": 2,
            "session_events": 2,
            "decision_context": 2,
            "composition_diagnostics": 1,
            "strategic_direction_pivots": 1,
            "persistence_errors": 1,
        }
        assert reader.player_ids() == [0]
        assert reader.player_event_count(0) == 2
        assert reader.player_event_count(1) == 0
        streamed = SQLitePlayerEventEntries(reader, 0)
        assert len(streamed) == 2
        assert [row["sequence_id"] for row in streamed.iter_sorted()] == [1, 2]
        streamed.close()  # The wrapper must not close its owning reader.
        assert [row["sequence_id"] for row in reader.iter_session_events()] == [2, 1]
        assert [row["sequence_id"] for row in reader.iter_player_events(0)] == [1, 2]
        assert [row["player_decision_sequence"] for row in reader.iter_decision_context()] == [1, 2]
        assert [row["sequence"] for row in reader.iter_composition_diagnostics()] == [1]
        assert [row["sequence"] for row in reader.iter_strategic_pivots()] == [1]
        assert list(reader.iter_persistence_errors())[0]["source_sequence"] == 9

    # Reader must not mutate the evidence database.
    with sqlite3.connect(path) as connection:
        assert connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"


def test_reader_rejects_running_session_by_default(tmp_path):
    store = ViewerSQLiteStore(tmp_path / "viewer_session.sqlite3", match_id="running")
    store.close()
    with pytest.raises(ValueError, match="encerramento confirmado"):
        ViewerSQLiteAuditReader(tmp_path / "viewer_session.sqlite3")


def test_reader_rejects_wrong_match_identity(tmp_path):
    path = _session(tmp_path / "viewer_session.sqlite3")
    with pytest.raises(ValueError, match="Identidade da sessão divergente"):
        ViewerSQLiteAuditReader(path, expected_match_id="another-match")


def test_reader_rejects_missing_or_incompatible_database(tmp_path):
    with pytest.raises(FileNotFoundError):
        ViewerSQLiteAuditReader(tmp_path / "missing.sqlite3")

    path = _session(tmp_path / "viewer_session.sqlite3")
    with sqlite3.connect(path) as connection:
        connection.execute(
            "UPDATE session_metadata SET value_json='999' WHERE key='schema_version'"
        )
    with pytest.raises(ValueError, match="Versão SQLite incompatível"):
        ViewerSQLiteAuditReader(path)
