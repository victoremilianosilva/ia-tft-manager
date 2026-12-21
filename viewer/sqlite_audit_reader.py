"""Read-only, streaming access to a completed Viewer SQLite session.

The audit consumes the database as its structured source of truth. This module
never imports legacy JSONL/JSON sidecars and never mutates the session database.
"""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any, Iterator

SCHEMA_VERSION = 2
SUPPORTED_SCHEMA_VERSIONS = frozenset({1, 2})
REQUIRED_TABLES = {
    "session_metadata", "player_events", "session_events", "decision_context",
    "composition_diagnostics", "strategic_direction_pivots", "persistence_errors",
}


class ViewerSQLiteAuditReader:
    """Validated read-only snapshot reader with bounded-memory record iterators."""

    def __init__(self, path: str | Path, *, require_completed: bool = True,
                 expected_match_id: str | None = None, batch_size: int = 512,
                 verify_integrity: bool = True):
        self.path = Path(path).expanduser().resolve()
        if not self.path.is_file():
            raise FileNotFoundError(f"Banco SQLite da sessão não encontrado: {self.path}")
        self.batch_size = max(1, int(batch_size))
        self.connection = sqlite3.connect(
            self.path.as_uri() + "?mode=ro", uri=True, timeout=10.0
        )
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA query_only=ON")
        self._closed = False
        try:
            self._validate(require_completed=require_completed,
                           expected_match_id=expected_match_id,
                           verify_integrity=verify_integrity)
        except BaseException:
            self.connection.close()
            self._closed = True
            raise

    def _validate(self, *, require_completed: bool,
                  expected_match_id: str | None, verify_integrity: bool) -> None:
        integrity = (
            self.connection.execute("PRAGMA integrity_check").fetchone()[0]
            if verify_integrity else "not_rechecked_read_only_snapshot"
        )
        if verify_integrity and integrity != "ok":
            raise ValueError(f"SQLite integrity_check falhou: {integrity}")
        tables = {
            row[0] for row in self.connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
        }
        missing = sorted(REQUIRED_TABLES - tables)
        if missing:
            raise ValueError(f"Schema SQLite incompleto; tabelas ausentes: {missing}")
        metadata = self.metadata()
        version = metadata.get("schema_version")
        if version not in SUPPORTED_SCHEMA_VERSIONS:
            raise ValueError(
                f"Versão SQLite incompatível: esperada uma de {sorted(SUPPORTED_SCHEMA_VERSIONS)}, recebida {version!r}"
            )
        match_id = metadata.get("match_id")
        if not isinstance(match_id, str) or not match_id.strip():
            raise ValueError("SQLite sem match_id válido em session_metadata.")
        if expected_match_id is not None and str(expected_match_id) != match_id:
            raise ValueError(
                f"Identidade da sessão divergente: esperada {expected_match_id!r}, "
                f"SQLite contém {match_id!r}."
            )
        if require_completed:
            status = metadata.get("termination_status")
            if status not in {"completed", "finished", "terminated"} and not metadata.get("finished"):
                raise ValueError(
                    "A sessão ainda não possui encerramento confirmado no SQLite "
                    f"(termination_status={status!r}); feche o Viewer antes da auditoria."
                )
        self.match_id = match_id
        self.session_metadata = metadata
        self.integrity = integrity

    def metadata(self) -> dict[str, Any]:
        rows = self.connection.execute(
            "SELECT key, value_json FROM session_metadata ORDER BY key"
        )
        result = {}
        for row in rows:
            try:
                result[str(row["key"])] = json.loads(row["value_json"])
            except (TypeError, json.JSONDecodeError) as exc:
                raise ValueError(
                    f"Metadado SQLite inválido para chave {row['key']!r}: {exc}"
                ) from exc
        return result

    def counts(self) -> dict[str, int]:
        result = {}
        for table in sorted(REQUIRED_TABLES - {"session_metadata"}):
            result[table] = int(self.connection.execute(
                f"SELECT COUNT(*) FROM {table} WHERE match_id = ?", (self.match_id,)
            ).fetchone()[0])
        return result

    def player_ids(self) -> list[int]:
        rows = self.connection.execute(
            "SELECT DISTINCT player_id FROM player_events WHERE match_id=? ORDER BY player_id",
            (self.match_id,),
        )
        return [int(row[0]) for row in rows]

    def _iter_payloads(self, sql: str, params: tuple = ()) -> Iterator[dict[str, Any]]:
        cursor = self.connection.execute(sql, params)
        while True:
            rows = cursor.fetchmany(self.batch_size)
            if not rows:
                break
            for row in rows:
                try:
                    value = json.loads(row[0])
                except (TypeError, json.JSONDecodeError) as exc:
                    raise ValueError(f"Payload JSON inválido no SQLite: {exc}") from exc
                if not isinstance(value, dict):
                    raise ValueError("Payload SQLite precisa ser um objeto JSON.")
                yield value

    def player_event_count(self, player_id: int) -> int:
        """Return the exact event count without decoding or copying payloads."""
        return int(self.connection.execute(
            "SELECT COUNT(*) FROM player_events WHERE match_id=? AND player_id=?",
            (self.match_id, int(player_id)),
        ).fetchone()[0])

    def iter_player_events(self, player_id: int) -> Iterator[dict[str, Any]]:
        return self._iter_payloads(
            """SELECT payload_json FROM player_events
               WHERE match_id=? AND player_id=? ORDER BY sequence_id, rowid""",
            (self.match_id, int(player_id)),
        )

