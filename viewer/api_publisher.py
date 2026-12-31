"""Manual publication helpers for completed Viewer SQLite sessions."""
from __future__ import annotations

import base64
import hashlib
import json
import sqlite3
import urllib.request
import urllib.error
import uuid
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from viewer.sqlite_audit_reader import ViewerSQLiteAuditReader
from scripts.export_ppo_decision_logits import build_rows, _identity

MAX_EVENTS = 256
MAX_LINE_BYTES = 1024 * 1024
MAX_METADATA_INLINE_BYTES = 256 * 1024
MAX_BODY_BYTES = 4 * 1024 * 1024


def _now():
    return datetime.now(timezone.utc).isoformat()


def _compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


def _positive(value):
    return value if type(value) is int and value > 0 else None


def _timestamp(value):
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return None
    return value


def _event_type(table, original):
    if table == "session_metadata":
        return "match.metadata"
    if table == "decision_context":
        return "ppo.decision"
    if table == "composition_diagnostics" or table == "persistence_errors":
        return "diagnostic.recorded"
    if table == "strategic_direction_pivots":
        return "strategy.observed"
    value = str(original or "").lower()
    if table == "player_events":
        if value in {"action", "action_execution", "action.execution", "action_rejected", "action_failed"}:
            return "action.execution"
        if value in {"strategy", "strategy_observed", "strategy.observed"}:
            return "strategy.observed"
        if value in {"economy", "economy_observed", "economy.observed"}:
            return "economy.observed"
        if value in {"reward", "reward_recorded", "reward.recorded"}:
            return "reward.recorded"
        if value in {"diagnostic_warning", "diagnostic_error", "diagnostic.recorded"}:
            return "diagnostic.recorded"
        if value in {"player_joined", "player.joined"}:
            return "player.joined"
        return "player.event"
    if table == "session_events":
        if value == "session_event_chunk":
            return "engine.event.chunk"
        if value in {"match_started", "session_started", "match.started"}:
            return "match.started"
        if value in {"match_metadata", "match.metadata", "match_finished", "session_terminated"}:
            return "match.metadata"
        return "engine.event"
    return "diagnostic.recorded"


def _envelope(match_id, table, key, payload, original=None, player=None,
              global_seq=None, player_seq=None, decision_seq=None,
              engine_instance=None, engine_match=None, timestamp=None):
    event = {
        "schema_version": "1.0",
        "event_id": str(uuid.uuid4()),
        "event_type": _event_type(table, original),
        "producer": {"name": "tft-manager-viewer", "session_id": match_id},
        "match": {"match_id": match_id},
        "payload": payload,
    }
    occurred = _timestamp(timestamp)
    if occurred:
        event["occurred_at"] = occurred
    if engine_instance is not None:
        event["match"]["engine_instance_id"] = str(engine_instance)
    if engine_match is not None:
        event["match"]["engine_match_id"] = str(engine_match)
    identity = {}
    if player is not None:
        identity["player_id"] = f"viewer-player-{int(player)}"
    for key_name, value in (
        ("global_sequence", global_seq),
        ("player_sequence", player_seq),
        ("decision_sequence", decision_seq),
    ):
        normalized = _positive(value)
        if normalized is not None:
            identity[key_name] = normalized
    if identity:
        event["identity"] = identity
    return event


