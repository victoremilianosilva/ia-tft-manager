"""SQLite persistence for structured Viewer session evidence.

The Viewer writes human-readable per-player .tft timelines and stores every
machine-readable artifact in one session database. No JSON/JSONL sidecars are
created by the live-session path.
"""
from __future__ import annotations

import json
import math
import sqlite3
import threading
from pathlib import Path
from typing import Any, Iterable, Mapping

SCHEMA_VERSION = 1


def _normalize_json(value: Any) -> Any:
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, Mapping):
        return {str(key): _normalize_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_normalize_json(item) for item in value]
    if hasattr(value, "tolist"):
        return _normalize_json(value.tolist())
    if hasattr(value, "item"):
        return _normalize_json(value.item())
    return value


def _json(value: Any) -> str:
    return json.dumps(
        _normalize_json(value), ensure_ascii=False,
        separators=(",", ":"), allow_nan=False
    )


class ViewerSQLiteStore:
    """Thread-safe, session-scoped SQLite writer with explicit batch transactions."""

    def __init__(self, path: str | Path, *, match_id: str):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.match_id = str(match_id)
        self._lock = threading.RLock()
        self._closed = False
        self._connection = sqlite3.connect(
            str(self.path), timeout=30.0, check_same_thread=False
        )
        self._connection.execute("PRAGMA busy_timeout=30000")
        self._connection.execute("PRAGMA foreign_keys=ON")
        self._connection.execute("PRAGMA journal_mode=WAL")
        # FULL is intentional: Viewer evidence must survive a successful commit.
        self._connection.execute("PRAGMA synchronous=FULL")
        self._create_schema()
        self.set_metadata({
            "schema_version": SCHEMA_VERSION,
            "match_id": self.match_id,
            "status": "running",
        })

    def _create_schema(self) -> None:
        with self._lock:
            self._connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS session_metadata (
                    key TEXT PRIMARY KEY,
                    value_json TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS player_events (
                    match_id TEXT NOT NULL,
                    player_id INTEGER NOT NULL,
                    sequence_id INTEGER NOT NULL,
                    step INTEGER,
                    round INTEGER,
                    stage INTEGER,
                    event_type TEXT,
                    timestamp TEXT,
                    tag TEXT,
                    payload_json TEXT NOT NULL,
                    PRIMARY KEY (match_id, player_id, sequence_id)
                );

                CREATE TABLE IF NOT EXISTS session_events (
                    id INTEGER PRIMARY KEY,
                    match_id TEXT NOT NULL,
                    sequence_id INTEGER NOT NULL,
                    step INTEGER,
                    round INTEGER,
                    stage INTEGER,
                    event_type TEXT,
                    timestamp TEXT,
                    payload_json TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS decision_context (
                    id INTEGER PRIMARY KEY,
                    match_id TEXT NOT NULL,
                    player_id INTEGER,
                    decision_sequence INTEGER,
                    player_decision_sequence INTEGER,
                    engine_match_id INTEGER,
                    engine_instance_id TEXT,
                    round INTEGER,
                    stage INTEGER,
                    timestamp TEXT,
                    payload_json TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS composition_diagnostics (
                    id INTEGER PRIMARY KEY,
                    match_id TEXT NOT NULL,
                    engine_match_id INTEGER,
                    player_id INTEGER,
                    round INTEGER,
                    sequence INTEGER,
                    timestamp TEXT,
                    payload_json TEXT NOT NULL,
                    raw_payload TEXT
                );

                CREATE TABLE IF NOT EXISTS strategic_direction_pivots (
                    id INTEGER PRIMARY KEY,
                    match_id TEXT NOT NULL,
                    player_id INTEGER,
                    round INTEGER,
                    sequence INTEGER,
                    payload_json TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS persistence_errors (
                    id INTEGER PRIMARY KEY,
                    match_id TEXT NOT NULL,
                    artifact_type TEXT NOT NULL,
                    source_sequence INTEGER,
                    error TEXT NOT NULL,
                    raw_payload TEXT
                );

                CREATE UNIQUE INDEX IF NOT EXISTS uq_session_events_sequence
                    ON session_events(match_id, sequence_id);
                CREATE UNIQUE INDEX IF NOT EXISTS uq_decision_context_player_sequence
                    ON decision_context(match_id, engine_instance_id, engine_match_id, player_id, player_decision_sequence)
                    WHERE engine_instance_id IS NOT NULL AND engine_match_id IS NOT NULL
                      AND player_id IS NOT NULL AND player_decision_sequence IS NOT NULL;
                CREATE UNIQUE INDEX IF NOT EXISTS uq_decision_context_global_sequence
                    ON decision_context(match_id, engine_match_id, decision_sequence)
                    WHERE engine_match_id IS NOT NULL AND decision_sequence IS NOT NULL;
                CREATE UNIQUE INDEX IF NOT EXISTS uq_composition_diagnostic_identity
                    ON composition_diagnostics(match_id, engine_match_id, player_id, sequence)
                    WHERE engine_match_id IS NOT NULL AND player_id IS NOT NULL AND sequence IS NOT NULL;
                CREATE UNIQUE INDEX IF NOT EXISTS uq_strategic_pivot_identity
                    ON strategic_direction_pivots(match_id, player_id, sequence)
                    WHERE player_id IS NOT NULL AND sequence IS NOT NULL;

                CREATE INDEX IF NOT EXISTS idx_player_events_player_sequence
                    ON player_events(match_id, player_id, sequence_id);
                CREATE INDEX IF NOT EXISTS idx_session_events_sequence
                    ON session_events(match_id, sequence_id);
                CREATE INDEX IF NOT EXISTS idx_decision_context_identity
                    ON decision_context(match_id, engine_match_id, player_id, player_decision_sequence);
                CREATE INDEX IF NOT EXISTS idx_decision_context_global_sequence
                    ON decision_context(match_id, decision_sequence);
                CREATE INDEX IF NOT EXISTS idx_composition_identity
                    ON composition_diagnostics(match_id, engine_match_id, player_id, sequence);
                CREATE INDEX IF NOT EXISTS idx_pivot_identity
                    ON strategic_direction_pivots(match_id, player_id, sequence);
                """
            )
            self._connection.commit()

    def _ensure_open(self) -> None:
        if self._closed:
            raise RuntimeError("Viewer SQLite store is already closed.")

    def set_metadata(self, values: Mapping[str, Any]) -> None:
        rows = [(str(key), _json(value)) for key, value in values.items()]
        if not rows:
            return
        with self._lock:
            self._ensure_open()
            with self._connection:
                self._connection.executemany(
                    """
                    INSERT INTO session_metadata(key, value_json) VALUES (?, ?)
                    ON CONFLICT(key) DO UPDATE SET value_json=excluded.value_json
                    """,
                    rows,
                )

    def append_player_events(self, events: Iterable[Mapping[str, Any]]) -> int:
        rows = []
        for event in events:
            player_id = event.get("player_id")
            sequence_id = event.get("sequence_id")
            if type(player_id) is not int or type(sequence_id) is not int:
                raise ValueError("Player event requires integer player_id and sequence_id.")
            rows.append((
                self.match_id, player_id, sequence_id, event.get("step"),
                event.get("round"), event.get("stage"), event.get("event_type"),
                event.get("timestamp_iso") or event.get("timestamp"), event.get("tag"),
                _json(dict(event)),
            ))
        if not rows:
            return 0
        with self._lock:
            self._ensure_open()
            with self._connection:
                self._connection.executemany(
                    """
                    INSERT INTO player_events(
                        match_id, player_id, sequence_id, step, round, stage,
                        event_type, timestamp, tag, payload_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(match_id, player_id, sequence_id) DO UPDATE SET
                        step=excluded.step, round=excluded.round, stage=excluded.stage,
                        event_type=excluded.event_type, timestamp=excluded.timestamp,
                        tag=excluded.tag, payload_json=excluded.payload_json
                    """,
                    rows,
                )
        return len(rows)

    def append_session_events(self, records: Iterable[Mapping[str, Any]]) -> int:
        rows = [(
            self.match_id, record.get("sequence_id"), record.get("step"),
            record.get("round"), record.get("stage"), record.get("event_type"),
            record.get("timestamp"), _json(dict(record)),
        ) for record in records]
        if not rows:
            return 0
        with self._lock:
            self._ensure_open()
            with self._connection:
                self._connection.executemany(
                    """
                    INSERT OR IGNORE INTO session_events(
                        match_id, sequence_id, step, round, stage, event_type,
                        timestamp, payload_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    rows,
                )
        return len(rows)

    def append_decision_context(self, records: Iterable[Mapping[str, Any]]) -> int:
        rows = []
        for record in records:
            rows.append((
                self.match_id, record.get("player_id"), record.get("decision_sequence"),
                record.get("player_decision_sequence"), record.get("engine_match_id"),
                record.get("engine_instance_id"), record.get("round"), record.get("stage"),
                record.get("timestamp"), _json(dict(record)),
            ))
        if not rows:
            return 0
        with self._lock:
            self._ensure_open()
            with self._connection:
                self._connection.executemany(
                    """
                    INSERT OR IGNORE INTO decision_context(
                        match_id, player_id, decision_sequence, player_decision_sequence,
                        engine_match_id, engine_instance_id, round, stage, timestamp, payload_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    rows,
                )
        return len(rows)

    def append_composition_diagnostics(
        self, record: Mapping[str, Any], *, raw_payload: str | None = None
    ) -> None:
        self.append_composition_diagnostics_batch([(record, raw_payload)])

    def append_composition_diagnostics_batch(
        self, records: Iterable[tuple[Mapping[str, Any], str | None]]
    ) -> int:
        rows = [(
            self.match_id, record.get("engine_match_id"), record.get("player_id"),
            record.get("round"), record.get("sequence"), record.get("timestamp"),
            _json(dict(record)), raw_payload,
        ) for record, raw_payload in records]
        if not rows:
            return 0
        with self._lock:
            self._ensure_open()
            with self._connection:
                self._connection.executemany(
                    """
                    INSERT OR IGNORE INTO composition_diagnostics(
                        match_id, engine_match_id, player_id, round, sequence,
                        timestamp, payload_json, raw_payload
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    rows,
                )
        return len(rows)

    def append_strategic_pivots(self, records: Iterable[Mapping[str, Any]]) -> int:
        rows = [(
            self.match_id, record.get("player_id"), record.get("round"),
            record.get("sequence"), _json(dict(record)),
        ) for record in records]
        if not rows:
            return 0
        with self._lock:
            self._ensure_open()
            with self._connection:
                self._connection.executemany(
                    """
                    INSERT OR IGNORE INTO strategic_direction_pivots(
                        match_id, player_id, round, sequence, payload_json
                    ) VALUES (?, ?, ?, ?, ?)
                    """,
                    rows,
                )
        return len(rows)

    def record_persistence_error(
        self, artifact_type: str, error: str, *,
        source_sequence: int | None = None, raw_payload: str | None = None
    ) -> None:
        with self._lock:
            self._ensure_open()
            with self._connection:
                self._connection.execute(
                    """
                    INSERT INTO persistence_errors(
                        match_id, artifact_type, source_sequence, error, raw_payload
                    ) VALUES (?, ?, ?, ?, ?)
                    """,
                    (self.match_id, artifact_type, source_sequence, str(error), raw_payload),
                )

    def counts(self) -> dict[str, int]:
        tables = (
            "player_events", "session_events", "decision_context", "composition_diagnostics",
            "strategic_direction_pivots", "persistence_errors",
        )
        with self._lock:
            self._ensure_open()
            return {
                table: int(self._connection.execute(
                    f"SELECT COUNT(*) FROM {table} WHERE match_id = ?", (self.match_id,)
                ).fetchone()[0])
                for table in tables
            }

    def get_metadata(self, key: str, default: Any = None) -> Any:
        with self._lock:
            self._ensure_open()
            row = self._connection.execute(
                "SELECT value_json FROM session_metadata WHERE key = ?", (str(key),)
            ).fetchone()
        return default if row is None else json.loads(row[0])

    def count_decision_context(self, player_id: int | None = None) -> int:
        with self._lock:
            self._ensure_open()
            if player_id is None:
                row = self._connection.execute(
                    "SELECT COUNT(*) FROM decision_context WHERE match_id = ?",
                    (self.match_id,),
                ).fetchone()
            else:
                row = self._connection.execute(
                    """
                    SELECT COUNT(*) FROM decision_context
                    WHERE match_id = ? AND player_id = ?
                    """,
                    (self.match_id, int(player_id)),
                ).fetchone()
        return int(row[0])

    def read_last_decision_context(self, player_id: int) -> dict[str, Any] | None:
        with self._lock:
            self._ensure_open()
            row = self._connection.execute(
                """
                SELECT payload_json FROM decision_context
                WHERE match_id = ? AND player_id = ?
                ORDER BY decision_sequence DESC, id DESC LIMIT 1
                """,
                (self.match_id, int(player_id)),
            ).fetchone()
        return None if row is None else json.loads(row[0])

    def read_player_events(self, player_id: int, *, limit: int = 250) -> list[dict[str, Any]]:
        with self._lock:
            self._ensure_open()
            rows = self._connection.execute(
                """
                SELECT payload_json FROM player_events
                WHERE match_id = ? AND player_id = ?
                ORDER BY sequence_id DESC LIMIT ?
                """,
                (self.match_id, int(player_id), max(1, int(limit))),
            ).fetchall()
        return [json.loads(row[0]) for row in reversed(rows)]

    @staticmethod
    def read_last_decision_context_from_path(
        path: str | Path, match_id: str, player_id: int
    ) -> dict[str, Any] | None:
        database = Path(path).expanduser().resolve()
        connection = sqlite3.connect(
            f"file:{database.as_posix()}?mode=ro", uri=True, timeout=5.0
        )
        try:
            row = connection.execute(
                """
                SELECT payload_json FROM decision_context
                WHERE match_id = ? AND player_id = ?
                ORDER BY decision_sequence DESC, id DESC LIMIT 1
                """,
                (str(match_id), int(player_id)),
            ).fetchone()
            return None if row is None else json.loads(row[0])
        finally:
            connection.close()

    @staticmethod
    def count_decision_context_from_path(
        path: str | Path, match_id: str
    ) -> int:
        database = Path(path).expanduser().resolve()
        connection = sqlite3.connect(
            f"file:{database.as_posix()}?mode=ro", uri=True, timeout=5.0
        )
        try:
            row = connection.execute(
                "SELECT COUNT(*) FROM decision_context WHERE match_id = ?",
                (str(match_id),),
            ).fetchone()
            return int(row[0])
        finally:
            connection.close()

    @staticmethod
    def get_metadata_from_path(
        path: str | Path, key: str, default: Any = None
    ) -> Any:
        database = Path(path).expanduser().resolve()
        connection = sqlite3.connect(
            f"file:{database.as_posix()}?mode=ro", uri=True, timeout=5.0
        )
        try:
            row = connection.execute(
                "SELECT value_json FROM session_metadata WHERE key = ?", (str(key),)
            ).fetchone()
            return default if row is None else json.loads(row[0])
        finally:
            connection.close()

    @staticmethod
    def read_player_events_from_path(
        path: str | Path, match_id: str, player_id: int, *, limit: int = 250
    ) -> list[dict[str, Any]]:
        database = Path(path).expanduser().resolve()
        connection = sqlite3.connect(
            f"file:{database.as_posix()}?mode=ro", uri=True, timeout=5.0
        )
        try:
            rows = connection.execute(
                """
                SELECT payload_json FROM player_events
                WHERE match_id = ? AND player_id = ?
                ORDER BY sequence_id DESC LIMIT ?
                """,
                (str(match_id), int(player_id), max(1, int(limit))),
            ).fetchall()
            return [json.loads(row[0]) for row in reversed(rows)]
        finally:
            connection.close()

    def integrity_check(self) -> str:
        with self._lock:
            self._ensure_open()
            return str(self._connection.execute("PRAGMA integrity_check").fetchone()[0])

    def close(self) -> None:
        with self._lock:
            if self._closed:
                return
            self._connection.commit()
            self._connection.execute("PRAGMA wal_checkpoint(TRUNCATE)")
            self._connection.close()
            self._closed = True



class SQLiteBatchWriter:
    """Small buffered adapter matching the append/close protocol used by Viewer."""

    def __init__(self, store: ViewerSQLiteStore, record_type: str, *, batch_size: int = 256):
        if record_type not in {"decision_context", "session_events"}:
            raise ValueError(f"Unsupported SQLite batch record type: {record_type}")
        self.store = store
        self.record_type = record_type
        self.batch_size = max(1, int(batch_size))
        self._buffer: list[dict[str, Any]] = []
        self._closed = False

    def append(self, record: Mapping[str, Any]) -> None:
        if self._closed:
            raise RuntimeError("Cannot append to a closed SQLite batch writer.")
        self._buffer.append(dict(record))
        if len(self._buffer) >= self.batch_size:
            self.flush()

    def flush(self) -> None:
        if not self._buffer:
            return
        pending, self._buffer = self._buffer, []
        try:
            if self.record_type == "decision_context":
                self.store.append_decision_context(pending)
            else:
                self.store.append_session_events(pending)
        except Exception:
            self._buffer = pending + self._buffer
            raise

    def close(self) -> None:
        if self._closed:
            return
        self.flush()
        self._closed = True
