from __future__ import annotations

import json
import sqlite3

import numpy as np

from viewer.sqlite_store import ViewerSQLiteStore
from viewer.session import ViewerSession
from viewer.integrated_audit import (
    build_integrated_audit_index,
    format_integrated_audit_markdown,
)


def _read_metadata(directory):
    with sqlite3.connect(directory / "viewer_session.sqlite3") as connection:
        return {
            key: json.loads(value)
            for key, value in connection.execute(
                "SELECT key, value_json FROM session_metadata"
            )
        }


def _session_with_metadata(tmp_path, monkeypatch):
    session = ViewerSession()
    session.started = True
    session._session_dir = tmp_path
    session._sqlite_store = ViewerSQLiteStore(
        tmp_path / "viewer_session.sqlite3", match_id="termination-test"
    )
    session._metadata_path = None
    session.public_state = {
        "round": 6,
        "stage": 6,
        "finished": False,
        "players": [
            {"player_id": 0, "alive": False},
            {"player_id": 1, "alive": True},
        ],
        "winner_id": None,
        "ranking": [0],
    }
    session.step_count = 42
    session._termination_recorded = False
    session._termination_status = "running"
    session._snapshot_for_event = lambda: {
        "round": 6,
        "players": session.public_state["players"],
        "winner_id": None,
        "ranking": [0],
    }
    emitted = []
    session._emit = lambda event_type, payload: emitted.append((event_type, payload))
    return session, emitted


def test_manual_close_persists_interrupted_session_without_inventing_result(tmp_path, monkeypatch):
    session, emitted = _session_with_metadata(tmp_path, monkeypatch)

    session._record_termination("interrupted", "manual_close")

    metadata = _read_metadata(tmp_path)
    assert metadata["termination_status"] == "interrupted"
    assert metadata["termination_reason"] == "manual_close"
    assert metadata["last_round"] == 6
    assert metadata["last_step"] == 42
    assert metadata["alive_player_ids"] == [1]
    assert metadata["last_state"]["winner_id"] is None
    assert emitted[0][0] == "session_terminated"


def test_step_error_persists_original_exception_and_is_idempotent(tmp_path, monkeypatch):
    session, emitted = _session_with_metadata(tmp_path, monkeypatch)
    error = RuntimeError("native combat step failed")

    session._record_termination("failed", "step_error", error)
    session._record_termination("interrupted", "manual_close")

    metadata = _read_metadata(tmp_path)
    assert metadata["termination_status"] == "failed"
    assert metadata["termination_reason"] == "step_error"
    assert metadata["error"] == {
        "type": "RuntimeError",
        "message": "native combat step failed",
    }
    assert len(emitted) == 1


def test_sqlite_metadata_exposes_termination_and_session_coverage(tmp_path, monkeypatch):
    session, _ = _session_with_metadata(tmp_path, monkeypatch)
    session._record_termination("interrupted", "manual_close")
    session._sqlite_store.set_metadata({"record_counts": {"player_events": 0}})
    session._sqlite_store.close()
    session._sqlite_store = None

    metadata = _read_metadata(tmp_path)
    assert metadata["termination_status"] == "interrupted"
    assert metadata["termination_reason"] == "manual_close"
    assert metadata["last_step"] == 42
    assert metadata["record_counts"]["player_events"] == 0


def test_integrated_audit_reports_incomplete_session_without_inventing_winner():
    index = build_integrated_audit_index(
        [], [], [], match_id="termination-test",
        session_metadata={
            "termination_status": "interrupted",
            "termination_reason": "manual_close",
            "last_round": 6,
            "last_stage": 6,
            "last_step": 42,
            "alive_player_ids": [1, 5],
            "winner_id": None,
        },
    )

    report = format_integrated_audit_markdown(index)
    assert "## Encerramento da sessão" in report
    assert "- Status: interrupted" in report
    assert "- Motivo: manual_close" in report
    assert "A sessão não possui confirmação de conclusão da partida" in report