def _metadata_records(match_id, metadata_key, value_json):
    """Yield one metadata event, or lossless bounded chunks for a large value."""
    metadata_key = str(metadata_key)
    value = json.loads(value_json)
    payload = {"metadata_key": metadata_key, "value": value}
    candidate = _envelope(match_id, "session_metadata", metadata_key, payload)
    if len(_compact(candidate)) <= MAX_METADATA_INLINE_BYTES:
        yield (
            "session_metadata", f"metadata:{metadata_key}", None, payload,
            None, None, None, None, None, None, None,
        )
        return

    # Keep oversized metadata values in conservative 150 KiB chunks. Base64 preserves
    # the exact UTF-8 bytes stored in value_json, including formatting and
    # Unicode, and can be reassembled without parsing/re-serializing the value.
    raw_value = value_json.encode("utf-8")
    digest = hashlib.sha256(raw_value).hexdigest()
    chunk_size = 150 * 1024
    chunks = [
        raw_value[offset:offset + chunk_size]
        for offset in range(0, len(raw_value), chunk_size)
    ]
    for index, chunk in enumerate(chunks):
        chunk_payload = {
            "metadata_key": metadata_key,
            "metadata_encoding": "base64-json-utf8",
            "chunk_index": index,
            "chunk_count": len(chunks),
            "value_bytes": len(raw_value),
            "value_sha256": digest,
            "value_base64": base64.b64encode(chunk).decode("ascii"),
        }
        yield (
            "session_metadata",
            f"metadata:{metadata_key}:chunk:{index:06d}",
            None, chunk_payload, None, None, None, None, None, None, None,
        )



def _session_event_records(match_id, rowid, sequence, timestamp, original_type,
                           raw_payload):
    """Keep normal events intact; transport oversized rows as verifiable chunks."""
    payload = json.loads(raw_payload)
    candidate = _envelope(
        match_id, "session_events", str(rowid), payload, original_type,
        global_seq=sequence, timestamp=timestamp,
    )
    if len(_compact(candidate)) <= MAX_LINE_BYTES:
        yield (
            "session_events", str(rowid), original_type, payload, None,
            sequence, None, None, None, None, timestamp,
        )
        return

    raw = raw_payload.encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    chunk_size = 150 * 1024
    chunks = [raw[offset:offset + chunk_size]
              for offset in range(0, len(raw), chunk_size)]
    for index, chunk in enumerate(chunks):
        chunk_payload = {
            "source_event_id": str(rowid),
            "source_event_type": str(original_type or ""),
            "source_sequence": sequence,
            "payload_encoding": "base64-json-utf8",
            "chunk_index": index,
            "chunk_count": len(chunks),
            "payload_bytes": len(raw),
            "payload_sha256": digest,
            "payload_base64": base64.b64encode(chunk).decode("ascii"),
        }
        yield (
            "session_events", f"{rowid}:chunk:{index:06d}",
            "session_event_chunk", chunk_payload, None,
            None, None, None, None, None, timestamp,
        )


