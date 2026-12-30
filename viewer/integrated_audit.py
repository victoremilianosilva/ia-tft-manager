"""Versioned, read-only correlation index across legacy and Composition Intelligence audits."""
from __future__ import annotations

from collections import Counter, defaultdict
from contextlib import closing
from datetime import datetime
from typing import Any, Iterable
import hashlib
import json
import os
import re
import shutil
import sqlite3
import tempfile
import uuid
from pathlib import Path
from functools import wraps

try:
    from viewer import partitioned_artifacts as _partitioned_artifacts
    from viewer.partitioned_artifacts import connect_temporary_sqlite
except ImportError:
    import partitioned_artifacts as _partitioned_artifacts
    from partitioned_artifacts import connect_temporary_sqlite


def _close_temporary_sqlite_connections_on_exit(function):
    """Scope disposable SQLite handles to one integrated-audit invocation."""
    @wraps(function)
    def wrapped(*args, **kwargs):
        registry = _partitioned_artifacts._TEMP_SQLITE_CONNECTIONS
        lock = _partitioned_artifacts._TEMP_SQLITE_CONNECTIONS_LOCK
        with lock:
            existing_ids = {id(connection) for connection in registry}
        try:
            return function(*args, **kwargs)
        finally:
            with lock:
                owned = [
                    connection for connection in registry
                    if id(connection) not in existing_ids
                ]
                owned_ids = {id(connection) for connection in owned}
                registry[:] = [
                    connection for connection in registry
                    if id(connection) not in owned_ids
                ]
            errors = []
            for connection in owned:
                try:
                    connection.close()
                except Exception as exc:
                    errors.append(exc)
            if errors:
                raise ExceptionGroup(
                    "Falha ao fechar conexões SQLite da auditoria integrada.",
                    errors,
                )
    return wrapped


def _new_disk_backed_records():
    try:
        from viewer.partitioned_artifacts import DiskBackedJsonEntries
    except ImportError:
        from partitioned_artifacts import DiskBackedJsonEntries
    return DiskBackedJsonEntries()


INDEX_SCHEMA_VERSION = 2
ACTION_KIND_NAMES = {
    0: "NONE", 1: "BUY_UNIT", 2: "BUY_XP", 3: "REROLL",
    4: "SELL", 5: "MOVE", 6: "HOLD",
}
PPO_ACTION_CATEGORIES = {
    "BUY": "BUY_UNIT", "BUY_UNIT": "BUY_UNIT",
    "REROLL": "REROLL", "REROLL_SHOP": "REROLL",
    "BUY_XP": "BUY_XP", "BUY_EXPERIENCE": "BUY_XP",
    "MOVE": "MOVE", "MOVE_BENCH": "MOVE", "MOVE_BOARD": "MOVE",
    "DEPLOY_OR_MOVE": "MOVE", "SELL": "SELL", "SELL_UNIT": "SELL",
    "PASS": "HOLD", "HOLD": "HOLD",
}

# Canonical semantic taxonomy for observational comparisons. Original labels are
# always retained in the exported records; mappings never change PPO behavior.
PPO_SEMANTIC_TAXONOMY = {
    "BUY": ("BUY_UNIT", "direct"),
    "BUY_UNIT": ("BUY_UNIT", "direct"),
    "SELL": ("SELL_UNIT", "direct"),
    "SELL_UNIT": ("SELL_UNIT", "direct"),
    "BUY_XP": ("BUY_XP", "direct"),
    "BUY_EXPERIENCE": ("BUY_XP", "direct"),
    "REROLL": ("REROLL", "direct"),
    "REROLL_SHOP": ("REROLL", "direct"),
    "MOVE_BOARD": ("DEPLOY_OR_MOVE", "partial"),
    "MOVE_BENCH": ("DEPLOY_OR_MOVE", "partial"),
    "MOVE": ("DEPLOY_OR_MOVE", "partial"),
    "PASS": ("HOLD", "partial"),
    "HOLD": ("HOLD", "partial"),
}
EVALUATOR_SEMANTIC_TAXONOMY = {
    "BUY_UNIT": "BUY_UNIT", "BUY": "BUY_UNIT",
    "SELL": "SELL_UNIT", "SELL_UNIT": "SELL_UNIT",
    "BUY_XP": "BUY_XP", "BUY_EXPERIENCE": "BUY_XP",
    "REROLL": "REROLL", "REROLL_SHOP": "REROLL",
    "MOVE": "DEPLOY_OR_MOVE", "DEPLOY_OR_MOVE": "DEPLOY_OR_MOVE",
    "HOLD": "HOLD",
}


def _normalized_action_source(value: Any) -> str:
    """Return a conservative provenance class for an executed action event."""
    source = str(value or "").strip().casefold()
    if source == "policy":
        return "policy"
    if source in {"forced_or_fallback", "forced", "fallback", "heuristic", "environment"}:
        return "forced_or_fallback"
    return "unavailable"


def normalize_ppo_action(raw_action: Any) -> dict:
    original = str(raw_action or "UNKNOWN").upper()
    mapped = PPO_SEMANTIC_TAXONOMY.get(original)
    return {
        "original": original,
        "semantic_category": mapped[0] if mapped else None,
        "mapping_quality": mapped[1] if mapped else "not_comparable",
        "comparability": "comparable" if mapped else "not_comparable",
    }


def normalize_evaluator_action(raw_action: Any) -> dict:
    original = str(raw_action or "UNKNOWN").upper()
    semantic = EVALUATOR_SEMANTIC_TAXONOMY.get(original)
    return {
        "original": original,
        "semantic_category": semantic,
        "mapping_quality": "direct" if semantic else "not_comparable",
        "comparability": "comparable" if semantic else "not_comparable",
    }


def classify_semantic_pair(ppo_normalized: dict, evaluator_normalized: dict) -> str:
    ppo_category = ppo_normalized.get("semantic_category")
    evaluator_category = evaluator_normalized.get("semantic_category")
    if not ppo_category or not evaluator_category:
        return "not_comparable"
    if ppo_category != evaluator_category:
        return "incompatible"
    if ppo_normalized.get("mapping_quality") != "direct":
        return "partial_compatibility"
    return "direct_match"



class _DiskBackedAuditGroups:
    """Bound the in-memory correlation groups to a small LRU cache.

    Group payloads are serialized to a temporary SQLite database. Iteration
    loads one group at a time and persists mutations when the iterator resumes,
    preserving the public dictionary-like behavior used by the audit builder.
    """

    def __init__(
        self,
        cache_size: int = 64,
        database_path: str | Path | None = None,
        *,
        delete_database_on_close: bool = False,
    ) -> None:
        from collections import OrderedDict
        import tempfile
        from pathlib import Path

        self._temporary = None
        if database_path is None:
            self._temporary = tempfile.TemporaryDirectory(prefix="tft-integrated-groups-")
            resolved_database = Path(self._temporary.name) / "groups.sqlite3"
        else:
            resolved_database = Path(database_path)
            resolved_database.parent.mkdir(parents=True, exist_ok=True)
        self._database_path = resolved_database
        self._delete_database_on_close = bool(delete_database_on_close)
        self._connection = sqlite3.connect(str(resolved_database))
        self._connection.execute("PRAGMA temp_store=FILE")
        self._connection.execute(
            "CREATE TABLE IF NOT EXISTS groups (group_key TEXT PRIMARY KEY, player_id INTEGER NOT NULL, "
            "round_number INTEGER NOT NULL, payload TEXT NOT NULL) WITHOUT ROWID"
        )
        self._cache = OrderedDict()
        self._cache_size = max(1, int(cache_size))

    @staticmethod
    def _encode_key(key: tuple) -> str:
        return json.dumps(list(key), ensure_ascii=False, separators=(",", ":"))

    def _flush(self, key: str, value: dict) -> None:
        decoded = json.loads(key)
        self._connection.execute(
            "INSERT INTO groups(group_key, player_id, round_number, payload) VALUES (?, ?, ?, ?) "
            "ON CONFLICT(group_key) DO UPDATE SET payload=excluded.payload",
            (key, int(decoded[1]), int(decoded[2]),
             json.dumps(value, ensure_ascii=False, separators=(",", ":"), default=str)),
        )

    def _flush_all(self) -> None:
        for key, value in self._cache.items():
            self._flush(key, value)
        self._connection.commit()
        self._cache.clear()

    def setdefault(self, key: tuple, default: dict) -> dict:
        encoded = self._encode_key(key)
        if encoded in self._cache:
            self._cache.move_to_end(encoded)
            return self._cache[encoded]
        row = self._connection.execute(
            "SELECT payload FROM groups WHERE group_key=?", (encoded,)
        ).fetchone()
        value = json.loads(row[0]) if row else default
        self._cache[encoded] = value
        if len(self._cache) > self._cache_size:
            evicted_key, evicted_value = self._cache.popitem(last=False)
            self._flush(evicted_key, evicted_value)
        return value

    def values(self):
        self._flush_all()
        last_key = ""
        while True:
            row = self._connection.execute(
                "SELECT group_key, payload FROM groups WHERE group_key > ? "
                "ORDER BY group_key LIMIT 1", (last_key,)
            ).fetchone()
            if row is None:
                break
            key, payload = row
            value = json.loads(payload)
            yield value
            self._flush(key, value)
            last_key = key
        self._connection.commit()

    def append(self, record):
        """Append one serialized group when restoring a streamed checkpoint."""
        if not isinstance(record, dict):
            return
        key = (
            record.get("match_id"),
            record.get("player_id"),
            record.get("round"),
        )
        if key[1] is None or key[2] is None:
            return
        self.setdefault(key, record)

    def items(self):
        self._flush_all()
        last_key = ""
        while True:
            row = self._connection.execute(
                "SELECT group_key, payload FROM groups WHERE group_key > ? "
                "ORDER BY group_key LIMIT 1", (last_key,)
            ).fetchone()
            if row is None:
                break
            key, payload = row
            value = json.loads(payload)
            yield tuple(json.loads(key)), value
            self._flush(key, value)
            last_key = key
        self._connection.commit()

    @classmethod
    def from_records(cls, records):
        """Restore checkpointed group records into a bounded SQLite-backed store."""
        store = cls()
        for record in records or ():
            if not isinstance(record, dict):
                continue
            key = (
                record.get("match_id"),
                record.get("player_id"),
                record.get("round"),
            )
            if key[1] is None or key[2] is None:
                continue
            store.setdefault(key, record)
        store._flush_all()
        return store

    def sorted_values(self):
        """Iterate finalized groups in player/round order without building a list."""
        self._flush_all()
        last_player = -1
        last_round = -1
        last_key = ""
        while True:
            row = self._connection.execute(
                "SELECT group_key, player_id, round_number, payload FROM groups "
                "WHERE (player_id, round_number, group_key) > (?, ?, ?) "
                "ORDER BY player_id, round_number, group_key LIMIT 1",
                (last_player, last_round, last_key),
            ).fetchone()
            if row is None:
                break
            key, player_id, round_number, payload = row
            value = json.loads(payload)
            yield value
            self._flush(key, value)
            last_player, last_round, last_key = int(player_id), int(round_number), key
        self._connection.commit()

    def __iter__(self):
        return self.sorted_values()

    def __getitem__(self, index):
        if isinstance(index, slice):
            return list(self)[index]
        resolved = int(index)
        count = len(self)
        if resolved < 0:
            resolved += count
        if resolved < 0 or resolved >= count:
            raise IndexError("integrated audit group index out of range")
        row = self._connection.execute(
            "SELECT payload FROM groups ORDER BY player_id, round_number, group_key "
            "LIMIT 1 OFFSET ?", (resolved,),
        ).fetchone()
        if row is None:
            raise IndexError("integrated audit group index out of range")
        return json.loads(row[0])

    def iter_json_items(self):
        return self.sorted_values()

    def __len__(self) -> int:
        self._flush_all()
        return int(self._connection.execute("SELECT COUNT(*) FROM groups").fetchone()[0])

    def __eq__(self, other):
        if isinstance(other, (list, tuple, _DiskBackedAuditGroups)):
            return list(self) == list(other)
        return NotImplemented

    def close(self) -> None:
        connection = getattr(self, "_connection", None)
        if connection is not None:
            connection.close()
            self._connection = None
        if getattr(self, "_delete_database_on_close", False):
            database_path = getattr(self, "_database_path", None)
            if database_path is not None:
                for suffix in ("", "-wal", "-shm"):
                    Path(str(database_path) + suffix).unlink(missing_ok=True)
        temporary = getattr(self, "_temporary", None)
        if temporary is not None:
            temporary.cleanup()
            self._temporary = None

    def __del__(self):
        try:
            self.close()
        except Exception:
            pass


