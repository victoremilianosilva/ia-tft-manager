from __future__ import annotations

import json

import numpy as np

from viewer.partitioned_artifacts import (
    validate_session_artifact_manifest,
    write_session_artifact_manifest,
)
from viewer.session import ViewerSession
from viewer.integrated_audit import (
    build_integrated_audit_index,
    format_integrated_audit_markdown,
)


def _session_with_metadata(tmp_path, monkeypatch):
    session = ViewerSession()
    session.started = True
    session._session_dir = tmp_path
    session._metadata_path = tmp_path / "metadata.json"
    session._metadata_path.write_text(
        json.dumps({"match_id": "termination-test"}), encoding="utf-8"
    )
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

    metadata = json.loads(session._metadata_path.read_text(encoding="utf-8"))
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

    metadata = json.loads(session._metadata_path.read_text(encoding="utf-8"))
    assert metadata["termination_status"] == "failed"
    assert metadata["termination_reason"] == "step_error"
    assert metadata["error"] == {
        "type": "RuntimeError",
        "message": "native combat step failed",
    }
    assert len(emitted) == 1


def test_artifact_manifest_exposes_and_validates_termination(tmp_path, monkeypatch):
    session, _ = _session_with_metadata(tmp_path, monkeypatch)
    session._record_termination("interrupted", "manual_close")

    manifest = write_session_artifact_manifest(tmp_path)
    assert manifest["termination"]["status"] == "interrupted"
    assert manifest["termination"]["reason"] == "manual_close"
    validated = validate_session_artifact_manifest(
        tmp_path / "viewer_artifacts.manifest.json"
    )
    assert validated["termination"]["last_step"] == 42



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


def test_close_persists_shadow_sidecars_before_writing_root_manifest(tmp_path, monkeypatch):
    session = ViewerSession()
    session._session_dir = tmp_path
    (tmp_path / "metadata.json").write_text(
        json.dumps({"match_id": "close-order-test"}), encoding="utf-8"
    )

    def persist_shadow():
        (tmp_path / "composition_diagnostics.jsonl").write_text(
            '{"sequence":7}\\n', encoding="utf-8"
        )

    monkeypatch.setattr(session, "_persist_composition_diagnostics", persist_shadow)
    session.close()

    manifest = validate_session_artifact_manifest(
        tmp_path / "viewer_artifacts.manifest.json"
    )
    names = {artifact["name"] for artifact in manifest["artifacts"]}
    assert "composition_diagnostics.jsonl" in names
    assert manifest["record_count"] == 2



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

    metadata = json.loads(session._metadata_path.read_text(encoding="utf-8"))
    assert metadata["last_state"]["public_state"]["players"][1]["native_values"] == [4, 5]
    assert metadata["last_state"]["audit_snapshot"]["players"][0]["native_mask"] == [True, False]


def test_close_can_preserve_finalized_session_reference_for_audit_publication(tmp_path):
    session, _ = _session_with_metadata(tmp_path, None)
    session.close(preserve_session_reference=True)

    metadata = json.loads((tmp_path / "metadata.json").read_text(encoding="utf-8"))
    assert session.started is False
    assert session._session_dir == tmp_path
    assert session._metadata_path == tmp_path / "metadata.json"
    assert session._termination_status == "interrupted"
    assert metadata["termination_status"] == "interrupted"
    assert (tmp_path / "viewer_artifacts.manifest.json").is_file()
