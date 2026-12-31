import json
import uuid

from viewer.api_publisher import build_manifest, export_all_logits, prepare_outbox
from viewer.sqlite_store import ViewerSQLiteStore


def _completed_session(path):
    match_id = str(uuid.uuid4())
    store = ViewerSQLiteStore(path, match_id=match_id)
    store.set_metadata({
        "termination_status": "completed",
        "termination_reason": "engine_finished",
        "finished": True,
    })
    store.append_player_events([{
        "player_id": 0,
        "sequence_id": 1,
        "event_type": "action",
        "timestamp": "2026-12-30T10:00:00Z",
        "payload": {"action_name": "PASS", "action": [6, 0, 0, 0, 0, 0]},
    }])
    store.append_session_events([{
        "sequence_id": 1,
        "event_type": "match_started",
        "timestamp": "2026-12-30T09:00:00Z",
        "payload": {"seed": 42},
    }])
    store.append_decision_context([{
        "player_id": 0,
        "decision_sequence": 1,
        "player_decision_sequence": 1,
        "engine_match_id": 7,
        "engine_instance_id": "engine-a",
        "timestamp": "2026-12-30T10:00:00Z",
        "policy_input": {"action_masks": [[True, True]]},
        "policy_output": {"distributions": [{"head": "type", "logits": [0.1, 0.2]}]},
    }])
    store.append_decision_context([{
        "record_type": "policy_decision_context",
        "policy_input": {"action_masks": [[True, False]]},
        "policy_output": {"distributions": [{"head": "type", "logits": [0.4, -0.2]}]},
        # Deliberately no temporal identity: raw evidence must still be exported.
    }])
    store.close()
    return match_id


def test_prepare_outbox_is_idempotent_and_preserves_source_bytes(tmp_path):
    database = tmp_path / "viewer_session.sqlite3"
    match_id = _completed_session(database)

    first = prepare_outbox(database, expected_match_id=match_id)
    second = prepare_outbox(database, expected_match_id=match_id)

    assert first["inserted"] == 10
    assert second["inserted"] == 0
    assert first["total"] == second["total"] == 10
    assert second["pending"] == 10

    import sqlite3
    with sqlite3.connect(database) as connection:
        rows = connection.execute(
            "SELECT event_id, raw_line, raw_sha256 FROM api_publish_outbox ORDER BY event_id"
        ).fetchall()
    assert len({row[0] for row in rows}) == 10
    for _event_id, raw_line, digest in rows:
        assert json.loads(raw_line)["match"]["match_id"] == match_id
        import hashlib
        assert hashlib.sha256(raw_line).hexdigest() == digest


def test_oversized_player_event_remains_one_lossless_idempotent_event(tmp_path):
    import hashlib
    import sqlite3

    database = tmp_path / "viewer_session.sqlite3"
    match_id = _completed_session(database)
    original_blob = "x" * (300 * 1024)
    store = ViewerSQLiteStore(database, match_id=match_id)
    store.append_player_events([{
        "player_id": 0,
        "sequence_id": 55,
        "event_type": "action",
        "timestamp": "2026-12-30T10:00:55Z",
        "payload": {
            "action_name": "MOVE_BENCH",
            "decision_sequence": 55,
            "diagnostic_blob": original_blob,
        },
    }])
    store.close()

    first = prepare_outbox(database, expected_match_id=match_id)
    second = prepare_outbox(database, expected_match_id=match_id)
    assert second["inserted"] == 0

    with sqlite3.connect(database) as connection:
        row = connection.execute(
            "SELECT event_id, raw_line, raw_sha256 FROM api_publish_outbox "
            "WHERE source_table='player_events' AND source_key='0:55'"
        ).fetchone()

    event_id, raw_line, digest = row
    assert 256 * 1024 < len(raw_line) <= 1024 * 1024
    assert hashlib.sha256(raw_line).hexdigest() == digest
    event = json.loads(raw_line)
    assert event["event_type"] == "action.execution"
    assert event["identity"]["player_id"] == "viewer-player-0"
    assert event["identity"]["player_sequence"] == 55
    assert event["payload"]["payload"]["diagnostic_blob"] == original_blob

    with sqlite3.connect(database) as connection:
        retry = connection.execute(
            "SELECT event_id, raw_line, raw_sha256 FROM api_publish_outbox "
            "WHERE source_table='player_events' AND source_key='0:55'"
        ).fetchone()
    assert retry == (event_id, raw_line, digest)