class _IntegratedCorrelationCheckpoint:
    """Persist phase-boundary snapshots so an interrupted correlation can resume safely."""

    SCHEMA_VERSION = 1

    def __init__(self, root: str | Path, inputs: Iterable[str | Path]):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self.inputs = self._fingerprints(inputs)
        self.manifest_path = self.root / "integrated-correlation.checkpoint.json"
        self.work_groups_path = self.root / "integrated-correlation.work.groups.sqlite3"
        self.work_sequences_path = self.root / "integrated-correlation.work.sequences.sqlite3"

    @staticmethod
    def _digest(path: Path) -> str:
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            while chunk := stream.read(1024 * 1024):
                digest.update(chunk)
        return digest.hexdigest()

    @classmethod
    def _fingerprints(cls, inputs: Iterable[str | Path]) -> list[dict[str, Any]]:
        fingerprints = []
        for path in sorted((Path(item) for item in inputs), key=lambda item: str(item)):
            if not path.is_file():
                raise FileNotFoundError(path)
            fingerprints.append({
                "path": str(path.resolve()),
                "size_bytes": path.stat().st_size,
                "sha256": cls._digest(path),
            })
        return fingerprints

    def _atomic_json(self, path: Path, document: dict[str, Any]) -> None:
        descriptor, temporary_name = tempfile.mkstemp(
            prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
        )
        temporary = Path(temporary_name)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
                json.dump(document, stream, ensure_ascii=False, sort_keys=True)
                stream.write("\n")
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)

    def restore(self) -> dict[str, Any] | None:
        if not self.manifest_path.is_file():
            return None
        try:
            manifest = json.loads(self.manifest_path.read_text(encoding="utf-8"))
            if (
                manifest.get("schema_version") != self.SCHEMA_VERSION
                or manifest.get("inputs") != self.inputs
                or manifest.get("status") != "completed"
                or manifest.get("phase_next") not in {"composition", "outcome", "finalize"}
            ):
                return None
            snapshots = {}
            for key in ("groups", "sequences", "state"):
                item = manifest[key]
                name = str(item["path"])
                if Path(name).name != name:
                    return None
                path = self.root / name
                if (
                    not path.is_file()
                    or path.stat().st_size != int(item["size_bytes"])
                    or self._digest(path) != item["sha256"]
                ):
                    return None
                snapshots[key] = path
            for path, required_tables in (
                (snapshots["groups"], {"groups"}),
                (snapshots["sequences"], {"global_sequences", "seen_payloads"}),
            ):
                with closing(sqlite3.connect(str(path))) as connection:
                    integrity = connection.execute("PRAGMA quick_check").fetchone()
                    tables = {
                        row[0] for row in connection.execute(
                            "SELECT name FROM sqlite_master WHERE type='table'"
                        )
                    }
                if not integrity or integrity[0] != "ok" or not required_tables.issubset(tables):
                    return None
            for path in (self.work_groups_path, self.work_sequences_path):
                for suffix in ("-wal", "-shm"):
                    Path(str(path) + suffix).unlink(missing_ok=True)
            shutil.copyfile(snapshots["groups"], self.work_groups_path)
            shutil.copyfile(snapshots["sequences"], self.work_sequences_path)
            state = json.loads(snapshots["state"].read_text(encoding="utf-8"))
            if not isinstance(state, dict):
                return None
            state["phase_next"] = manifest["phase_next"]
            return state
        except (
            OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError, sqlite3.DatabaseError,
        ):
            return None

    def save(
        self,
        groups_connection: sqlite3.Connection,
        sequence_connection: sqlite3.Connection,
        state: dict[str, Any],
        *,
        phase_next: str,
    ) -> None:
        if self._fingerprints_from_paths() != self.inputs:
            raise RuntimeError("integrated audit inputs changed during correlation")
        generation = uuid.uuid4().hex
        files = {
            "groups": self.root / f"integrated-correlation-{generation}.groups.sqlite3",
            "sequences": self.root / f"integrated-correlation-{generation}.sequences.sqlite3",
            "state": self.root / f"integrated-correlation-{generation}.state.json",
        }
        temporary_files = {
            key: path.with_name(f".{path.name}.tmp") for key, path in files.items()
        }
        try:
            for key, connection in (
                ("groups", groups_connection), ("sequences", sequence_connection)
            ):
                # sqlite3.Connection's context manager commits/rolls back but
                # does not close the handle. Windows refuses os.replace() while
                # the destination database is still open, so close it explicitly
                # before publishing the immutable checkpoint snapshot.
                with closing(sqlite3.connect(str(temporary_files[key]))) as destination:
                    connection.commit()
                    connection.backup(destination)
                    destination.commit()
            self._atomic_json(temporary_files["state"], state)
            for key in ("groups", "sequences", "state"):
                os.replace(temporary_files[key], files[key])
            manifest = {
                "schema_version": self.SCHEMA_VERSION,
                "status": "completed",
                "phase_next": phase_next,
                "inputs": self.inputs,
                **{
                    key: {
                        "path": path.name,
                        "size_bytes": path.stat().st_size,
                        "sha256": self._digest(path),
                    }
                    for key, path in files.items()
                },
            }
            previous = None
            if self.manifest_path.is_file():
                try:
                    previous = json.loads(self.manifest_path.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    previous = None
            self._atomic_json(self.manifest_path, manifest)
            if isinstance(previous, dict):
                for key in ("groups", "sequences", "state"):
                    old_name = (previous.get(key) or {}).get("path")
                    if old_name and old_name not in {path.name for path in files.values()}:
                        (self.root / Path(old_name).name).unlink(missing_ok=True)
        finally:
            for path in temporary_files.values():
                path.unlink(missing_ok=True)

    def _fingerprints_from_paths(self) -> list[dict[str, Any]]:
        return self._fingerprints(Path(item["path"]) for item in self.inputs)


def _player_id(value: Any) -> int | None:
    if isinstance(value, int) and not isinstance(value, bool):
        return value
    match = re.search(r"(?:Jogador\s*)?(\d+)", str(value or ""), re.IGNORECASE)
    if not match:
        return None
    number = int(match.group(1))
    return number - 1 if "jogador" in str(value).casefold() else number


def _round(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        match = re.fullmatch(r"\s*(\d+)\s*-\s*(\d+)\s*", str(value or ""))
        if not match:
            return None
        stage, round_in_stage = (int(part) for part in match.groups())
        if stage < 1 or round_in_stage < 1:
            return None
        if stage == 1:
            return round_in_stage
        return 5 + (stage - 2) * 7 + (round_in_stage - 1)


def _timestamp_ms(value: Any) -> int | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return int(value)
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return int(parsed.timestamp() * 1000)
    except (ValueError, OverflowError):
        return None


def _state(event: dict) -> dict:
    return event.get("state_after") or event.get("state_before") or {}


def _shadow(event: dict) -> dict | None:
    for candidate in (event.get("state_after"), event.get("state_before")):
        if isinstance(candidate, dict):
            value = candidate.get("shadow_planning")
            if isinstance(value, dict) and value:
                return value
    return None


def _economic_controller_available(event: dict, composition: dict | None = None) -> bool:
    """Detect controller execution evidence, not generic action economy telemetry."""
    for state in (event.get("state_after"), event.get("state_before")):
        if not isinstance(state, dict):
            continue
        legacy = state.get("shadow_planning") or {}
        if isinstance(legacy, dict) and legacy.get("economic_posture_name") is not None:
            return True
        controller = state.get("economic_controller") or state.get("economic_decision")
        if isinstance(controller, dict) and controller:
            return True
    if composition:
        bridge = composition.get("context_bridge") or {}
        recommended = bridge.get("recommended") or {} if isinstance(bridge, dict) else {}
        posture = recommended.get("economic_posture") or {} if isinstance(recommended, dict) else {}
        if isinstance(posture, dict):
            # The source is emitted even when evidence is insufficient and value=null.
            if posture.get("source") == "EconomicController":
                return True
            quality = str(posture.get("quality") or "").lower()
            if posture.get("value") is not None and quality in ("valid", "partial"):
                return True
    return False


def _nearest_timestamp_record(records: list[tuple[int, int, dict]], timestamp_ms: int):
    """Find the nearest timestamp in a sorted bucket in O(log n).

    Each tuple is (timestamp_ms, original_position, record). Original position
    is retained to preserve the old min() stable tie-break for equal deltas.
    """
    from bisect import bisect_left

    if not records:
        return None
    position = bisect_left(records, (timestamp_ms, -1, {}))
    candidate_times = set()
    if position < len(records):
        candidate_times.add(records[position][0])
    if position:
        candidate_times.add(records[position - 1][0])
    candidates = []
    for candidate_time in candidate_times:
        first_at_time = bisect_left(records, (candidate_time, -1, {}))
        candidates.append(records[first_at_time])
    return min(candidates, key=lambda item: (abs(item[0] - timestamp_ms), item[1]))


def _recommendations(record: dict) -> dict[str, Any]:
    comparison = record.get("action_evaluator_comparison") or {}
    if not isinstance(comparison, dict):
        comparison = {}
    baseline = comparison.get("baseline") or {}
    contextual = comparison.get("contextual") or {}
    if not isinstance(baseline, dict):
        baseline = {}
    if not isinstance(contextual, dict):
        contextual = {}
    if not baseline:
        old = (record.get("diagnostics") or {}).get("action_recommendation") or {}
        if not isinstance(old, dict):
            old = {}
        if old:
            baseline = {
                "recommended_action": old.get("recommended_action"),
                "recommended_champion_id": old.get("recommended_champion_id"),
                "stale": old.get("stale", False),
            }
    result = {}
    for source, item in (("baseline", baseline), ("contextual", contextual)):
        if not item:
            result[source] = None
            continue
        raw = item.get("recommended_action")
        try:
            category = ACTION_KIND_NAMES.get(int(raw))
        except (TypeError, ValueError):
            category = None
        result[source] = {
            "category": category,
            "raw_action": raw,
            "champion_id": item.get("recommended_champion_id"),
            "stale": bool(item.get("stale", False)),
            "available": not bool(item.get("stale", False)) and category not in (None, "NONE"),
        }
    return result


@_close_temporary_sqlite_connections_on_exit
def build_integrated_audit_index(
    decision_timeline: Iterable[dict],
    outcome_timeline: Iterable[dict],
    composition_records: Iterable[dict],
    composition_errors: list[str] | None = None,
    *,
    match_id: str | None = None,
    session_metadata: dict | None = None,
    progress_callback=None,
    checkpoint_dir: str | Path | None = None,
    checkpoint_inputs: Iterable[str | Path] = (),
) -> dict:
    """Correlate by explicit identity, resuming safely at stream boundaries."""
    metadata = session_metadata if isinstance(session_metadata, dict) else {}
    termination_status = metadata.get("termination_status", "unknown")
    if termination_status not in {"unknown", "running", "completed", "interrupted", "failed"}:
        termination_status = "invalid"
    termination = {
        "status": termination_status,
        "reason": metadata.get("termination_reason"),
        "timestamp": metadata.get("termination_timestamp"),
        "last_round": metadata.get("last_round"),
        "last_stage": metadata.get("last_stage"),
        "last_step": metadata.get("last_step"),
        "alive_player_ids": metadata.get("alive_player_ids"),
    }

    checkpoint = (
        _IntegratedCorrelationCheckpoint(checkpoint_dir, checkpoint_inputs)
        if checkpoint_dir is not None else None
    )
    restored_state = checkpoint.restore() if checkpoint is not None else None
    if restored_state is not None and restored_state.get("match_id") != match_id:
        restored_state = None
    if checkpoint is not None:
        if restored_state is None:
            for path in (checkpoint.work_groups_path, checkpoint.work_sequences_path):
                for suffix in ("", "-wal", "-shm"):
                    Path(str(path) + suffix).unlink(missing_ok=True)
        groups = _DiskBackedAuditGroups(
            database_path=checkpoint.work_groups_path,
            delete_database_on_close=True,
        )
        sequence_db = connect_temporary_sqlite(checkpoint.work_sequences_path)
    else:
        groups = _DiskBackedAuditGroups()
        sequence_db = connect_temporary_sqlite()
    # This database is a disposable audit workspace, not a durable user store.
    # Keep hot indexes in cache and avoid fsync-heavy journaling; source artifacts
    # remain the recovery boundary and audit checkpoints are committed by phase.
    sequence_db.execute("PRAGMA temp_store=FILE")
    sequence_db.execute("PRAGMA synchronous=OFF")
    sequence_db.execute("PRAGMA journal_mode=OFF")
    sequence_db.execute("PRAGMA cache_size=-65536")
    sequence_db.execute("PRAGMA mmap_size=268435456")
    sequence_db.execute(
        "CREATE TABLE IF NOT EXISTS global_sequences (match_id TEXT NOT NULL, sequence INTEGER NOT NULL, "
        "PRIMARY KEY (match_id, sequence)) WITHOUT ROWID"
    )
    sequence_db.execute(
        "CREATE TABLE IF NOT EXISTS seen_payloads (namespace TEXT NOT NULL, match_id TEXT NOT NULL, "
        "player_id INTEGER NOT NULL, sequence INTEGER NOT NULL, digest TEXT NOT NULL, "
        "PRIMARY KEY (namespace, match_id, player_id, sequence)) WITHOUT ROWID"
    )

    state = restored_state or {}
    errors = list(state.get("errors", composition_errors or []))
    processed_records = int(state.get("processed_records", 0))
    phase_next = str(state.get("phase_next", "decision"))
    producer_counts: Counter[str] = Counter(state.get("producer_counts", {}))
    legacy_action_evaluator_active = bool(state.get("legacy_action_evaluator_active", False))
    missing_envelope = list(state.get("missing_envelope", []))
    missing_envelope_count = int(state.get("missing_envelope_count", 0))
    bridge_identity_mismatches = list(state.get("bridge_identity_mismatches", []))
    bridge_identity_mismatch_count = int(state.get("bridge_identity_mismatch_count", 0))
    duplicate_sequences = list(state.get("duplicate_sequences", []))
    player_sequence_conflicts = list(state.get("player_sequence_conflicts", []))
    player_sequence_conflict_count = int(state.get("player_sequence_conflict_count", 0))
    composition_sequence_conflicts = list(state.get("composition_sequence_conflicts", []))
    composition_sequence_conflict_count = int(state.get("composition_sequence_conflict_count", 0))
    out_of_order_sequences = list(state.get("out_of_order_sequences", []))
    out_of_order_sequence_count = int(state.get("out_of_order_sequence_count", 0))
    last_sequence_by_player = {
        (item[0], int(item[1])): int(item[2])
        for item in state.get("last_sequence_by_player", [])
    }
    player_duplicate_count = int(state.get("player_duplicate_count", 0))
    duplicate_comp_count = int(state.get("duplicate_comp_count", 0))
    evaluator_comparison_count = int(state.get("evaluator_comparison_count", 0))
    evaluator_divergence_count = int(state.get("evaluator_divergence_count", 0))
    incompatible_schemas = list(state.get("incompatible_schemas", []))
    incompatible_schema_count = int(state.get("incompatible_schema_count", 0))
    legacy_schema_count = int(state.get("legacy_schema_count", 0))

    def report_progress() -> None:
        nonlocal processed_records
        processed_records += 1
        if callable(progress_callback):
            progress_callback(processed_records)

    def save_phase_checkpoint(next_phase: str) -> None:
        if checkpoint is None:
            return
        groups._flush_all()
        sequence_db.commit()
        checkpoint_state = {
            "match_id": match_id,
            "termination": termination,
            "errors": errors,
            "processed_records": processed_records,
            "producer_counts": dict(producer_counts),
            "legacy_action_evaluator_active": legacy_action_evaluator_active,
            "missing_envelope": missing_envelope,
            "missing_envelope_count": missing_envelope_count,
            "bridge_identity_mismatches": bridge_identity_mismatches,
            "bridge_identity_mismatch_count": bridge_identity_mismatch_count,
            "duplicate_sequences": duplicate_sequences,
            "player_sequence_conflicts": player_sequence_conflicts,
            "player_sequence_conflict_count": player_sequence_conflict_count,
            "composition_sequence_conflicts": composition_sequence_conflicts,
            "composition_sequence_conflict_count": composition_sequence_conflict_count,
            "out_of_order_sequences": out_of_order_sequences,
            "out_of_order_sequence_count": out_of_order_sequence_count,
            "last_sequence_by_player": [
                [key[0], key[1], value]
                for key, value in last_sequence_by_player.items()
            ],
            "player_duplicate_count": player_duplicate_count,
            "duplicate_comp_count": duplicate_comp_count,
            "evaluator_comparison_count": evaluator_comparison_count,
            "evaluator_divergence_count": evaluator_divergence_count,
            "incompatible_schemas": incompatible_schemas,
            "incompatible_schema_count": incompatible_schema_count,
            "legacy_schema_count": legacy_schema_count,
        }
        checkpoint.save(
            groups._connection, sequence_db, checkpoint_state, phase_next=next_phase
        )

    if restored_state is not None and callable(progress_callback):
        progress_callback(processed_records)

    def payload_seen(namespace: str, source_match: Any, pid: int, sequence: int, payload: dict):
        encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False, default=str).encode("utf-8")
        digest = hashlib.sha256(encoded).hexdigest()
        # Composition sequence identity is match-wide in the legacy audit;
        # player-log identity is scoped to the player as well.
        key_pid = pid if namespace == "player" else -1
        key = (namespace, str(source_match or ""), key_pid, sequence)
        previous = sequence_db.execute(
            "SELECT digest FROM seen_payloads WHERE namespace = ? AND match_id = ? "
            "AND player_id = ? AND sequence = ?", key,
        ).fetchone()
        if previous is None:
            sequence_db.execute(
                "INSERT INTO seen_payloads(namespace, match_id, player_id, sequence, digest) "
                "VALUES (?, ?, ?, ?, ?)", (*key, digest),
            )
            return False, False
        return True, previous[0] == digest

    def group_for(pid: int, rnd: int, source_match: str | None = None) -> dict:
        resolved_match = source_match if source_match is not None else match_id
        key = (resolved_match, pid, rnd)
        return groups.setdefault(key, {
            "match_id": resolved_match, "player_id": pid, "round": rnd,
            "correlation_key": {"match_id": resolved_match, "player_id": pid, "round": rnd},
            "strategic_reviews": [], "strategic_review_observations": 0,
            "economic_observations": [], "ppo_actions": [], "composition_snapshots": [],
            "composition_versions": [], "action_evaluator_recommendations": [], "outcomes": [],
            "correlation_semantics": "same_match_player_round_association_not_causality",
        })

    if phase_next == "decision":
        for event in decision_timeline or []:
            report_progress()
            if not isinstance(event, dict):
                continue
            pid = _player_id(event.get("player_id", event.get("player")))
            rnd = _round(event.get("round"))
            if pid is None or rnd is None:
                continue
            event_match = event.get("match_id") or match_id
            event_sequence = event.get("sequence_id")
            if isinstance(event_sequence, int):
                duplicate, identical = payload_seen("player", event_match, pid, event_sequence, event)
                if duplicate:
                    player_duplicate_count += 1
                    if identical:
                        continue
                    player_sequence_conflict_count += 1
                    if len(player_sequence_conflicts) < 100:
                        player_sequence_conflicts.append({
                            "match_id": event_match, "player_id": pid,
                            "sequence": event_sequence, "conflict": "same_sequence_different_payload",
                        })
            group = group_for(pid, rnd, event_match)
            action = str(event.get("action_name") or event.get("raw_action") or "UNKNOWN").upper()
            category = PPO_ACTION_CATEGORIES.get(action)
            strategy_phase = _event_ppo_strategy_phase(event)
            native_fields = _event_native_identity_fields(event)
            decision_identity_key = _action_decision_identity_key(
                event_match, pid, rnd,
                native_fields.get("player_decision_sequence"),
                native_fields.get("engine_match_id"),
                native_fields.get("decision_sequence"),
                native_fields.get("engine_instance_id"),
            )
            decision_id = (
                "decision-v1:" + json.dumps(
                    [decision_identity_key, native_fields.get("engine_instance_id")],
                    ensure_ascii=False, separators=(",", ":"),
                )
                if decision_identity_key is not None else None
            )
            decision_identity = {
                "schema_id": "tft.viewer.decision-identity",
                "schema_version": 1,
                "namespace": decision_identity_key[0] if decision_identity_key else "unavailable",
                "status": "available" if decision_identity_key else "identity_unavailable",
                "key": list(decision_identity_key) if decision_identity_key else None,
                "engine_instance_id": native_fields.get("engine_instance_id"),
                "episode_id": native_fields.get("episode_id"),
            }
            state = _state(event)
            composition_id = state.get("active_composition_id") or state.get("composition_id")
            composition_version = state.get("active_composition_version", state.get("composition_version"))
            composition_state = state.get("composition") if isinstance(state.get("composition"), dict) else {}
            composition_id = composition_id or composition_state.get("composition_id")
            composition_version = composition_version if composition_version is not None else composition_state.get("composition_version")
            decision = {
                "source": "structured_player_log",
                "sequence_id": event.get("sequence_id"),
                "composition_id": composition_id,
                "composition_version": composition_version,
                "source_reference": {
                    "file": event.get("source_file") or f"player_{pid + 1}_log.json",
                    "sequence_id": event.get("sequence_id"),
                    "step": event.get("step"),
                },
                "step": event.get("step"),
                "timestamp": event.get("timestamp"),
                "action": action,
                "normalized_category": category,
                "semantic_normalization": normalize_ppo_action(action),
                "strategy": strategy_phase.get("strategy"),
                "strategy_reason": strategy_phase.get("strategy_reason"),
                "ppo_strategy_decision": strategy_phase.get("ppo_strategy_decision"),
                "strategy_source": strategy_phase.get("strategy_source"),
                "stage": strategy_phase.get("stage") if strategy_phase.get("stage") is not None else native_fields.get("stage"),
                "phase": strategy_phase.get("phase") if strategy_phase.get("phase") is not None else native_fields.get("stage"),
                "round": strategy_phase.get("round") if strategy_phase.get("round") is not None else rnd,
                "decision_id": decision_id,
                "decision_identity": decision_identity,
                "player_decision_sequence": native_fields.get("player_decision_sequence"),
                "decision_sequence": native_fields.get("decision_sequence"),
                "engine_match_id": native_fields.get("engine_match_id"),
                "episode_id": native_fields.get("episode_id"),
                "engine_instance_id": native_fields.get("engine_instance_id"),
                "source_payload": event.get("source_payload") or {
                    "action": event.get("action"),
                    "state_before": event.get("state_before"),
                    "state_after": event.get("state_after"),
                    "decision_context": event.get("decision_context"),
                    "economic_diagnostics": event.get("economic_diagnostics"),
                    "legal_action_audit": event.get("legal_action_audit"),
                    "policy_diagnostics": event.get("policy_diagnostics"),
                    "reward_components": event.get("reward_components"),
                    "reward_audit": event.get("reward_audit"),
                    "unit_intent_diagnostics": event.get("unit_intent_diagnostics"),
                    "unit_intent_comparison": event.get("unit_intent_comparison"),
                },
            }
            shadow = _shadow(event)
            evaluator_shadow = shadow or event.get("strategic_planner") or {}
            if evaluator_shadow.get("action_recommendation_name") is not None:
                legacy_action_evaluator_active = True
            if shadow:
                decision["strategic_planner"] = shadow
                group["strategic_reviews"].append({
                    "source": "shadow_planning",
                    "composition_id": composition_id,
                    "composition_version": composition_version,
                    "sequence_id": event.get("sequence_id"),
                    "source_reference": {"file": event.get("source_file") or f"player_{pid + 1}_log.json", "sequence_id": event.get("sequence_id")},
                    "payload": shadow,
                    "step": event.get("step"),
                    "timestamp": event.get("timestamp"),
                    "decision": shadow.get("strategic_decision_name"),
                    "decision_path_reason": shadow.get("decision_path_reason"),
                    "candidate_generation_reason": shadow.get("candidate_generation_reason"),
                    "current_direction": state.get("comp_direction"),
                    "target_direction": shadow.get("target_composition_direction"),
                    "current_direction_score": shadow.get("current_direction_score"),
                    "best_anchor_score": shadow.get("best_anchor_score"),
                    "alternative_advantage": shadow.get("alternative_advantage"),
                    "minimum_adapt_advantage": shadow.get("minimum_adapt_advantage"),
                    "required_pivot_advantage": shadow.get("required_pivot_advantage"),
                    "anchor_confidence": shadow.get("anchor_confidence"),
                    "current_direction_confidence": shadow.get("current_direction_confidence"),
                    "has_anchor_candidate": shadow.get("has_anchor_candidate"),
                    "current_direction_viable": shadow.get("current_direction_viable"),
                })
                producer_counts["strategic_planner"] += 1
            group["ppo_actions"].append(decision)
            producer_counts["ppo"] += 1
            source_payload = event.get("source_payload")
            if not isinstance(source_payload, dict):
                source_payload = {}
            reward_components = (
                event.get("reward_components")
                or source_payload.get("reward_components")
                or {}
            )
            if isinstance(reward_components, dict):
                for component_name, component_value in reward_components.items():
                    if component_value is not None:
                        producer_counts[f"reward_component:{component_name}"] += 1
            reward_audit = event.get("reward_audit") or source_payload.get("reward_audit")
            if isinstance(reward_audit, dict):
                producer_counts["reward_audit_ledger"] += 1
                player_reward = reward_audit.get("player_reward")
                if isinstance(player_reward, dict):
                    for family in (
                        "economic_contextual_reward",
                        "strategic_coherence_reward",
                        "opportunity_cost_reward",
                        "board_quality_shadow",
                    ):
                        if player_reward.get(family) is not None:
                            producer_counts[f"reward_family:{family}"] += 1
                    action_decision = player_reward.get("action_decision")
                    action_event = action_decision.get("event") if isinstance(action_decision, dict) else {}
                    if isinstance(action_event, dict):
                        for field, family in (
                            ("item_assignment_reward", "item_assignment"),
                            ("action_efficiency_reward", "action_efficiency"),
                        ):
                            if action_event.get(field) is not None:
                                producer_counts[f"reward_family:{family}"] += 1
            intent_diagnostics = (
                event.get("unit_intent_diagnostics")
                or source_payload.get("unit_intent_diagnostics")
            )
            if intent_diagnostics is not None:
                producer_counts["ppo_unit_intent_diagnostics"] += 1
            intent_comparison = (
                event.get("unit_intent_comparison")
                or source_payload.get("unit_intent_comparison")
            )
            if intent_comparison is not None:
                producer_counts["ppo_unit_intent_comparison"] += 1
            if _economic_controller_available(event):
                economy = event.get("economic_diagnostics") or {}
                group["economic_observations"].append({
                    "source": "structured_player_log",
                    "sequence_id": event.get("sequence_id"),
                    "step": event.get("step"),
                    "timestamp": event.get("timestamp"),
                    "observed": economy,
                })
                producer_counts["economic_controller"] += 1
        save_phase_checkpoint("composition")

    if phase_next in {"decision", "composition"}:
        for record in composition_records or []:
            report_progress()
            if not isinstance(record, dict):
                continue
            corr = record.get("correlation") if isinstance(record.get("correlation"), dict) else {}
            record_match = record.get("match_id") or corr.get("match_id")
            raw_player_id = record.get("player_id")
            raw_round = record.get("round")
            sequence = record.get("sequence")
            pid = _player_id(raw_player_id if raw_player_id is not None else corr.get("player_id"))
            rnd = _round(raw_round if raw_round is not None else corr.get("round"))
            sequence = sequence if sequence is not None else corr.get("sequence_id")
            schema = record.get("schema_version")
            if schema is None:
                legacy_schema_count += 1
            elif schema not in {1, 2, 3}:
                incompatible_schema_count += 1
                if len(incompatible_schemas) < 100:
                    incompatible_schemas.append({"schema_version": schema, "sequence": sequence, "player_id": pid})
            if pid is None or rnd is None or not record_match:
                missing_envelope_count += 1
                if len(missing_envelope) < 100:
                    missing_envelope.append({
                        "sequence": sequence, "player_id": pid, "round": rnd,
                        "missing": [name for name, value in (
                            ("match_id", record_match), ("player_id", pid), ("round", rnd)
                        ) if value is None],
                    })
                continue
            # Records from another match are never joined into this session.
            if match_id and str(record_match) != str(match_id):
                continue
            bridge_snapshot = record.get("context_bridge") or {}
            bridge_metadata = bridge_snapshot.get("metadata") or {} if isinstance(bridge_snapshot, dict) else {}
            if isinstance(bridge_metadata, dict):
                native_identity = {
                    "match_id": record.get("engine_match_id", corr.get("engine_match_id")),
                    "player_id": pid,
                    "round": rnd,
                    "composition_id": record.get("composition_id"),
                    "composition_version": record.get("composition_version"),
                    "timestamp_unix_ms": record.get("timestamp_unix_ms", corr.get("timestamp_unix_ms")),
                }
                for field, top_value in native_identity.items():
                    bridge_value = bridge_metadata.get(field)
                    if top_value is not None and bridge_value is not None and str(top_value) != str(bridge_value):
                        bridge_identity_mismatch_count += 1
                        if len(bridge_identity_mismatches) < 100:
                            bridge_identity_mismatches.append({
                                "player_id": pid, "round": rnd, "sequence": sequence,
                                "field": field, "record_value": top_value, "bridge_value": bridge_value,
                            })
            if isinstance(sequence, int):
                key = (str(record_match), sequence)
                duplicate, identical = payload_seen("composition", record_match, pid, sequence, record)
                if duplicate:
                    duplicate_comp_count += 1
                    if len(duplicate_sequences) < 100:
                        duplicate_sequences.append({"player_id": pid, "sequence": sequence})
                    if identical:
                        continue
                    composition_sequence_conflict_count += 1
                    if len(composition_sequence_conflicts) < 100:
                        composition_sequence_conflicts.append({
                            "match_id": str(record_match), "player_id": pid,
                            "sequence": sequence, "conflict": "same_sequence_different_payload",
                        })
                sequence_key = (str(record_match), pid)
                previous_sequence = last_sequence_by_player.get(sequence_key)
                if previous_sequence is not None and sequence < previous_sequence:
                    out_of_order_sequence_count += 1
                    if len(out_of_order_sequences) < 100:
                        out_of_order_sequences.append({
                            "match_id": sequence_key[0], "player_id": pid,
                            "previous": previous_sequence, "current": sequence,
                        })
                last_sequence_by_player[sequence_key] = sequence
                if sequence > 0:
                    sequence_db.execute(
                        "INSERT OR IGNORE INTO global_sequences(match_id, sequence) VALUES (?, ?)",
                        (str(record_match), sequence),
                    )
            group = group_for(pid, rnd, str(record_match))
            recommendations = _recommendations(record)
            evaluator_comparison = record.get("action_evaluator_comparison") or {}
            evaluator_comparison_meta = evaluator_comparison.get("comparison") or {} if isinstance(evaluator_comparison, dict) else {}
            if not isinstance(evaluator_comparison_meta, dict):
                evaluator_comparison_meta = {}
            if evaluator_comparison_meta.get("comparison_available"):
                evaluator_comparison_count += 1
                if evaluator_comparison_meta.get("diverged") is True:
                    evaluator_divergence_count += 1
            item = {
                "source": "composition_intelligence",
                "source_reference": {"file": "composition_diagnostics.jsonl", "sequence": sequence},
                "schema_version": schema,
                "sequence": sequence,
                "timestamp_unix_ms": record.get("timestamp_unix_ms", corr.get("timestamp_unix_ms")),
                "composition_id": record.get("composition_id"),
                "composition_version": record.get("composition_version"),
                "stale": bool(record.get("stale", False)),
                "stale_reason": record.get("stale_reason"),
                "action_evaluator_comparison": record.get("action_evaluator_comparison"),
                "recommendations": recommendations,
                "context_bridge": record.get("context_bridge"),
                "diagnostics": record.get("diagnostics"),
                "source_payload": record,
            }
            group["composition_snapshots"].append(item)
            identity = {
                "composition_id": item["composition_id"],
                "composition_version": item["composition_version"],
            }
            if identity not in group["composition_versions"]:
                group["composition_versions"].append(identity)
            group["action_evaluator_recommendations"].append({
                "sequence": sequence, "composition_version": item["composition_version"],
                **recommendations,
            })
            item["timestamp"] = record.get("timestamp")
            producer_counts["composition_intelligence"] += 1
            if recommendations["baseline"] is not None:
                producer_counts["action_evaluator_baseline"] += 1
            if recommendations["contextual"] is not None:
                producer_counts["contextual_action_evaluator"] += 1
            bridge = record.get("context_bridge") or {}
            recommended_bridge = bridge.get("recommended") or {} if isinstance(bridge, dict) else {}
            if not isinstance(recommended_bridge, dict):
                recommended_bridge = {}
            strategic_value = recommended_bridge.get("composition_decision") or {}
            economic_value = recommended_bridge.get("economic_posture") or {}
            if not isinstance(strategic_value, dict):
                strategic_value = {}
            if not isinstance(economic_value, dict):
                economic_value = {}
            if isinstance(strategic_value, dict) and strategic_value.get("value") is not None:
                producer_counts["strategic_planner"] += 1
                group["strategic_reviews"].append({
                    "source": "context_bridge",
                    "composition_id": record.get("composition_id"),
                    "composition_version": record.get("composition_version"),
                    "sequence": sequence,
                    "source_reference": {"file": "composition_diagnostics.jsonl", "sequence": sequence},
                    "payload": strategic_value,
                    "decision": strategic_value.get("value"),
                    "quality": strategic_value.get("quality"),
                    "origin": strategic_value.get("origin"),
                })
            if _economic_controller_available({}, record):
                producer_counts["economic_controller"] += 1
                group["economic_observations"].append({
                    "source": "context_bridge",
                    "sequence": sequence,
                    "posture": economic_value.get("value"),
                    "quality": economic_value.get("quality"),
                    "origin": economic_value.get("origin"),
                })
            diagnostics = record.get("diagnostics") or {}
            if "unit_intentions" in diagnostics:
                producer_counts["unit_priority"] += 1
            if isinstance(diagnostics.get("lineup_plan"), dict):
                producer_counts["lineup"] += 1
            evidence = diagnostics.get("evidence") or {}
            if not isinstance(evidence, dict):
                evidence = {}
            for domain in ("economy", "board", "items"):
                domain_evidence = evidence.get(domain) or {}
                metadata = domain_evidence.get("metadata") or {} if isinstance(domain_evidence, dict) else {}
                if not isinstance(metadata, dict) or not metadata:
                    continue
                producer_counts[f"{domain}_evidence_records"] += 1
                evidence_key = "item_evidence" if domain == "items" else f"{domain}_evidence"
                producer_counts[evidence_key] += 1
                quality_name = str(metadata.get("quality_name") or "").lower()
                is_valid = metadata.get("available") is True and (
                    quality_name == "valid" or (not quality_name and metadata.get("quality") == 2)
                )
                if is_valid:
                    valid_key = "item_evidence_valid" if domain == "items" else f"{domain}_evidence_valid"
                    producer_counts[valid_key] += 1
                if domain == "economy":
                    group["economic_observations"].append({
                        "source": "planner_evidence",
                        "sequence": sequence,
                        "quality": metadata.get("quality_name") or metadata.get("quality"),
                        "available": metadata.get("available"),
                    })
        save_phase_checkpoint("outcome")

    if phase_next in {"decision", "composition", "outcome"}:
        for outcome in outcome_timeline or []:
            report_progress()
            if not isinstance(outcome, dict):
                continue
            pid = _player_id(outcome.get("player"))
            rnd = _round(outcome.get("round"))
            if pid is None or rnd is None:
                continue
            outcome_match = outcome.get("match_id") or match_id
            group = group_for(pid, rnd, outcome_match)
            group["outcomes"].append({
                "source": "round_outcome_timeline",
                "source_reference": {
                    "file": outcome.get("source_file") or f"player_{pid + 1}_log.json",
                    "sequence_id": outcome.get("sequence_id"),
                    "step": outcome.get("step"),
                },
                "step": outcome.get("step"),
                "sequence_id": outcome.get("sequence_id"),
                "placement": outcome.get("placement"),
                "combat_reward": outcome.get("combat_reward"),
                "reward": outcome.get("reward"),
                "source_payload": outcome.get("source_payload") or {
                    "state_after": outcome.get("state_after"),
                    "combat_reward": outcome.get("combat_reward"),
                    "reward": outcome.get("reward"),
                    "placement": outcome.get("placement"),
                },
                "interpretation": "correlation_only_not_causation",
            })
            producer_counts["outcomes"] += 1

    # Rebuild comparison from restored groups even when resuming at finalize.
    comparison = {
        "baseline": {"compared": 0, "matches": 0, "divergences": 0, "unavailable": 0},
        "contextual": {"compared": 0, "matches": 0, "divergences": 0, "unavailable": 0},
        # This is the Action Evaluator recommendation embedded in the exact PPO
        # decision event. It is a separate comparison track, not a substitute
        # for the baseline/contextual snapshot tracks below.
        "shadow_action_evaluator": {
            "compared": 0, "matches": 0, "divergences": 0, "unavailable": 0,
            "legacy_schema_skipped": 0,
        },
        "method": "baseline/contextual: nearest timestamp within same player/round and at most 30 seconds; otherwise unavailable",
        "shadow_action_evaluator_method": "recommendation embedded in the exact same PPO decision event",
        "policy_action_is_not_ground_truth": True,
        "semantic_taxonomy": {
            source: {"direct_match": 0, "partial_compatibility": 0, "incompatible": 0, "not_comparable": 0}
            for source in ("baseline", "contextual", "shadow_action_evaluator")
        },
        "semantic_examples": {"baseline": [], "contextual": [], "shadow_action_evaluator": []},
        "taxonomy_version": 1,
    }
    # Compare the recommendation embedded in each PPO decision first. Unlike
    # Composition Intelligence snapshots, this recommendation belongs to the
    # exact same event, so no timestamp or composition-version join is needed.
    for decision_group in groups.values():
        pid = decision_group["player_id"]
        rnd = decision_group["round"]
        for event in decision_group["ppo_actions"]:
            source = "shadow_action_evaluator"
            shadow = event.get("strategic_planner") or _shadow(event) or {}
            ppo_semantic = event.get("semantic_normalization") or normalize_ppo_action(event.get("action"))
            raw_recommendation = shadow.get("action_recommendation_name")
            if raw_recommendation is None and not legacy_action_evaluator_active:
                comparison[source]["legacy_schema_skipped"] += 1
                continue
            evaluator_semantic = normalize_evaluator_action(raw_recommendation)
            classification = classify_semantic_pair(ppo_semantic, evaluator_semantic)
            if classification == "not_comparable":
                comparison[source]["unavailable"] += 1
                comparison["semantic_taxonomy"][source]["not_comparable"] += 1
            else:
                comparison[source]["compared"] += 1
                if ppo_semantic.get("semantic_category") == evaluator_semantic.get("semantic_category"):
                    comparison[source]["matches"] += 1
                else:
                    comparison[source]["divergences"] += 1
                comparison["semantic_taxonomy"][source][classification] += 1
            if len(comparison["semantic_examples"][source]) < 20:
                comparison["semantic_examples"][source].append({
                    "player_id": pid, "round": rnd,
                    "ppo_original": ppo_semantic.get("original"),
                    "ppo_semantic": ppo_semantic.get("semantic_category"),
                    "evaluator_original": raw_recommendation,
                    "evaluator_semantic": evaluator_semantic.get("semantic_category"),
                    "classification": classification,
                    "correlation": "same_decision_event",
                })

    for key, decision_group in groups.items():
        event_match, pid, rnd = key
        events = decision_group["ppo_actions"]
        snapshots = decision_group["composition_snapshots"]
        usable = []
        by_composition_id: dict[Any, list[tuple[int, int, dict]]] = defaultdict(list)
        by_composition_version: dict[Any, list[tuple[int, int, dict]]] = defaultdict(list)
        by_composition_identity: dict[tuple[Any, Any], list[tuple[int, int, dict]]] = defaultdict(list)
        for original_position, record in enumerate(snapshots):
            rec_time = _timestamp_ms(record.get("timestamp_unix_ms"))
            if rec_time is None:
                rec_time = _timestamp_ms(record.get("timestamp"))
            if rec_time is not None:
                entry = (rec_time, original_position, record)
                usable.append(entry)
                composition_id = record.get("composition_id")
                composition_version = record.get("composition_version")
                by_composition_id[composition_id].append(entry)
                by_composition_version[composition_version].append(entry)
                by_composition_identity[(composition_id, composition_version)].append(entry)
        # Build sorted indexes once per player/round. The previous implementation
        # filtered every snapshot and called min() for every PPO action (O(A*S)).
        # Indexed timestamp lookup keeps exact identity filtering and tie order,
        # while reducing the common fully-identified path to O(S log S + A log S).
        for bucket in (usable, *by_composition_id.values(),
                       *by_composition_version.values(), *by_composition_identity.values()):
            bucket.sort(key=lambda pair: (pair[0], pair[1]))
        for event in events:
            event_time = _timestamp_ms(event.get("timestamp"))
            action = str(event.get("action") or "UNKNOWN").upper()
            actual = event.get("normalized_category") or PPO_ACTION_CATEGORIES.get(action)
            event_comp_id = event.get("composition_id")
            event_comp_version = event.get("composition_version")
            if event_comp_id is not None and event_comp_version is not None:
                eligible_snapshots = by_composition_identity.get((event_comp_id, event_comp_version), [])
            elif event_comp_id is not None:
                eligible_snapshots = by_composition_id.get(event_comp_id, [])
            elif event_comp_version is not None:
                eligible_snapshots = by_composition_version.get(event_comp_version, [])
            else:
                eligible_snapshots = usable
            if event_time is None or not eligible_snapshots:
                for source in ("baseline", "contextual"):
                    comparison[source]["unavailable"] += 1
                    comparison["semantic_taxonomy"][source]["not_comparable"] += 1
                continue
            nearest = _nearest_timestamp_record(eligible_snapshots, event_time)
            if nearest is None:
                for source in ("baseline", "contextual"):
                    comparison[source]["unavailable"] += 1
                    comparison[source]["semantic_taxonomy"][source]["not_comparable"] += 1
                continue
            nearest_time, _original_position, record = nearest
            if abs(nearest_time - event_time) > 30_000:
                for source in ("baseline", "contextual"):
                    comparison[source]["unavailable"] += 1
                    comparison["semantic_taxonomy"][source]["not_comparable"] += 1
                continue
            recommendations = _recommendations(record)
            ppo_semantic = event.get("semantic_normalization") or normalize_ppo_action(action)
            for source in ("baseline", "contextual"):
                recommendation = recommendations[source]
                if actual is None or recommendation is None or not recommendation.get("available"):
                    comparison[source]["unavailable"] += 1
                    evaluator_semantic = normalize_evaluator_action(
                        recommendation.get("category") if recommendation else None
                    )
                    comparison["semantic_taxonomy"][source]["not_comparable"] += 1
                    if len(comparison["semantic_examples"][source]) < 20:
                        comparison["semantic_examples"][source].append({
                            "player_id": pid, "round": rnd,
                            "ppo_original": ppo_semantic.get("original"),
                            "ppo_semantic": ppo_semantic.get("semantic_category"),
                            "evaluator_original": recommendation.get("category") if recommendation else None,
                            "evaluator_semantic": evaluator_semantic.get("semantic_category"),
                            "classification": "not_comparable",
                            "timestamp_delta_ms": abs(nearest_time - event_time),
                        })
                    continue
                comparison[source]["compared"] += 1
                if actual == recommendation["category"]:
                    comparison[source]["matches"] += 1
                else:
                    comparison[source]["divergences"] += 1

                evaluator_semantic = normalize_evaluator_action(recommendation.get("category"))
                classification = classify_semantic_pair(ppo_semantic, evaluator_semantic)
                comparison["semantic_taxonomy"][source][classification] += 1
                if len(comparison["semantic_examples"][source]) < 20:
                    comparison["semantic_examples"][source].append({
                        "player_id": pid, "round": rnd,
                        "ppo_original": action,
                        "ppo_semantic": ppo_semantic.get("semantic_category"),
                        "evaluator_original": recommendation.get("category"),
                        "evaluator_semantic": evaluator_semantic.get("semantic_category"),
                        "classification": classification,
                        "timestamp_delta_ms": abs(nearest_time - event_time),
                    })
    save_phase_checkpoint("finalize")

    for group in groups.values():
        observations = group["strategic_reviews"]
        unique_reviews = {}
        for observation in observations:
            key = (
                observation.get("source"),
                observation.get("composition_id"),
                observation.get("composition_version"),
                observation.get("decision"),
                observation.get("decision_path_reason"),
                observation.get("candidate_generation_reason"),
                observation.get("current_direction"),
                observation.get("target_direction"),
                observation.get("current_direction_score"),
                observation.get("best_anchor_score"),
                observation.get("alternative_advantage"),
                observation.get("minimum_adapt_advantage"),
                observation.get("required_pivot_advantage"),
                observation.get("anchor_confidence"),
                observation.get("current_direction_confidence"),
                observation.get("has_anchor_candidate"),
                observation.get("current_direction_viable"),
                observation.get("origin"),
                observation.get("quality"),
            )
            if key not in unique_reviews:
                unique_reviews[key] = {**observation, "observations": 0}
            unique_reviews[key]["observations"] += 1
        group["strategic_review_observations"] = len(observations)
        group["strategic_reviews"] = list(unique_reviews.values())
        group["strategic_review_count"] = len(group["strategic_reviews"])
        group["composition_versions"].sort(
            key=lambda item: (str(item.get("composition_id")), item.get("composition_version") or 0)
        )
        group["ppo_action_count"] = len(group["ppo_actions"])
        group["composition_snapshot_count"] = len(group["composition_snapshots"])
        group["outcome_count"] = len(group["outcomes"])
        group["correlated"] = bool(group["composition_snapshots"] and group["ppo_actions"])
        group["correlation_quality"] = (
            "same_player_round" if group["correlated"] else "partial_or_unavailable"
        )

    sequence_gap_report = []
    sequence_matches = [
        row[0] for row in sequence_db.execute(
            "SELECT DISTINCT match_id FROM global_sequences ORDER BY match_id"
        )
    ]
    for sequence_match in sequence_matches:
        missing_count = 0
        missing_sample = []
        previous = 0
        cursor = sequence_db.execute(
            "SELECT sequence FROM global_sequences WHERE match_id = ? ORDER BY sequence",
            (sequence_match,),
        )
        for (sequence_value,) in cursor:
            if sequence_value > previous + 1:
                gap_size = sequence_value - previous - 1
                missing_count += gap_size
                remaining_sample = 100 - len(missing_sample)
                if remaining_sample > 0:
                    missing_sample.extend(
                        range(previous + 1, min(sequence_value, previous + 1 + remaining_sample))
                    )
            previous = sequence_value
        if missing_count:
            sequence_gap_report.append({
                "match_id": sequence_match, "count": missing_count, "missing": missing_sample,
            })
    sequence_db.close()
    if checkpoint is not None:
        for suffix in ("", "-wal", "-shm"):
            Path(str(checkpoint.work_sequences_path) + suffix).unlink(missing_ok=True)

    players = sorted({group["player_id"] for group in groups.values()})
    group_count = len(groups)
    source_presence = {
        "strategic_planner": producer_counts["strategic_planner"] > 0,
        "economic_controller": producer_counts["economic_controller"] > 0,
        "economy_evidence": producer_counts["economy_evidence_records"] > 0,
        "economy_evidence_valid": producer_counts["economy_evidence_valid"] > 0,
        "board_evidence": producer_counts["board_evidence_records"] > 0,
        "board_evidence_valid": producer_counts["board_evidence_valid"] > 0,
        "item_evidence": producer_counts["item_evidence"] > 0,
        "item_evidence_valid": producer_counts["item_evidence_valid"] > 0,
        "unit_priority": producer_counts["unit_priority"] > 0,
        "lineup": producer_counts["lineup"] > 0,
        "composition_intelligence": producer_counts["composition_intelligence"] > 0,
        "action_evaluator_baseline": producer_counts["action_evaluator_baseline"] > 0,
        "contextual_action_evaluator": producer_counts["contextual_action_evaluator"] > 0,
        "ppo": producer_counts["ppo"] > 0,
        "reward_audit_ledger": producer_counts["reward_audit_ledger"] > 0,
        "reward_economic_contextual": producer_counts["reward_family:economic_contextual_reward"] > 0,
        "reward_strategic_coherence": producer_counts["reward_family:strategic_coherence_reward"] > 0,
        "reward_opportunity_cost": producer_counts["reward_family:opportunity_cost_reward"] > 0,
        "reward_board_quality_shadow": producer_counts["reward_family:board_quality_shadow"] > 0,
        "reward_item_assignment": producer_counts["reward_family:item_assignment"] > 0,
        "reward_action_efficiency": producer_counts["reward_family:action_efficiency"] > 0,
        "ppo_unit_intent_diagnostics": producer_counts["ppo_unit_intent_diagnostics"] > 0,
        "ppo_unit_intent_comparison": producer_counts["ppo_unit_intent_comparison"] > 0,
        "outcomes": producer_counts["outcomes"] > 0,
    }
    missing_producers = [name for name, present in source_presence.items() if not present]
    result = {
        "schema_version": INDEX_SCHEMA_VERSION,
        "match_id": match_id,
        "termination": termination,
        "group_count": group_count,
        "records_processed": processed_records,
        "players": players,
        "groups": groups,
        "producer_counts": dict(producer_counts),
        "source_presence": source_presence,
        "missing_producers": missing_producers,
        "composition_envelope_missing_count": missing_envelope_count,
        "composition_envelope_missing": missing_envelope[:100],
        "bridge_identity_mismatch_count": bridge_identity_mismatch_count,
        "bridge_identity_mismatches": bridge_identity_mismatches[:100],
        "composition_duplicate_count": duplicate_comp_count,
        "player_log_duplicate_count": player_duplicate_count,
        "player_sequence_conflict_count": player_sequence_conflict_count,
        "player_sequence_conflicts": player_sequence_conflicts[:100],
        "composition_sequence_conflict_count": composition_sequence_conflict_count,
        "composition_sequence_conflicts": composition_sequence_conflicts[:100],
        "evaluator_comparison_count": evaluator_comparison_count,
        "evaluator_divergence_count": evaluator_divergence_count,
        "duplicate_sequences": duplicate_sequences[:100],
        "out_of_order_sequence_count": out_of_order_sequence_count,
        "out_of_order_sequences": out_of_order_sequences[:100],
        "sequence_gaps": sequence_gap_report,
        "incompatible_schema_count": incompatible_schema_count,
        "incompatible_schemas": incompatible_schemas[:100],
        "legacy_schema_count": legacy_schema_count,
        "parse_errors": errors,
        "recommendation_vs_ppo": comparison,
        "limitations": [
            "Associação por match/player/round não demonstra causalidade.",
            "Comparação PPO × Evaluator canônica usa a auditoria por decisão com identidade exata; snapshots próximos no tempo permanecem em trilha diagnóstica separada.",
            "Ação PPO não é ground truth; concordância não é métrica de qualidade.",
            "Taxonomia semântica v1 é uma relação diagnóstica; compatibilidade parcial não equivale a execução idêntica.",
            "Snapshots sem identidade ou timestamp suficiente permanecem unavailable e não são reconstruídos.",
            "Sessões antigas podem não conter o envelope completo; são preservadas como dados legados não correlacionáveis.",
            "Fontes ausentes, stale, partial ou invalid não são convertidas em zero nem substituídas por decisões artificiais.",
        ],
    }
    return result



def reconcile_integrated_evaluator_comparisons(index: dict, evaluator_audit: dict) -> dict:
    """Reconcile PPO/Evaluator comparisons from the exact per-decision audit.

    The source audit validates viewer match, player, round, player decision
    sequence, engine match, global decision sequence and composition identity.
    This function never falls back to timestamp proximity or round-only joins.
    """
    comparison = index.setdefault("recommendation_vs_ppo", {})
    comparison["composition_snapshot_temporal"] = {
        "baseline": dict(comparison.get("baseline") or {}),
        "contextual": dict(comparison.get("contextual") or {}),
        "method": comparison.get("method"),
        "interpretation": "Legacy nearest-timestamp composition snapshot comparison; diagnostic only, not an exact PPO decision join.",
    }
    sources = ("baseline", "contextual")
    exact = {source: {"compared": 0, "matches": 0, "divergences": 0, "unavailable": 0,
                      "exact_action_matches": 0, "evaluator_available": 0, "unavailable_reasons": {}}
             for source in sources}
    semantic = {source: {"direct_match": 0, "partial_compatibility": 0, "incompatible": 0, "not_comparable": 0}
                for source in sources}
    examples = {source: [] for source in sources}
    unavailable_reasons = {source: Counter() for source in sources}
    records = evaluator_audit.get("records") or ()
    identity_counts: Counter[tuple] = Counter()
    missing_identity_count = 0
    legacy_identity_count = 0
    def identity_of(record: dict) -> tuple | None:
        engine_match_id = record.get("engine_match_id")
        if engine_match_id is None:
            engine_match_id = record.get("episode_id")
        return _action_decision_identity_key(
            record.get("match_id"), record.get("player_id"), record.get("round"),
            record.get("player_decision_sequence"), engine_match_id,
            record.get("decision_sequence"), record.get("engine_instance_id"),
        )
    for record in records:
        if not isinstance(record, dict):
            continue
        identity = identity_of(record)
        if identity is None:
            missing_identity_count += 1
        else:
            identity_counts[identity] += 1
            if identity[0] == "legacy-v1":
                legacy_identity_count += 1
    duplicate_identity_count = sum(1 for count in identity_counts.values() if count > 1)
    unique_identity_count = sum(
        1 for identity, count in identity_counts.items()
        if identity[0] == "native-v2" and count == 1
    )
    exact_action_match_count = 0
    evaluator_available_exact_count = 0
    action_status_counts: Counter[str] = Counter()
    evaluator_status_counts: Counter[str] = Counter()
    def evaluator_action(raw: Any) -> dict:
        if raw is None:
            return normalize_evaluator_action(None)
        try:
            numeric = int(raw)
        except (TypeError, ValueError):
            return normalize_evaluator_action(raw)
        return normalize_evaluator_action(ACTION_KIND_NAMES.get(numeric))
    for record in records:
        if not isinstance(record, dict):
            continue
        identity = identity_of(record)
        identity_status = (
            "identity_unavailable" if identity is None
            else "legacy_identity_unverified" if identity[0] == "legacy-v1"
            else "ambiguous_identity" if identity_counts[identity] > 1
            else "unique"
        )
        action_status = str(record.get("action_match_status") or "unavailable")
        evaluator_status = str(record.get("evaluator_status") or "unavailable")
        action_status_counts[action_status] += 1
        evaluator_status_counts[evaluator_status] += 1
        if identity_status == "unique" and action_status == "matched":
            exact_action_match_count += 1
            if evaluator_status == "available":
                evaluator_available_exact_count += 1
        ppo = normalize_ppo_action(record.get("action_name"))
        for source in sources:
            bucket = exact[source]
            recommendation = record.get(source)
            recommendation = recommendation if isinstance(recommendation, dict) else {}
            reason = None
            if identity_status != "unique":
                reason = identity_status
            elif action_status != "matched":
                reason = action_status
            elif evaluator_status != "available":
                reason = f"evaluator_{evaluator_status}"
            elif recommendation.get("stale") is True or (source == "baseline" and record.get("baseline_status") == "stale"):
                reason = "recommendation_stale"
            else:
                evaluator = evaluator_action(recommendation.get("recommended_action"))
                classification = classify_semantic_pair(ppo, evaluator)
                if classification == "not_comparable":
                    reason = "recommendation_or_action_not_comparable"
                else:
                    bucket["compared"] += 1
                    if ppo.get("semantic_category") == evaluator.get("semantic_category"):
                        bucket["matches"] += 1
                    else:
                        bucket["divergences"] += 1
                    semantic[source][classification] += 1
                    if len(examples[source]) < 20:
                        examples[source].append({"match_id": identity[0], "player_id": identity[1],
                            "round": identity[2], "player_decision_sequence": identity[3],
                            "ppo_original": ppo.get("original"), "ppo_semantic": ppo.get("semantic_category"),
                            "evaluator_original": recommendation.get("recommended_action"),
                            "evaluator_semantic": evaluator.get("semantic_category"),
                            "classification": classification, "correlation": "exact_decision_identity"})
            if reason:
                bucket["unavailable"] += 1
                unavailable_reasons[source][reason] += 1
                semantic[source]["not_comparable"] += 1
            if identity_status == "unique" and action_status == "matched":
                bucket["exact_action_matches"] += 1
                if evaluator_status == "available":
                    bucket["evaluator_available"] += 1
    for source in sources:
        exact[source]["unavailable_reasons"] = dict(unavailable_reasons[source])
    comparison["baseline"] = exact["baseline"]
    comparison["contextual"] = exact["contextual"]
    comparison["semantic_taxonomy"] = {**(comparison.get("semantic_taxonomy") or {}), **semantic}
    comparison["semantic_examples"] = {**(comparison.get("semantic_examples") or {}), **examples}
    comparison["method"] = ("baseline/contextual: exact viewer match + engine episode + player + player round "
        "+ player_decision_sequence + global decision_sequence; optional engine_instance_id is cross-checked when present. "
        "Legacy identities without episode/global sequence are isolated and never counted as exact. No timestamp or round-only fallback.")
    reconciliation = {
        "source": "action_evaluator_decision_audit",
        "decision_context_count": int(evaluator_audit.get("decision_context_count", 0)),
        "ppo_action_count": int(evaluator_audit.get("ppo_action_count", 0)),
        "unique_identity_count": unique_identity_count,
        "legacy_identity_count": legacy_identity_count,
        "missing_identity_count": missing_identity_count,
        "duplicate_identity_count": duplicate_identity_count,
        "exact_context_action_matches": int(evaluator_audit.get("native_v2_matched_action_count", exact_action_match_count)),
        "exact_context_action_matches_observed": exact_action_match_count,
        "evaluator_available_on_exact_action": evaluator_available_exact_count,
        "action_match_status_counts": dict(action_status_counts),
        "evaluator_status_counts": dict(evaluator_status_counts),
        "identity_mismatch_count": int(evaluator_audit.get("identity_mismatch_count", 0)),
        "action_reconciliation": dict(evaluator_audit.get("reconciliation") or {}),
        "comparison_scope": "Only unique native-v2 decision identities with action_match_status=matched and evaluator_status=available are eligible; legacy identities remain unverified and are never counted as exact.",
    }
    comparison["exact_identity_reconciliation"] = reconciliation
    index["exact_evaluator_reconciliation"] = reconciliation
    return reconciliation



def _event_source_payload(event: dict) -> dict:
    payload = event.get("source_payload")
    return payload if isinstance(payload, dict) else {}


def _event_policy_diagnostics(event: dict) -> dict:
    diagnostics = event.get("policy_diagnostics")
    if not isinstance(diagnostics, dict):
        diagnostics = _event_source_payload(event).get("policy_diagnostics")
    return diagnostics if isinstance(diagnostics, dict) else {}


def _event_native_identity_fields(event: dict) -> dict:
    """Read exact native identity from the action record or its PPO diagnostic envelope.

    This is a source-field projection only: it never guesses from timestamps,
    event order, evaluator identity, or nearby records.
    """
    diagnostics = _event_policy_diagnostics(event)
    payload = _event_source_payload(event)
    context = event.get("decision_context")
    if not isinstance(context, dict):
        context = payload.get("decision_context")
    if not isinstance(context, dict):
        context = {}
    fields = {
        "player_id": ("player_id",),
        "round": ("round", "player_round"),
        "player_decision_sequence": ("player_decision_sequence",),
        "engine_match_id": ("engine_match_id", "episode_id"),
        "episode_id": ("episode_id",),
        "decision_sequence": ("decision_sequence",),
        "engine_instance_id": ("engine_instance_id",),
        "stage": ("stage",),
    }
    result = {}
    for output, candidates in fields.items():
        value = event.get(output)
        if value is None:
            for source in (diagnostics, context, payload):
                for candidate in candidates:
                    value = source.get(candidate)
                    if value is not None:
                        break
                if value is not None:
                    break
        result[output] = value
    return result


def _event_ppo_strategy_phase(event: dict) -> dict:
    """Project PPO-owned strategy and native phase from structured decision data."""
    diagnostics = _event_policy_diagnostics(event)
    payload = _event_source_payload(event)
    event_context = event.get("decision_context")
    if not isinstance(event_context, dict):
        event_context = {}
    payload_context = payload.get("decision_context")
    if not isinstance(payload_context, dict):
        payload_context = {}
    # The top-level context may be a compact/legacy projection. Merge it over
    # the structured payload so fields present only in the native context
    # (notably stage/round) are not discarded.
    context = {**payload_context, **event_context}
    strategy_decision = (
        event.get("ppo_strategy_decision")
        or diagnostics.get("strategy_decision")
        or diagnostics.get("ppo_strategy_decision")
        or payload.get("ppo_strategy_decision")
    )
    if not isinstance(strategy_decision, dict):
        strategy_decision = {}
    active_strategy = strategy_decision.get("active_strategy")
    strategy = (
        active_strategy if isinstance(active_strategy, str) and active_strategy
        else event.get("strategy") or context.get("strategy")
    )
    strategy_reason = (
        strategy_decision.get("boundary_reason")
        or strategy_decision.get("reason")
        or event.get("strategy_reason")
        or context.get("strategy_reason")
    )
    stage = event.get("stage")
    if stage is None:
        stage = diagnostics.get("stage")
    if stage is None:
        stage = context.get("stage")
    if stage is None:
        stage = payload.get("stage")
    round_number = event.get("round")
    if round_number is None:
        round_number = diagnostics.get("round")
    if round_number is None:
        round_number = context.get("round")
    if round_number is None:
        round_number = payload.get("round")
    return {
        "strategy": strategy,
        "strategy_reason": strategy_reason,
        "ppo_strategy_decision": strategy_decision or None,
        "strategy_source": "ppo_strategy_decision.active_strategy" if active_strategy else (
            "legacy_action_context" if strategy is not None else "unavailable"
        ),
        "stage": stage,
        "round": round_number,
        "phase": stage,
    }


def _action_decision_identity_key(
    match_id: Any, player_id: Any, round_number: Any,
    player_sequence: Any, engine_match_id: Any, decision_sequence: Any,
    engine_instance_id: Any = None,
) -> tuple | None:
    """Return a versioned exact key; never mix native and legacy identities.

    Native identity includes the Engine episode, global snapshot sequence and,
    when supplied, the Engine instance. A record carrying only an instance ID
    is still a partial native identity and must not be downgraded to legacy.
    """
    if (
        match_id is None or type(player_id) is not int or type(round_number) is not int
        or type(player_sequence) is not int or player_sequence < 0
    ):
        return None
    has_engine = engine_match_id is not None
    has_snapshot = decision_sequence is not None
    has_instance = engine_instance_id is not None
    if not has_engine and not has_snapshot:
        if has_instance:
            return None
        return ("legacy-v1", str(match_id), player_id, round_number, player_sequence)
    if has_engine != has_snapshot:
        return None
    if (
        isinstance(engine_match_id, bool)
        or not isinstance(engine_match_id, (int, str))
        or (isinstance(engine_match_id, str) and not engine_match_id.strip())
        or type(decision_sequence) is not int or decision_sequence < 0
        or (
            has_instance and (
                isinstance(engine_instance_id, bool)
                or not isinstance(engine_instance_id, (int, str))
                or (isinstance(engine_instance_id, str) and not engine_instance_id.strip())
            )
        )
    ):
        return None
    return (
        "native-v2", str(match_id), str(engine_match_id),
        player_id, round_number, player_sequence, decision_sequence,
    )


def _action_decision_base_identity_key(
    match_id: Any, player_id: Any, round_number: Any, player_sequence: Any,
) -> tuple | None:
    """Identity shared by records that may need a mismatch explanation."""
    if (
        match_id is None or type(player_id) is not int or type(round_number) is not int
        or type(player_sequence) is not int or player_sequence < 0
    ):
        return None
    return (str(match_id), player_id, round_number, player_sequence)


def build_action_evaluator_decision_audit(
    decision_context_records: list[dict],
    decision_timeline: list[dict],
    *,
    match_id: str | None = None,
    progress_callback=None,
) -> dict:
    """Reconcile evaluator evidence using exact match/player/round/sequence/composition identity.

    A context is never attached to a nearby action. The native per-player
    decision sequence indexes the action, then engine match and global decision
    sequence are cross-checked against the original policy context. Mismatches
    or absent identities remain explicitly unavailable.
    """
    # Identity indexes live in SQLite: unique action/context keys can scale
    # with the match, so keeping them in Python dictionaries would reintroduce
    # an unbounded in-memory correlation structure.
    reconciliation_db = connect_temporary_sqlite()
    reconciliation_db.execute("PRAGMA temp_store=FILE")
    reconciliation_db.execute(
        "CREATE TABLE action_identity (identity_key TEXT PRIMARY KEY, "
        "match_count INTEGER NOT NULL, projection TEXT) WITHOUT ROWID"
    )
    reconciliation_db.execute(
        "CREATE TABLE context_identity (identity_key TEXT PRIMARY KEY, "
        "match_count INTEGER NOT NULL) WITHOUT ROWID"
    )
    reconciliation_db.execute(
        "CREATE TABLE action_base_identity (base_key TEXT NOT NULL, "
        "engine_match_id TEXT, decision_sequence TEXT, engine_instance_id TEXT)"
    )
    reconciliation_db.execute("CREATE INDEX action_base_identity_key ON action_base_identity(base_key)")
    reconciliation_db.execute(
        "CREATE TABLE context_base_identity (base_key TEXT NOT NULL, "
        "engine_match_id TEXT, decision_sequence TEXT, engine_instance_id TEXT)"
    )
    reconciliation_db.execute("CREATE INDEX context_base_identity_key ON context_base_identity(base_key)")

    def encode_identity_key(key: tuple) -> str:
        return json.dumps(list(key), ensure_ascii=False, separators=(",", ":"))

    def encode_base_identity_key(key: tuple) -> str:
        return json.dumps(list(key), ensure_ascii=False, separators=(",", ":"))

    action_coverage_by_player: Counter[str] = Counter()
    action_coverage_by_round: Counter[str] = Counter()
    action_coverage_by_source: Counter[str] = Counter()
    action_coverage_by_player_sequence: Counter[str] = Counter()
    context_coverage_by_player_sequence: Counter[str] = Counter()
    matched_coverage_by_player_sequence: Counter[str] = Counter()
    context_coverage_by_player: Counter[str] = Counter()
    context_coverage_by_round: Counter[str] = Counter()
    matched_coverage_by_player: Counter[str] = Counter()
    identity_scope_counts: Counter[str] = Counter()
    unindexed_action_count = 0
    partial_native_action_count = 0
    action_identity_unavailable_samples = []
    action_count = 0
    unverified_action_source_event_count = 0
    total_action_event_count = 0
    for event in decision_timeline or []:
        if not isinstance(event, dict):
            continue
        total_action_event_count += 1
        native_fields = _event_native_identity_fields(event)
        strategy_phase = _event_ppo_strategy_phase(event)
        raw_player_id = event.get("player_id")
        if raw_player_id is None:
            raw_player_id = native_fields.get("player_id")
        if raw_player_id is None:
            raw_player_id = event.get("player")
        pid = _player_id(raw_player_id)
        rnd = _round(
            event.get("round") if event.get("round") is not None
            else native_fields.get("round")
        )
        player_sequence = native_fields.get("player_decision_sequence")
        event_match = event.get("match_id") or match_id
        event_engine_match_id = native_fields.get("engine_match_id")
        event_decision_sequence = native_fields.get("decision_sequence")
        event_engine_instance_id = native_fields.get("engine_instance_id")
        if pid is not None:
            action_coverage_by_player[str(pid)] += 1
        if rnd is not None:
            action_coverage_by_round[str(rnd)] += 1
        if pid is not None and type(player_sequence) is int:
            action_coverage_by_player_sequence[f"{pid}:{player_sequence}"] += 1
        legal_source = event.get("legal_action_audit")
        legal_source = legal_source if isinstance(legal_source, dict) else {}
        action_source = _normalized_action_source(legal_source.get("action_source"))
        action_coverage_by_source[action_source] += 1
        # The PPO denominator contains only explicitly policy-sampled actions.
        # Unknown provenance remains visible as an execution event, but is never
        # silently promoted to a policy decision for backward compatibility.
        if action_source == "policy":
            action_count += 1
        elif action_source == "unavailable":
            unverified_action_source_event_count += 1
        base_key = _action_decision_base_identity_key(event_match, pid, rnd, player_sequence)
        if base_key is not None:
            reconciliation_db.execute(
                "INSERT INTO action_base_identity(base_key, engine_match_id, decision_sequence, engine_instance_id) VALUES (?, ?, ?, ?)",
                (encode_base_identity_key(base_key),
                 str(event_engine_match_id) if event_engine_match_id is not None else None,
                 str(event_decision_sequence) if event_decision_sequence is not None else None,
                 str(event_engine_instance_id) if event_engine_instance_id is not None else None),
            )
        key = _action_decision_identity_key(
            event_match, pid, rnd, player_sequence,
            event_engine_match_id, event_decision_sequence, event_engine_instance_id,
        )
        if key is None:
            unindexed_action_count += 1
            if (
                (event_engine_match_id is None) != (event_decision_sequence is None)
                or (
                    event_engine_instance_id is not None
                    and event_engine_match_id is None
                    and event_decision_sequence is None
                )
            ):
                # Do not downgrade a partially populated native identity to legacy.
                partial_native_action_count += 1
            if len(action_identity_unavailable_samples) < 100:
                action_identity_unavailable_samples.append({
                    "match_id": event_match, "player_id": pid, "round": rnd,
                    "player_decision_sequence": player_sequence,
                    "engine_match_id": event_engine_match_id,
                    "decision_sequence": event_decision_sequence,
                    "step": event.get("step"), "action_name": event.get("action_name"),
                    "reason": (
                        "partial_native_identity"
                        if (event_engine_match_id is None) != (event_decision_sequence is None)
                        else "required_identity_field_missing_or_invalid"
                    ),
                })
            continue
        identity_scope_counts[key[0]] += 1
        encoded_key = encode_identity_key(key)
        previous = reconciliation_db.execute(
            "SELECT match_count FROM action_identity WHERE identity_key=?",
            (encoded_key,),
        ).fetchone()
        if previous is None:
            legal_audit = event.get("legal_action_audit")
            legal_audit = legal_audit if isinstance(legal_audit, dict) else {}
            action_projection = {
                "step": event.get("step"),
                "player_decision_sequence": player_sequence,
                "decision_sequence": event_decision_sequence,
                "engine_match_id": event_engine_match_id,
                "engine_instance_id": event_engine_instance_id,
                "composition_id": event.get("composition_id"),
                "composition_version": event.get("composition_version"),
                "action_name": event.get("action_name"),
                "strategy": strategy_phase.get("strategy"),
                "strategy_reason": strategy_phase.get("strategy_reason"),
                "ppo_strategy_decision": strategy_phase.get("ppo_strategy_decision"),
                "strategy_source": strategy_phase.get("strategy_source"),
                "stage": strategy_phase.get("stage"),
                "phase": strategy_phase.get("phase"),
                "round": strategy_phase.get("round"),
                "action": event.get("action"),
                "legal_action_audit": legal_audit,
                "action_mask_before": event.get("action_mask_before"),
                "decision_context": event.get("decision_context"),
                "state_before": event.get("state_before"),
                "state_after": event.get("state_after"),
                "reward_components": event.get("reward_components"),
            }
            reconciliation_db.execute(
                "INSERT INTO action_identity(identity_key, match_count, projection) "
                "VALUES (?, 1, ?)",
                (encoded_key, json.dumps(action_projection, ensure_ascii=False, separators=(",", ":"))),
            )
        else:
            reconciliation_db.execute(
                "UPDATE action_identity SET match_count=match_count+1, projection=NULL "
                "WHERE identity_key=?",
                (encoded_key,),
            )

    for context in decision_context_records or []:
        if not isinstance(context, dict):
            continue
        pid = _player_id(context.get("player_id"))
        # The player-specific round is the action identity. The global Engine
        # round can advance between decisions for different players.
        rnd = _round(context.get("player_round") if context.get("player_round") is not None else context.get("round"))
        player_sequence = context.get("player_decision_sequence")
        context_match = context.get("match_id") or match_id
        context_engine_match = (
            context.get("engine_match_id")
            if context.get("engine_match_id") is not None else context.get("episode_id")
        )
        base_key = _action_decision_base_identity_key(context_match, pid, rnd, player_sequence)
        if base_key is not None:
            reconciliation_db.execute(
                "INSERT INTO context_base_identity(base_key, engine_match_id, decision_sequence, engine_instance_id) VALUES (?, ?, ?, ?)",
                (encode_base_identity_key(base_key),
                 str(context_engine_match) if context_engine_match is not None else None,
                 str(context.get("decision_sequence")) if context.get("decision_sequence") is not None else None,
                 str(context.get("engine_instance_id")) if context.get("engine_instance_id") is not None else None),
            )
        key = _action_decision_identity_key(
            context_match, pid, rnd, player_sequence,
            context_engine_match, context.get("decision_sequence"),
            context.get("engine_instance_id"),
        )
        if key is not None:
            encoded_key = encode_identity_key(key)
            reconciliation_db.execute(
                "INSERT INTO context_identity(identity_key, match_count) VALUES (?, 1) "
                "ON CONFLICT(identity_key) DO UPDATE SET match_count=match_count+1",
                (encoded_key,),
            )
    reconciliation_db.commit()

    def classify_counterpart_identity(
        table: str, base_key: tuple | None, engine_match_id: Any, decision_sequence: Any,
        engine_instance_id: Any = None,
    ) -> str:
        if base_key is None:
            return "base_identity_unavailable"
        rows = reconciliation_db.execute(
            f"SELECT engine_match_id, decision_sequence, engine_instance_id FROM {table} WHERE base_key=?",
            (encode_base_identity_key(base_key),),
        ).fetchall()
        if not rows:
            return "no_counterpart_for_player_sequence"
        reasons = []
        for counterpart_engine, counterpart_sequence, counterpart_instance in rows:
            if (
                engine_match_id is None or decision_sequence is None
                or counterpart_engine is None or counterpart_sequence is None
            ):
                reasons.append("counterpart_identity_incomplete")
                continue
            mismatches = []
            if str(engine_match_id) != str(counterpart_engine):
                mismatches.append("engine_episode")
            if str(decision_sequence) != str(counterpart_sequence):
                mismatches.append("decision_sequence")
            if engine_instance_id is not None and counterpart_instance is not None and str(engine_instance_id) != str(counterpart_instance):
                mismatches.append("engine_instance")
            reasons.append(
                "_and_".join(mismatches) + "_mismatch" if mismatches
                else "exact_identity_not_indexed"
            )
        unique = set(reasons)
        return next(iter(unique)) if len(unique) == 1 else "mixed_counterpart_identities"

    def has_context_identity(identity_key: tuple | None) -> bool:
        if identity_key is None:
            return False
        return reconciliation_db.execute(
            "SELECT 1 FROM context_identity WHERE identity_key=?",
            (encode_identity_key(identity_key),),
        ).fetchone() is not None

    ppo_action_kinds = {
        "BUY": 1, "BUY_XP": 2, "REROLL": 3, "SELL": 4,
        "MOVE_BENCH": 5, "MOVE_BOARD": 5, "PASS": 6,
    }
    evaluator_input_delivery_counts: Counter[str] = Counter()
    inference_without_action_reason_counts: Counter[str] = Counter()
    action_without_context_reason_counts: Counter[str] = Counter()
    recommendation_output_leak_count = 0
    candidate_coverage_counts: Counter[str] = Counter()
    ppo_contextual_relation_counts: Counter[str] = Counter()
    records = _new_disk_backed_records()
    matched_action_count = 0
    execution_event_context_match_count = 0
    forced_or_fallback_context_match_count = 0
    action_source_unavailable_context_match_count = 0
    native_v2_matched_action_count = 0
    legacy_matched_action_count = 0
    status_counts: Counter[str] = Counter()
    reason_counts: Counter[str] = Counter()
    reconciliation = Counter({
        "context_identity_unavailable": 0,
        "ambiguous_context_identity": 0,
        "ambiguous_action_identity": 0,
        "action_context_identity_mismatch": 0,
        "action_context_identity_unavailable": 0,
        "composition_identity_unavailable": 0,
        "composition_identity_mismatch": 0,
        "inference_without_action": 0,
        "matched_context_action": 0,
        "forced_or_fallback_context_matches": 0,
        "action_source_unavailable_context_matches": 0,
        "evaluator_available_for_action": 0,
        "action_without_context": 0,
        "action_identity_unavailable": 0,
        "forced_or_fallback_actions": 0,
        "forced_or_fallback_without_context": 0,
        "policy_actions": 0,
        "policy_action_without_context": 0,
        "action_source_unavailable": 0,
        "action_without_context_source_unknown": 0,
        "legacy_identity_contexts": 0,
        "native_v2_identity_contexts": 0,
        "partial_native_identity_contexts": 0,
        "legacy_identity_actions": 0,
        "native_v2_identity_actions": 0,
        "partial_native_identity_actions": 0,
    })
    identity_mismatches = []
    identity_mismatch_total = 0
    context_identity_unavailable_samples = []
    ambiguous_context_identity_samples = []
    ambiguous_action_identity_samples = []
    inference_without_action_samples = []
    context_record_count = 0
    for context in decision_context_records or []:
        if isinstance(context, dict):
            context_record_count += 1
            if callable(progress_callback):
                progress_callback(context_record_count)
        if not isinstance(context, dict):
            continue
        context_match = context.get("match_id") or match_id
        pid = _player_id(context.get("player_id"))
        # Prefer the player-specific round; the global Engine round can move
        # between per-player decisions in the same step.
        rnd = _round(context.get("player_round") if context.get("player_round") is not None else context.get("round"))
        player_sequence = context.get("player_decision_sequence")
        player_round = _round(context.get("player_round"))
        if pid is not None:
            context_coverage_by_player[str(pid)] += 1
        if rnd is not None:
            context_coverage_by_round[str(rnd)] += 1
        if pid is not None and type(player_sequence) is int:
            context_coverage_by_player_sequence[f"{pid}:{player_sequence}"] += 1
        context_engine_match_id = (
            context.get("engine_match_id")
            if context.get("engine_match_id") is not None else context.get("episode_id")
        )
        key = _action_decision_identity_key(
            context_match, pid, rnd, player_sequence,
            context_engine_match_id, context.get("decision_sequence"),
            context.get("engine_instance_id"),
        )
        if key is None:
            reconciliation["context_identity_unavailable"] += 1
            if (
                (context_engine_match_id is None) != (context.get("decision_sequence") is None)
                or (
                    context.get("engine_instance_id") is not None
                    and context_engine_match_id is None
                    and context.get("decision_sequence") is None
                )
            ):
                reconciliation["partial_native_identity_contexts"] += 1
                reason_counts["partial_native_identity"] += 1
            else:
                reason_counts["decision_identity_unavailable"] += 1
            for field, value in (
                ("match_id", context_match), ("player_id", pid),
                ("round", rnd), ("player_decision_sequence", player_sequence),
            ):
                if value is None:
                    reason_counts[f"context_missing_{field}"] += 1
            if len(context_identity_unavailable_samples) < 100:
                context_identity_unavailable_samples.append({
                    "match_id": context_match, "player_id": pid, "round": rnd,
                    "player_decision_sequence": player_sequence,
                    "engine_match_id": context_engine_match_id,
                    "decision_sequence": context.get("decision_sequence"),
                    "reason": (
                        "partial_native_identity"
                        if (context_engine_match_id is None) != (context.get("decision_sequence") is None)
                        else "required_identity_field_missing_or_invalid"
                    ),
                })
            status_counts["unavailable"] += 1
            continue
        if key[0] == "legacy-v1":
            reconciliation["legacy_identity_contexts"] += 1
        else:
            reconciliation["native_v2_identity_contexts"] += 1
        identity_scope_counts[key[0]] += 1
        encoded_key = encode_identity_key(key)
        context_row = reconciliation_db.execute(
            "SELECT match_count FROM context_identity WHERE identity_key=?",
            (encoded_key,),
        ).fetchone()
        context_identity_count = int(context_row[0]) if context_row else 0
        action_row = reconciliation_db.execute(
            "SELECT match_count, projection FROM action_identity WHERE identity_key=?",
            (encoded_key,),
        ).fetchone()
        match_count = int(action_row[0]) if action_row else 0
        action_candidate = (
            json.loads(action_row[1])
            if action_row and action_row[1] is not None else None
        )
        evaluator = context.get("shadow_evaluator_at_decision")
        if not isinstance(evaluator, dict):
            evaluator = {"status": "unavailable", "reason": "evaluator_context_missing"}
        status = str(evaluator.get("status") or "unavailable")
        if status not in {"available", "stale", "unavailable"}:
            status = "unavailable"
        reason = evaluator.get("stale_reason") or evaluator.get("reason")
        diagnostic = evaluator.get("diagnostic_identity")
        identity = evaluator.get("evaluator_identity")
        identity_valid = False
        if status == "available":
            if isinstance(diagnostic, dict) and isinstance(identity, dict):
                pairs = (
                    (identity.get("match_id"), diagnostic.get("engine_match_id")),
                    (identity.get("player_id"), diagnostic.get("player_id")),
                    (identity.get("round"), diagnostic.get("round")),
                    (identity.get("sequence"), diagnostic.get("sequence")),
                    (identity.get("composition_id"), diagnostic.get("composition_id")),
                    (identity.get("composition_version"), diagnostic.get("composition_version")),
                )
                identity_valid = all(left is not None and right is not None and str(left) == str(right)
                                     for left, right in pairs)
            if not identity_valid:
                identity_mismatch_total += 1
                status = "unavailable"
                reason = "evaluator_identity_missing_or_mismatched"
                if len(identity_mismatches) < 100:
                    identity_mismatches.append({
                        "match_id": context_match, "player_id": pid, "round": rnd,
                        "player_decision_sequence": player_sequence,
                        "diagnostic_identity": diagnostic, "evaluator_identity": identity,
                    })
        if match_count != 1:
            action_candidate = None
        action = None
        action_match_status = "unavailable"
        if context_identity_count > 1:
            reconciliation["ambiguous_context_identity"] += 1
            if len(ambiguous_context_identity_samples) < 100:
                ambiguous_context_identity_samples.append({
                    "identity": list(key), "match_count": context_identity_count,
                })
            action_candidate = None
            action_match_status = "ambiguous_context"
        elif match_count > 1:
            action_match_status = "ambiguous"
            reconciliation["ambiguous_action_identity"] += 1
            if len(ambiguous_action_identity_samples) < 100:
                ambiguous_action_identity_samples.append({
                    "identity": list(key), "match_count": match_count,
                })
        elif action_candidate is None:
            reconciliation["inference_without_action"] += 1
            base_key = _action_decision_base_identity_key(context_match, pid, rnd, player_sequence)
            missing_action_reason = classify_counterpart_identity(
                "action_base_identity", base_key, context_engine_match_id,
                context.get("decision_sequence"), context.get("engine_instance_id"),
            )
            inference_without_action_reason_counts[missing_action_reason] += 1
            if len(inference_without_action_samples) < 100:
                inference_without_action_samples.append({
                    "reason": missing_action_reason,
                    "identity_scope": key[0], "match_id": context_match,
                    "engine_match_id": context_engine_match_id,
                    "decision_sequence": context.get("decision_sequence"),
                    "player_id": pid, "round": rnd,
                    "player_decision_sequence": player_sequence,
                    "action_match_status": action_match_status,
                })
        else:
            # The native engine identity is the episode_id in the
            # decision-context envelope. The Viewer session UUID is a separate
            # outer correlation key and must not replace the engine identity.
            # The decision key already scopes Viewer match/player/round/player
            # sequence. Native-v2 additionally requires the Engine episode and
            # global decision sequence. Composition identity is optional state
            # metadata: early-game decisions legitimately have no active comp.
            action_identity_pairs = (
                (
                    (context_engine_match_id, action_candidate.get("engine_match_id")),
                    (context.get("decision_sequence"), action_candidate.get("decision_sequence")),
                    (context.get("player_decision_sequence"), action_candidate.get("player_decision_sequence")),
                )
                if key[0] == "native-v2" else
                ((context.get("player_decision_sequence"), action_candidate.get("player_decision_sequence")),)
            )
            # Engine instance is an additional cross-check when both artifact
            # generations provide it; older action logs remain session-scoped.
            if context.get("engine_instance_id") is not None and action_candidate.get("engine_instance_id") is not None:
                action_identity_pairs += ((context.get("engine_instance_id"), action_candidate.get("engine_instance_id")),)
            composition_pairs = (
                (context.get("composition_id"), action_candidate.get("composition_id")),
                (context.get("composition_version"), action_candidate.get("composition_version")),
            )
            if any(left is None or right is None for left, right in composition_pairs):
                reconciliation["composition_identity_unavailable"] += 1
            if any(
                left is not None and right is not None and str(left) != str(right)
                for left, right in composition_pairs
            ):
                reconciliation["composition_identity_mismatch"] += 1
            if any(left is None or right is None for left, right in action_identity_pairs):
                action_match_status = "identity_unavailable"
                reconciliation["action_context_identity_unavailable"] += 1
            elif all(str(left) == str(right) for left, right in action_identity_pairs):
                execution_event_context_match_count += 1
                candidate_legal_audit = action_candidate.get("legal_action_audit")
                candidate_legal_audit = candidate_legal_audit if isinstance(candidate_legal_audit, dict) else {}
                candidate_source = _normalized_action_source(candidate_legal_audit.get("action_source"))
                if candidate_source == "policy":
                    action = action_candidate
                    action_match_status = "matched"
                    matched_action_count += 1
                    if key[0] == "native-v2":
                        native_v2_matched_action_count += 1
                    else:
                        legacy_matched_action_count += 1
                    matched_coverage_by_player[str(pid)] += 1
                    matched_coverage_by_player_sequence[f"{pid}:{player_sequence}"] += 1
                    reconciliation["matched_context_action"] += 1
                elif candidate_source == "forced_or_fallback":
                    action_match_status = "forced_or_fallback_execution"
                    forced_or_fallback_context_match_count += 1
                    reconciliation["forced_or_fallback_context_matches"] += 1
                else:
                    action_match_status = "action_source_unavailable"
                    action_source_unavailable_context_match_count += 1
                    reconciliation["action_source_unavailable_context_matches"] += 1
            else:
                identity_mismatch_total += 1
                action_match_status = "identity_mismatch"
                reconciliation["action_context_identity_mismatch"] += 1
                if len(identity_mismatches) < 100:
                    identity_mismatches.append({
                        "match_id": context_match, "player_id": pid, "round": rnd,
                        "player_decision_sequence": player_sequence,
                        "action_identity": {
                            "engine_match_id": action_candidate.get("engine_match_id"),
                            "decision_sequence": action_candidate.get("decision_sequence"),
                            "player_decision_sequence": action_candidate.get("player_decision_sequence"),
                            "composition_id": action_candidate.get("composition_id"),
                            "composition_version": action_candidate.get("composition_version"),
                        },
                        "context_identity": {
                            "engine_match_id": context_engine_match_id,
                            "decision_sequence": context.get("decision_sequence"),
                            "player_decision_sequence": context.get("player_decision_sequence"),
                            "composition_id": context.get("composition_id"),
                            "composition_version": context.get("composition_version"),
                        },
                    })
        action_for_record = action
        execution_action_for_record = (
            action_candidate
            if action_match_status in {
                "matched", "forced_or_fallback_execution", "action_source_unavailable"
            }
            else None
        )
        if action is not None and status == "available":
            reconciliation["evaluator_available_for_action"] += 1
        status_counts[status] += 1
        if reason:
            reason_counts[str(reason)] += 1
        comparison = evaluator.get("comparison") if isinstance(evaluator.get("comparison"), dict) else {}
        contextual = evaluator.get("contextual_evaluator") if isinstance(evaluator.get("contextual_evaluator"), dict) else {}
        baseline = evaluator.get("baseline_evaluator") if isinstance(evaluator.get("baseline_evaluator"), dict) else {}
        policy_output = context.get("policy_output")
        policy_output = policy_output if isinstance(policy_output, dict) else {}
        positioning_policy_comparison = policy_output.get("positioning_policy_comparison")
        if not isinstance(positioning_policy_comparison, dict):
            positioning_policy_comparison = None
        combat_start_threat_assessment = policy_output.get("combat_start_threat_assessment")
        if not isinstance(combat_start_threat_assessment, dict):
            combat_start_threat_assessment = None
        combat_snapshot = context.get("combat_snapshot")
        if not isinstance(combat_snapshot, dict):
            combat_snapshot = policy_output.get("combat_snapshot")
        if not isinstance(combat_snapshot, dict) and isinstance(combat_start_threat_assessment, dict):
            combat_snapshot = combat_start_threat_assessment.get("combat_snapshot", combat_start_threat_assessment.get("snapshot"))
        if not isinstance(combat_snapshot, dict):
            combat_snapshot = None
        evaluator_input_delivery = context.get("evaluator_input_delivery")
        evaluator_input_delivery = (
            evaluator_input_delivery if isinstance(evaluator_input_delivery, dict) else {}
        )
        delivery_status = str(evaluator_input_delivery.get("status") or "unavailable")
        evaluator_input_delivery_counts[delivery_status] += 1
        policy_input = context.get("policy_input")
        forbidden_policy_fields = {
            "recommended_action", "recommended_champion_id", "contextual_evaluator",
            "shadow_evaluator_at_decision", "native_action_resolution",
        }
        if isinstance(policy_input, dict) and forbidden_policy_fields.intersection(policy_input):
            recommendation_output_leak_count += 1
        action_name = action_for_record.get("action_name") if action_for_record else None
        ppo_kind = ppo_action_kinds.get(str(action_name or "").upper())
        contextual_candidates = contextual.get("candidates")
        if action_for_record is None:
            candidate_coverage = "no_correlated_action"
            ppo_contextual_relation = "no_correlated_action"
        elif ppo_kind is None:
            candidate_coverage = "unsupported_ppo_action"
            ppo_contextual_relation = "not_comparable"
        elif not isinstance(contextual_candidates, list):
            candidate_coverage = "candidates_unavailable"
            ppo_contextual_relation = "not_comparable"
        else:
            candidate_coverage = (
                "covered" if any(
                    isinstance(candidate, dict)
                    and candidate.get("eligible") is True
                    and candidate.get("kind") == ppo_kind
                    for candidate in contextual_candidates
                ) else "not_covered"
            )
            ppo_contextual_relation = (
                "same_action_kind"
                if contextual.get("recommended_action") == ppo_kind
                else "different_action_kind"
            )
        candidate_coverage_counts[candidate_coverage] += 1
        ppo_contextual_relation_counts[ppo_contextual_relation] += 1
        records.append({
            "match_id": context_match,
            "identity_scope": key[0],
            "engine_match_id": context_engine_match_id,
            "engine_instance_id": context.get("engine_instance_id"),
            "decision_sequence": context.get("decision_sequence"),
            "player_id": pid,
            "round": rnd,
            "player_round": player_round,
            "player_decision_sequence": player_sequence,
            "action_step": action_for_record.get("step") if action_for_record else None,
            "action_player_decision_sequence": (
                action_for_record.get("player_decision_sequence") if action_for_record else None
            ),
            "action_decision_sequence": (
                action_for_record.get("decision_sequence") if action_for_record else None
            ),
            "action_engine_match_id": (
                action_for_record.get("engine_match_id") if action_for_record else None
            ),
            "action_composition_id": (
                action_for_record.get("composition_id") if action_for_record else None
            ),
            "action_composition_version": (
                action_for_record.get("composition_version") if action_for_record else None
            ),
            "action_name": action_for_record.get("action_name") if action_for_record else None,
            "action": action_for_record.get("action") if action_for_record else None,
            "legal_action_audit": action_for_record.get("legal_action_audit") if action_for_record else None,
            "action_mask_before": action_for_record.get("action_mask_before") if action_for_record else None,
            "decision_context": action_for_record.get("decision_context") if action_for_record else None,
            "state_before": action_for_record.get("state_before") if action_for_record else None,
            "state_after": action_for_record.get("state_after") if action_for_record else None,
            "reward_components": action_for_record.get("reward_components") if action_for_record else None,
            "strategy": action_for_record.get("strategy") if action_for_record else None,
            "action_source": (
                _normalized_action_source((action_for_record.get("legal_action_audit") or {}).get("action_source"))
                if action_for_record else None
            ),
            "execution_action_name": execution_action_for_record.get("action_name") if execution_action_for_record else None,
            "execution_action": execution_action_for_record.get("action") if execution_action_for_record else None,
            "execution_action_source": (
                _normalized_action_source((execution_action_for_record.get("legal_action_audit") or {}).get("action_source"))
                if execution_action_for_record else None
            ),
            "execution_action_match_status": action_match_status if execution_action_for_record else "unavailable",
            "action_match_status": action_match_status,
            "evaluator_status": status,
            "evaluator_reason": reason,
            "evaluator_identity": identity,
            "diagnostic_identity": diagnostic,
            "baseline": baseline,
            "baseline_status": (
                "stale" if baseline.get("stale") else
                "available" if baseline else "unavailable"
            ),
            "contextual": contextual,
            "evaluator_input_delivery": evaluator_input_delivery,
            "recommendation_output_passed_to_policy": (
                evaluator_input_delivery.get("recommendation_output_passed_to_policy")
            ),
            "candidate_generation": evaluator.get("candidate_generation"),
            "comparison": comparison,
            "baseline_contextual_diverged": comparison.get("diverged"),
            "ppo_contextual_relation": ppo_contextual_relation,
            "ppo_candidate_coverage": candidate_coverage,
            "ppo_action_kind": ppo_kind,
            "strategic_positioning": evaluator.get("strategic_positioning"),
            "positioning_policy_comparison": positioning_policy_comparison,
            "combat_start_threat_assessment": combat_start_threat_assessment,
            "combat_snapshot": combat_snapshot,
            "lobby_id": context.get("lobby_id"),
            "strategic_context_sequence": context.get("strategic_context_sequence"),
            "native_action_resolution": evaluator.get("native_action_resolution"),
            "shadow_auxiliary_supervision": context.get("shadow_auxiliary_supervision"),
            "correlation_semantics": (
                "native_v2_viewer_match_engine_episode_player_round_global_sequence_player_sequence"
                if key[0] == "native-v2"
                else "legacy_v1_viewer_match_player_round_player_sequence"
            ),
        })

    action_without_context_samples = []
    action_without_context_count = 0
    for event in (decision_timeline or []):
        if not isinstance(event, dict):
            continue
        legal = event.get("legal_action_audit")
        source = _normalized_action_source(legal.get("action_source") if isinstance(legal, dict) else None)
        if source != "policy":
            # Forced and unknown-provenance events have separate buckets; they
            # are never reported as policy actions missing a context.
            continue
        key = _action_decision_identity_key(
            event.get("match_id") or match_id,
            _player_id(event.get("player_id", event.get("player"))),
            _round(event.get("round")),
            event.get("player_decision_sequence"),
            (event.get("engine_match_id") if event.get("engine_match_id") is not None else event.get("episode_id")),
            event.get("decision_sequence"), event.get("engine_instance_id"),
        )
        if key is None:
            continue
        if key[0] == "legacy-v1":
            reconciliation["legacy_identity_actions"] += 1
        else:
            reconciliation["native_v2_identity_actions"] += 1
        if not has_context_identity(key):
            action_without_context_count += 1
            base_key = _action_decision_base_identity_key(
                event.get("match_id") or match_id,
                _player_id(event.get("player_id", event.get("player"))),
                _round(event.get("round")), event.get("player_decision_sequence"),
            )
            missing_context_reason = classify_counterpart_identity(
                "context_base_identity", base_key,
                (event.get("engine_match_id") if event.get("engine_match_id") is not None else event.get("episode_id")),
                event.get("decision_sequence"), event.get("engine_instance_id"),
            )
            action_without_context_reason_counts[missing_context_reason] += 1
            if len(action_without_context_samples) < 100:
                action_without_context_samples.append({
                    "reason": missing_context_reason,
                    "identity_scope": key[0], "match_id": event.get("match_id") or match_id,
                    "engine_match_id": (event.get("engine_match_id") if event.get("engine_match_id") is not None else event.get("episode_id")),
                    "decision_sequence": event.get("decision_sequence"),
                    "player_id": _player_id(event.get("player_id", event.get("player"))),
                    "round": _round(event.get("round")),
                    "player_decision_sequence": event.get("player_decision_sequence"),
                    "step": event.get("step"), "action_name": event.get("action_name"),
                    "action_source": ((event.get("legal_action_audit") or {}).get("action_source")
                                      if isinstance(event.get("legal_action_audit"), dict) else None),
                })
    reconciliation["action_without_context"] = action_without_context_count
    reconciliation["action_identity_unavailable"] = unindexed_action_count
    reconciliation["partial_native_identity_actions"] = partial_native_action_count
    for event in (decision_timeline or []):
        if not isinstance(event, dict):
            continue
        pid = _player_id(event.get("player_id", event.get("player")))
        rnd = _round(event.get("round"))
        player_sequence = event.get("player_decision_sequence")
        event_match = event.get("match_id") or match_id
        key = _action_decision_identity_key(
            event_match, pid, rnd, player_sequence,
            (event.get("engine_match_id") if event.get("engine_match_id") is not None else event.get("episode_id")),
            event.get("decision_sequence"), event.get("engine_instance_id"),
        )
        legal = event.get("legal_action_audit") or {}
        source = _normalized_action_source(legal.get("action_source") if isinstance(legal, dict) else None)
        if source == "forced_or_fallback":
            reconciliation["forced_or_fallback_actions"] += 1
            if key is None or not has_context_identity(key):
                reconciliation["forced_or_fallback_without_context"] += 1
                # Forced events have their own provenance bucket; do not mix
                # them into policy action-without-context diagnostics.
                if key is None:
                    if len(action_without_context_samples) < 100:
                        action_without_context_samples.append({
                            "reason": "action_identity_unavailable_forced_or_fallback",
                            "match_id": event_match, "player_id": pid, "round": rnd,
                            "player_decision_sequence": player_sequence,
                            "engine_match_id": event.get("engine_match_id") or event.get("episode_id"),
                            "decision_sequence": event.get("decision_sequence"),
                            "step": event.get("step"), "action_name": event.get("action_name"),
                            "action_source": source,
                        })
        elif source == "policy":
            reconciliation["policy_actions"] += 1
            if key is not None and not has_context_identity(key):
                reconciliation["policy_action_without_context"] += 1
        else:
            reconciliation["action_source_unavailable"] += 1
            if key is not None and not has_context_identity(key):
                reconciliation["action_without_context_source_unknown"] += 1
    reconciliation["action_without_context"] = action_without_context_count
    reconciliation_db.close()
    player_sequence_keys = sorted(
        set(action_coverage_by_player_sequence)
        | set(context_coverage_by_player_sequence)
        | set(matched_coverage_by_player_sequence)
    )
    player_sequence_coverage = {
        key: {
            "contexts": context_coverage_by_player_sequence.get(key, 0),
            "actions": action_coverage_by_player_sequence.get(key, 0),
            "matched": matched_coverage_by_player_sequence.get(key, 0),
        }
        for key in player_sequence_keys
    }

    context_stream_integrity = {}
    context_manifest_path = getattr(decision_context_records, "manifest_path", None)
    if context_manifest_path is not None:
        try:
            context_manifest = json.loads(Path(context_manifest_path).read_text(encoding="utf-8"))
            computed_player_sequences = getattr(decision_context_records, "sequence_validation", None)
            computed_global_sequences = getattr(decision_context_records, "global_sequence_validation", None)
            context_stream_integrity = {
                "manifest_record_count": context_manifest.get("record_count"),
                "part_count": len(context_manifest.get("parts") or []),
                "manifest_sequence_validation_version": context_manifest.get("sequence_validation_version", 1),
                "sequence_validation_status": (
                    "computed_from_verified_stream_v2"
                    if computed_player_sequences is not None and computed_global_sequences is not None
                    else "manifest_v2" if int(context_manifest.get("sequence_validation_version", 1) or 1) >= 2
                    else "legacy_v1_manifest"
                ),
                "sequence_validation": (
                    computed_player_sequences if computed_player_sequences is not None
                    else context_manifest.get("sequence_validation") or {}
                ),
                "global_sequence_validation": (
                    computed_global_sequences if computed_global_sequences is not None
                    else context_manifest.get("global_sequence_validation") or {}
                ),
            }
        except (OSError, ValueError, TypeError):
            context_stream_integrity = {"manifest_metadata_status": "unavailable"}

    return {
        "schema_version": 2,
        "match_id": match_id,
        "context_stream_integrity": context_stream_integrity,
        "decision_context_count": context_record_count,
        "ppo_action_count": action_count,
        "unverified_action_source_event_count": unverified_action_source_event_count,
        "total_action_event_count": total_action_event_count,
        "execution_event_context_match_count": execution_event_context_match_count,
        "forced_or_fallback_context_match_count": forced_or_fallback_context_match_count,
        "action_source_unavailable_context_match_count": action_source_unavailable_context_match_count,
        "matched_action_count": matched_action_count,
        "native_v2_matched_action_count": native_v2_matched_action_count,
        "legacy_matched_action_count": legacy_matched_action_count,
        "evaluator_status_counts": dict(status_counts),
        "evaluator_reason_counts": dict(reason_counts),
        "reconciliation": dict(reconciliation),
        "identity_mismatch_count": identity_mismatch_total,
        "identity_mismatches": identity_mismatches,
        "action_identity_unavailable_samples": action_identity_unavailable_samples,
        "context_identity_unavailable_samples": context_identity_unavailable_samples,
        "ambiguous_context_identity_samples": ambiguous_context_identity_samples,
        "ambiguous_action_identity_samples": ambiguous_action_identity_samples,
        "inference_without_action_samples": inference_without_action_samples,
        "action_without_context_samples": action_without_context_samples,
        "inference_without_action_reason_counts": dict(inference_without_action_reason_counts),
        "action_without_context_reason_counts": dict(action_without_context_reason_counts),
        "ppo_candidate_coverage_counts": dict(candidate_coverage_counts),
        "ppo_contextual_relation_counts": dict(ppo_contextual_relation_counts),
        "evaluator_input_delivery_counts": dict(evaluator_input_delivery_counts),
        "coverage": {
            "actions_by_player": dict(action_coverage_by_player),
            "actions_by_round": dict(action_coverage_by_round),
            "actions_by_source": dict(action_coverage_by_source),
            "contexts_by_player": dict(context_coverage_by_player),
            "contexts_by_round": dict(context_coverage_by_round),
            "matched_by_player": dict(matched_coverage_by_player),
            "by_player_sequence": player_sequence_coverage,
            "identity_scope_counts": dict(identity_scope_counts),
        },
        "recommendation_output_leak_count": recommendation_output_leak_count,
        "records": records,
        "limitations": [
            "Identidade native-v2 usa Viewer match + Engine episode + jogador + rodada + sequência global + sequência do jogador; identidades legadas ficam em namespace separado.",
            "Contextos sem ação, ações sem contexto e identidades ambíguas permanecem separados.",
            "Recomendação Shadow é evidência diagnóstica, não ground truth nem substituto da ação PPO.",
        ],
    }



def build_economic_controller_decision_audit(
    decision_audit: dict,
    composition_records: list[dict],
    *,
    progress_callback=None,
) -> dict:
    """Report Economic Controller evidence from exact native decision identities.

    Decision-time evaluator envelopes are primary. Composition diagnostics enrich
    them only when match/player/round/engine-sequence/composition/version all match.
    No timestamp or nearest-snapshot fallback is permitted.
    """
    posture_names = {
        0: "ACCUMULATE_RESOURCES",
        1: "PRESERVE_WIN_STREAK",
        2: "PRESERVE_LOSS_STREAK",
        3: "INVEST_EXPERIENCE",
        4: "ROLL_FOR_UPGRADES",
        5: "STABILIZE_BOARD",
        6: "EMERGENCY_INVESTMENT",
    }

    def identity_key(engine_match, player, round_value, sequence, composition, version):
        # Composition diagnostics are session-scoped inputs; their match_id is
        # the native engine match id, not the Viewer session UUID.
        values = (engine_match, player, round_value, sequence, composition, version)
        if any(value is None for value in values):
            return None
        return tuple(str(value) for value in values)

    composition_index_db = connect_temporary_sqlite()
    composition_index_db.execute("PRAGMA temp_store=FILE")
    composition_index_db.execute(
        "CREATE TABLE composition_identity (identity_key TEXT PRIMARY KEY, "
        "match_count INTEGER NOT NULL, retained_source TEXT) WITHOUT ROWID"
    )
    processed_records = 0
    for source in composition_records or []:
        processed_records += 1
        if callable(progress_callback):
            progress_callback(processed_records)
        if not isinstance(source, dict):
            continue
        correlation = source.get("correlation") if isinstance(source.get("correlation"), dict) else {}
        key = identity_key(
            source.get("engine_match_id") or source.get("match_id") or correlation.get("engine_match_id"),
            source.get("player_id", correlation.get("player_id")),
            source.get("round", correlation.get("round")),
            source.get("sequence", correlation.get("sequence")),
            source.get("composition_id"),
            source.get("composition_version"),
        )
        if key is not None:
            encoded_key = json.dumps(list(key), ensure_ascii=False, separators=(",", ":"))
            previous = composition_index_db.execute(
                "SELECT match_count FROM composition_identity WHERE identity_key=?",
                (encoded_key,),
            ).fetchone()
            if previous is None:
                bridge = source.get("context_bridge")
                bridge = bridge if isinstance(bridge, dict) else {}
                metadata = bridge.get("metadata")
                metadata = metadata if isinstance(metadata, dict) else {}
                recommended = bridge.get("recommended")
                recommended = recommended if isinstance(recommended, dict) else {}
                retained_source = {
                    "context_bridge": {
                        "metadata": metadata,
                        "recommended": {
                            "economic_posture": recommended.get("economic_posture"),
                            "economic_confidence": recommended.get("economic_confidence"),
                            "economic_survival_pressure": recommended.get("economic_survival_pressure"),
                            "economic_board_pressure": recommended.get("economic_board_pressure"),
                            "economic_economy_pressure": recommended.get("economic_economy_pressure"),
                        },
                    },
                    "stale": bool(source.get("stale")),
                    "stale_reason": source.get("stale_reason"),
                    "availability_status": source.get("availability_status"),
                    "availability_reason": source.get("availability_reason"),
                }
                composition_index_db.execute(
                    "INSERT INTO composition_identity(identity_key, match_count, retained_source) "
                    "VALUES (?, 1, ?)",
                    (encoded_key, json.dumps(retained_source, ensure_ascii=False, separators=(",", ":"))),
                )
            else:
                composition_index_db.execute(
                    "UPDATE composition_identity SET match_count=match_count+1, retained_source=NULL "
                    "WHERE identity_key=?",
                    (encoded_key,),
                )
    composition_index_db.commit()

    records = _new_disk_backed_records()
    status_counts: Counter[str] = Counter()
    correlated_status_counts: Counter[str] = Counter()
    execution_evidence_counts: Counter[str] = Counter()
    posture_counts: Counter[str] = Counter()
    for decision in decision_audit.get("records", []):
        processed_records += 1
        if callable(progress_callback):
            progress_callback(processed_records)
        if not isinstance(decision, dict):
            continue
        diagnostic = decision.get("diagnostic_identity")
        diagnostic = diagnostic if isinstance(diagnostic, dict) else {}
        key = identity_key(
            diagnostic.get("engine_match_id"),
            decision.get("player_id"),
            decision.get("round"),
            diagnostic.get("global_sequence"),
            diagnostic.get("composition_id"),
            diagnostic.get("composition_version"),
        )
        composition_row = (
            composition_index_db.execute(
                "SELECT match_count, retained_source FROM composition_identity WHERE identity_key=?",
                (json.dumps(list(key), ensure_ascii=False, separators=(",", ":")),),
            ).fetchone()
            if key is not None else None
        )
        composition_count = int(composition_row[0]) if composition_row else 0
        composition_record = (
            json.loads(composition_row[1])
            if composition_count == 1 and composition_row[1] is not None else None
        )
        composition_identity_status = (
            "matched" if composition_count == 1
            else "ambiguous" if composition_count > 1
            else "unavailable" if key is None
            else "not_found"
        )
        bridge = (
            composition_record.get("context_bridge")
            if composition_record and isinstance(composition_record.get("context_bridge"), dict)
            else {}
        )
        bridge_metadata = bridge.get("metadata") if isinstance(bridge.get("metadata"), dict) else {}
        recommended = bridge.get("recommended") if isinstance(bridge.get("recommended"), dict) else {}
        bridge_posture = (
            recommended.get("economic_posture")
            if isinstance(recommended.get("economic_posture"), dict) else {}
        )
        bridge_confidence = (
            recommended.get("economic_confidence")
            if isinstance(recommended.get("economic_confidence"), dict) else {}
        )

        contextual = decision.get("contextual") if isinstance(decision.get("contextual"), dict) else {}
        economic = contextual.get("economic_context") if isinstance(contextual.get("economic_context"), dict) else {}
        evidence_consumed = contextual.get("evidence_consumed") if isinstance(contextual.get("evidence_consumed"), dict) else {}
        evidence_rejected = contextual.get("evidence_rejected")
        evidence_rejected = evidence_rejected if isinstance(evidence_rejected, list) else []
        evidence_invalid = economic.get("evidence_invalid")
        evidence_invalid = evidence_invalid if isinstance(evidence_invalid, list) else []

        economic_rejections = [
            str(item) for item in evidence_rejected
            if str(item).startswith(("EconomicController:", "PlannerEvidenceSnapshot:"))
        ]
        execution_evidence = []
        if bridge_posture.get("source") == "EconomicController":
            execution_evidence.append("context_bridge.recommended.economic_posture.source")
        if evidence_consumed.get("economy") is True:
            execution_evidence.append("contextual_evaluator.evidence_consumed.economy")
        if economic_rejections:
            execution_evidence.append("contextual_evaluator.economic_evidence_rejection")
        controller_executed = bool(execution_evidence)
        evidence_accepted = evidence_consumed.get("economy")
        bridge_quality = str(bridge_metadata.get("quality") or "").lower()
        posture_quality = str(bridge_posture.get("quality") or "").lower()
        evaluator_status = str(decision.get("evaluator_status") or "unavailable").lower()
        economic_rejected_text = " ".join(item.lower() for item in economic_rejections)
        legacy_no_active_composition = bool(
            composition_record
            and str(composition_record.get("stale_reason") or "").strip().casefold()
            in {"no active composition", "no_active_composition", "waiting for active composition"}
        )
        composition_availability = str(
            (composition_record or {}).get("availability_status") or ""
        ).strip().lower()
        composition_stale = bool(
            composition_record
            and (
                composition_availability == "stale"
                or (
                    not composition_availability
                    and composition_record.get("stale")
                    and not legacy_no_active_composition
                )
            )
        )
        is_stale = (
            evaluator_status == "stale"
            or composition_stale
            or bridge_quality == "stale"
            or posture_quality == "stale"
            or "stale" in economic_rejected_text
        )
        is_invalid = (
            bridge_quality == "incompatible"
            or posture_quality == "incompatible"
            or bool(evidence_invalid)
            or any(token in economic_rejected_text for token in ("identity_mismatch", "invalid", "provenance"))
        )

        posture_value = bridge_posture.get("value")
        posture_available = (
            economic.get("posture_available") is True
            or (posture_value is not None and posture_quality in {"valid", "partial"})
        )
        posture = posture_value if posture_available else None
        if posture is None and posture_available and economic.get("posture") is not None:
            try:
                posture = posture_names.get(int(economic.get("posture")), str(economic.get("posture")))
            except (TypeError, ValueError):
                posture = str(economic.get("posture"))
        posture_reason = bridge_posture.get("reason") or economic.get("reason")
        if is_stale:
            status = "stale"
        elif is_invalid:
            status = "invalid"
        elif not controller_executed:
            status = "not_evaluated"
        elif posture_available:
            status = "available"
        elif (
            evidence_accepted is True
            or posture_reason == "economic_decision_insufficient_evidence"
            or (economic and economic.get("posture_available") is False)
        ):
            status = "insufficient_evidence"
        else:
            status = "not_evaluated"

        confidence = None
        if economic.get("confidence_available") is True:
            confidence = economic.get("confidence_not_probability")
        elif bridge_confidence.get("value") is not None:
            confidence = bridge_confidence.get("value")
        confidence_origin = bridge_confidence.get("origin")
        confidence_quality = bridge_confidence.get("quality")
        posture_origin = bridge_posture.get("origin") or (
            "EconomicController" if posture_available else None
        )
        if not posture_quality and posture_available:
            posture_quality = "available"
        pressure = {}
        for name in ("survival", "board", "economy"):
            if economic.get(f"{name}_pressure_available") is True:
                pressure[name] = economic.get(f"{name}_pressure")
        if not pressure:
            for name, key_name in (
                ("survival", "survival_pressure"),
                ("board", "board_pressure"),
                ("economy", "economy_pressure"),
            ):
                candidate = recommended.get(
                    "economic_" + ("confidence" if name == "confidence" else name + "_pressure")
                )
                if isinstance(candidate, dict) and candidate.get("value") is not None:
                    pressure[name] = candidate.get("value")

        correlated_to_action = decision.get("action_match_status") == "matched"
        evidence_status = (
            "accepted" if evidence_accepted is True
            else "rejected" if economic_rejections
            else "not_accepted" if controller_executed and evidence_accepted is False
            else "not_recorded"
        )
        record = {
            "match_id": decision.get("match_id"),
            "player_id": decision.get("player_id"),
            "round": decision.get("round"),
            "step": decision.get("action_step"),
            "player_decision_sequence": decision.get("player_decision_sequence"),
            "decision_sequence": decision.get("action_decision_sequence"),
            "engine_match_id": decision.get("action_engine_match_id") or diagnostic.get("engine_match_id"),
            "composition_id": diagnostic.get("composition_id"),
            "composition_version": diagnostic.get("composition_version"),
            "action_name": decision.get("action_name"),
            "action_match_status": decision.get("action_match_status"),
            "correlated_to_action": correlated_to_action,
            "composition_identity_status": composition_identity_status,
            "controller_executed": controller_executed,
            "execution_evidence": execution_evidence,
            "evidence_accepted": evidence_accepted,
            "evidence_status": evidence_status,
            "status": status,
            "posture": posture,
            "posture_available": posture_available,
            "posture_origin": posture_origin,
            "posture_quality": posture_quality or None,
            "posture_reason": posture_reason,
            "confidence_not_probability": confidence,
            "confidence_origin": confidence_origin,
            "confidence_quality": confidence_quality,
            "pressure": pressure,
            "evidence_used": economic.get("evidence_used") or [],
            "evidence_missing": economic.get("evidence_missing") or [],
            "evidence_invalid": evidence_invalid,
            "evidence_rejected": evidence_rejected,
            "projected_income": {
                "available": economic.get("projected_income_available"),
                "source": economic.get("projected_income_source"),
                "horizon_rounds": economic.get("projected_income_horizon_rounds"),
                "uncertainty": economic.get("projected_income_uncertainty"),
            },
            "incoming_damage": {
                "available": economic.get("incoming_damage_available"),
                "value": economic.get("incoming_damage"),
                "source": economic.get("incoming_damage_source"),
                "horizon_rounds": economic.get("combat_horizon_rounds"),
                "evidence_sequence": economic.get("combat_evidence_sequence"),
                "uncertainty": economic.get("combat_evidence_uncertainty"),
            },
            "elimination_risk": {
                "available": economic.get("elimination_risk_available"),
                "value": economic.get("elimination_risk"),
                "source": economic.get("elimination_risk_source"),
            },
            "progression_available": economic.get("progression_available"),
            "bridge_metadata": bridge_metadata,
        }
        records.append(record)
        status_counts[status] += 1
        if correlated_to_action:
            correlated_status_counts[status] += 1
        if controller_executed:
            execution_evidence_counts["observed"] += 1
        else:
            execution_evidence_counts["not_observed"] += 1
        if status == "available" and posture is not None:
            posture_counts[str(posture)] += 1

    identity_unavailable = int(
        (decision_audit.get("reconciliation") or {}).get("context_identity_unavailable", 0)
    )
    if identity_unavailable:
        status_counts["not_evaluated"] += identity_unavailable
    decision_context_count = int(decision_audit.get("decision_context_count", len(records)))
    correlated_action_count = sum(1 for item in records if item["correlated_to_action"])
    controller_execution_count = sum(1 for item in records if item["controller_executed"])
    correlated_controller_execution_count = sum(
        1 for item in records if item["correlated_to_action"] and item["controller_executed"]
    )
    available_count = status_counts.get("available", 0)
    composition_index_db.close()
    return {
        "schema_version": 1,
        "decision_context_count": decision_context_count,
        "records_with_identity": len(records),
        "correlated_action_count": correlated_action_count,
        "composition_identity_matched_count": sum(
            1 for item in records if item["composition_identity_status"] == "matched"
        ),
        "composition_identity_ambiguous_count": sum(
            1 for item in records if item["composition_identity_status"] == "ambiguous"
        ),
        "controller_execution_count": controller_execution_count,
        "correlated_controller_execution_count": correlated_controller_execution_count,
        "controller_execution_evidence_counts": dict(execution_evidence_counts),
        "posture_available_count": available_count,
        "status_counts": dict(status_counts),
        "correlated_status_counts": dict(correlated_status_counts),
        "posture_counts": dict(posture_counts),
        "execution_rate_over_correlated_actions": (
            correlated_controller_execution_count / correlated_action_count if correlated_action_count else None
        ),
        "availability_rate_over_correlated_actions": (
            correlated_status_counts.get("available", 0) / correlated_action_count
            if correlated_action_count else None
        ),
        "records": records,
        "limitations": [
            "A execução é contabilizada somente quando há evidência explícita no ContextBridge ou no envelope do Contextual Evaluator.",
            "A disponibilidade da postura não equivale à execução do controller; evidência insuficiente permanece em categoria própria.",
            "A correlação com a ação PPO exige identidade nativa exata; snapshots de outro instante não são associados.",
            "Confiança é score não calibrado, não probabilidade. Pressões e projeções são exibidas apenas quando marcadas como disponíveis.",
            "not_evaluated significa ausência de evidência de execução no artefato, não prova de que o código não foi chamado.",
        ],
    }


def format_economic_controller_decision_audit(audit: dict) -> str:
    lines = [
        "# Economic Controller — auditoria por decisão",
        "",
        f"- Schema: v{audit.get('schema_version')}",
        f"- Contextos de decisão: {audit.get('decision_context_count', 0)}",
        f"- Contextos com identidade analisável: {audit.get('records_with_identity', 0)}",
        f"- Decisões correlacionadas a uma ação PPO por identidade exata: {audit.get('correlated_action_count', 0)}",
        f"- Snapshots de Composition Diagnostics com identidade exata: {audit.get('composition_identity_matched_count', 0)}",
        f"- Execuções observadas do controller: {audit.get('controller_execution_count', 0)}",
        f"- Execuções em decisões correlacionadas: {audit.get('correlated_controller_execution_count', 0)} / {audit.get('correlated_action_count', 0)}",
        f"- Posturas disponíveis: {audit.get('posture_available_count', 0)}",
        f"- Posturas disponíveis em decisões correlacionadas: {(audit.get('correlated_status_counts') or {}).get('available', 0)} / {audit.get('correlated_action_count', 0)}",
        f"- Taxa de execução sobre ações correlacionadas: {audit.get('execution_rate_over_correlated_actions') if audit.get('execution_rate_over_correlated_actions') is not None else 'indisponível'}",
        f"- Disponibilidade da postura sobre ações correlacionadas: {audit.get('availability_rate_over_correlated_actions') if audit.get('availability_rate_over_correlated_actions') is not None else 'indisponível'}",
        "",
        "## Estados por decisão",
        "",
        "| Estado | Todas as decisões | Ações correlacionadas |",
        "|---|---:|---:|",
    ]
    statuses = sorted(set(audit.get("status_counts", {})) | set(audit.get("correlated_status_counts", {})))
    for status in statuses:
        lines.append(
            f"| {status} | {audit['status_counts'].get(status, 0)} | "
            f"{audit['correlated_status_counts'].get(status, 0)} |"
        )
    lines.extend(["", "## Posturas observadas", ""])
    if audit.get("posture_counts"):
        for posture, count in sorted(audit["posture_counts"].items()):
            lines.append(f"- {posture}: {count}")
    else:
        lines.append("Nenhuma postura disponível foi comprovada nos artefatos correlacionados.")
    lines.extend([
        "",
        "## Evidência econômica por decisão",
        "",
        "| Jogador | Round | Step | Sequência PPO | Ação | Correlação | Controller | Evidência | Estado | Postura | Confiança (score) | Origem/qualidade | Pressões | Evidência usada | Ausente | Inválida/rejeitada | Motivo |",
        "|---:|---|---:|---:|---|---|---|---|---|---|---:|---|---|---|---|---|---|",
    ])
    for record in audit.get("records", []):
        evidence_status = record.get("evidence_status") or "not_recorded"
        lines.append("| " + " | ".join(str(value).replace("|", r"\|").replace("\n", " ") for value in (
            record.get("player_id", "—"),
            record.get("round", "—"),
            record.get("step") if record.get("step") is not None else "—",
            record.get("player_decision_sequence", "—"),
            record.get("action_name") or "—",
            record.get("action_match_status") or "unavailable",
            "observed" if record.get("controller_executed") else "not_observed",
            evidence_status,
            record.get("status"),
            record.get("posture") or "—",
            record.get("confidence_not_probability") if record.get("confidence_not_probability") is not None else "—",
            f"{record.get('posture_origin') or '—'}/{record.get('posture_quality') or '—'}",
            record.get("pressure") or "—",
            record.get("evidence_used") or "—",
            record.get("evidence_missing") or "—",
            (record.get("evidence_invalid") or []) + (record.get("evidence_rejected") or []) or "—",
            record.get("posture_reason") or "—",
        )) + " |")
    if not audit.get("records"):
        lines.append("| — | — | — | — | — | — | — | — | not_evaluated | — | — | — | — | — | — | — | Nenhum envelope de decisão disponível |")
    lines.extend(["", "## Limitações", ""])
    lines.extend(f"- {item}" for item in audit.get("limitations", []))
    lines.append("")
    return "\n".join(lines)



def format_action_evaluator_decision_audit(audit: dict) -> str:
    threat_status_counts = Counter(
        str(assessment.get("status") or "unknown")
        for record in audit.get("records", [])
        if isinstance(record, dict)
        for assessment in [record.get("combat_start_threat_assessment")]
        if isinstance(assessment, dict)
    )
    lines = [
        "# Action Evaluator por decisão PPO",
        "",
        f"- Schema: v{audit.get('schema_version')}",
        f"- Match: {audit.get('match_id') or 'unavailable'}",
        f"- Contextos de decisão: {audit.get('decision_context_count', 0)}",
        f"- Ações PPO observadas (origem explicitamente policy): {audit.get('ppo_action_count', 0)}",
        f"- Eventos de execução correlacionados por identidade exata: {audit.get('execution_event_context_match_count', 0)}",
        f"- Execuções forçadas/fallback correlacionadas: {audit.get('forced_or_fallback_context_match_count', 0)}",
        f"- Execuções com origem indisponível correlacionadas: {audit.get('action_source_unavailable_context_match_count', 0)}",
        f"- Eventos com origem indisponível (não promovidos a PPO): {audit.get('unverified_action_source_event_count', 0)}",
        f"- Entrega de dados nativos ao PPO: {audit.get('evaluator_input_delivery_counts', {})}",
        f"- Recomendações do Evaluator detectadas na entrada da política: {audit.get('recommendation_output_leak_count', 0)}",
        f"- Pares native-v2 com identidade exata: {audit.get('native_v2_matched_action_count', 0)}",
        f"- Pares legados isolados (não contabilizados como exatos): {audit.get('legacy_matched_action_count', 0)}",
        f"- Identidades native-v2: {((audit.get('reconciliation') or {}).get('native_v2_identity_contexts', 0))} contextos / {((audit.get('reconciliation') or {}).get('native_v2_identity_actions', 0))} ações",
        f"- Identidades legadas isoladas: {((audit.get('reconciliation') or {}).get('legacy_identity_contexts', 0))} contextos / {((audit.get('reconciliation') or {}).get('legacy_identity_actions', 0))} ações",
        f"- Mismatches de identidade do evaluator: {audit.get('identity_mismatch_count', 0)}",
        "",
        "## Disponibilidade do evaluator",
        "",
        "| Estado | Decisões |",
        "|---|---:|",
    ]
    for status, count in sorted((audit.get("evaluator_status_counts") or {}).items()):
        lines.append(f"| {status} | {count} |")
    stream_integrity = audit.get("context_stream_integrity") or {}
    lines.extend([
        "", "## Integridade das partições de contexto", "",
        f"- Registros no manifesto: {stream_integrity.get('manifest_record_count', 'indisponível')}",
        f"- Partições verificadas: {stream_integrity.get('part_count', 'indisponível')}",
        f"- Schema da validação de sequência: {stream_integrity.get('sequence_validation_status', 'indisponível')}",
        "", "| Escopo de sequência do jogador | Registros | Duplicados | Fora de ordem | Lacunas |",
        "|---|---:|---:|---:|---:|",
    ])
    for scope, metrics in sorted((stream_integrity.get("sequence_validation") or {}).items()):
        lines.append(
            f"| {scope} | {metrics.get('sequence_count', 0)} | {metrics.get('duplicate_count', 0)} "
            f"| {metrics.get('out_of_order_count', 0)} | {metrics.get('gap_count', 0)} |"
        )
    lines.extend([
        "", "| Escopo da sequência global do Engine | Snapshots | Repetições não adjacentes | Fora de ordem | Lacunas |",
        "|---|---:|---:|---:|---:|",
    ])
    for scope, metrics in sorted((stream_integrity.get("global_sequence_validation") or {}).items()):
        lines.append(
            f"| {scope} | {metrics.get('sequence_count', 0)} | {metrics.get('duplicate_count', 0)} "
            f"| {metrics.get('out_of_order_count', 0)} | {metrics.get('gap_count', 0)} |"
        )
    lines.extend(["", "## Reconciliação contextos × ações", "", "| Categoria | Registros |", "|---|---:|"])
    for category, count in sorted((audit.get("reconciliation") or {}).items()):
        lines.append(f"| {category} | {count} |")
    coverage = audit.get("coverage") or {}
    players = sorted(set(coverage.get("actions_by_player", {}))
                     | set(coverage.get("contexts_by_player", {}))
                     | set(coverage.get("matched_by_player", {})))
    lines.extend(["", "## Cobertura por jogador", "", "| Player id | Contextos | Ações | Pares exatos |", "|---:|---:|---:|---:|"])
    for player in players:
        lines.append(
            f"| {player} | {coverage.get('contexts_by_player', {}).get(player, 0)} "
            f"| {coverage.get('actions_by_player', {}).get(player, 0)} "
            f"| {coverage.get('matched_by_player', {}).get(player, 0)} |"
        )
    lines.extend(["", "## Cobertura por rodada", "", "| Round | Contextos | Ações |", "|---:|---:|---:|"])
    rounds = sorted(set(coverage.get("actions_by_round", {})) | set(coverage.get("contexts_by_round", {})), key=lambda value: int(value))
    for round_value in rounds:
        lines.append(
            f"| {round_value} | {coverage.get('contexts_by_round', {}).get(round_value, 0)} "
            f"| {coverage.get('actions_by_round', {}).get(round_value, 0)} |"
        )
    sequence_coverage = coverage.get("by_player_sequence") or {}
    sequence_anomalies = [
        (key, value) for key, value in sequence_coverage.items()
        if value.get("actions", 0) != value.get("contexts", 0)
        or value.get("matched", 0) < min(value.get("actions", 0), value.get("contexts", 0))
    ]
    lines.extend([
        "", "## Cobertura por sequência do jogador", "",
        f"- Sequências observadas: {len(sequence_coverage)}",
        f"- Sequências com divergência/ambiguidade: {len(sequence_anomalies)}",
        "", "| Player:sequence | Contextos | Ações | Pares exatos |", "|---|---:|---:|---:|",
    ])
    for key, value in sequence_anomalies[:100]:
        lines.append(
            f"| {key} | {value.get('contexts', 0)} | {value.get('actions', 0)} "
            f"| {value.get('matched', 0)} |"
        )
    if not sequence_anomalies:
        lines.append("| Todas | Cobertura consistente | | |")
    lines.extend(["", "## Origem das ações", "", "| Fonte | Ações |", "|---|---:|"])
    for source, count in sorted(coverage.get("actions_by_source", {}).items()):
        lines.append(f"| {source} | {count} |")
    lines.extend(["", "## Amostras de ações sem contexto", ""])
    for item in audit.get("action_without_context_samples", []):
        lines.append(
            f"- reason={item.get('reason')} scope={item.get('identity_scope')} match={item.get('match_id')} "
            f"engine={item.get('engine_match_id')} decision={item.get('decision_sequence')} "
            f"player={item.get('player_id')} round={item.get('round')} "
            f"player_seq={item.get('player_decision_sequence')} step={item.get('step')} "
            f"action={item.get('action_name')} source={item.get('action_source')}"
        )
    if not audit.get("action_without_context_samples"):
        lines.append("- Nenhuma amostra.")
    lines.extend(["", "## Amostras de inferências sem ação", ""])
    for item in audit.get("inference_without_action_samples", []):
        lines.append(
            f"- reason={item.get('reason')} scope={item.get('identity_scope')} match={item.get('match_id')} "
            f"engine={item.get('engine_match_id')} decision={item.get('decision_sequence')} "
            f"player={item.get('player_id')} round={item.get('round')} "
            f"player_seq={item.get('player_decision_sequence')} status={item.get('action_match_status')}"
        )
    if not audit.get("inference_without_action_samples"):
        lines.append("- Nenhuma amostra.")
    lines.extend(["", "## Causas das ações sem contexto", "", "| Causa | Registros |", "|---|---:|"])
    for reason, count in sorted((audit.get("action_without_context_reason_counts") or {}).items()):
        lines.append(f"| {reason} | {count} |")
    lines.extend(["", "## Causas das inferências sem ação", "", "| Causa | Registros |", "|---|---:|"])
    for reason, count in sorted((audit.get("inference_without_action_reason_counts") or {}).items()):
        lines.append(f"| {reason} | {count} |")
    lines.extend(["", "## Identidades duplicadas", ""])
    for item in audit.get("ambiguous_context_identity_samples", []):
        lines.append(f"- Contexto duplicado: {item}")
    for item in audit.get("ambiguous_action_identity_samples", []):
        lines.append(f"- Ação duplicada: {item}")
    if not audit.get("ambiguous_context_identity_samples") and not audit.get("ambiguous_action_identity_samples"):
        lines.append("- Nenhuma identidade duplicada.")
    lines.extend(["", "## Identidades indisponíveis", ""])
    for item in audit.get("context_identity_unavailable_samples", []):
        lines.append(f"- Contexto: {item}")
    for item in audit.get("action_identity_unavailable_samples", []):
        lines.append(f"- Ação: {item}")
    if not audit.get("context_identity_unavailable_samples") and not audit.get("action_identity_unavailable_samples"):
        lines.append("- Nenhuma identidade indisponível.")
    lines.extend(["", "## Motivos de indisponibilidade", "", "| Motivo | Registros |", "|---|---:|"])
    for reason, count in sorted((audit.get("evaluator_reason_counts") or {}).items()):
        lines.append(f"| {reason} | {count} |")
    lines.extend(["", "## Cobertura e comparação PPO × Contextual", "",
                  "A cobertura abaixo compara famílias de ação (kind), não prova equivalência de campeão, slot ou parâmetros.",
                  "",
                  "| Relação | Registros |", "|---|---:|"])
    for relation, count in sorted((audit.get("ppo_contextual_relation_counts") or {}).items()):
        lines.append(f"| {relation} | {count} |")
    lines.extend(["", "| Cobertura de candidatos | Registros |", "|---|---:|"])
    for coverage, count in sorted((audit.get("ppo_candidate_coverage_counts") or {}).items()):
        lines.append(f"| {coverage} | {count} |")
    threat_total = sum(threat_status_counts.values())
    lines.extend([
        "", "## Evidência tática de combate — início do combate", "",
        f"- Avaliações de destino de movimento: {threat_total}",
        f"- Ameaçadas: {threat_status_counts.get('threatened', 0)}",
        f"- Livres na cobertura observada: {threat_status_counts.get('clear', 0)}",
        f"- Inconclusivas: {threat_status_counts.get('inconclusive', 0)}",
        "- Escopo: ataques básicos observados no início do combate; não representa pathing, movimentação posterior ou habilidades.",
    ])
    lines.extend(["", "## Decisões correlacionadas", "",
                  "| Jogador | Round | Step | PPO | Execução | Origem PPO | Origem execução | Ameaça no destino | Evaluator | Correlação | Composição | Baseline | Contextual | Baseline×Contextual divergiu | PPO×Contextual | Cobertura PPO | Candidatos e scores (até 4) | Rationale | Custo oportunidade selecionado | Resolução nativa |",
                  "|---:|---:|---:|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---:|---|"])
    def action_label(value):
        try:
            return ACTION_KIND_NAMES.get(int(value), str(value))
        except (TypeError, ValueError):
            return "—"
    for record in audit.get("records", []):
        contextual = record.get("contextual") or {}
        baseline = record.get("baseline") or {}
        action = contextual.get("recommended_action")
        candidates = [
            item for item in (contextual.get("candidates") or [])
            if isinstance(item, dict)
        ]
        def candidate_score(item):
            components = item.get("components") or {}
            value = components.get("total_score") if isinstance(components, dict) else None
            return float(value) if isinstance(value, (int, float)) else float("-inf")
        ranked = sorted(candidates, key=candidate_score, reverse=True)[:4]
        selected = [item for item in candidates if item.get("selected")]
        if selected and selected[0] not in ranked:
            ranked.append(selected[0])
        candidate_summaries = []
        for candidate in ranked:
            components = candidate.get("components") or {}
            score = components.get("total_score", "—") if isinstance(components, dict) else "—"
            opportunity_value = components.get("opportunity_cost") if isinstance(components, dict) else None
            opportunity_valid = isinstance(components, dict) and components.get("opportunity_cost_available") is True
            marker = "*" if candidate.get("selected") else ""
            candidate_summaries.append(
                f"{marker}{action_label(candidate.get('kind'))}#{candidate.get('champion_id', '—')}"
                f"[{score}; opp={opportunity_value if opportunity_valid else 'n/a'}]"
            )
        candidates_summary = "; ".join(candidate_summaries) if candidate_summaries else "indisponíveis"
        selected_components = (
            selected[0].get("components") if selected and isinstance(selected[0].get("components"), dict)
            else {}
        )
        rationale = contextual.get("rationale") or "—"
        opportunity = selected_components.get("opportunity_cost")
        if selected_components.get("opportunity_cost_available") is not True:
            opportunity = "indisponível"
        baseline_candidates = [
            item for item in (baseline.get("candidate_scores") or [])
            if isinstance(item, dict)
        ]
        baseline_selected = next(
            (item for item in baseline_candidates if item.get("selected")), None
        )
        baseline_summary = action_label(baseline.get("recommended_action"))
        baseline_status = record.get("baseline_status", "unavailable")
        baseline_summary = f"{baseline_status}: {baseline_summary}"
        if baseline.get("stale_reason"):
            baseline_summary += f" ({baseline.get('stale_reason')})"
        if baseline_candidates:
            baseline_summary += f" (candidates={len(baseline_candidates)}"
            if baseline_selected:
                baseline_summary += (
                    f"; selected={action_label(baseline_selected.get('kind'))}"
                    f"#{baseline_selected.get('champion_id', '—')}"
                    f"[{baseline_selected.get('total_score', '—')}]"
                )
            baseline_summary += ")"
        comparison = record.get("comparison") or {}
        diagnostic_identity = record.get("diagnostic_identity") or {}
        composition_label = (
            f"{diagnostic_identity.get('composition_id') or '—'}@"
            f"{diagnostic_identity.get('composition_version') if diagnostic_identity.get('composition_version') is not None else '—'}"
        )
        resolution = record.get("native_action_resolution") or {}
        resolution_data = resolution.get("resolution") if isinstance(resolution, dict) else {}
        validation_data = resolution.get("validation") if isinstance(resolution, dict) else {}
        execution_data = resolution.get("execution") if isinstance(resolution, dict) else {}
        if isinstance(resolution_data, dict) and resolution_data.get("accepted"):
            resolution_status = f"accepted: {resolution_data.get('reason') or '—'}"
        else:
            resolution_status = (
                f"not accepted: {resolution_data.get('reason') or 'unavailable'}"
                if isinstance(resolution_data, dict) else "unavailable"
            )
        if isinstance(validation_data, dict) and validation_data.get("reason"):
            resolution_status += f"; validation={validation_data.get('reason')}"
        if isinstance(execution_data, dict) and execution_data.get("status"):
            resolution_status += f"; execution={execution_data.get('status')}"
        threat_assessment = record.get("combat_start_threat_assessment")
        threat_status = (
            f"{threat_assessment.get('status')}: {threat_assessment.get('reason') or '—'}"
            if isinstance(threat_assessment, dict) else "não avaliada"
        )
        lines.append(
            f"| {record.get('player_id', '—')} | {record.get('round', '—')} | "
            f"{record.get('action_step') if record.get('action_step') is not None else '—'} | "
            f"{record.get('action_name') or 'sem ação'} | {record.get('execution_action_name') or '—'} | "
            f"{record.get('action_source') or '—'} | {record.get('execution_action_source') or '—'} | "
            f"{threat_status} | {record.get('evaluator_status')} | {record.get('action_match_status')} | "
            f"{composition_label} | {baseline_summary} | "
            f"{action_label(action)} | {record.get('baseline_contextual_diverged', '—')} | "
            f"{record.get('ppo_contextual_relation', '—')} | {record.get('ppo_candidate_coverage', '—')} | "
            f"{candidates_summary} | {rationale} | {opportunity} | {resolution_status} |"
        )
    lines.extend(["", "## Limitações", ""])
    lines.extend(f"- {item}" for item in audit.get("limitations", []))
    lines.append("")
    return "\n".join(lines)


def format_integrated_audit_markdown(index: dict) -> str:
    counts = index.get("producer_counts", {})
    lines = [
        "# Índice integrado de auditoria",
        "",
        f"- Schema do índice: v{index.get('schema_version')}",
        f"- Match: {index.get('match_id') or 'unavailable'}",
        f"- Jogadores: {', '.join(str(p + 1) for p in index.get('players', [])) or 'nenhum'}",
        "",
        "## Encerramento da sessão",
        "",
        f"- Status: {(index.get('termination') or {}).get('status', 'unknown')}",
        f"- Motivo: {(index.get('termination') or {}).get('reason') or 'não informado'}",
        f"- Último round/etapa: {(index.get('termination') or {}).get('last_round') or '—'} / {(index.get('termination') or {}).get('last_stage') or '—'}",
        f"- Último step concluído: {(index.get('termination') or {}).get('last_step') if (index.get('termination') or {}).get('last_step') is not None else '—'}",
        f"- IDs declarados vivos no metadado da sessão: {', '.join(str(p + 1) for p in ((index.get('termination') or {}).get('alive_player_ids') or [])) or 'não registrado'}",
        "- Esta lista é o snapshot de metadados do encerramento; não substitui a reconciliação dos estados terminais por jogador em audit_resultado_sessao.md.",
        "",
        ("A partida foi concluída após confirmação do Engine."
         if (index.get("termination") or {}).get("status") == "completed"
         else "A sessão não possui confirmação de conclusão da partida; não inferir vencedor ou colocação final."
         if (index.get("termination") or {}).get("status") in {"interrupted", "failed", "running", "unknown"}
         else "O estado de encerramento é inválido e exige inspeção do manifesto."),
        f"- Grupos jogador/round: {index.get('group_count', 0)}",
        "",
        "## Integridade dos produtores",
        "",
        "| Produtor | Registros | Disponível |",
        "|---|---:|---|",
    ]
    mapping = (
        ("strategic_planner", "Strategic Planner"),
        ("economic_controller", "Economic Controller"),
        ("economy_evidence", "Economy evidence records"),
        ("economy_evidence_valid", "Economy evidence valid"),
        ("board_evidence", "Board evidence records"),
        ("board_evidence_valid", "Board evidence valid"),
        ("item_evidence", "Item evidence records"),
        ("item_evidence_valid", "Item evidence valid"),
        ("unit_priority", "Unit Priority"),
        ("lineup", "Lineup Planner"),
        ("composition_intelligence", "Composition Intelligence"),
        ("action_evaluator_baseline", "Action Evaluator baseline"),
        ("contextual_action_evaluator", "Contextual Action Evaluator"),
        ("ppo", "Ações PPO observadas"),
        ("outcomes", "Outcomes"),
    )
    for key, label in mapping:
        lines.append(f"| {label} | {counts.get(key, 0)} | {'sim' if index.get('source_presence', {}).get(key) else 'unavailable'} |")
    lines += [
        "",
        "## Integridade do stream",
        "",
        f"- Envelopes de composição incompletos: {index.get('composition_envelope_missing_count', 0)}",
        f"- Divergências de identidade no Context Bridge: {index.get('bridge_identity_mismatch_count', 0)}",
        f"- Sequências duplicadas: {index.get('composition_duplicate_count', 0)}",
        f"- Inversões de sequência: {index.get('out_of_order_sequence_count', 0)}",
        f"- Lacunas de sequência: {sum(item.get('count', 0) for item in index.get('sequence_gaps', []))}",
        f"- Eventos duplicados no log de jogadores: {index.get('player_log_duplicate_count', 0)}",
        f"- Conflitos de sequência no log de jogadores: {index.get('player_sequence_conflict_count', 0)}",
        f"- Conflitos de sequência Composition Intelligence: {index.get('composition_sequence_conflict_count', 0)}",
        f"- Comparações baseline × contextual nos snapshots de composição (não PPO×Evaluator): {index.get('evaluator_comparison_count', 0)}",
        f"- Divergências baseline × contextual nesses snapshots: {index.get('evaluator_divergence_count', 0)}",
        f"- Registros sem versão (legado): {index.get('legacy_schema_count', 0)}",
        f"- Schemas incompatíveis: {index.get('incompatible_schema_count', 0)}",
        f"- Erros de parsing: {len(index.get('parse_errors', []))}",
        "",
        "## Comparação PPO × Evaluator por identidade exata",
        "",
        f"- Contextos de decisão: {(index.get('exact_evaluator_reconciliation') or {}).get('decision_context_count', 'não integrado')}.",
        f"- Pares contexto/ação com identidade exata: {(index.get('exact_evaluator_reconciliation') or {}).get('exact_context_action_matches', 'não integrado')}.",
        f"- Pares exatos com Evaluator disponível: {(index.get('exact_evaluator_reconciliation') or {}).get('evaluator_available_on_exact_action', 'não integrado')}.",
        "- Chave: match da sessão + jogador + rodada + sequência da decisão do jogador; o pareamento também valida identidade nativa do Engine e composição/versão.",
        "- Ausência, duplicidade ou mismatch de identidade nunca usa fallback por jogador/rodada ou timestamp.",
        "",
        "| Evaluator | Comparáveis | Concordâncias | Divergências | Indisponíveis |",
        "|---|---:|---:|---:|---:|",
    ]
    for key, label in (("baseline", "Baseline"), ("contextual", "Contextual"), ("shadow_action_evaluator", "Shadow (mesma decisão)")):
        data = index.get("recommendation_vs_ppo", {}).get(key, {})
        lines.append(
            f"| {label} | {data.get('compared', 0)} | {data.get('matches', 0)} | "
            f"{data.get('divergences', 0)} | {data.get('unavailable', 0)} |"
        )
    snapshot_temporal = index.get("recommendation_vs_ppo", {}).get("composition_snapshot_temporal", {})
    if snapshot_temporal:
        lines += [
            "",
            "## Comparação temporal de snapshots — trilha separada",
            "",
            "- Esta comparação usa snapshots de composição próximos no tempo e não representa pareamento exato de uma decisão PPO.",
            "| Fonte | Comparáveis | Concordâncias | Divergências | Indisponíveis |",
            "|---|---:|---:|---:|---:|",
        ]
        for key, label in (("baseline", "Baseline"), ("contextual", "Contextual")):
            data = snapshot_temporal.get(key, {})
            lines.append(
                f"| {label} | {data.get('compared', 0)} | {data.get('matches', 0)} | "
                f"{data.get('divergences', 0)} | {data.get('unavailable', 0)} |"
            )
    lines += [
        "",
        "### Comparação com taxonomia semântica normalizada",
        "",
        f"- Versão da taxonomia: v{index.get('recommendation_vs_ppo', {}).get('taxonomy_version', 1)}",
        "| Evaluator | Correspondência direta | Compatibilidade parcial | Incompatibilidade | Não comparável |",
        "|---|---:|---:|---:|---:|",
    ]
    for key, label in (("baseline", "Baseline"), ("contextual", "Contextual"), ("shadow_action_evaluator", "Shadow (mesma decisão)")):
        data = index.get("recommendation_vs_ppo", {}).get("semantic_taxonomy", {}).get(key, {})
        lines.append(
            f"| {label} | {data.get('direct_match', 0)} | {data.get('partial_compatibility', 0)} | "
            f"{data.get('incompatible', 0)} | {data.get('not_comparable', 0)} |"
        )
    for key, label in (("baseline", "Baseline"), ("contextual", "Contextual"), ("shadow_action_evaluator", "Shadow (mesma decisão)")):
        examples = index.get("recommendation_vs_ppo", {}).get("semantic_examples", {}).get(key, [])
        if examples:
            lines += ["", f"#### Exemplos — {label}", "",
                      "| PPO original | PPO normalizado | Evaluator original | Evaluator normalizado | Classificação |",
                      "|---|---|---|---|---|"]
            for item in examples[:10]:
                lines.append(
                    f"| {item['ppo_original']} | {item['ppo_semantic'] or '—'} | "
                    f"{item['evaluator_original'] or '—'} | {item['evaluator_semantic'] or '—'} | "
                    f"{item['classification']} |"
                )
    lines += ["", "## Timeline correlacionada", ""]
    for group in index.get("groups", []):
        lines.append(
            f"### Jogador {group['player_id'] + 1} · round {group['round']} "
            f"({group['correlation_quality']})"
        )
        versions = ", ".join(
            f"{item.get('composition_id') or 'unavailable'}@{item.get('composition_version') if item.get('composition_version') is not None else 'unavailable'}"
            for item in group.get("composition_versions", [])
        ) or "unavailable"
        lines.append(
            f"- Strategic reviews únicos: {group['strategic_review_count']} "
            f"(observações={group['strategic_review_observations']}) · "
            f"PPO actions: {group['ppo_action_count']} · "
            f"Composition snapshots: {group['composition_snapshot_count']} · "
            f"Outcomes: {group['outcome_count']}"
        )
        lines.append(f"- Composition identity/version: {versions}")
        for decision in group["strategic_reviews"][:10]:
            lines.append(
                f"- Strategic Planner [{decision.get('source')} seq={decision.get('sequence_id', decision.get('sequence', '—'))}]: "
                f"{decision.get('decision') or 'unavailable'} "
                f"({decision.get('decision_path_reason') or 'reason unavailable'})"
            )
        for recommendation in group["action_evaluator_recommendations"][-3:]:
            lines.append(
                f"- Evaluators [composition_diagnostics.jsonl seq={recommendation.get('sequence', '—')}]: "
                f"baseline={((recommendation.get('baseline') or {}).get('category') or 'unavailable')} · "
                f"contextual={((recommendation.get('contextual') or {}).get('category') or 'unavailable')}"
            )
        for action in group["ppo_actions"][-5:]:
            lines.append(
                f"- PPO observado [{(action.get('source_reference') or {}).get('file')} "
                f"seq={(action.get('source_reference') or {}).get('sequence_id')}]: "
                f"{action.get('action')} → {action.get('normalized_category') or 'unavailable'}"
            )
        for outcome in group["outcomes"]:
            lines.append(f"- Outcome observado: placement={outcome.get('placement')} (correlação, não causalidade)")
        lines.append("")
    lines += ["## Limitações explícitas", ""]
    lines.extend(f"- {item}" for item in index.get("limitations", []))
    return "\n".join(lines) + "\n"


def build_strategic_planner_decision_audit(
    composition_records: list[dict],
    decision_audit: dict,
    *,
    progress_callback=None,
) -> dict:
    """Expose the native StrategicPlanner payload without recomputation or temporal joins."""
    def key(identity):
        if not isinstance(identity, dict):
            return None
        values = (
            identity.get("engine_match_id"), identity.get("player_id"),
            identity.get("round"), identity.get("sequence"),
            identity.get("composition_id"), identity.get("composition_version"),
        )
        if any(value is None for value in values):
            return None
        return tuple(str(value) for value in values)

    action_index_db = connect_temporary_sqlite()
    action_index_db.execute("PRAGMA temp_store=FILE")
    action_index_db.execute(
        "CREATE TABLE action_identity (identity_key TEXT PRIMARY KEY, "
        "match_count INTEGER NOT NULL, action_name TEXT) WITHOUT ROWID"
    )
    processed_records = 0
    for action in decision_audit.get("records", []):
        processed_records += 1
        if callable(progress_callback):
            progress_callback(processed_records)
        if not isinstance(action, dict):
            continue
        identity = action.get("diagnostic_identity")
        action_key = key({
            "engine_match_id": identity.get("engine_match_id"),
            "player_id": action.get("player_id"),
            "round": action.get("round"),
            "sequence": identity.get("sequence"),
            "composition_id": identity.get("composition_id"),
            "composition_version": identity.get("composition_version"),
        }) if isinstance(identity, dict) else None
        if action_key is not None:
            encoded_key = json.dumps(list(action_key), ensure_ascii=False, separators=(",", ":"))
            previous = action_index_db.execute(
                "SELECT match_count FROM action_identity WHERE identity_key=?",
                (encoded_key,),
            ).fetchone()
            if previous is None:
                action_index_db.execute(
                    "INSERT INTO action_identity(identity_key, match_count, action_name) "
                    "VALUES (?, 1, ?)",
                    (encoded_key, action.get("action_name")),
                )
            else:
                action_index_db.execute(
                    "UPDATE action_identity SET match_count=match_count+1, action_name=NULL "
                    "WHERE identity_key=?",
                    (encoded_key,),
                )
    action_index_db.commit()

    records = _new_disk_backed_records()
    status_counts: Counter[str] = Counter()
    correlated_status_counts: Counter[str] = Counter()
    identity_unavailable = 0
    ambiguous_action_identity = 0
    for source in composition_records or []:
        processed_records += 1
        if callable(progress_callback):
            progress_callback(processed_records)
        if not isinstance(source, dict):
            continue
        payload = source.get("strategic_planner_decision")
        payload = payload if isinstance(payload, dict) else {}
        identity = payload.get("identity")
        identity_key = key(identity)
        if identity_key is None:
            identity_unavailable += 1
        action_row = (
            action_index_db.execute(
                "SELECT match_count, action_name FROM action_identity WHERE identity_key=?",
                (json.dumps(list(identity_key), ensure_ascii=False, separators=(",", ":")),),
            ).fetchone()
            if identity_key is not None else None
        )
        match_count = int(action_row[0]) if action_row else 0
        ppo_action_name = (
            action_row[1] if match_count == 1 and action_row[1] is not None else None
        )
        if match_count > 1:
            ambiguous_action_identity += 1
        status = str(payload.get("status") or "not_evaluated")
        if status not in {"available", "insufficient_evidence", "stale", "invalid", "not_evaluated"}:
            status = "not_evaluated"
        status_counts[status] += 1
        if match_count == 1:
            correlated_status_counts[status] += 1
        records.append({
            "identity": identity,
            "source_identity": {
                "engine_match_id": source.get("engine_match_id") or source.get("match_id"),
                "player_id": source.get("player_id"),
                "round": source.get("round"),
                "composition_id": source.get("composition_id"),
                "composition_version": source.get("composition_version"),
            },
            "status": status,
            "evidence": payload.get("evidence") if isinstance(payload.get("evidence"), dict) else {},
            "decision": payload.get("decision") if isinstance(payload.get("decision"), dict) else {},
            "commitment_after_evaluation": (
                payload.get("commitment_after_evaluation")
                if isinstance(payload.get("commitment_after_evaluation"), dict) else {}
            ),
            "action_match_status": (
                "matched" if match_count == 1
                else "ambiguous" if match_count > 1
                else "not_found" if identity_key is not None
                else "identity_unavailable"
            ),
            "ppo_action": ppo_action_name,
            "native_payload_schema_version": payload.get("schema_version"),
        })
    action_index_db.close()
    return {
        "schema_version": 1,
        "native_payload_schema_version": 1,
        "record_count": len(records),
        "status_counts": dict(status_counts),
        "correlated_status_counts": dict(correlated_status_counts),
        "correlated_record_count": sum(correlated_status_counts.values()),
        "identity_unavailable_count": identity_unavailable,
        "ambiguous_action_identity_count": ambiguous_action_identity,
        "records": records,
        "limitations": [
            "O relatório apresenta a saída nativa preservada; não recalcula decisões nem scores do Strategic Planner.",
            "A correlação com decisões PPO exige match/player/round/sequence/composição/versão exatos.",
            "Detalhes ausentes no payload nativo permanecem ausentes; não são inferidos a partir do ContextBridge.",
            "Confiança é score não calibrado, não probabilidade.",
        ],
    }


def format_strategic_planner_decision_audit(audit: dict) -> str:
    lines = [
        "# Strategic Planner — auditoria por decisão",
        "",
        f"- Schema da auditoria: v{audit.get('schema_version')}",
        f"- Payload nativo: v{audit.get('native_payload_schema_version')}",
        f"- Avaliações preservadas: {audit.get('record_count', 0)}",
        f"- Avaliações correlacionadas por identidade exata: {audit.get('correlated_record_count', 0)}",
        f"- Identidades indisponíveis: {audit.get('identity_unavailable_count', 0)}",
        f"- Identidades de ação ambíguas: {audit.get('ambiguous_action_identity_count', 0)}",
        "",
        "## Estados",
        "",
        "| Estado | Todas | Correlacionadas |",
        "|---|---:|---:|",
    ]
    statuses = sorted(set(audit.get("status_counts", {})) | set(audit.get("correlated_status_counts", {})))
    for status in statuses:
        lines.append(
            f"| {status} | {audit['status_counts'].get(status, 0)} | "
            f"{audit['correlated_status_counts'].get(status, 0)} |"
        )
    lines.extend(["", "## Avaliações preservadas", ""])
    if not audit.get("records"):
        lines.append("Nenhum payload strategic_planner_decision foi encontrado nos artefatos.")
    for record in audit.get("records", []):
        identity = record.get("identity") or {}
        evidence = record.get("evidence") or {}
        decision = record.get("decision") or {}
        commitment = record.get("commitment_after_evaluation") or {}
        lines.extend([
            f"### Jogador {identity.get('player_id')} — rodada {identity.get('round')} — sequência {identity.get('sequence')}",
            "",
            f"- Identidade: match={identity.get('engine_match_id')}; composição={identity.get('composition_id')}@{identity.get('composition_version')}",
            f"- Estado: {record.get('status')} — {evidence.get('quality_reason') or 'motivo não fornecido'}",
            f"- Direção de evidência: {evidence.get('direction') or 'não fornecida'} ({evidence.get('direction_source') or 'origem não fornecida'})",
            f"- Decisão: {decision.get('composition_decision', 'não fornecida')}; destino={decision.get('target_composition_direction') or 'não fornecido'}",
            f"- Justificativa: {decision.get('decision_path_reason') or 'não fornecida'}",
            f"- Confiança (não probabilidade): {decision.get('confidence_not_probability', 'não fornecida')}",
            f"- Âncora: {decision.get('anchor_champion_id', 'não fornecida')}; score={decision.get('best_anchor_score', 'não fornecido')}; vantagem alternativa={decision.get('alternative_advantage', 'não fornecida')}",
            f"- Histerese: revisões consecutivas={commitment.get('consecutive_reviews', 'não fornecidas')}; candidata={commitment.get('candidate_composition_direction') or 'não fornecida'}; score={commitment.get('candidate_score', 'não fornecido')}",
            f"- Correlação PPO: {record.get('action_match_status')}; ação={record.get('ppo_action') or 'não correlacionada'}",
            "",
        ])
    lines.extend(["## Limitações", ""])
    lines.extend(f"- {item}" for item in audit.get("limitations", []))
    return "\\n".join(lines) + "\\n"