def test_close_flushes_structured_diagnostics_into_sqlite(tmp_path, monkeypatch):
    session = ViewerSession()
    session._session_dir = tmp_path
    session.match_id = "close-order-test"
    session._sqlite_store = ViewerSQLiteStore(
        tmp_path / "viewer_session.sqlite3", match_id=session.match_id
    )

    def persist_shadow():
        session._sqlite_store.append_composition_diagnostics({
            "engine_match_id": 1, "player_id": 0, "round": 2, "sequence": 7,
        })

    monkeypatch.setattr(session, "_persist_composition_diagnostics", persist_shadow)
    session.close()

    with sqlite3.connect(tmp_path / "viewer_session.sqlite3") as connection:
        assert connection.execute(
            "SELECT COUNT(*) FROM composition_diagnostics"
        ).fetchone()[0] == 1
        assert connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    assert not list(tmp_path.glob("*.jsonl"))
    assert not list(tmp_path.glob("*.json"))



def test_player_history_reader_loads_closed_sqlite_session(tmp_path):
    session = ViewerSession()
    session._session_dir = tmp_path
    session.match_id = "history-read-test"
    store = ViewerSQLiteStore(
        tmp_path / "viewer_session.sqlite3", match_id=session.match_id
    )
    store.append_player_events([{
        "player_id": 2, "sequence_id": 9, "step": 8, "round": 4,
        "stage": 2, "event_type": "action", "timestamp": "t9",
        "tag": "action", "text": "BUY",
        "payload": {"action_name": "BUY"},
    }])
    store.close()

    entries = session.read_player_log_entries(2, limit=10)
    assert len(entries) == 1
    assert entries[0]["payload"]["action_name"] == "BUY"


def test_snapshot_for_event_normalizes_nested_native_numpy_arrays():
    session = ViewerSession()
    session.public_state = {
        "round": 3,
        "stage": 2,
        "finished": False,
        "ranking": np.asarray([1, 2], dtype=np.int64),
        "players": [
            {"player_id": 0, "features": np.asarray([0.25, 0.75], dtype=np.float32)}
        ],
    }
    session.audit_snapshot = {
        "players": [
            {"player_id": 0, "action_mask": np.asarray([[True, False]], dtype=np.bool_)}
        ]
    }

    snapshot = session._snapshot_for_event()

    assert snapshot["ranking"] == [1, 2]
    assert snapshot["players"][0]["features"] == [0.25, 0.75]
    assert snapshot["audit_players"][0]["action_mask"] == [[True, False]]
    json.dumps(snapshot)


def test_termination_fallback_normalizes_nested_native_numpy_arrays(tmp_path, monkeypatch):
    session, _ = _session_with_metadata(tmp_path, monkeypatch)
    session.public_state["players"][1]["native_values"] = np.asarray([4, 5], dtype=np.int64)
    session.audit_snapshot = {
        "players": [{"player_id": 1, "native_mask": np.asarray([True, False])}]
    }

    def unavailable_snapshot():
        raise RuntimeError("native snapshot unavailable")

    session._snapshot_for_event = unavailable_snapshot
    session._record_termination("failed", "step_error", RuntimeError("step failed"))

    metadata = _read_metadata(tmp_path)
    assert metadata["termination_status"] == "failed"
    assert metadata["termination_reason"] == "step_error"
    assert metadata["last_state"]["public_state"]["players"][1]["native_values"] == [4, 5]
    assert metadata["last_state"]["audit_snapshot"]["players"][0]["native_mask"] == [True, False]


def test_close_can_preserve_finalized_session_reference_for_audit_publication(tmp_path):
    session, _ = _session_with_metadata(tmp_path, None)
    session.close(preserve_session_reference=True)

    metadata = _read_metadata(tmp_path)
    assert session.started is False
    assert session._session_dir == tmp_path
    assert session._metadata_path is None
    assert session._termination_status == "interrupted"
    assert metadata["termination_status"] == "interrupted"
    assert (tmp_path / "viewer_session.sqlite3").is_file()
