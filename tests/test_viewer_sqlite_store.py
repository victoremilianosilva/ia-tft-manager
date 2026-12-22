from __future__ import annotations

import json
import sqlite3

from viewer.sqlite_store import ViewerSQLiteStore
from viewer.player_logs import PlayerJsonLogWriter, recover_tft_logs_from_sqlite


def test_viewer_sqlite_store_persists_all_structured_artifact_families(tmp_path):
    path = tmp_path / "viewer_session.sqlite3"
    store = ViewerSQLiteStore(path, match_id="match-sqlite")
    store.set_metadata({"seed": 17, "termination_status": "running"})
    store.append_player_events([{
        "player_id": 0, "sequence_id": 1, "step": 0, "round": 1,
        "stage": 1, "event_type": "match_started", "timestamp": "t0",
        "tag": "round_msg", "payload": {"gold": 10},
    }])
    store.append_session_events([{
        "sequence_id": 1, "step": 0, "round": 1, "stage": 1,
        "event_type": "match_started", "timestamp": "t0",
        "payload": {"seed": 17},
    }])
    store.append_decision_context([{
        "player_id": 0, "decision_sequence": 7, "player_decision_sequence": 2,
        "engine_match_id": 3, "engine_instance_id": "engine-a",
        "round": 2, "stage": 1, "timestamp": "t1",
        "policy_input": {"observation": [0.1, 0.2]},
    }])
    store.append_composition_diagnostics({
        "engine_match_id": 3, "player_id": 0, "round": 2,
        "sequence": 4, "composition_id": "comp-a",
    })
    store.append_strategic_pivots([{
        "player_id": 0, "round": 2, "sequence": 1,
        "transition": {"reason": "validated"},
    }])
    # Retrying a committed batch with the same stable identity is idempotent.
    store.append_player_events([{
        "player_id": 0, "sequence_id": 1, "step": 0, "round": 1,
        "stage": 1, "event_type": "match_started", "timestamp": "t0",
        "tag": "round_msg", "payload": {"gold": 10},
    }])
    store.append_session_events([{
        "sequence_id": 1, "step": 0, "round": 1, "stage": 1,
        "event_type": "match_started", "timestamp": "t0",
        "payload": {"seed": 17},
    }])
    store.append_decision_context([{
        "player_id": 0, "decision_sequence": 7, "player_decision_sequence": 2,
        "engine_match_id": 3, "engine_instance_id": "engine-a",
        "round": 2, "stage": 1, "timestamp": "t1",
        "policy_input": {"observation": [0.1, 0.2]},
    }])
    store.append_composition_diagnostics({
        "engine_match_id": 3, "player_id": 0, "round": 2,
        "sequence": 4, "composition_id": "comp-a",
    })
    store.append_strategic_pivots([{
        "player_id": 0, "round": 2, "sequence": 1,
        "transition": {"reason": "validated"},
    }])
    assert store.integrity_check() == "ok"
    live_entries = store.read_player_events(0, limit=10)
    assert len(live_entries) == 1
    assert live_entries[0]["payload"]["gold"] == 10
    last_context = store.read_last_decision_context(0)
    assert last_context["decision_sequence"] == 7
    assert store.count_decision_context() == 1
    assert store.counts() == {
        "player_events": 1,
        "session_events": 1,
        "decision_context": 1,
        "composition_diagnostics": 1,
        "strategic_direction_pivots": 1,
        "persistence_errors": 0,
    }
    store.close()

    with sqlite3.connect(path) as connection:
        metadata = dict(connection.execute(
            "SELECT key, value_json FROM session_metadata"
        ).fetchall())
        assert json.loads(metadata["seed"]) == 17
        assert json.loads(metadata["schema_version"]) == 2
        session_event = json.loads(connection.execute(
            "SELECT payload_json FROM session_events"
        ).fetchone()[0])
        assert session_event["payload"]["seed"] == 17
        event = json.loads(connection.execute(
            "SELECT payload_json FROM player_events"
        ).fetchone()[0])
        assert event["payload"]["gold"] == 10
        context = json.loads(connection.execute(
            "SELECT payload_json FROM decision_context"
        ).fetchone()[0])
        assert context["policy_input"]["observation"] == [0.1, 0.2]
        assert connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    assert ViewerSQLiteStore.read_last_decision_context_from_path(path, "match-sqlite", 0)["decision_sequence"] == 7
    assert ViewerSQLiteStore.count_decision_context_from_path(path, "match-sqlite") == 1
    assert ViewerSQLiteStore.get_metadata_from_path(path, "match_id") == "match-sqlite"


