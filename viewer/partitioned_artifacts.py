"""Lossless, bounded-size persistence primitives for Viewer artifacts."""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import tempfile
import threading
import time
import weakref
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


_TEMP_SQLITE_CONNECTIONS: list[sqlite3.Connection] = []
_TEMP_SQLITE_CONNECTIONS_LOCK = threading.RLock()


def connect_temporary_sqlite(database: str | Path = "") -> sqlite3.Connection:
    """Open a disposable SQLite database registered for guaranteed process cleanup."""
    connection = sqlite3.connect(str(database))
    with _TEMP_SQLITE_CONNECTIONS_LOCK:
        _TEMP_SQLITE_CONNECTIONS.append(connection)
    return connection


def close_temporary_sqlite_connections() -> None:
    """Close every registered disposable SQLite connection and report failures."""
    with _TEMP_SQLITE_CONNECTIONS_LOCK:
        connections = list(_TEMP_SQLITE_CONNECTIONS)
    errors = []
    processed_ids = {id(connection) for connection in connections}
    failed_ids = set()
    for connection in connections:
        try:
            connection.close()
        except Exception as exc:
            errors.append(exc)
            failed_ids.add(id(connection))
    with _TEMP_SQLITE_CONNECTIONS_LOCK:
        _TEMP_SQLITE_CONNECTIONS[:] = [
            connection for connection in _TEMP_SQLITE_CONNECTIONS
            if id(connection) not in processed_ids or id(connection) in failed_ids
        ]
    if errors:
        raise ExceptionGroup(
            "Falha ao fechar conexões SQLite temporárias da auditoria.",
            errors,
        )