def test_manifest_hashes_exact_envelope_bytes_and_sequence_domains(tmp_path):
    database = tmp_path / "viewer_session.sqlite3"
    _completed_session(database)
    prepare_outbox(database)

    import sqlite3
    with sqlite3.connect(database) as connection:
        rows = [
            (str(event_id), bytes(raw_line), str(digest))
            for event_id, raw_line, digest in connection.execute(
                "SELECT event_id, raw_line, raw_sha256 FROM api_publish_outbox"
            )
        ]
    manifest = build_manifest(rows)

    assert manifest["eventCount"] == 10
    assert manifest["globalSequence"] == {
        "sequenceMin": 1, "sequenceMax": 1, "sequenceCount": 1
    }
    assert len(manifest["players"]) == 1
    assert manifest["players"][0]["playerId"] == "viewer-player-0"
    # Decision-context and player-log sequences are distinct domains; only
    # player_events contributes to player_sequence in the API manifest.
    assert manifest["players"][0]["sequenceCount"] == 1
    assert len(manifest["eventsSha256"]) == 64



def test_full_logits_export_keeps_identity_missing_raw_decisions(tmp_path):
    database = tmp_path / "viewer_session.sqlite3"
    _completed_session(database)
    output = tmp_path / "full_export"

    result = export_all_logits(database, output)
    rows = [
        json.loads(line)
        for line in (output / "ppo_decision_logits_all.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    assert result["decisions"] == 2
    assert result["identity_missing"] == 1
    assert rows[0]["identity_status"] == "missing_or_invalid"
    assert rows[0]["raw_decision_context"]["policy_output"]["distributions"][0]["logits"] == [0.4, -0.2]
    assert rows[0]["audit_projection"] is None



def test_large_metadata_table_is_split_into_individual_bounded_events(tmp_path):
    import sqlite3

    database = tmp_path / "viewer_session.sqlite3"
    match_id = _completed_session(database)
    # The combined metadata is >256 KiB, while each individual value is safe.
    with sqlite3.connect(database) as connection:
        for index in range(4):
            connection.execute(
                "INSERT INTO session_metadata(key, value_json) VALUES(?, ?)",
                (f"large_{index}", json.dumps({"blob": "x" * 90_000})),
            )

    result = prepare_outbox(database, expected_match_id=match_id)
    assert result["pending"] == result["total"]
    with sqlite3.connect(database) as connection:
        metadata_rows = connection.execute(
            "SELECT source_key, raw_line FROM api_publish_outbox "
            "WHERE source_table='session_metadata' ORDER BY source_key"
        ).fetchall()

    assert len(metadata_rows) == 10
    assert all(key.startswith("metadata:") for key, _ in metadata_rows)
    assert all(len(raw_line) <= 256 * 1024 for _, raw_line in metadata_rows)
    values = [json.loads(raw_line)["payload"]["value"] for _, raw_line in metadata_rows]
    assert sum(1 for value in values if isinstance(value, dict) and "blob" in value) == 4



def test_oversized_metadata_value_is_chunked_losslessly_and_idempotently(tmp_path):
    import base64
    import hashlib
    import sqlite3

    database = tmp_path / "viewer_session.sqlite3"
    match_id = _completed_session(database)
    original_value = {"state": "á🙂", "blob": "x" * 420_000}
    original_json = json.dumps(original_value, ensure_ascii=False)
    with sqlite3.connect(database) as connection:
        connection.execute(
            "INSERT INTO session_metadata(key, value_json) VALUES(?, ?)",
            ("last_state", original_json),
        )

    first = prepare_outbox(database, expected_match_id=match_id)
    second = prepare_outbox(database, expected_match_id=match_id)
    assert first["inserted"] > 1
    assert second["inserted"] == 0

    with sqlite3.connect(database) as connection:
        rows = connection.execute(
            "SELECT source_key, event_id, raw_line, raw_sha256 FROM api_publish_outbox "
            "WHERE source_table='session_metadata' AND source_key LIKE 'metadata:last_state:chunk:%' "
            "ORDER BY source_key"
        ).fetchall()

    assert len(rows) > 1
    chunks = [json.loads(raw_line)["payload"] for _, _, raw_line, _ in rows]
    assert [item["chunk_index"] for item in chunks] == list(range(len(chunks)))
    assert all(item["chunk_count"] == len(chunks) for item in chunks)
    assert all(len(raw_line) <= 256 * 1024 for _, _, raw_line, _ in rows)
    assert all(hashlib.sha256(raw_line).hexdigest() == digest
               for _, _, raw_line, digest in rows)

    reconstructed = b"".join(
        base64.b64decode(item["value_base64"], validate=True) for item in chunks
    )
    assert reconstructed == original_json.encode("utf-8")
    assert hashlib.sha256(reconstructed).hexdigest() == chunks[0]["value_sha256"]
    assert json.loads(reconstructed) == original_value
    assert all(item["value_sha256"] == chunks[0]["value_sha256"] for item in chunks)

    with sqlite3.connect(database) as connection:
        first_ids = [row[1] for row in rows]
        retry_ids = [row[0] for row in connection.execute(
            "SELECT event_id FROM api_publish_outbox "
            "WHERE source_table='session_metadata' AND source_key LIKE 'metadata:last_state:chunk:%' "
            "ORDER BY source_key"
        )]
    assert retry_ids == first_ids


def test_oversized_session_event_is_chunked_losslessly_and_idempotently(tmp_path):
    import base64
    import hashlib
    import sqlite3

    database = tmp_path / "viewer_session.sqlite3"
    match_id = _completed_session(database)
    original_record = {
        "schema_version": 1,
        "match_id": match_id,
        "sequence_id": 11,
        "step": 10,
        "round": 5,
        "stage": 2,
        "event_type": "step_completed",
        "timestamp": "2026-12-30T10:01:00Z",
        "payload": {
            "before": {"players": [{"player_id": 0, "state": "á🙂"}]},
            "after": {"players": [{"player_id": 0, "state": "x" * (1400 * 1024)}]},
        },
    }
    original_json = json.dumps(original_record, ensure_ascii=False, separators=(",", ":"))
    with sqlite3.connect(database) as connection:
        connection.execute(
            "INSERT INTO session_events(match_id, sequence_id, timestamp, event_type, payload_json) "
            "VALUES(?, ?, ?, ?, ?)",
            (match_id, 11, original_record["timestamp"], "step_completed", original_json),
        )

    first = prepare_outbox(database, expected_match_id=match_id)
    second = prepare_outbox(database, expected_match_id=match_id)
    assert first["inserted"] > 1
    assert second["inserted"] == 0

    with sqlite3.connect(database) as connection:
        rows = connection.execute(
            "SELECT source_key, event_id, raw_line, raw_sha256 FROM api_publish_outbox "
            "WHERE source_table='session_events' AND source_key LIKE '11:chunk:%' "
            "ORDER BY source_key"
        ).fetchall()

    assert len(rows) > 1
    assert all(len(raw_line) <= 1024 * 1024 for _, _, raw_line, _ in rows)
    chunks = [json.loads(raw_line)["payload"] for _, _, raw_line, _ in rows]
    assert [item["chunk_index"] for item in chunks] == list(range(len(chunks)))
    assert all(item["chunk_count"] == len(chunks) for item in chunks)
    assert all(json.loads(raw_line)["event_type"] == "engine.event.chunk"
               for _, _, raw_line, _ in rows)
    assert all(hashlib.sha256(raw_line).hexdigest() == digest
               for _, _, raw_line, digest in rows)

    reconstructed = b"".join(
        base64.b64decode(item["payload_base64"], validate=True) for item in chunks
    )
    assert reconstructed == original_json.encode("utf-8")
    assert hashlib.sha256(reconstructed).hexdigest() == chunks[0]["payload_sha256"]
    assert json.loads(reconstructed) == original_record
    assert all(item["payload_sha256"] == chunks[0]["payload_sha256"] for item in chunks)

    with sqlite3.connect(database) as connection:
        first_ids = [row[1] for row in rows]
        retry_ids = [row[0] for row in connection.execute(
            "SELECT event_id FROM api_publish_outbox "
            "WHERE source_table='session_events' AND source_key LIKE '11:chunk:%' "
            "ORDER BY source_key"
        )]
    assert retry_ids == first_ids