def test_player_log_writer_outputs_only_eight_plain_tft_files_and_persists_events(tmp_path):
    catalog = tmp_path / "units.json"
    catalog.write_text("[]", encoding="utf-8")
    output = tmp_path / "session"
    store = ViewerSQLiteStore(output / "viewer_session.sqlite3", match_id="match-tft")
    writer = PlayerJsonLogWriter(
        output,
        match_id="match-tft",
        checkpoint_sha256="abc",
        seed=1,
        deterministic=True,
        catalog_path=catalog,
        initial_snapshot={},
        sqlite_store=store,
        retain_memory=False,
        max_tft_bytes=1024,
        max_tft_records=1,
    )
    writer.close()
    assert all(not document["entries"] for document in writer.documents)
    store.close()

    tft_files = sorted(output.glob("player_*_log.tft"))
    assert len(tft_files) == 8
    assert not list(output.glob("player_*_log.json"))
    assert not list(output.glob("*.json"))
    assert not list(output.glob("*.manifest.json"))
    assert not list(output.glob("*.jsonl"))
    assert not list(output.glob("*.part-*"))
    with sqlite3.connect(output / "viewer_session.sqlite3") as connection:
        assert connection.execute("SELECT COUNT(*) FROM player_events").fetchone()[0] == 8
    reopened = ViewerSQLiteStore.read_player_events_from_path(
        output / "viewer_session.sqlite3", "match-tft", 0, limit=10
    )
    assert len(reopened) == 1
    assert reopened[0]["event_type"] == "match_started"
    for path in tft_files:
        assert path.read_text(encoding="utf-8").startswith("=" * 58)



def test_tft_logs_can_be_recovered_from_sqlite_after_interruption(tmp_path):
    output = tmp_path / "interrupted-session"
    store = ViewerSQLiteStore(output / "viewer_session.sqlite3", match_id="recover-me")
    store.set_metadata({
        "seed": 7, "deterministic": True, "checkpoint_sha256": "checkpoint-sha",
    })
    store.append_player_events([
        {
            "player_id": player_id, "sequence_id": 1, "step": 1, "round": 1,
            "stage": 1, "event_type": "action", "timestamp": "t1",
            "tag": "action", "text": f"recovered-player-{player_id + 1}",
            "payload": {"action": player_id},
        }
        for player_id in range(8)
    ])
    store.close()

    # Simulate a process interruption after the database commit but before the
    # text projections were appended.
    for player_id in range(8):
        (output / f"player_{player_id + 1}_log.tft").write_text(
            "partial write", encoding="utf-8"
        )

    recovered = recover_tft_logs_from_sqlite(output)
    assert len(recovered) == 8
    for player_id, path in enumerate(recovered):
        text = path.read_text(encoding="utf-8")
        assert f"PLAYER {player_id + 1}" in text
        assert f"recovered-player-{player_id + 1}" in text
        assert "partial write" not in text
    assert not list(output.glob("*.tmp"))
    assert not list(output.glob("*.json"))
    assert not list(output.glob("*.jsonl"))



def test_decision_batch_sequence_is_shared_across_players_and_old_unique_index_is_migrated(tmp_path):
    path = tmp_path / "batch-context.sqlite3"
    store = ViewerSQLiteStore(path, match_id="match-batch")
    store.close()

    # Recreate the legacy index to exercise the in-place schema migration.
    with sqlite3.connect(path) as connection:
        connection.execute(
            """
            CREATE UNIQUE INDEX uq_decision_context_global_sequence
            ON decision_context(match_id, engine_match_id, decision_sequence)
            WHERE engine_match_id IS NOT NULL AND decision_sequence IS NOT NULL
            """
        )
        connection.execute(
            "UPDATE session_metadata SET value_json = '1' WHERE key = 'schema_version'"
        )

    store = ViewerSQLiteStore(path, match_id="match-batch")
    contexts = [
        {
            "player_id": player_id,
            "decision_sequence": 101,
            "player_decision_sequence": 7,
            "engine_match_id": 42,
            "engine_instance_id": "engine-batch",
            "round": 3,
            "stage": 3,
            "timestamp": "t-batch",
            "policy_input": {"player": player_id},
        }
        for player_id in range(8)
    ]
    assert store.append_decision_context(contexts) == 8
    assert store.count_decision_context() == 8
    for player_id in range(8):
        record = store.read_last_decision_context(player_id)
        assert record["player_id"] == player_id
        assert record["decision_sequence"] == 101
        assert record["player_decision_sequence"] == 7
    assert store.integrity_check() == "ok"
    store.close()

    with sqlite3.connect(path) as connection:
        indexes = {
            row[1] for row in connection.execute("PRAGMA index_list('decision_context')")
        }
        assert "uq_decision_context_global_sequence" not in indexes
        metadata = dict(connection.execute(
            "SELECT key, value_json FROM session_metadata"
        ).fetchall())
        assert json.loads(metadata["schema_version"]) == 2