def _sha256_file(path: Path, *, chunk_size: int = 1024 * 1024) -> str:
    """Hash a file with bounded memory instead of reading its full payload."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


class _DiskBackedDecisionSequenceValidation:
    """Keep exact sequence-integrity accounting on disk for large JSONL streams."""

    def __init__(self):
        self._temporary = tempfile.TemporaryDirectory(prefix="tft-audit-sequences-")
        # Viewer sessions are created by the UI thread but stepped by a
        # QThread worker. Keep one connection usable across those lifecycle
        # boundaries and serialize every operation on it.
        self._lock = threading.RLock()
        self._connection = sqlite3.connect(
            str(Path(self._temporary.name) / "sequences.sqlite3"),
            check_same_thread=False,
        )
        self._connection.execute(
            "CREATE TABLE sequences (player TEXT NOT NULL, ordinal INTEGER NOT NULL, value INTEGER NOT NULL)"
        )
        self._connection.execute(
            "CREATE TABLE global_sequences (scope TEXT NOT NULL, ordinal INTEGER NOT NULL, value INTEGER NOT NULL)"
        )
        self._ordinal = 0
        self._global_ordinal = 0
        self._last_global_sequence: dict[str, int] = {}

    def add(self, record: Any) -> None:
        if not isinstance(record, dict):
            return
        sequence = record.get("player_decision_sequence")
        if sequence is None:
            sequence = record.get("decision_sequence")
        if sequence is None:
            sequence = record.get("sequence_id")
        if type(sequence) is not int:
            sequence = None
        player_id = record.get("player_id")
        player = str(player_id) if type(player_id) is int else "global"
        engine_instance_id = record.get("engine_instance_id")
        engine_match_id = record.get("engine_match_id")
        if engine_match_id is None:
            engine_match_id = record.get("episode_id")
        engine_scope = (
            f"engine={engine_instance_id or 'unknown'}|episode={engine_match_id}"
            if engine_match_id is not None else "legacy-engine"
        )
        if engine_match_id is not None:
            # Sequence counters may restart at an Engine episode boundary.
            # Keep validation scoped to the native Engine instance/episode
            # instead of reporting legitimate resets as duplicates or gaps.
            player = f"{engine_scope}|player={player}"
        with self._lock:
            if sequence is not None:
                self._connection.execute(
                    "INSERT INTO sequences(player, ordinal, value) VALUES (?, ?, ?)",
                    (player, self._ordinal, sequence),
                )
                self._ordinal += 1
            global_sequence = record.get("decision_sequence")
            if type(global_sequence) is int and self._last_global_sequence.get(engine_scope) != global_sequence:
                # The same global snapshot sequence is emitted once per player
                # decision. Collapse adjacent repeats while preserving a later
                # reappearance so out-of-order resets remain detectable.
                self._connection.execute(
                    "INSERT INTO global_sequences(scope, ordinal, value) VALUES (?, ?, ?)",
                    (engine_scope, self._global_ordinal, global_sequence),
                )
                self._global_ordinal += 1
                self._last_global_sequence[engine_scope] = global_sequence

    def result(self) -> dict[str, Any]:
        with self._lock:
            self._connection.commit()
            rows = self._connection.execute(
                """
                SELECT player,
                       COUNT(*) AS sequence_count,
                       COUNT(DISTINCT value) AS unique_count,
                       SUM(CASE WHEN previous_value IS NOT NULL
                                      AND value < previous_value THEN 1 ELSE 0 END)
                           AS out_of_order_count
                FROM (
                    SELECT player, ordinal, value,
                           LAG(value) OVER (PARTITION BY player ORDER BY ordinal) AS previous_value
                    FROM sequences
                )
                GROUP BY player
                ORDER BY player
                """
            ).fetchall()
            result = {}
            for player, count, unique_count, out_of_order in rows:
                gap_count = self._connection.execute(
                    """
                    SELECT COALESCE(SUM(value - previous_value - 1), 0)
                    FROM (
                        SELECT value,
                               LAG(value) OVER (ORDER BY value) AS previous_value
                        FROM (SELECT DISTINCT value FROM sequences WHERE player = ?)
                    )
                    WHERE previous_value IS NOT NULL AND value > previous_value + 1
                    """,
                    (player,),
                ).fetchone()[0]
                result[player] = {
                    "sequence_count": int(count),
                    "duplicate_count": int(count - unique_count),
                    "out_of_order_count": int(out_of_order or 0),
                    "gap_count": int(gap_count or 0),
                }
            return result

    def global_result(self) -> dict[str, Any]:
        """Validate global Engine decision_sequence independently of player sequences."""
        with self._lock:
            self._connection.commit()
            rows = self._connection.execute(
                """
                SELECT scope,
                       COUNT(*) AS sequence_count,
                       COUNT(DISTINCT value) AS unique_count,
                       SUM(CASE WHEN previous_value IS NOT NULL
                                      AND value < previous_value THEN 1 ELSE 0 END)
                           AS out_of_order_count
                FROM (
                    SELECT scope, ordinal, value,
                           LAG(value) OVER (PARTITION BY scope ORDER BY ordinal) AS previous_value
                    FROM global_sequences
                )
                GROUP BY scope
                ORDER BY scope
                """
            ).fetchall()
            result = {}
            for scope, count, unique_count, out_of_order in rows:
                gap_count = self._connection.execute(
                    """
                    SELECT COALESCE(SUM(value - previous_value - 1), 0)
                    FROM (
                        SELECT value,
                               LAG(value) OVER (ORDER BY value) AS previous_value
                        FROM (SELECT DISTINCT value FROM global_sequences WHERE scope = ?)
                    )
                    WHERE previous_value IS NOT NULL AND value > previous_value + 1
                    """,
                    (scope,),
                ).fetchone()[0]
                result[scope] = {
                    "sequence_count": int(count),
                    "duplicate_count": int(count - unique_count),
                    "out_of_order_count": int(out_of_order or 0),
                    "gap_count": int(gap_count or 0),
                }
            return result

    def close(self) -> None:
        with self._lock:
            self._connection.close()
        self._temporary.cleanup()


def _atomic_write(path: Path, payload: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())

        # Windows may briefly deny replacement while antivirus/indexing or a
        # concurrent reader holds the destination without delete sharing.
        # Retry only the atomic replace; never unlink the previous manifest.
        delays = (0.02, 0.05, 0.1, 0.2, 0.4)
        for attempt, delay in enumerate(delays):
            try:
                os.replace(temporary, path)
                return
            except PermissionError:
                if attempt == len(delays) - 1:
                    raise
                time.sleep(delay)
    finally:
        try:
            temporary.unlink(missing_ok=True)
        except OSError:
            pass


def _sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def _manifest_path(base_path: Path) -> Path:
    return base_path.with_name(base_path.name + ".manifest.json")


def iter_partitioned_text_lines(
    base_path: str | Path, *, verify: bool = False
) -> Iterator[str]:
    """Yield legacy or partitioned .tft lines without reconstructing the full log."""
    base = Path(base_path)
    manifest_path = _manifest_path(base)
    if not manifest_path.is_file():
        with base.open("r", encoding="utf-8", newline="") as stream:
            first_line = stream.readline()
            if first_line.startswith("TFT PLAYER LOG — PARTITIONED"):
                raise ValueError(f"Manifesto obrigatório do log .tft ausente: {manifest_path}")
            if first_line:
                yield first_line
            yield from stream
        return

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("format") != "tft_text_partitions" or manifest.get("schema_version") != 1:
        raise ValueError(f"Manifesto .tft incompatível: {manifest_path}")
    parts = manifest.get("parts")
    if not isinstance(parts, list) or not parts:
        raise ValueError(f"Manifesto .tft sem partes: {manifest_path}")

    expected_records = 0
    for expected_index, part in enumerate(parts, 1):
        if int(part.get("index", -1)) != expected_index:
            raise ValueError("Índice de partes .tft fora de ordem.")
        path = base.parent / str(part["path"])
        digest = hashlib.sha256()
        size = 0
        with path.open("rb") as stream:
            for raw_line in stream:
                size += len(raw_line)
                digest.update(raw_line)
                yield raw_line.decode("utf-8")
        if verify:
            if size != int(part["size_bytes"]):
                raise ValueError(f"Tamanho divergente na parte .tft: {path.name}")
            if digest.hexdigest() != part["sha256"]:
                raise ValueError(f"SHA-256 divergente na parte .tft: {path.name}")
        expected_records += int(part.get("record_count", 0))
    if verify and expected_records != int(manifest.get("record_count", -1)):
        raise ValueError("Contagem de registros divergente no manifesto .tft.")


def read_partitioned_text(base_path: str | Path, *, verify: bool = False) -> str:
    """Read a plain legacy .tft file or reconstruct its lossless partition set."""
    base = Path(base_path)
    manifest_path = _manifest_path(base)
    if not manifest_path.is_file():
        legacy_content = base.read_text(encoding="utf-8")
        if legacy_content.startswith("TFT PLAYER LOG — PARTITIONED"):
            raise ValueError(f"Manifesto obrigatório do log .tft ausente: {manifest_path}")
        return legacy_content
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("format") != "tft_text_partitions" or manifest.get("schema_version") != 1:
        raise ValueError(f"Manifesto .tft incompatível: {manifest_path}")
    parts = manifest.get("parts")
    if not isinstance(parts, list) or not parts:
        raise ValueError(f"Manifesto .tft sem partes: {manifest_path}")
    chunks: list[str] = []
    expected_records = 0
    for expected_index, part in enumerate(parts, 1):
        if int(part.get("index", -1)) != expected_index:
            raise ValueError("Índice de partes .tft fora de ordem.")
        path = base.parent / str(part["path"])
        payload = path.read_bytes()
        if verify:
            if len(payload) != int(part["size_bytes"]):
                raise ValueError(f"Tamanho divergente na parte .tft: {path.name}")
            if _sha256(payload) != part["sha256"]:
                raise ValueError(f"SHA-256 divergente na parte .tft: {path.name}")
        chunks.append(payload.decode("utf-8"))
        expected_records += int(part.get("record_count", 0))
    if verify and expected_records != int(manifest.get("record_count", -1)):
        raise ValueError("Contagem de registros divergente no manifesto .tft.")
    return "".join(chunks)


def find_orphaned_partition_files(base_path: str | Path) -> list[str]:
    """List immutable parts not referenced by the current manifest (crash recovery aid)."""
    base = Path(base_path)
    manifest_path = _manifest_path(base)
    if not manifest_path.is_file():
        return sorted(
            path.name for path in base.parent.glob(f"{base.stem}.*.part-*{base.suffix}")
        )
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    referenced = {str(part.get("path")) for part in manifest.get("parts", [])}
    return sorted(
        path.name for path in base.parent.glob(f"{base.stem}.*.part-*{base.suffix}")
        if path.name not in referenced
    )


def write_partitioned_text(
    base_path: str | Path,
    header: str,
    records: Iterable[tuple[int, str]],
    *,
    max_bytes: int = 5 * 1024 * 1024,
    max_records: int = 2000,
    metadata: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Write a readable .tft log, partitioning only between complete entry records.

    Small logs remain a single historical .tft file. Large logs use immutable,
    content-addressed .tft parts and a small manifest/pointer, so repeated input
    produces stable part names and a crash before manifest replacement cannot
    invalidate the previously committed generation.
    """
    base = Path(base_path)
    base.parent.mkdir(parents=True, exist_ok=True)
    max_bytes = max(1024, int(max_bytes))
    max_records = max(1, int(max_records))
    # Keep even empty records: a blank event is still an event and must survive
    # the partition/round-trip boundary exactly.
    normalized = [(int(sequence), str(text)) for sequence, text in records]
    complete = header + "".join(text if text.endswith("\n") else text + "\n" for _, text in normalized)
    encoded_complete = complete.encode("utf-8")
    manifest_path = _manifest_path(base)
    previous: dict[str, Any] = {}
    if manifest_path.is_file():
        try:
            previous = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            previous = {}
    old_part_paths = [
        base.parent / str(part.get("path"))
        for part in previous.get("parts", [])
        if isinstance(part, dict) and part.get("path")
    ]

    # Keep the exact historical single-file representation while it is bounded.
    if len(encoded_complete) <= max_bytes and len(normalized) <= max_records:
        _atomic_write(base, encoded_complete)
        if manifest_path.exists():
            manifest_path.unlink()
        for old_path in old_part_paths:
            if old_path.exists():
                old_path.unlink()
        return {
            "partitioned": False,
            "record_count": len(normalized),
            "size_bytes": len(encoded_complete),
            "parts": [],
        }

    generation = int(previous.get("generation", 0)) + 1
    groups: list[list[tuple[int, str]]] = []
    current: list[tuple[int, str]] = []
    current_size = len(header.encode("utf-8"))
    current_records = 0
    prefix = header
    for sequence, record_text in normalized:
        record = record_text if record_text.endswith("\n") else record_text + "\n"
        record_size = len(record.encode("utf-8"))
        would_overflow = current and (
            current_size + record_size > max_bytes or current_records >= max_records
        )
        if would_overflow:
            groups.append(current)
            current = []
            current_size = 0
            current_records = 0
            prefix = ""
        current.append((sequence, record))
        current_size += record_size
        current_records += 1
    if current or not groups:
        groups.append(current)

    parts: list[dict[str, Any]] = []
    generation_paths: list[Path] = []
    for index, group in enumerate(groups, 1):
        part_header = header if index == 1 else ""
        content = part_header + "".join(record for _, record in group)
        payload = content.encode("utf-8")
        part_digest = _sha256(payload)
        filename = f"{base.stem}.{part_digest}.part-{index:06d}{base.suffix}"
        part_path = base.parent / filename
        _atomic_write(part_path, payload)
        generation_paths.append(part_path)
        sequences = [sequence for sequence, _ in group]
        parts.append({
            "index": index,
            "path": filename,
            "first_sequence": sequences[0] if sequences else None,
            "last_sequence": sequences[-1] if sequences else None,
            "record_count": len(group),
            "size_bytes": len(payload),
            "sha256": part_digest,
            "oversized_record": (
                len(payload) > max_bytes and len(group) <= 1
            ) or any(len(record.encode("utf-8")) > max_bytes for _, record in group),
        })

    sequence_values = [sequence for sequence, _ in normalized]
    unique_sequences = sorted(set(sequence_values))
    sequence_validation = {
        "duplicate_count": len(sequence_values) - len(unique_sequences),
        "out_of_order_count": sum(
            1 for left, right in zip(sequence_values, sequence_values[1:]) if right < left
        ),
        "gap_count": sum(
            max(0, right - left - 1)
            for left, right in zip(unique_sequences, unique_sequences[1:])
        ),
    }
    manifest = {
        "schema_version": 1,
        "format": "tft_text_partitions",
        "generation": generation,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "max_part_bytes": max_bytes,
        "max_records_per_part": max_records,
        "record_count": len(normalized),
        "size_bytes": sum(part["size_bytes"] for part in parts),
        "metadata": metadata or {},
        "sequence_validation": sequence_validation,
        "parts": parts,
    }
    _atomic_write(
        manifest_path,
        (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    )
    pointer = (
        "TFT PLAYER LOG — PARTITIONED\n"
        f"manifest={manifest_path.name}\n"
        f"generation={generation}\n"
        f"parts={len(parts)} records={len(normalized)}\n"
        "Use the Viewer to read and validate the complete ordered log.\n"
    )
    _atomic_write(base, pointer.encode("utf-8"))

    # Only remove the prior generation after the new manifest is committed.
    current_paths = {path.resolve() for path in generation_paths}
    for old_path in old_part_paths:
        if old_path.exists() and old_path.resolve() not in current_paths:
            old_path.unlink()
    return manifest


def _json_document_manifest_path(base_path: Path) -> Path:
    return base_path.with_name(base_path.name + ".manifest.json")


def write_partitioned_json_document(
    base_path: str | Path,
    document: dict[str, Any],
    *,
    max_bytes: int = 5 * 1024 * 1024,
    max_records: int = 2000,
) -> dict[str, Any]:
    """Persist a structured player log as legacy JSON or lossless JSONL parts."""
    base = Path(base_path)
    base.parent.mkdir(parents=True, exist_ok=True)
    max_bytes = max(1024, int(max_bytes))
    max_records = max(1, int(max_records))
    full_payload = (json.dumps(document, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    manifest_path = _json_document_manifest_path(base)
    previous = {}
    if manifest_path.is_file():
        try:
            previous = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            previous = {}
    old_parts = [
        base.parent / part["path"]
        for part in previous.get("parts", [])
        if isinstance(part, dict) and part.get("path")
    ]
    entries = list(document.get("entries", []) or [])
    if len(full_payload) <= max_bytes and len(entries) <= max_records:
        _atomic_write(base, full_payload)
        manifest_path.unlink(missing_ok=True)
        for path in old_parts:
            path.unlink(missing_ok=True)
        return {
            "partitioned": False,
            "entry_count": len(entries),
            "size_bytes": len(full_payload),
            "parts": [],
        }

    metadata = {key: value for key, value in document.items() if key != "entries"}
    records = [{"record_type": "document_metadata", "document": metadata}]
    records.extend({"record_type": "entry", "entry": entry} for entry in entries)
    encoded = [
        (json.dumps(record, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")
        for record in records
    ]
    generation = int(previous.get("generation", 0)) + 1
    groups: list[list[bytes]] = []
    current: list[bytes] = []
    current_size = 0
    for record in encoded:
        if current and (
            current_size + len(record) > max_bytes or len(current) >= max_records
        ):
            groups.append(current)
            current = []
            current_size = 0
        current.append(record)
        current_size += len(record)
    if current:
        groups.append(current)

    parts = []
    new_paths = []
    for index, group in enumerate(groups, 1):
        payload = b"".join(group)
        part_digest = _sha256(payload)
        filename = f"{base.stem}.{part_digest}.part-{index:06d}.jsonl"
        path = base.parent / filename
        _atomic_write(path, payload)
        new_paths.append(path)
        group_records = [json.loads(record.decode("utf-8")) for record in group]
        group_entries = [
            record["entry"] for record in group_records
            if record.get("record_type") == "entry"
        ]
        sequence_values = [
            entry.get("decision_sequence", entry.get("sequence_id"))
            for entry in group_entries
            if entry.get("decision_sequence", entry.get("sequence_id")) is not None
        ]
        entries_in_part = len(group_entries)
        parts.append({
            "index": index,
            "path": filename,
            "record_count": len(group),
            "entry_count": entries_in_part,
            "first_sequence": sequence_values[0] if sequence_values else None,
            "last_sequence": sequence_values[-1] if sequence_values else None,
            "size_bytes": len(payload),
            "sha256": part_digest,
            "oversized_record": (
                any(len(record) > max_bytes for record in group)
                or (index == 1 and len(payload) > max_bytes and len(group) <= 2)
            ),
        })
    all_sequences = [
        entry.get("decision_sequence", entry.get("sequence_id"))
        for entry in entries
        if entry.get("decision_sequence", entry.get("sequence_id")) is not None
    ]
    unique_sequences = sorted(set(all_sequences))
    sequence_validation = {
        "duplicate_count": len(all_sequences) - len(unique_sequences),
        "out_of_order_count": sum(
            1 for left, right in zip(all_sequences, all_sequences[1:]) if right < left
        ),
        "gap_count": sum(
            max(0, right - left - 1)
            for left, right in zip(unique_sequences, unique_sequences[1:])
        ),
    }
    manifest = {
        "schema_version": 1,
        "format": "tft_player_json_partitions",
        "generation": generation,
        "sequence_validation": sequence_validation,
        "match_id": document.get("match_id"),
        "player_id": document.get("player_id"),
        "record_count": len(records),
        "entry_count": len(entries),
        "size_bytes": sum(part["size_bytes"] for part in parts),
        "max_part_bytes": max_bytes,
        "max_records_per_part": max_records,
        "parts": parts,
    }
    _atomic_write(
        manifest_path,
        (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    )
    pointer = {
        "schema_version": 1,
        "log_format": "tft_player_log_partitioned",
        "manifest": manifest_path.name,
        "generation": generation,
        "entry_count": len(entries),
    }
    _atomic_write(
        base,
        (json.dumps(pointer, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    )
    for path in old_parts:
        if path.exists() and path not in new_paths:
            path.unlink()
    return manifest



def find_orphaned_json_document_parts(base_path: str | Path) -> list[str]:
    """List content-addressed structured player parts not committed by the manifest."""
    base = Path(base_path)
    manifest_path = _json_document_manifest_path(base)
    if not manifest_path.is_file():
        return sorted(path.name for path in base.parent.glob(f"{base.stem}.*.part-*.jsonl"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    referenced = {str(part.get("path")) for part in manifest.get("parts", [])}
    return sorted(
        path.name for path in base.parent.glob(f"{base.stem}.*.part-*.jsonl")
        if path.name not in referenced
    )


class DiskBackedJsonEntries:
    """Replayable JSON entries stored in temporary SQLite, not a Python list.

    Every instance is registered so the audit entry point can deterministically
    close stores even when an intermediate analysis raises before its owner
    reaches the normal cleanup path.
    """

    _instances = weakref.WeakValueDictionary()
    _instances_lock = threading.RLock()

    def __init__(self):
        self._closed = False
        self._temporary = tempfile.TemporaryDirectory(prefix="tft-player-entries-")
        try:
            self._connection = sqlite3.connect(
                str(Path(self._temporary.name) / "entries.sqlite3")
            )
            self._connection.execute(
                "CREATE TABLE entries (ordinal INTEGER PRIMARY KEY, player_key TEXT NOT NULL, "
                "sequence_key INTEGER, step_key INTEGER, payload TEXT NOT NULL)"
            )
            # Player audits replay the active-entry stream through several
            # independent analyses. Keep this ordering indexed so each replay
            # does not sort the full payload table into a temporary B-tree.
            self._connection.execute(
                "CREATE INDEX entries_sequence_order "
                "ON entries(sequence_key, step_key, ordinal)"
            )
        except BaseException:
            self._temporary.cleanup()
            raise
        self._count = 0
        self._decision_sorted = False
        with self._instances_lock:
            type(self)._instances[id(self)] = self

    @classmethod
    def close_all(cls) -> None:
        """Close every live temporary entry store and surface cleanup failures."""
        with cls._instances_lock:
            instances = list(cls._instances.values())
        errors = []
        for instance in instances:
            try:
                instance.close()
            except Exception as exc:
                errors.append(exc)
        if errors:
            raise ExceptionGroup(
                "Falha ao fechar um ou mais armazenamentos SQLite temporários da auditoria.",
                errors,
            )

    @staticmethod
    def _number(value: Any) -> int:
        # Sequence and step identifiers are integral in the player-log schema.
        # REAL silently collapses distinct integers above 2**53 and can reorder
        # events; keep their exact value in SQLite's signed 64-bit INTEGER.
        try:
            return int(value)
        except (TypeError, ValueError, OverflowError):
            return 0

    def append(self, entry: Any) -> None:
        sequence = entry.get("sequence_id", 0) if isinstance(entry, dict) else 0
        step = entry.get("step", 0) if isinstance(entry, dict) else 0
        player_value = (
            entry.get("player")
            if isinstance(entry, dict) else None
        )
        if player_value is None and isinstance(entry, dict):
            player_value = entry.get("player_id")
        player = str(player_value)
        self._connection.execute(
            "INSERT INTO entries(ordinal, player_key, sequence_key, step_key, payload) "
            "VALUES (?, ?, ?, ?, ?)",
            (self._count, str(player), self._number(sequence), self._number(step),
             json.dumps(entry, ensure_ascii=False, separators=(",", ":"))),
        )
        self._count += 1

    def extend(self, entries: Iterable[Any]) -> None:
        for entry in entries:
            self.append(entry)

    def replace(self, index: int, entry: Any) -> None:
        """Replace one stored record without materializing the surrounding sequence."""
        resolved = int(index)
        if resolved < 0:
            resolved += self._count
        if resolved < 0 or resolved >= self._count:
            raise IndexError("disk-backed entry index out of range")
        order = (
            "player_key, step_key, sequence_key, ordinal"
            if self._decision_sorted else "ordinal"
        )
        row = self._connection.execute(
            f"SELECT ordinal FROM entries ORDER BY {order} LIMIT 1 OFFSET ?",
            (resolved,),
        ).fetchone()
        if row is None:
            raise IndexError("disk-backed entry index out of range")
        ordinal = int(row[0])
        sequence = entry.get("sequence_id", 0) if isinstance(entry, dict) else 0
        step = entry.get("step", 0) if isinstance(entry, dict) else 0
        player_value = entry.get("player") if isinstance(entry, dict) else None
        if player_value is None and isinstance(entry, dict):
            player_value = entry.get("player_id")
        self._connection.execute(
            "UPDATE entries SET player_key=?, sequence_key=?, step_key=?, payload=? "
            "WHERE ordinal=?",
            (
                str(player_value), self._number(sequence), self._number(step),
                json.dumps(entry, ensure_ascii=False, separators=(",", ":")), ordinal,
            ),
        )

    def truncate(self, length: int) -> None:
        """Discard appended tail records without materializing the remaining timeline."""
        resolved = max(0, min(int(length), self._count))
        self._connection.execute(
            "DELETE FROM entries WHERE ordinal >= ?", (resolved,)
        )
        self._connection.commit()
        self._count = resolved
        self._decision_sorted = False

    def __len__(self) -> int:
        return self._count

    def __iter__(self):
        order = (
            "player_key, step_key, sequence_key, ordinal"
            if self._decision_sorted else "ordinal"
        )
        cursor = self._connection.execute(f"SELECT payload FROM entries ORDER BY {order}")
        try:
            for (payload,) in cursor:
                yield json.loads(payload)
        finally:
            cursor.close()

    def __getitem__(self, index: int):
        if isinstance(index, slice):
            start, stop, step = index.indices(self._count)
            if step == 1:
                order = (
                    "player_key, step_key, sequence_key, ordinal"
                    if self._decision_sorted else "ordinal"
                )
                cursor = self._connection.execute(
                    f"SELECT payload FROM entries ORDER BY {order} LIMIT ? OFFSET ?",
                    (max(0, stop - start), start),
                )
                return [json.loads(payload) for (payload,) in cursor]
            return [self[position] for position in range(start, stop, step)]
        resolved = int(index)
        if resolved < 0:
            resolved += self._count
        if resolved < 0 or resolved >= self._count:
            raise IndexError("disk-backed entry index out of range")
        order = (
            "player_key, step_key, sequence_key, ordinal"
            if self._decision_sorted else "ordinal"
        )
        row = self._connection.execute(
            f"SELECT payload FROM entries ORDER BY {order} LIMIT 1 OFFSET ?",
            (resolved,),
        ).fetchone()
        if row is None:
            raise IndexError("disk-backed entry index out of range")
        return json.loads(row[0])

    def iter_sorted(self):
        cursor = self._connection.execute(
            "SELECT payload FROM entries ORDER BY sequence_key, step_key, ordinal"
        )
        try:
            for (payload,) in cursor:
                yield json.loads(payload)
        finally:
            cursor.close()

    def sort_decisions(self) -> None:
        """Switch iteration to the same player/step/sequence ordering as the audit."""
        self._decision_sorted = True

    def iter_json_items(self):
        """Expose a streaming array interface to the audit JSON writer."""
        return iter(self)

    def close(self) -> None:
        if self._closed:
            return
        # Closing the SQLite connection must precede deleting its database.
        # Keep the instance retryable if Windows temporarily denies cleanup.
        try:
            self._connection.close()
        finally:
            self._temporary.cleanup()
        self._closed = True

    def __enter__(self) -> "DiskBackedJsonEntries":
        if self._closed:
            raise RuntimeError("DiskBackedJsonEntries já foi fechado.")
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()

    def __del__(self):
        # Best-effort fallback only. The audit entry point calls close_all()
        # before process exit so cleanup errors remain observable.
        try:
            self.close()
        except Exception:
            pass

    def __eq__(self, other: Any) -> bool:
        if isinstance(other, (list, tuple, DiskBackedJsonEntries)):
            return list(self) == list(other)
        return NotImplemented


def close_all_temporary_audit_stores() -> None:
    """Close disk-backed entry stores and raw disposable SQLite connections."""
    errors = []
    for close_operation in (
        DiskBackedJsonEntries.close_all,
        close_temporary_sqlite_connections,
    ):
        try:
            close_operation()
        except Exception as exc:
            errors.append(exc)
    if errors:
        raise ExceptionGroup(
            "Falha ao finalizar os armazenamentos temporários da auditoria.",
            errors,
        )


def read_partitioned_json_document(
    base_path: str | Path, *, verify: bool = False
) -> dict[str, Any]:
    """Read a legacy structured player JSON file or reconstruct its JSONL parts."""
    base = Path(base_path)
    manifest_path = _json_document_manifest_path(base)
    if not manifest_path.is_file():
        # Legacy single-file player documents must use the same bounded-memory
        # path as partitioned documents. Only the entries array is spilled to
        # SQLite; document metadata remains a small in-memory object.
        try:
            from viewer.audit_runtime import _load_json_streaming
        except ImportError:
            from audit_runtime import _load_json_streaming
        document = _load_json_streaming(
            base,
            {("entries",): DiskBackedJsonEntries},
            encoding="utf-8-sig",
        )
        if not isinstance(document, dict) or not isinstance(
            document.get("entries"), DiskBackedJsonEntries
        ):
            raise ValueError(f"Log JSON não reconhecido: {base}")
        return document
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 1 or manifest.get("format") != "tft_player_json_partitions":
        raise ValueError(f"Manifesto JSON de player incompatível: {manifest_path}")
    metadata = None
    entries = DiskBackedJsonEntries()
    total_records = 0
    for expected_index, part in enumerate(manifest.get("parts", []), 1):
        if int(part.get("index", -1)) != expected_index:
            raise ValueError("Índice de partes JSON do player fora de ordem.")
        part_path = base.parent / part["path"]
        if verify and (
            part_path.stat().st_size != int(part["size_bytes"])
            or _sha256_file(part_path) != part["sha256"]
        ):
            raise ValueError(f"Integridade inválida na parte JSON do player: {part['path']}")
        part_count = 0
        part_entry_count = 0
        first_sequence = None
        last_sequence = None
        with part_path.open("rb") as stream:
            for line in stream:
                if not line.strip():
                    continue
                record = json.loads(line.decode("utf-8"))
                if record.get("record_type") == "document_metadata":
                    if metadata is not None or expected_index != 1:
                        raise ValueError("Metadados do log JSON fora da primeira posição.")
                    metadata = record.get("document")
                elif record.get("record_type") == "entry":
                    entry = record.get("entry")
                    entries.append(entry)
                    part_entry_count += 1
                    sequence = (
                        entry.get("decision_sequence", entry.get("sequence_id"))
                        if isinstance(entry, dict) else None
                    )
                    if sequence is not None:
                        if first_sequence is None:
                            first_sequence = sequence
                        last_sequence = sequence
                else:
                    raise ValueError("Registro desconhecido no log JSON particionado.")
                part_count += 1
                total_records += 1
        if verify and (
            part_count != int(part.get("record_count", -1))
            or (
                "entry_count" in part
                and part_entry_count != int(part["entry_count"])
            )
            or (
                "first_sequence" in part
                and part.get("first_sequence") != first_sequence
            )
            or (
                "last_sequence" in part
                and part.get("last_sequence") != last_sequence
            )
        ):
            raise ValueError(f"Contagem/intervalo divergente na parte JSON do player: {part['path']}")
    if metadata is None:
        raise ValueError("Log JSON particionado sem metadados iniciais.")
    if verify and (
        total_records != int(manifest.get("record_count", -1))
        or len(entries) != int(manifest.get("entry_count", -1))
    ):
        raise ValueError("Contagem total divergente no manifesto JSON do player.")
    metadata["entries"] = entries
    return metadata



def _decision_sequence_validation(records: Iterable[dict[str, Any]]) -> dict[str, Any]:
    """Validate sequence integrity on disk; memory use is independent of record count."""
    validator = _DiskBackedDecisionSequenceValidation()
    try:
        for record in records:
            validator.add(record)
        return validator.result()
    finally:
        validator.close()


def _global_decision_sequence_validation(records: Iterable[dict[str, Any]]) -> dict[str, Any]:
    """Validate Engine-global decision_sequence independently of player counters."""
    validator = _DiskBackedDecisionSequenceValidation()
    try:
        for record in records:
            validator.add(record)
        return validator.global_result()
    finally:
        validator.close()


class PartitionedJsonlWriter:
    """Append-only JSONL stream with bounded, atomically replaced parts."""

    def __init__(
        self,
        base_path: str | Path,
        *,
        max_bytes: int = 2 * 1024 * 1024,
        max_records: int = 1000,
        metadata: dict[str, Any] | None = None,
    ):
        self.base_path = Path(base_path)
        self.base_path.parent.mkdir(parents=True, exist_ok=True)
        self.max_bytes = max(1024, int(max_bytes))
        self.max_records = max(1, int(max_records))
        self.metadata = metadata or {}
        self.manifest_path = self.base_path.with_name(self.base_path.stem + ".manifest.json")
        self.parts: list[dict[str, Any]] = []
        # Keep sequence integrity state in a temporary SQLite database instead
        # of retaining every sequence value in Python lists while writing.
        self._sequence_validator = _DiskBackedDecisionSequenceValidation()
        self._closed = False
        self._open_part()
        self._write_manifest()

    def _part_path(self, index: int) -> Path:
        if index == 1:
            return self.base_path
        return self.base_path.with_name(
            f"{self.base_path.stem}.part-{index:06d}{self.base_path.suffix}"
        )

    def _open_part(self):
        index = len(self.parts) + 1
        path = self._part_path(index)
        if not path.exists():
            _atomic_write(path, b"")
        existing = path.read_bytes()
        self._hasher = hashlib.sha256(existing)
        self.parts.append({
            "index": index, "path": path.name, "record_count": 0,
            "size_bytes": len(existing),
            "sha256": self._hasher.hexdigest(),
            "first_sequence": None, "last_sequence": None,
            "oversized_record": False,
        })

    def append(self, record: dict[str, Any]) -> None:
        if self._closed:
            raise RuntimeError("JSONL partition writer is closed.")
        line = (
            json.dumps(record, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n"
        ).encode("utf-8")
        part = self.parts[-1]
        if part["record_count"] and (
            part["size_bytes"] + len(line) > self.max_bytes
            or part["record_count"] >= self.max_records
        ):
            self._open_part()
            part = self.parts[-1]
        path = self.base_path.parent / part["path"]
        with path.open("ab") as stream:
            written = stream.write(line)
            if written != len(line):
                raise OSError(f"Append incompleto no artefato JSONL: {path}")
            stream.flush()
            os.fsync(stream.fileno())
        self._hasher.update(line)
        part["size_bytes"] += len(line)
        part["record_count"] += 1
        part["sha256"] = self._hasher.hexdigest()
        # Part boundaries describe the global Engine stream when available;
        # player-local counters are validated independently per player below.
        sequence = record.get("decision_sequence")
        if sequence is None:
            sequence = record.get("player_decision_sequence")
        if sequence is None:
            sequence = record.get("sequence_id")
        if type(sequence) is int:
            if part["first_sequence"] is None:
                part["first_sequence"] = sequence
            part["last_sequence"] = sequence
        self._sequence_validator.add(record)
        part["oversized_record"] = len(line) > self.max_bytes
        self._write_manifest()

    def _write_manifest(self):
        manifest = {
            "schema_version": 1,
            "format": "partitioned_jsonl",
            "stream": self.base_path.name,
            "max_part_bytes": self.max_bytes,
            "max_records_per_part": self.max_records,
            "record_count": sum(part["record_count"] for part in self.parts),
            "size_bytes": sum(part["size_bytes"] for part in self.parts),
            "metadata": self.metadata,
            "complete": self._closed,
            "sequence_validation_version": 2,
            "sequence_validation": self._sequence_validator.result(),
            "global_sequence_validation": self._sequence_validator.global_result(),
            "parts": self.parts,
        }
        _atomic_write(
            self.manifest_path,
            (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        )

    def close(self):
        if self._closed:
            return
        self._closed = True
        try:
            self._write_manifest()
        finally:
            self._sequence_validator.close()




def find_orphaned_jsonl_parts(manifest_path: str | Path) -> list[str]:
    """Detect JSONL part files not committed in the current manifest."""
    manifest_file = Path(manifest_path)
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    referenced = {str(part.get("path")) for part in manifest.get("parts", [])}
    stem = manifest.get("stream", "decision_context.jsonl")
    suffix = Path(stem).suffix or ".jsonl"
    prefix = Path(stem).stem
    candidates = set(manifest_file.parent.glob(f"{prefix}.part-*{suffix}"))
    candidates.update(manifest_file.parent.glob(f"{prefix}.*.part-*{suffix}"))
    return sorted(path.name for path in candidates if path.name not in referenced)


def read_last_partitioned_jsonl_record(
    manifest_path: str | Path, *, player_id: int | None = None, verify: bool = False
) -> dict[str, Any] | None:
    """Read the latest decision record for a player without materializing the full stream."""
    manifest_file = Path(manifest_path)
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 1 or manifest.get("format") != "partitioned_jsonl":
        raise ValueError(f"Manifesto JSONL incompatível: {manifest_file}")
    for part in reversed(manifest.get("parts", [])):
        path = manifest_file.parent / str(part["path"])
        if verify and (
            path.stat().st_size != int(part["size_bytes"])
            or _sha256_file(path) != part["sha256"]
        ):
            raise ValueError(f"Integridade inválida na parte JSONL: {part['path']}")
        latest = None
        with path.open("rb") as stream:
            for line in stream:
                if not line.strip():
                    continue
                record = json.loads(line.decode("utf-8"))
                if player_id is None or int(record.get("player_id", -1)) == int(player_id):
                    latest = record
        if latest is not None:
            return latest
    return None


def iter_partitioned_jsonl(manifest_path: str | Path, *, verify: bool = False):
    """Yield records part-by-part, keeping audit memory bounded by one artifact."""
    manifest_file = Path(manifest_path)
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 1 or manifest.get("format") != "partitioned_jsonl":
        raise ValueError(f"Manifesto JSONL incompatível: {manifest_file}")
    total = 0
    sequence_validation = _DiskBackedDecisionSequenceValidation()
    try:
        for expected_index, part in enumerate(manifest.get("parts", []), 1):
            if int(part.get("index", -1)) != expected_index:
                raise ValueError("Índice de partes JSONL fora de ordem.")
            part_path = manifest_file.parent / part["path"]
            if verify and (
                part_path.stat().st_size != int(part["size_bytes"])
                or _sha256_file(part_path) != part["sha256"]
            ):
                raise ValueError(f"Integridade inválida na parte JSONL: {part['path']}")
            part_count = 0
            with part_path.open("rb") as stream:
                for line in stream:
                    if not line.strip():
                        continue
                    record = json.loads(line.decode("utf-8"))
                    sequence_validation.add(record)
                    yield record
                    part_count += 1
                    total += 1
            if verify and part_count != int(part.get("record_count", -1)):
                raise ValueError(f"Contagem de registros divergente na parte: {part['path']}")
        if verify and total != int(manifest.get("record_count", -1)):
            raise ValueError("Contagem de registros JSONL divergente.")
        validation_version = int(manifest.get("sequence_validation_version", 1) or 1)
        if verify and validation_version >= 2 and "sequence_validation" in manifest:
            actual_sequence_validation = sequence_validation.result()
            if actual_sequence_validation != manifest["sequence_validation"]:
                raise ValueError("Validação de sequência divergente no manifesto JSONL.")
        if verify and validation_version >= 2 and "global_sequence_validation" in manifest:
            actual_global_sequence_validation = sequence_validation.global_result()
            if actual_global_sequence_validation != manifest["global_sequence_validation"]:
                raise ValueError("Validação da sequência global divergente no manifesto JSONL.")
    finally:
        sequence_validation.close()



def recover_partitioned_jsonl(manifest_path: str | Path) -> dict[str, Any]:
    """Recover complete JSONL records appended before a crash but not yet manifested.

    Incomplete or invalid tails are preserved as sidecar evidence instead of
    being silently discarded. The recovered manifest remains marked incomplete.
    """
    manifest_file = Path(manifest_path)
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 1 or manifest.get("format") != "partitioned_jsonl":
        raise ValueError(f"Manifesto JSONL incompatível: {manifest_file}")
    parts = manifest.get("parts", [])
    referenced = {str(part["path"]) for part in parts}
    recovered_records = 0

    def complete_records(payload: bytes, source: Path):
        records = []
        consumed = 0
        for line in payload.splitlines(keepends=True):
            if not line.endswith(b"\n"):
                break
            if line.strip():
                try:
                    records.append(json.loads(line.decode("utf-8")))
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    evidence = source.with_name(source.name + ".invalid-tail")
                    _atomic_write(evidence, payload[consumed:])
                    raise ValueError(f"Registro JSONL inválido preservado em {evidence.name}") from exc
            consumed += len(line)
        return records, consumed

    for part in parts:
        path = manifest_file.parent / str(part["path"])
        payload = path.read_bytes()
        committed_size = int(part["size_bytes"])
        if len(payload) < committed_size:
            raise ValueError(f"Parte JSONL menor que o manifesto: {path.name}")
        committed_prefix = payload[:committed_size]
        if _sha256(committed_prefix) != part["sha256"]:
            raise ValueError(f"Prefixo comprometido corrompido: {path.name}")
        tail = payload[committed_size:]
        if not tail:
            continue
        records, consumed = complete_records(tail, path)
        if consumed < len(tail):
            _atomic_write(path.with_name(path.name + ".incomplete-tail"), tail[consumed:])
        if records:
            recovered_records += len(records)
            part["record_count"] = int(part["record_count"]) + len(records)
            part["size_bytes"] = committed_size + consumed
            part["sha256"] = _sha256(payload[:committed_size + consumed])
            for record in records:
                sequence = record.get("decision_sequence", record.get("sequence_id"))
                if sequence is not None:
                    if part.get("first_sequence") is None:
                        part["first_sequence"] = sequence
                    part["last_sequence"] = sequence
        _atomic_write(path, payload[:committed_size + consumed])

    # A crash may happen after creating the next numbered part and writing it,
    # but before adding it to the manifest. Recover only contiguous part numbers.
    stream_name = str(manifest.get("stream", "decision_context.jsonl"))
    stream = Path(stream_name)
    orphan_paths = sorted(
        manifest_file.parent.glob(f"{stream.stem}.part-*{stream.suffix}")
    )
    expected_index = len(parts) + 1
    for path in orphan_paths:
        if path.name in referenced:
            continue
        match = re.search(r"\.part-(\d+)", path.name)
        if not match or int(match.group(1)) != expected_index:
            continue
        payload = path.read_bytes()
        records, consumed = complete_records(payload, path)
        if not records:
            continue
        if consumed < len(payload):
            _atomic_write(path.with_name(path.name + ".incomplete-tail"), payload[consumed:])
        valid_payload = payload[:consumed]
        sequence_values = [
            record.get("decision_sequence", record.get("sequence_id"))
            for record in records
        ]
        parts.append({
            "index": expected_index,
            "path": path.name,
            "record_count": len(records),
            "size_bytes": len(valid_payload),
            "sha256": _sha256(valid_payload),
            "first_sequence": next((value for value in sequence_values if value is not None), None),
            "last_sequence": next((value for value in reversed(sequence_values) if value is not None), None),
            "oversized_record": len(valid_payload) > int(manifest.get("max_part_bytes", 0)),
        })
        _atomic_write(path, valid_payload)
        referenced.add(path.name)
        recovered_records += len(records)
        expected_index += 1

    manifest["parts"] = parts
    manifest["sequence_validation_version"] = 2
    def recovered_records_iter():
        for part in parts:
            for line in (manifest_file.parent / str(part["path"])).read_bytes().splitlines():
                if line:
                    yield json.loads(line.decode("utf-8"))

    manifest["sequence_validation"] = _decision_sequence_validation(recovered_records_iter())
    manifest["global_sequence_validation"] = _global_decision_sequence_validation(recovered_records_iter())
    manifest["record_count"] = sum(int(part["record_count"]) for part in parts)
    manifest["size_bytes"] = sum(int(part["size_bytes"]) for part in parts)
    manifest["complete"] = False
    manifest["recovered_after_interruption"] = True
    manifest["recovered_record_count"] = recovered_records
    _atomic_write(
        manifest_file,
        (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    )
    return manifest


def read_partitioned_jsonl(manifest_path: str | Path, *, verify: bool = False) -> list[dict[str, Any]]:
    return list(iter_partitioned_jsonl(manifest_path, verify=verify))




def finalize_partitioned_raw_jsonl(base_path: str | Path, *, max_bytes: int = 2 * 1024 * 1024, max_records: int = 2000) -> dict[str, Any] | None:
    """Losslessly partition a closed append-only JSONL stream, preserving raw lines."""
    base = Path(base_path)
    if not base.is_file():
        return None
    manifest_path = base.with_name(base.name + ".manifest.json")
    if manifest_path.is_file():
        existing = json.loads(manifest_path.read_text(encoding="utf-8"))
        if existing.get("format") == "partitioned_jsonl_raw":
            read_partitioned_raw_jsonl(base)
            try:
                pointer = json.loads(base.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError):
                pointer = {}
            if pointer.get("log_format") != "tft_raw_jsonl_partitioned":
                pointer = {
                    "log_format": "tft_raw_jsonl_partitioned", "schema_version": 1,
                    "manifest": manifest_path.name, "record_count": existing["record_count"],
                    "size_bytes": existing["size_bytes"], "sha256": existing["source_sha256"],
                }
                _atomic_write(base, (json.dumps(pointer, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8"))
            return existing
    source = base.read_bytes()
    if not source:
        return None
    try:
        existing_pointer = json.loads(source.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        existing_pointer = {}
    if existing_pointer.get("log_format") == "tft_raw_jsonl_partitioned":
        raise ValueError(f"Manifesto JSONL bruto ausente ou incompatível: {manifest_path}")
    limit_bytes, limit_records = max(1024, int(max_bytes)), max(1, int(max_records))
    chunks: list[bytes] = []
    current = bytearray()
    count = 0
    for line in source.splitlines(keepends=True):
        if count and (len(current) + len(line) > limit_bytes or count >= limit_records):
            chunks.append(bytes(current))
            current.clear()
            count = 0
        current.extend(line)
        count += 1
    if current:
        chunks.append(bytes(current))
    if len(chunks) == 1 and len(source) <= limit_bytes and len(source.splitlines()) <= limit_records:
        return None
    parts = []
    global_sequences: list[int] = []
    player_sequences_by_player: dict[str, list[int]] = {}
    for index, payload in enumerate(chunks, 1):
        digest = _sha256(payload)
        name = f"{base.stem}.{digest}.part-{index:06d}{base.suffix}"
        path = base.parent / name
        if path.exists() and path.read_bytes() != payload:
            raise FileExistsError(f"Parte existente diverge do conteúdo: {name}")
        if not path.exists():
            _atomic_write(path, payload)
        part_sequences, part_rounds = [], []
        for raw_line in payload.splitlines():
            try:
                record = json.loads(raw_line.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                continue
            if not isinstance(record, dict):
                continue
            sequence = record.get("sequence", record.get("sequence_id"))
            if type(sequence) is int:
                global_sequences.append(sequence)
                part_sequences.append(sequence)
            player_sequence = record.get("player_sequence")
            if type(player_sequence) is int and type(record.get("player_id")) is int:
                player_key = str(record["player_id"])
                player_sequences_by_player.setdefault(player_key, []).append(player_sequence)
            round_number = record.get("round")
            if type(round_number) is int:
                part_rounds.append(round_number)
        parts.append({"index": index, "path": name, "record_count": len(payload.splitlines()),
                      "size_bytes": len(payload), "sha256": digest,
                      "first_sequence": part_sequences[0] if part_sequences else None,
                      "last_sequence": part_sequences[-1] if part_sequences else None,
                      "first_round": part_rounds[0] if part_rounds else None,
                      "last_round": part_rounds[-1] if part_rounds else None,
                      "oversized_record": len(payload) > limit_bytes})
    def sequence_metrics(values: list[int]) -> dict[str, int]:
        unique = sorted(set(values))
        return {
            "sequence_count": len(values),
            "duplicate_count": len(values) - len(unique),
            "out_of_order_count": sum(
                right < left for left, right in zip(values, values[1:])
            ),
            "gap_count": sum(
                max(0, right - left - 1) for left, right in zip(unique, unique[1:])
            ),
        }

    sequence_validation = {
        "contract_id": "tft.sequence-validation",
        "contract_version": 2,
        "scope": "global_and_per_player" if player_sequences_by_player else "global_stream_only",
        "global_stream": sequence_metrics(global_sequences),
        "player_sequence_by_player": {
            player_key: sequence_metrics(values)
            for player_key, values in sorted(player_sequences_by_player.items())
        },
    }
    manifest = {"schema_version": 1, "format": "partitioned_jsonl_raw", "stream": base.name,
                "max_part_bytes": limit_bytes, "max_records_per_part": limit_records,
                "record_count": sum(p["record_count"] for p in parts), "size_bytes": len(source),
                "complete": True, "parts": parts, "sequence_validation": sequence_validation,
                "source_sha256": _sha256(source)}
    manifest_path = base.with_name(base.name + ".manifest.json")
    _atomic_write(manifest_path, (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    pointer = {"log_format": "tft_raw_jsonl_partitioned", "schema_version": 1,
               "manifest": manifest_path.name, "record_count": manifest["record_count"],
               "size_bytes": len(source), "sha256": manifest["source_sha256"]}
    _atomic_write(base, (json.dumps(pointer, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8"))
    return manifest


def iter_partitioned_raw_jsonl_lines(
    base_path: str | Path, *, verify: bool = False
):
    """Yield raw JSONL lines from legacy or partitioned artifacts with bounded memory."""
    base = Path(base_path)
    manifest_path = base.with_name(base.name + ".manifest.json")
    if not manifest_path.is_file():
        with base.open("rb") as stream:
            prefix = stream.read(64 * 1024)
            try:
                pointer = json.loads(prefix.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                pointer = {}
            if pointer.get("log_format") == "tft_raw_jsonl_partitioned":
                raise ValueError(f"Manifesto JSONL bruto ausente: {manifest_path}")
            stream.seek(0)
            yield from stream
        return

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 1 or manifest.get("format") != "partitioned_jsonl_raw":
        raise ValueError(f"Manifesto JSONL bruto incompatível: {manifest_path}")
    total_records = 0
    source_digest = hashlib.sha256()
    for expected, part in enumerate(manifest.get("parts", []), 1):
        if int(part.get("index", -1)) != expected:
            raise ValueError("Índice de partes JSONL bruto fora de ordem.")
        part_path = base.parent / str(part["path"])
        if verify and (
            part_path.stat().st_size != int(part["size_bytes"])
            or _sha256_file(part_path) != part["sha256"]
        ):
            raise ValueError(f"Integridade inválida na parte JSONL bruta: {part['path']}")
        part_records = 0
        with part_path.open("rb") as stream:
            for line in stream:
                source_digest.update(line)
                part_records += 1
                total_records += 1
                yield line
        if verify and part_records != int(part["record_count"]):
            raise ValueError(f"Contagem divergente na parte JSONL bruta: {part['path']}")
    if verify and (
        total_records != int(manifest.get("record_count", -1))
        or source_digest.hexdigest() != manifest.get("source_sha256")
    ):
        raise ValueError("Round-trip divergente no manifesto JSONL bruto.")


def read_partitioned_raw_jsonl(base_path: str | Path, *, verify: bool = False) -> bytes:
    """Compatibility wrapper; streaming consumers should use iter_partitioned_raw_jsonl_lines."""
    return b"".join(iter_partitioned_raw_jsonl_lines(base_path, verify=verify))


def write_session_artifact_manifest(session_dir: str | Path) -> dict[str, Any]:
    """Validate and index every per-player/context log artifact in one small root manifest."""
    root = Path(session_dir)
    artifacts: list[dict[str, Any]] = []
    orphaned: list[dict[str, str]] = []
    total_bytes = 0
    total_records = 0
    total_parts = 0

    def add_artifact(base: Path, kind: str, manifest_path: Path | None = None):
        nonlocal total_bytes, total_records, total_parts
        if manifest_path is not None and manifest_path.is_file():
            if not base.is_file():
                raise FileNotFoundError(
                    f"Arquivo-base/pointer ausente para manifesto de partes: {base.name}"
                )
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            parts = manifest.get("parts", [])
            for part in parts:
                part_path = root / str(part["path"])
                payload = part_path.read_bytes()
                if (
                    len(payload) != int(part["size_bytes"])
                    or _sha256(payload) != part["sha256"]
                ):
                    raise ValueError(
                        f"Integridade inválida ao montar manifesto da sessão: {part_path.name}"
                    )
            size_bytes = sum(int(part["size_bytes"]) for part in parts)
            record_count = int(
                manifest.get("entry_count", manifest.get("record_count", 0))
            )
            total_bytes += size_bytes
            total_records += record_count
            total_parts += len(parts)
            indexed_parts = [
                {
                    "index": part["index"],
                    "path": part["path"],
                    "size_bytes": part["size_bytes"],
                    "sha256": part["sha256"],
                    "record_count": part.get("entry_count", part.get("record_count", 0)),
                    "first_sequence": part.get("first_sequence"),
                    "last_sequence": part.get("last_sequence"),
                    "first_round": part.get("first_round"),
                    "last_round": part.get("last_round"),
                }
                for part in parts
            ]
            manifest_part_paths = {str(part.get("path")) for part in parts}
            if base.is_file() and base.name not in manifest_part_paths:
                pointer_payload = base.read_bytes()
                indexed_parts.insert(0, {
                    "index": 0,
                    "path": base.name,
                    "size_bytes": len(pointer_payload),
                    "sha256": _sha256(pointer_payload),
                    "record_count": 0,
                    "role": "partition_pointer",
                })
                size_bytes += len(pointer_payload)
                total_bytes += len(pointer_payload)
                total_parts += 1
            artifacts.append({
                "name": base.name,
                "format": kind,
                "partitioned": True,
                "complete": manifest.get("complete", True),
                "manifest": manifest_path.name,
                "manifest_sha256": _sha256(manifest_path.read_bytes()),
                "manifest_size_bytes": manifest_path.stat().st_size,
                "record_count": record_count,
                "part_count": len(indexed_parts),
                "size_bytes": size_bytes,
                "sequence_validation": manifest.get("sequence_validation"),
                "parts": indexed_parts,
            })
        elif base.is_file():
            with base.open("rb") as stream:
                prefix = stream.read(64 * 1024)
            if prefix.startswith(b"TFT PLAYER LOG"):
                raise ValueError(f"Manifesto .tft ausente para {base.name}")
            try:
                pointer = json.loads(prefix.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                pointer = {}
            if pointer.get("log_format") == "tft_player_log_partitioned":
                raise ValueError(f"Manifesto JSON ausente para {base.name}")
            size_bytes = base.stat().st_size
            digest = _sha256_file(base)
            total_bytes += size_bytes
            total_parts += 1
            artifacts.append({
                "name": base.name,
                "format": kind,
                "complete": True,
                "partitioned": False,
                "record_count": None,
                "part_count": 1,
                "size_bytes": size_bytes,
                "sha256": digest,
                "parts": [{
                    "index": 1,
                    "path": base.name,
                    "size_bytes": size_bytes,
                    "sha256": digest,
                    "record_count": None,
                }],
            })

    for player_number in range(1, 9):
        tft = root / f"player_{player_number}_log.tft"
        tft_manifest = root / f"{tft.name}.manifest.json"
        add_artifact(tft, "tft_player_text", tft_manifest)
        for name in find_orphaned_partition_files(tft):
            orphaned.append({"artifact": tft.name, "path": name})
        structured = root / f"player_{player_number}_log.json"
        structured_manifest = _json_document_manifest_path(structured)
        add_artifact(structured, "tft_player_structured_json", structured_manifest)
        for name in find_orphaned_json_document_parts(structured):
            orphaned.append({"artifact": structured.name, "path": name})

    context_manifest = root / "decision_context.manifest.json"
    context_base = root / "decision_context.jsonl"
    if context_manifest.is_file():
        add_artifact(context_base, "decision_context_jsonl", context_manifest)
        for name in find_orphaned_jsonl_parts(context_manifest):
            orphaned.append({"artifact": context_base.name, "path": name})
    elif context_base.is_file():
        raise ValueError("Manifesto do contexto de decisão ausente.")

    def add_plain_artifact(base: Path, kind: str, record_count: int):
        nonlocal total_bytes, total_records, total_parts
        if not base.is_file():
            return
        size_bytes = base.stat().st_size
        digest = _sha256_file(base)
        total_bytes += size_bytes
        total_records += record_count
        total_parts += 1
        artifacts.append({
            "name": base.name,
            "format": kind,
            "complete": True,
            "partitioned": False,
            "record_count": record_count,
            "part_count": 1,
            "size_bytes": size_bytes,
            "sha256": digest,
            "parts": [{
                "index": 1,
                "path": base.name,
                "size_bytes": size_bytes,
                "sha256": digest,
                "record_count": record_count,
            }],
        })

    metadata_path = root / "metadata.json"
    add_plain_artifact(metadata_path, "viewer_session_metadata_json", 1)
    # These native Shadow sidecars are consumed by offline audit and must travel
    # with the session, not remain invisible local-only files.
    for sidecar_name in ("composition_diagnostics.jsonl", "strategic_direction_pivot.jsonl"):
        sidecar = root / sidecar_name
        sidecar_manifest = sidecar.with_name(sidecar.name + ".manifest.json")
        if sidecar_manifest.is_file():
            add_artifact(sidecar, "viewer_shadow_jsonl", sidecar_manifest)
            for orphan in find_orphaned_jsonl_parts(sidecar_manifest):
                orphaned.append({"artifact": sidecar.name, "path": orphan})
        elif sidecar.is_file():
            try:
                with sidecar.open("rb") as stream:
                    sidecar_prefix = stream.read(64 * 1024)
                sidecar_pointer = json.loads(sidecar_prefix.decode("utf-8"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError):
                sidecar_pointer = {}
            if sidecar_pointer.get("log_format") == "tft_raw_jsonl_partitioned":
                raise ValueError(f"Manifesto JSONL bruto ausente para {sidecar.name}")
            with sidecar.open("rb") as stream:
                record_count = sum(1 for line in stream if line.strip())
            add_plain_artifact(sidecar, "viewer_shadow_jsonl", record_count)

    metadata = {}
    if metadata_path.is_file():
        try:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            metadata = {}
    result = {
        "schema_version": 1,
        "format": "viewer_session_artifacts",
        "session_id": metadata.get("match_id") or root.name,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "termination": {
            "status": metadata.get("termination_status", "unknown"),
            "reason": metadata.get("termination_reason"),
            "timestamp": metadata.get("termination_timestamp"),
            "last_round": metadata.get("last_round"),
            "last_stage": metadata.get("last_stage"),
            "last_step": metadata.get("last_step"),
            "alive_player_ids": metadata.get("alive_player_ids"),
        },
        "artifact_count": len(artifacts),
        "part_count": total_parts,
        "record_count": total_records,
        "payload_size_bytes": total_bytes,
        "sequence_validation": {
            artifact["name"]: artifact["sequence_validation"]
            for artifact in artifacts
            if artifact.get("sequence_validation") is not None
        },
        "orphaned_part_count": len(orphaned),
        "orphaned_parts": orphaned,
        "artifacts": artifacts,
    }
    _atomic_write(
        root / "viewer_artifacts.manifest.json",
        (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    )
    return result


def validate_session_artifact_manifest(
    manifest_path: str | Path,
) -> dict[str, Any]:
    """Validate session structure and sizes without hashing large payloads.

    SHA-256 remains recorded for explicit publication/integrity checks, but the
    interactive audit path avoids rereading every partition solely to hash it.
    """
    path = Path(manifest_path)
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 1 or manifest.get("format") != "viewer_session_artifacts":
        raise ValueError(f"Manifesto raiz de artefatos incompatível: {path}")
    termination = manifest.get("termination")
    if termination is not None:
        if not isinstance(termination, dict) or termination.get("status") not in {
            "unknown", "running", "completed", "interrupted", "failed"
        }:
            raise ValueError("Estado terminal inválido no manifesto raiz da sessão.")
        if termination.get("status") == "completed" and termination.get("reason") != "engine_finished":
            raise ValueError("Partida marcada como concluída sem confirmação do Engine.")
    artifacts = manifest.get("artifacts", [])
    indexed_names = {str(item.get("name")) for item in artifacts}
    required_if_present = [
        *(f"player_{number}_log.{suffix}" for number in range(1, 9) for suffix in ("tft", "json")),
        "metadata.json", "composition_diagnostics.jsonl", "strategic_direction_pivot.jsonl",
        "decision_context.jsonl",
    ]
    unindexed = [
        name for name in required_if_present
        if (path.parent / name).is_file() and name not in indexed_names
    ]
    if unindexed:
        raise ValueError(
            "Artefatos produzidos não indexados no manifesto da sessão: "
            + ", ".join(sorted(unindexed))
        )
    if int(manifest.get("artifact_count", -1)) != len(artifacts):
        raise ValueError("Quantidade de artefatos divergente no manifesto raiz.")
    metadata_path = path.parent / "metadata.json"
    if metadata_path.is_file():
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        if "metadata.json" not in indexed_names:
            raise ValueError("metadata.json existe mas não está indexado no manifesto raiz.")
        for field in ("player_log_files", "structured_player_log_files"):
            declared = metadata.get(field, [])
            if not isinstance(declared, list):
                raise ValueError(f"Lista {field} inválida em metadata.json.")
            missing = [
                str(name) for name in declared
                if not (path.parent / str(name)).is_file() or str(name) not in indexed_names
            ]
            if missing:
                raise ValueError(
                    f"Logs declarados em metadata.json ausentes ou não indexados ({field}): "
                    + ", ".join(missing)
                )
        context_name = metadata.get("decision_context_file")
        context_manifest_name = metadata.get("decision_context_manifest")
        if context_name and (
            not (path.parent / str(context_name)).is_file()
            or str(context_name) not in indexed_names
        ):
            raise ValueError("Contexto de decisão declarado está ausente ou não indexado.")
        if context_manifest_name and not (path.parent / str(context_manifest_name)).is_file():
            raise FileNotFoundError(
                f"Manifesto do contexto declarado ausente: {context_manifest_name}"
            )
    if int(manifest.get("orphaned_part_count", 0)) != 0:
        raise ValueError("Manifesto da sessão contém partes órfãs não publicáveis.")
    discovered_orphans: list[str] = []
    for number in range(1, 9):
        tft = path.parent / f"player_{number}_log.tft"
        structured = path.parent / f"player_{number}_log.json"
        discovered_orphans.extend(find_orphaned_partition_files(tft))
        discovered_orphans.extend(find_orphaned_json_document_parts(structured))
    context_manifest_path = path.parent / "decision_context.manifest.json"
    if context_manifest_path.is_file():
        discovered_orphans.extend(find_orphaned_jsonl_parts(context_manifest_path))
    if discovered_orphans:
        raise ValueError(
            "Partes extras não indexadas encontradas após a criação do manifesto: "
            + ", ".join(sorted(discovered_orphans))
        )

    total_bytes = 0
    total_parts = 0
    total_records = 0
    for artifact in artifacts:
        artifact_manifest = artifact.get("manifest")
        if artifact_manifest:
            manifest_file = path.parent / artifact_manifest
            if not manifest_file.is_file():
                raise FileNotFoundError(
                    f"Manifesto de artefato ausente: {artifact_manifest}"
                )
            expected_manifest_size = artifact.get("manifest_size_bytes")
            if (
                expected_manifest_size is not None
                and manifest_file.stat().st_size != int(expected_manifest_size)
            ):
                raise ValueError(f"Tamanho divergente no manifesto de artefato: {artifact_manifest}")
        for part in artifact.get("parts", []):
            part_path = path.parent / str(part["path"])
            if not part_path.is_file():
                raise FileNotFoundError(f"Parte de artefato ausente: {part_path.name}")
            part_size = part_path.stat().st_size
            if part_size != int(part["size_bytes"]):
                raise ValueError(f"Tamanho divergente no artefato: {part_path.name}")
            total_bytes += part_size
            total_parts += 1
            if isinstance(part.get("record_count"), int):
                total_records += part["record_count"]
    if total_bytes != int(manifest.get("payload_size_bytes", -1)):
        raise ValueError("Tamanho total divergente no manifesto raiz.")
    if total_parts != int(manifest.get("part_count", -1)):
        raise ValueError("Quantidade de partes divergente no manifesto raiz.")
    if total_records != int(manifest.get("record_count", -1)):
        raise ValueError("Quantidade de registros divergente no manifesto raiz.")
    return manifest


def session_artifact_publication_integrity(manifest_path: str | Path) -> dict[str, dict[str, Any]]:
    """Return expected size/hash for each file in the published session closure."""
    path = Path(manifest_path).resolve()
    manifest = validate_session_artifact_manifest(path)
    expected: dict[str, dict[str, Any]] = {
        path.name: {
            "size_bytes": path.stat().st_size,
            "sha256": _sha256(path.read_bytes()),
        }
    }
    for artifact in manifest.get("artifacts", []):
        if artifact.get("manifest"):
            expected[str(artifact["manifest"])] = {
                "size_bytes": artifact.get("manifest_size_bytes"),
                "sha256": artifact.get("manifest_sha256"),
            }
        for part in artifact.get("parts", []):
            expected[str(part["path"])] = {
                "size_bytes": int(part["size_bytes"]),
                "sha256": str(part["sha256"]),
            }
    return {
        str((path.parent / item).resolve().relative_to(path.parent.parent.resolve())): value
        for item, value in expected.items()
    }


def session_artifact_publication_paths(manifest_path: str | Path) -> set[str]:
    """Return every repository-relative file that must exist in the Git tree."""
    return set(session_artifact_publication_integrity(manifest_path))


def validate_session_artifact_publication(
    manifest_path: str | Path,
    tracked_paths: Iterable[str],
    tracked_integrity: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Compare the manifest closure and content hashes with files in a Git tree."""
    expected = session_artifact_publication_integrity(manifest_path)
    tracked = {str(item).replace("\\\\", "/").removeprefix("./") for item in tracked_paths}
    missing = sorted(set(expected) - tracked)
    if missing:
        raise ValueError(
            "Sessão não reproduzível no Git: arquivos do manifesto ausentes da árvore versionada: "
            + ", ".join(missing)
        )
    if tracked_integrity is not None:
        mismatches = []
        for name, expected_data in expected.items():
            actual = tracked_integrity.get(name)
            if actual is None:
                mismatches.append(f"{name} (conteúdo Git não recuperado)")
                continue
            for field in ("size_bytes", "sha256"):
                wanted = expected_data.get(field)
                observed = actual.get(field)
                if wanted is not None and wanted != observed:
                    mismatches.append(f"{name} ({field} divergente)")
                    break
        if mismatches:
            raise ValueError(
                "Conteúdo versionado diverge do manifesto/local validado: "
                + ", ".join(mismatches)
            )
    return {
        "status": "reproducible_in_git",
        "expected_path_count": len(expected),
        "tracked_path_count": len(set(expected) & tracked),
        "missing_paths": [],
        "content_hashes_verified": tracked_integrity is not None,
    }