class SQLitePlayerEventEntries:
    """Replayable, sorted player-event view backed directly by the read-only session DB.

    The audit's elimination filter consumes this interface once and spills only
    retained active events to its existing disk-backed sequence. This avoids an
    intermediate JSON dump/reload of every source event.
    """

    def __init__(self, reader: ViewerSQLiteAuditReader, player_id: int):
        self.reader = reader
        self.player_id = int(player_id)
        self._count = reader.player_event_count(self.player_id)

    def __len__(self) -> int:
        return self._count

    def iter_sorted(self) -> Iterator[dict[str, Any]]:
        # sequence_id is unique per (match_id, player_id), so this is the same
        # stable order used by DiskBackedJsonEntries.iter_sorted().
        return self.reader.iter_player_events(self.player_id)

    def close(self) -> None:
        # The owning audit_session_inputs scope owns and closes the reader.
        return None


    def iter_session_events(self) -> Iterator[dict[str, Any]]:
        return self._iter_payloads(
            """SELECT payload_json FROM session_events
               WHERE match_id=? ORDER BY id""",
            (self.match_id,),
        )

    def iter_decision_context(self) -> Iterator[dict[str, Any]]:
        return self._iter_payloads(
            """SELECT payload_json FROM decision_context
               WHERE match_id=? ORDER BY decision_sequence, player_id,
               player_decision_sequence, id""", (self.match_id,)
        )

    def iter_composition_diagnostics(self) -> Iterator[dict[str, Any]]:
        return self._iter_payloads(
            """SELECT payload_json FROM composition_diagnostics
               WHERE match_id=? ORDER BY engine_match_id, player_id, sequence, id""",
            (self.match_id,),
        )

    def iter_strategic_pivots(self) -> Iterator[dict[str, Any]]:
        return self._iter_payloads(
            """SELECT payload_json FROM strategic_direction_pivots
               WHERE match_id=? ORDER BY player_id, sequence, id""",
            (self.match_id,),
        )

    def iter_persistence_errors(self) -> Iterator[dict[str, Any]]:
        cursor = self.connection.execute(
            """SELECT artifact_type, source_sequence, error, raw_payload
               FROM persistence_errors WHERE match_id=? ORDER BY id""",
            (self.match_id,),
        )
        for row in cursor:
            yield dict(row)

    def close(self) -> None:
        if not self._closed:
            self.connection.close()
            self._closed = True

    def __enter__(self) -> "ViewerSQLiteAuditReader":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()