def _records(db, match_id, *, include_metadata=True):
    # Mutable session metadata is deferred until finalization. Publishing it
    # while the match is running would freeze values under immutable outbox keys.
    if include_metadata:
        for metadata_key, value_json in db.execute(
            "SELECT key,value_json FROM session_metadata ORDER BY key"
        ):
            yield from _metadata_records(match_id, metadata_key, value_json)

    queries = [
        ("player_events",
         "SELECT player_id,sequence_id,timestamp,event_type,payload_json FROM player_events WHERE match_id=? ORDER BY player_id,sequence_id"),
        ("session_events",
         "SELECT id,sequence_id,timestamp,event_type,payload_json FROM session_events WHERE match_id=? ORDER BY id"),
    ]
    for table, sql in queries:
        for row in db.execute(sql, (match_id,)):
            if table == "player_events":
                player, seq, stamp, typ, raw = row
                payload = json.loads(raw)
                nested = payload.get("payload")
                nested = nested if isinstance(nested, dict) else {}
                decision_sequence = payload.get("decision_sequence")
                if decision_sequence is None:
                    decision_sequence = nested.get("decision_sequence")
                engine_instance = payload.get("engine_instance_id")
                if engine_instance is None:
                    engine_instance = nested.get("engine_instance_id")
                engine_match = payload.get("engine_match_id")
                if engine_match is None:
                    engine_match = nested.get("engine_match_id")
                yield (
                    table, f"{player}:{seq}", typ, payload, player, None, seq,
                    decision_sequence, engine_instance, engine_match, stamp,
                )
            else:
                rowid, seq, stamp, typ, raw = row
                yield from _session_event_records(
                    match_id, rowid, seq, stamp, typ, raw
                )

    for row in db.execute(
        "SELECT id,player_id,decision_sequence,player_decision_sequence,engine_match_id,engine_instance_id,timestamp,payload_json FROM decision_context WHERE match_id=? ORDER BY id",
        (match_id,),
    ):
        rid, player, decision, pseq, ematch, einst, stamp, raw = row
        payload = json.loads(raw)
        policy_output = payload.get("policy_output")
        if isinstance(policy_output, dict):
            strategy_decision = policy_output.get("strategy_decision")
            if isinstance(strategy_decision, dict):
                active_strategy = strategy_decision.get("active_strategy")
                sampled_strategy = strategy_decision.get("sampled_strategy")
                if isinstance(active_strategy, str) and active_strategy:
                    if not isinstance(payload.get("active_strategy"), str) or not payload.get("active_strategy"):
                        payload["active_strategy"] = active_strategy
                elif (
                    strategy_decision.get("decision_valid") is True
                    and isinstance(sampled_strategy, str) and sampled_strategy
                ):
                    if not isinstance(payload.get("strategy"), str) or not payload.get("strategy"):
                        payload["strategy"] = sampled_strategy
        yield ("decision_context", str(rid), "ppo.decision", payload, player, None, None, decision, einst, ematch, stamp)

    for row in db.execute(
        "SELECT id,player_id,sequence,engine_match_id,timestamp,payload_json FROM composition_diagnostics WHERE match_id=? ORDER BY id",
        (match_id,),
    ):
        rid, player, seq, ematch, stamp, raw = row
        yield ("composition_diagnostics", str(rid), "diagnostic.recorded", json.loads(raw), player, None, None, None, None, ematch, stamp)

    for row in db.execute(
        "SELECT id,player_id,sequence,payload_json FROM strategic_direction_pivots WHERE match_id=? ORDER BY id",
        (match_id,),
    ):
        rid, player, seq, raw = row
        yield ("strategic_direction_pivots", str(rid), "strategy.observed", json.loads(raw), player, None, None, None, None, None, None)

    for row in db.execute(
        "SELECT id,artifact_type,source_sequence,error,raw_payload FROM persistence_errors WHERE match_id=? ORDER BY id",
        (match_id,),
    ):
        rid, kind, seq, error, raw = row
        yield ("persistence_errors", str(rid), "diagnostic.recorded",
               {"artifact_type": kind, "source_sequence": seq, "error": error, "raw_payload": raw},
               None, None, None, None, None, None, None)


def prepare_outbox(database, expected_match_id=None, *, allow_in_progress=False,
                   include_metadata=True):
    path = Path(database).expanduser().resolve()
    with ViewerSQLiteAuditReader(
        path, require_completed=not allow_in_progress,
        expected_match_id=expected_match_id, verify_integrity=not allow_in_progress,
    ) as reader:
        match_id = reader.match_id
        try:
            uuid.UUID(match_id)
        except (ValueError, TypeError, AttributeError) as exc:
            raise ValueError("match_id do SQLite não é UUID; a API v1 exige UUID e o publicador não irá inventar outra identidade.") from exc
        metadata = reader.session_metadata
        counts = reader.counts()
    if (not allow_in_progress and
            metadata.get("termination_status") not in {"completed", "finished", "terminated"}
            and not metadata.get("finished")):
        raise ValueError("Somente partidas encerradas podem ser publicadas.")
    db = sqlite3.connect(str(path), timeout=30)
    try:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS api_publish_outbox (
          event_id TEXT PRIMARY KEY, match_id TEXT NOT NULL,
          source_table TEXT NOT NULL, source_key TEXT NOT NULL,
          event_type TEXT NOT NULL, raw_line BLOB NOT NULL,
          raw_sha256 TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'pending',
          server_status TEXT, updated_at TEXT NOT NULL,
          UNIQUE(match_id,source_table,source_key)
        );
        CREATE INDEX IF NOT EXISTS idx_api_publish_pending
          ON api_publish_outbox(match_id,status,event_id);
        """)
        inserted = 0
        processed = 0
        for rec in _records(db, match_id, include_metadata=include_metadata):
            processed += 1
            table, key, original, payload, player, gseq, pseq, dseq, einst, ematch, stamp = rec
            event = _envelope(match_id, table, key, payload, original, player,
                              gseq, pseq, dseq, einst, ematch, stamp)
            line = _compact(event)
            if len(line) > MAX_LINE_BYTES:
                raise ValueError(f"Evento {table}/{key} excede 1 MiB.")
            digest = hashlib.sha256(line).hexdigest()
            old = db.execute(
                "SELECT raw_line FROM api_publish_outbox WHERE match_id=? AND source_table=? AND source_key=?",
                (match_id, table, key),
            ).fetchone()
            if old:
                old_event = json.loads(bytes(old[0]))
                new_event = dict(event)
                old_event.pop("event_id", None)
                new_event.pop("event_id", None)
                if _compact(old_event) != _compact(new_event):
                    raise ValueError(f"Origem {table}/{key} mudou após entrar na outbox.")
                continue
            db.execute(
                "INSERT INTO api_publish_outbox(event_id,match_id,source_table,source_key,event_type,raw_line,raw_sha256,status,updated_at) VALUES(?,?,?,?,?,?,?,'pending',?)",
                (event["event_id"], match_id, table, key, event["event_type"],
                 sqlite3.Binary(line), digest, _now()),
            )
            inserted += 1
            # Keep the SQLite writer lock short so live capture can continue
            # committing its own rows while the publisher prepares the outbox.
            if processed % 32 == 0:
                db.commit()
        db.commit()
        total = db.execute("SELECT COUNT(*) FROM api_publish_outbox WHERE match_id=?", (match_id,)).fetchone()[0]
        pending = db.execute("SELECT COUNT(*) FROM api_publish_outbox WHERE match_id=? AND status!='confirmed'", (match_id,)).fetchone()[0]
        return {"match_id": match_id, "inserted": inserted, "total": total,
                "pending": pending, "sqlite_counts": counts, "database": str(path)}
    except BaseException:
        db.rollback()
        raise
    finally:
        db.close()


def _batches(rows):
    batch, size = [], 0
    for row in rows:
        amount = len(row[1]) + 1
        if batch and (len(batch) >= MAX_EVENTS or size + amount > MAX_BODY_BYTES):
            yield batch
            batch, size = [], 0
        batch.append(row)
        size += amount
    if batch:
        yield batch


def _post(url, body, token, content_type):
    headers = {"Content-Type": content_type, "Accept": "application/json",
               "ngrok-skip-browser-warning": "true"}
    if token:
        headers["X-Ingest-Token"] = token
    request = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            raw = response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read(4096).decode("utf-8", errors="replace")
        raise RuntimeError(f"API HTTP {exc.code}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RuntimeError(f"Falha de transporte: {exc}") from exc
    try:
        result = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuntimeError("API retornou JSON inválido.") from exc
    if not isinstance(result, dict):
        raise RuntimeError("Resposta da API precisa ser objeto JSON.")
    return result


def build_manifest(rows):
    decoded = [(eid, bytes(raw), digest, json.loads(bytes(raw))) for eid, raw, digest in rows]
    global_lines = "".join(f"{eid}:{digest}\n" for eid, _, digest, _ in sorted(decoded))
    event_types = Counter(event["event_type"] for _, _, _, event in decoded)
    global_seq = [event["identity"]["global_sequence"] for _, _, _, event in decoded
                  if isinstance(event.get("identity"), dict)
                  and _positive(event["identity"].get("global_sequence"))]
    grouped = defaultdict(list)
    for item in decoded:
        identity = item[3].get("identity")
        if isinstance(identity, dict) and isinstance(identity.get("player_id"), str):
            grouped[identity["player_id"]].append(item)
    if len(grouped) > 8:
        raise ValueError("Manifesto excede oito jogadores.")
    players = []
    for player_id, items in sorted(grouped.items()):
        seqs = [item[3]["identity"]["player_sequence"] for item in items
                if _positive(item[3].get("identity", {}).get("player_sequence"))]
        lines = "".join(f"{eid}:{digest}\n" for eid, _, digest, _ in sorted(items))
        players.append({
            "playerId": player_id, "eventCount": len(items),
            "sequenceMin": min(seqs) if seqs else 0,
            "sequenceMax": max(seqs) if seqs else 0,
            "sequenceCount": len(seqs),
            "eventsSha256": hashlib.sha256(lines.encode("utf-8")).hexdigest(),
        })
    return {
        "version": "1.0", "eventCount": len(decoded),
        "eventsSha256": hashlib.sha256(global_lines.encode("utf-8")).hexdigest(),
        "eventTypes": dict(sorted(event_types.items())),
        "globalSequence": {
            "sequenceMin": min(global_seq) if global_seq else 0,
            "sequenceMax": max(global_seq) if global_seq else 0,
            "sequenceCount": len(global_seq),
        },
        "players": players,
    }



def publish_pending_events(database, base_url, token=None, expected_match_id=None,
                           progress=None):
    """Publish only newly persisted immutable records; never finalize a live match."""
    base = base_url.rstrip("/")
    if not base.startswith(("https://", "http://")):
        raise ValueError("URL da API inválida.")
    prepared = prepare_outbox(
        database, expected_match_id, allow_in_progress=True,
        include_metadata=False,
    )
    db = sqlite3.connect(str(Path(database).expanduser().resolve()), timeout=30)
    try:
        pending = [(str(eid), bytes(raw), str(digest)) for eid, raw, digest in db.execute(
            "SELECT event_id,raw_line,raw_sha256 FROM api_publish_outbox "
            "WHERE match_id=? AND status!='confirmed' ORDER BY event_id",
            (prepared["match_id"],))]
        confirmed = 0
        batches = list(_batches(pending))
        for index, batch in enumerate(batches, 1):
            body = b"".join(line + b"\\n" for _, line, _ in batch)
            response = _post(base + "/api/v1/ingest/events", body, token,
                             "application/x-ndjson; charset=utf-8")
            results = response.get("results")
            if not isinstance(results, list):
                raise RuntimeError("Resposta da ingestão sem resultados por evento.")
            by_id = {
                str(item.get("event_id") or item.get("eventId")): item
                for item in results if isinstance(item, dict)
                and (item.get("event_id") or item.get("eventId"))
            }
            for event_id, _, _ in batch:
                status = by_id.get(event_id, {}).get("status")
                if status not in {"persisted", "duplicate"}:
                    db.execute(
                        "UPDATE api_publish_outbox SET status='pending',server_status=?,updated_at=? WHERE event_id=?",
                        (str(status or "missing_result"), _now(), event_id),
                    )
                    db.commit()
                    raise RuntimeError(
                        f"Evento {event_id} não confirmado (status={status!r})."
                    )
                db.execute(
                    "UPDATE api_publish_outbox SET status='confirmed',server_status=?,updated_at=? WHERE event_id=?",
                    (status, _now(), event_id),
                )
                confirmed += 1
            db.commit()
            if progress:
                progress(f"Lote ao vivo {index}/{len(batches)} confirmado.")
        pending_count = db.execute(
            "SELECT COUNT(*) FROM api_publish_outbox WHERE match_id=? AND status!='confirmed'",
            (prepared["match_id"],),
        ).fetchone()[0]
        return {**prepared, "confirmed_now": confirmed,
                "pending": int(pending_count), "finalized": False}
    finally:
        db.close()


def publish_session(database, base_url, token=None, expected_match_id=None, progress=None):
    base = base_url.rstrip("/")
    if not base.startswith(("https://", "http://")):
        raise ValueError("URL da API inválida.")
    prepared = prepare_outbox(database, expected_match_id)
    db = sqlite3.connect(str(Path(database).expanduser().resolve()), timeout=30)
    try:
        pending = [(str(eid), bytes(raw), str(digest)) for eid, raw, digest in db.execute(
            "SELECT event_id,raw_line,raw_sha256 FROM api_publish_outbox WHERE match_id=? AND status!='confirmed' ORDER BY event_id",
            (prepared["match_id"],))]
        batches = list(_batches(pending))
        confirmed = 0
        for index, batch in enumerate(batches, 1):
            body = b"".join(line + b"\n" for _, line, _ in batch)
            response = _post(base + "/api/v1/ingest/events", body, token,
                             "application/x-ndjson; charset=utf-8")
            results = response.get("results")
            if not isinstance(results, list):
                raise RuntimeError("Resposta da ingestão sem resultados por evento.")
            by_id = {
                str(item.get("event_id") or item.get("eventId")): item
                for item in results
                if isinstance(item, dict) and (item.get("event_id") or item.get("eventId"))
            }
            for event_id, _, _ in batch:
                status = by_id.get(event_id, {}).get("status")
                if status not in {"persisted", "duplicate"}:
                    db.execute("UPDATE api_publish_outbox SET status='pending',server_status=?,updated_at=? WHERE event_id=?",
                               (str(status or "missing_result"), _now(), event_id))
                    db.commit()
                    raise RuntimeError(f"Evento {event_id} não confirmado (status={status!r}).")
                db.execute("UPDATE api_publish_outbox SET status='confirmed',server_status=?,updated_at=? WHERE event_id=?",
                           (status, _now(), event_id))
                confirmed += 1
            db.commit()
            if progress:
                progress(f"Lote {index}/{len(batches)} confirmado.")
        unconfirmed = db.execute(
            "SELECT COUNT(*) FROM api_publish_outbox WHERE match_id=? AND status!='confirmed'",
            (prepared["match_id"],)).fetchone()[0]
        if unconfirmed:
            raise RuntimeError(f"{unconfirmed} eventos sem confirmação.")
        all_rows = [(str(eid), bytes(raw), str(digest)) for eid, raw, digest in db.execute(
            "SELECT event_id,raw_line,raw_sha256 FROM api_publish_outbox WHERE match_id=? ORDER BY event_id",
            (prepared["match_id"],))]
        manifest = build_manifest(all_rows)
        final = _post(
            base + f"/api/v1/ingest/matches/{prepared['match_id']}/finalize",
            _compact(manifest), token, "application/json")
        db.execute("""
          CREATE TABLE IF NOT EXISTS api_publish_finalization (
            match_id TEXT PRIMARY KEY, manifest_json TEXT NOT NULL,
            response_json TEXT NOT NULL, updated_at TEXT NOT NULL)
        """)
        db.execute(
            "INSERT INTO api_publish_finalization VALUES(?,?,?,?) ON CONFLICT(match_id) DO UPDATE SET manifest_json=excluded.manifest_json,response_json=excluded.response_json,updated_at=excluded.updated_at",
            (prepared["match_id"], _compact(manifest).decode("utf-8"),
             json.dumps(final, ensure_ascii=False, separators=(",", ":")), _now()))
        db.commit()
        return {**prepared, "confirmed_now": confirmed,
                "manifest": manifest, "finalization": final}
    finally:
        db.close()


def export_all_logits(database, output_dir):
    """Export every canonical decision context, including identity-deficient rows."""
    import csv

    output = Path(output_dir).expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)
    with ViewerSQLiteAuditReader(database, require_completed=True) as reader:
        raw_records = [
            record for record in reader.iter_decision_context()
            if record.get("record_type") in (None, "policy_decision_context")
        ]
        projected_rows, summary = build_rows(reader)

    projections = defaultdict(list)
    for row in projected_rows:
        key = (
            row.get("player_id"), row.get("engine_match_id"),
            row.get("decision_sequence"), row.get("player_decision_sequence"),
        )
        projections[key].append(row)

    exported = []
    identity_valid = 0
    identity_missing = 0
    for record in raw_records:
        identity = _identity(record)
        projection = None
        if identity is None:
            identity_missing += 1
        else:
            identity_valid += 1
            candidates = projections.get(identity, [])
            if candidates:
                projection = candidates.pop(0)
        exported.append({
            "identity_status": "valid" if identity is not None else "missing_or_invalid",
            "raw_decision_context": record,
            "audit_projection": projection,
        })

    jsonl = output / "ppo_decision_logits_all.jsonl"
    csv_path = output / "ppo_decision_logits_all.csv"
    report = output / "ppo_decision_logits_all.md"
    with jsonl.open("w", encoding="utf-8", newline="\n") as handle:
        for row in exported:
            handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n")
    columns = [
        "identity_status", "player_id", "engine_match_id", "decision_sequence",
        "player_decision_sequence", "round", "stage", "raw_policy_input",
        "raw_policy_output", "action_projection", "strategy_projection",
        "executed_action_name", "execution_source", "execution_matches_policy",
        "event_match_count",
    ]
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for item in exported:
            raw = item["raw_decision_context"]
            projection = item["audit_projection"] or {}
            writer.writerow({
                "identity_status": item["identity_status"],
                "player_id": raw.get("player_id"),
                "engine_match_id": raw.get("engine_match_id"),
                "decision_sequence": raw.get("decision_sequence"),
                "player_decision_sequence": raw.get("player_decision_sequence"),
                "round": raw.get("round"), "stage": raw.get("stage"),
                "raw_policy_input": json.dumps(raw.get("policy_input"), ensure_ascii=False),
                "raw_policy_output": json.dumps(raw.get("policy_output"), ensure_ascii=False),
                "action_projection": json.dumps(projection.get("action"), ensure_ascii=False),
                "strategy_projection": json.dumps(projection.get("strategy"), ensure_ascii=False),
                "executed_action_name": projection.get("executed_action_name"),
                "execution_source": projection.get("execution_source"),
                "execution_matches_policy": projection.get("execution_matches_policy"),
                "event_match_count": projection.get("event_match_count"),
            })
    coverage = summary.get("reconciliation", {})
    report.write_text("\n".join([
        "# Exportação integral de decisões PPO", "",
        f"- Match: {summary.get('match_id')}",
        f"- Contextos canônicos exportados: {len(exported)}",
        f"- Contextos com identidade utilizável: {identity_valid}",
        f"- Contextos sem identidade utilizável: {identity_missing}",
        "- Filtro econômico: nenhum.",
        "- JSONL preserva o contexto original completo e acrescenta a projeção de auditoria quando a identidade permite reconciliação.",
        f"- Eventos de execução correspondentes: {coverage.get('event_matched', 0)}",
        f"- Eventos sem correspondência: {coverage.get('event_unmatched', 0)}",
        f"- Correspondências ambíguas: {coverage.get('event_ambiguous', 0)}",
        f"- Evidência logits/máscara completa: {coverage.get('action_evidence_complete', 0)}",
        f"- Evidência logits/máscara parcial: {coverage.get('action_evidence_partial', 0)}",
        f"- Evidência logits/máscara ausente: {coverage.get('action_evidence_not_persisted', 0)}",
        "",
        "Identidades ausentes ou inválidas são preservadas no JSONL sem inventar correlações. O relatório de cobertura distingue essas linhas das decisões reconciliadas.",
        "",
    ]), encoding="utf-8")
    return {
        "decisions": len(exported), "identity_valid": identity_valid,
        "identity_missing": identity_missing, "jsonl": str(jsonl),
        "csv": str(csv_path), "report": str(report),
        "reconciliation": coverage,
    }
