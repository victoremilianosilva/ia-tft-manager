"""Resource telemetry and source-bound checkpoints for offline session audits."""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
import time
import sys
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator

from viewer.audit_path_redaction import redact_local_paths


def _file_sha256(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def _iterencode_json_document(value: Any, encoder: json.JSONEncoder):
    """Yield JSON text while traversing ordinary and disk-backed arrays."""
    disk_iterator = getattr(value, "iter_json_items", None)
    if callable(disk_iterator):
        yield "["
        first = True
        for item in disk_iterator():
            if not first:
                yield ","
            first = False
            yield from _iterencode_json_document(item, encoder)
        yield "]"
        return
    if isinstance(value, dict):
        yield "{"
        first = True
        for key in sorted(value):
            if not first:
                yield ","
            first = False
            if isinstance(key, str):
                json_key = key
            elif key is None:
                json_key = "null"
            elif key is True:
                json_key = "true"
            elif key is False:
                json_key = "false"
            elif isinstance(key, (int, float)):
                json_key = str(key)
            else:
                raise TypeError(f"unsupported JSON object key: {type(key).__name__}")
            yield encoder.encode(json_key)
            yield ":"
            yield from _iterencode_json_document(value[key], encoder)
        yield "}"
        return
    if isinstance(value, (list, tuple)):
        yield "["
        for index, item in enumerate(value):
            if index:
                yield ","
            yield from _iterencode_json_document(item, encoder)
        yield "]"
        return
    yield from encoder.iterencode(value)


class _StreamingJsonReader:
    """Incrementally decode a JSON document and spill selected arrays to disk."""

    def __init__(self, stream, disk_backed_arrays: dict[tuple[str, ...], Callable[[], Any]]):
        self.stream = stream
        self.factories = disk_backed_arrays
        self.decoder = json.JSONDecoder()
        self.buffer = ""
        self.offset = 0
        self.eof = False

    def _read_more(self) -> None:
        if self.offset:
            self.buffer = self.buffer[self.offset:]
            self.offset = 0
        chunk = self.stream.read(64 * 1024)
        if chunk:
            self.buffer += chunk
        else:
            self.eof = True

    def _ensure(self) -> bool:
        while self.offset >= len(self.buffer) and not self.eof:
            self._read_more()
        return self.offset < len(self.buffer)

    def _skip_whitespace(self) -> None:
        while self._ensure() and self.buffer[self.offset] in " \t\r\n":
            self.offset += 1

    def _peek(self) -> str:
        if not self._ensure():
            raise ValueError("unexpected end of JSON document")
        return self.buffer[self.offset]

    def _consume(self, expected: str) -> None:
        self._skip_whitespace()
        actual = self._peek()
        if actual != expected:
            raise ValueError(f"expected {expected!r} in JSON document, got {actual!r}")
        self.offset += 1

    def _scalar(self):
        self._skip_whitespace()
        while True:
            try:
                value, end = self.decoder.raw_decode(self.buffer, self.offset)
            except json.JSONDecodeError:
                if self.eof:
                    raise
                self._read_more()
                continue
            # A number/literal may be split at the end of a read chunk. Read
            # one more chunk before accepting a token that touches that edge.
            if end == len(self.buffer) and not self.eof:
                self._read_more()
                continue
            self.offset = end
            return value

    def _object(self, path: tuple[str, ...]):
        self._consume("{")
        result = {}
        self._skip_whitespace()
        if self._peek() == "}":
            self.offset += 1
            return result
        while True:
            key = self._scalar()
            if not isinstance(key, str):
                raise ValueError("JSON object keys must be strings")
            self._consume(":")
            result[key] = self._value((*path, key))
            self._skip_whitespace()
            delimiter = self._peek()
            self.offset += 1
            if delimiter == "}":
                return result
            if delimiter != ",":
                raise ValueError("expected ',' or '}' in JSON object")

    def _array(self, path: tuple[str, ...]):
        self._consume("[")
        factory = self.factories.get(path)
        if factory is None:
            factory = next(
                (
                    candidate
                    for pattern, candidate in self.factories.items()
                    if len(pattern) == len(path)
                    and all(expected == "*" or expected == actual
                            for expected, actual in zip(pattern, path))
                ),
                None,
            )
        result = factory() if factory is not None else []
        self._skip_whitespace()
        if self._peek() == "]":
            self.offset += 1
            return result
        while True:
            item = self._value((*path, "[]"))
            if factory is not None:
                result.append(item)
            else:
                result.append(item)
            self._skip_whitespace()
            delimiter = self._peek()
            self.offset += 1
            if delimiter == "]":
                return result
            if delimiter != ",":
                raise ValueError("expected ',' or ']' in JSON array")

    def _value(self, path: tuple[str, ...]):
        self._skip_whitespace()
        token = self._peek()
        if token == "{":
            return self._object(path)
        if token == "[":
            return self._array(path)
        return self._scalar()

    def read(self):
        document = self._value(())
        self._skip_whitespace()
        if self._ensure():
            raise ValueError("unexpected trailing content after JSON document")
        return document


def _load_json_streaming(
    path: Path,
    disk_backed_arrays: dict[tuple[str, ...], Callable[[], Any]],
    *,
    encoding: str = "utf-8",
):
    with path.open("r", encoding=encoding) as stream:
        return _StreamingJsonReader(stream, disk_backed_arrays).read()


def _windows_peak_working_set_bytes() -> int | None:
    """Read the Windows process high-water working set without an optional dependency."""
    try:
        import ctypes
        from ctypes import wintypes

        class ProcessMemoryCountersEx(ctypes.Structure):
            _fields_ = [
                ("cb", wintypes.DWORD),
                ("PageFaultCount", wintypes.DWORD),
                ("PeakWorkingSetSize", ctypes.c_size_t),
                ("WorkingSetSize", ctypes.c_size_t),
                ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                ("PagefileUsage", ctypes.c_size_t),
                ("PeakPagefileUsage", ctypes.c_size_t),
                ("PrivateUsage", ctypes.c_size_t),
            ]

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        psapi = ctypes.WinDLL("psapi", use_last_error=True)
        kernel32.GetCurrentProcess.restype = wintypes.HANDLE
        process = kernel32.GetCurrentProcess()
        counters = ProcessMemoryCountersEx()
        counters.cb = ctypes.sizeof(counters)
        get_info = psapi.GetProcessMemoryInfo
        get_info.argtypes = [
            wintypes.HANDLE,
            ctypes.POINTER(ProcessMemoryCountersEx),
            wintypes.DWORD,
        ]
        get_info.restype = wintypes.BOOL
        if not get_info(process, ctypes.byref(counters), counters.cb):
            return None
        return int(counters.PeakWorkingSetSize)
    except (AttributeError, OSError, TypeError, ValueError):
        return None


def _rss_bytes() -> int | None:
    """Return process high-water RSS, never a misleading instantaneous sample."""
    if sys.platform == "win32":
        try:
            import psutil  # type: ignore[import-not-found]

            peak = getattr(psutil.Process().memory_info(), "peak_wset", None)
            if peak is not None:
                return int(peak)
        except (ImportError, OSError, AttributeError):
            pass
        return _windows_peak_working_set_bytes()
    try:
        import resource

        value = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        # macOS reports bytes; Linux and the BSDs commonly report KiB.
        return value if sys.platform == "darwin" else value * 1024
    except (ImportError, OSError, ValueError):
        return None


class AuditMemoryBudgetExceeded(RuntimeError):
    """Raised when the audit process exceeds its configured RSS budget."""


class AuditMemoryBudgetUnavailable(RuntimeError):
    """Raised when a configured memory budget cannot be measured reliably."""


class AuditResourceMonitor:
    """Collect stage timing, input volume and process-memory observations."""

    def __init__(
        self,
        max_memory_bytes: int | None = None,
        telemetry_path: str | Path | None = None,
    ) -> None:
        self._stages: list[dict[str, Any]] = []
        self.max_memory_bytes = max_memory_bytes
        self.telemetry_path = Path(telemetry_path) if telemetry_path is not None else None
        self._telemetry_write_failures = 0
        self._telemetry_last_error: str | None = None
        self._telemetry_recovered = False
        self._last_progress_persist_at = 0.0
        self._last_progress_persist_records = 0

    def _persist(self) -> bool:
        """Persist best-effort diagnostics without interrupting domain auditing."""
        if self.telemetry_path is None:
            return True
        self._telemetry_recovered = self._telemetry_write_failures > 0
        try:
            self.telemetry_path.parent.mkdir(parents=True, exist_ok=True)
            AuditCheckpointStore._atomic_write_json(self.telemetry_path, self.to_dict())
        except OSError as exc:
            self._telemetry_write_failures += 1
            self._telemetry_last_error = f"{type(exc).__name__}: {exc}"
            self._telemetry_recovered = False
            return False
        return True

    def start(self, name: str, inputs: Iterable[str | Path] = ()) -> dict[str, Any]:
        paths = sorted({Path(item) for item in inputs}, key=str)
        stage: dict[str, Any] = {
            "name": str(name),
            "status": "running",
            "input_file_count": len(paths),
            "input_bytes": sum(path.stat().st_size for path in paths if path.is_file()),
            "records_processed": None,
            "progress_records": 0,
            "process_peak_rss_before_bytes": _rss_bytes(),
            "_started_at": time.perf_counter(),
            "_started_cpu": time.process_time(),
        }
        self._stages.append(stage)
        self._last_progress_persist_at = time.monotonic()
        self._last_progress_persist_records = 0
        self._persist()
        return stage

    def finish(
        self, stage: dict[str, Any], *, records_processed: int | None = None,
        error: BaseException | None = None,
    ) -> None:
        if records_processed is not None:
            stage["records_processed"] = int(records_processed)
            stage["progress_records"] = int(records_processed)
        else:
            # Preserve the last live counter when a stage is interrupted or
            # fails before its final record total is known.
            stage["records_processed"] = int(stage.get("progress_records", 0))
        stage["status"] = "failed" if error is not None else "completed"
        if error is not None:
            stage["error"] = f"{type(error).__name__}: {error}"
        stage["duration_seconds"] = round(time.perf_counter() - stage.pop("_started_at"), 6)
        stage["cpu_seconds"] = round(time.process_time() - stage.pop("_started_cpu"), 6)
        stage["cpu_to_wall_ratio"] = (
            round(stage["cpu_seconds"] / stage["duration_seconds"], 3)
            if stage["duration_seconds"] > 0 else None
        )
        peak_rss = _rss_bytes()
        stage["process_peak_rss_after_bytes"] = peak_rss
        stage["process_peak_rss_bytes"] = peak_rss
        if self.max_memory_bytes is not None and peak_rss is None:
            stage["status"] = "incomplete"
            stage["memory_budget_measurement_unavailable"] = True
            self._persist()
            raise AuditMemoryBudgetUnavailable(
                "configured memory budget cannot be enforced because process peak RSS is unavailable"
            )
        if self.max_memory_bytes is not None and peak_rss > self.max_memory_bytes:
            stage["status"] = "incomplete"
            stage["memory_budget_exceeded"] = True
            self._persist()
            raise AuditMemoryBudgetExceeded(
                f"process peak RSS {peak_rss} bytes exceeds "
                f"configured budget {self.max_memory_bytes} bytes"
            )
        self._persist()

    def progress(self, stage: dict[str, Any], records_processed: int) -> None:
        """Update a stage record counter without retaining processed records."""
        if stage.get("status") != "running":
            raise RuntimeError("cannot update progress for a finished audit stage")
        current = max(0, int(records_processed))
        stage["progress_records"] = current
        now = time.monotonic()
        if (
            current == 0
            or current - self._last_progress_persist_records >= 1024
            or now - self._last_progress_persist_at >= 1.0
        ):
            self._persist()
            self._last_progress_persist_records = current
            self._last_progress_persist_at = now

    @contextmanager
    def measure(
        self, name: str, inputs: Iterable[str | Path] = (), *,
        records_processed: int | None = None,
    ) -> Iterator[dict[str, Any]]:
        stage = self.start(name, inputs)
        try:
            yield stage
        except BaseException as exc:
            self.finish(stage, records_processed=records_processed, error=exc)
            raise
        else:
            self.finish(
                stage,
                records_processed=stage.get("records_processed", records_processed),
            )

    def to_dict(self) -> dict[str, Any]:
        def stage_throughput(stage: dict[str, Any]) -> float | None:
            duration = stage.get("duration_seconds")
            if not isinstance(duration, (int, float)):
                started = stage.get("_started_at")
                duration = time.perf_counter() - started if isinstance(started, (int, float)) else 0.0
            records = stage.get("records_processed")
            if not isinstance(records, (int, float)):
                records = stage.get("progress_records", 0)
            return round(float(records) / float(duration), 3) if duration > 0 else None

        def stage_cpu_metrics(stage: dict[str, Any]) -> dict[str, float | None]:
            cpu = stage.get("cpu_seconds")
            if not isinstance(cpu, (int, float)):
                started = stage.get("_started_cpu")
                cpu = time.process_time() - started if isinstance(started, (int, float)) else None
            duration = stage.get("duration_seconds")
            if not isinstance(duration, (int, float)):
                started_wall = stage.get("_started_at")
                duration = time.perf_counter() - started_wall if isinstance(started_wall, (int, float)) else None
            ratio = (
                round(float(cpu) / float(duration), 3)
                if isinstance(cpu, (int, float)) and isinstance(duration, (int, float)) and duration > 0
                else None
            )
            return {"cpu_seconds": round(float(cpu), 6) if isinstance(cpu, (int, float)) else None,
                    "cpu_to_wall_ratio": ratio}

        peaks = [
            stage["process_peak_rss_bytes"]
            for stage in self._stages
            if isinstance(stage.get("process_peak_rss_bytes"), int)
        ]
        return {
            "schema_version": 1,
            "memory_metric": "process_peak_rss_bytes",
            "memory_budget_bytes": self.max_memory_bytes,
            "telemetry_persistence": {
                "write_failures": self._telemetry_write_failures,
                "last_error": self._telemetry_last_error,
                "recovered": self._telemetry_recovered,
            },
            "stages": [
                {
                    **{key: value for key, value in stage.items() if key not in {"_started_at", "_started_cpu"}},
                    **(
                        {"duration_seconds": round(time.perf_counter() - stage["_started_at"], 6)}
                        if "_started_at" in stage else {}
                    ),
                    **stage_cpu_metrics(stage),
                    "records_per_second": stage_throughput(stage),

                }
                for stage in self._stages
            ],
            "observed_process_peak_rss_bytes": max(peaks) if peaks else None,
            "complete": bool(self._stages) and all(
                stage.get("status") == "completed" for stage in self._stages
            ),
        }



def artifact_checkpoint_inputs(
    base_path: str | Path, manifest_path: str | Path | None = None
) -> list[Path]:
    """Fingerprint a pointer, its manifest, and every referenced immutable part."""
    base = Path(base_path)
    manifest = Path(manifest_path) if manifest_path is not None else base.with_name(base.name + ".manifest.json")
    if not manifest.is_file():
        inputs = [base] if base.is_file() else []
        inputs.extend(sorted(base.parent.glob(f"{base.stem}*.part-*"), key=lambda path: str(path)))
        return inputs or [base]
    document = json.loads(manifest.read_text(encoding="utf-8"))
    parts = document.get("parts", [])
    if not isinstance(parts, list):
        raise ValueError(f"invalid artifact parts list in {manifest}")
    inputs = [manifest]
    if base.is_file():
        inputs.insert(0, base)
    part_paths = {base.parent / str(part["path"]) for part in parts}
    # Include orphaned part files too: adding an unreferenced tail must invalidate
    # a cached audit so recovery/integrity checks cannot be skipped.
    part_paths.update(base.parent.glob(f"{base.stem}*.part-*"))
    inputs.extend(sorted(part_paths, key=lambda path: str(path)))
    return inputs


class AuditCheckpointStore:
    """Atomically cache JSON stage outputs, bound to exact input file hashes."""

    SCHEMA_VERSION = 1

    def __init__(self, root: str | Path, *, enabled: bool = True) -> None:
        self.root = Path(root)
        self.enabled = bool(enabled)
        if self.enabled:
            self.root.mkdir(parents=True, exist_ok=True)
        # A single audit repeatedly fingerprints the same immutable session
        # inputs while checkpointing each completed player. Cache only by a
        # complete stat signature; any observed file replacement or mutation
        # forces a fresh SHA-256 read before a checkpoint can be reused.
        self._fingerprint_cache: dict[str, tuple[tuple[int, ...], str]] = {}
        self._fingerprint_file_metrics: dict[str, dict[str, Any]] = {}
        self._fingerprint_metrics = {
            "cache_hits": 0,
            "cache_misses": 0,
            "bytes_hashed": 0,
            "hash_duration_seconds": 0.0,
        }

    @staticmethod
    def _fingerprint_signature(stat_result: os.stat_result) -> tuple[int, ...]:
        return (
            int(getattr(stat_result, "st_dev", 0)),
            int(getattr(stat_result, "st_ino", 0)),
            int(stat_result.st_size),
            int(stat_result.st_mtime_ns),
            int(getattr(stat_result, "st_ctime_ns", 0)),
        )

    def fingerprint_stats(self) -> dict[str, Any]:
        """Return cumulative per-instance SHA-256 cache telemetry."""
        return {
            **self._fingerprint_metrics,
            "enabled": self.enabled,
            "cached_file_count": len(self._fingerprint_cache),
            "files": {
                path: dict(metrics)
                for path, metrics in sorted(self._fingerprint_file_metrics.items())
            },
        }

    def _fingerprints(self, inputs: Iterable[str | Path]) -> list[dict[str, Any]]:
        result = []
        for item in sorted({Path(value) for value in inputs}, key=str):
            try:
                stat_result = item.stat()
            except OSError as exc:
                raise FileNotFoundError(item) from exc
            if not item.is_file():
                raise FileNotFoundError(item)
            resolved = str(item.resolve())
            signature = self._fingerprint_signature(stat_result)
            file_metrics = self._fingerprint_file_metrics.setdefault(
                resolved,
                {
                    "size_bytes": int(stat_result.st_size),
                    "cache_hits": 0,
                    "cache_misses": 0,
                    "bytes_hashed": 0,
                    "hash_duration_seconds": 0.0,
                },
            )
            file_metrics["size_bytes"] = int(stat_result.st_size)
            cached = self._fingerprint_cache.get(resolved)
            if cached is not None and cached[0] == signature:
                digest = cached[1]
                self._fingerprint_metrics["cache_hits"] += 1
                file_metrics["cache_hits"] += 1
            else:
                started = time.perf_counter()
                digest = _file_sha256(item)
                hash_duration = time.perf_counter() - started
                self._fingerprint_metrics["hash_duration_seconds"] += hash_duration
                self._fingerprint_metrics["bytes_hashed"] += int(stat_result.st_size)
                self._fingerprint_metrics["cache_misses"] += 1
                file_metrics["hash_duration_seconds"] += hash_duration
                file_metrics["bytes_hashed"] += int(stat_result.st_size)
                file_metrics["cache_misses"] += 1
                self._fingerprint_cache[resolved] = (signature, digest)
            result.append({
                "path": resolved,
                "size_bytes": int(stat_result.st_size),
                "sha256": digest,
            })
        return result

    def _checkpoint_path(self, stage: str) -> Path:
        safe_name = "".join(char if char.isalnum() or char in "-_" else "_" for char in stage)
        if not safe_name:
            raise ValueError("checkpoint stage name cannot be empty")
        return self.root / f"{safe_name}.checkpoint.json"

    def save_json(
        self, stage: str, inputs: Iterable[str | Path], output: dict[str, Any]
    ) -> Path:
        if not self.enabled:
            return self.root
        fingerprints = self._fingerprints(inputs)
        output_path = self.root / f"{self._checkpoint_path(stage).stem}.output.json"
        output_size, output_digest = self._atomic_write_json(output_path, output)
        checkpoint = {
            "schema_version": self.SCHEMA_VERSION,
            "stage": stage,
            "status": "completed",
            "inputs": fingerprints,
            "output_path": output_path.name,
            "output_size_bytes": output_size,
            "output_sha256": output_digest,
        }
        checkpoint_path = self._checkpoint_path(stage)
        self._atomic_write(
            checkpoint_path,
            (json.dumps(checkpoint, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        )
        return checkpoint_path

    def load_json(
        self,
        stage: str,
        inputs: Iterable[str | Path],
        *,
        disk_backed_arrays: dict[tuple[str, ...], Callable[[], Any]] | None = None,
    ) -> dict[str, Any] | None:
        if not self.enabled:
            return None
        checkpoint_path = self._checkpoint_path(stage)
        if not checkpoint_path.is_file():
            return None
        try:
            checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
            if (
                checkpoint.get("schema_version") != self.SCHEMA_VERSION
                or checkpoint.get("stage") != stage
                or checkpoint.get("status") != "completed"
                or checkpoint.get("inputs") != self._fingerprints(inputs)
            ):
                return None
            output_name = str(checkpoint["output_path"])
            if Path(output_name).name != output_name:
                return None
            output_path = self.root / output_name
            if (
                not output_path.is_file()
                or output_path.stat().st_size != int(checkpoint["output_size_bytes"])
                or _file_sha256(output_path) != checkpoint["output_sha256"]
            ):
                return None
            if disk_backed_arrays:
                output = _load_json_streaming(output_path, disk_backed_arrays)
            else:
                # json.load avoids a second, full-size Python string created by
                # Path.read_text() for ordinary checkpoint documents.
                with output_path.open("r", encoding="utf-8") as stream:
                    output = json.load(stream)
            return output if isinstance(output, dict) else None
        except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError):
            return None

    @staticmethod
    def _atomic_replace(temporary: str | Path, path: Path, *, retries: int = 6) -> None:
        """Retry transient Windows sharing/AV locks before failing an atomic publish."""
        for attempt in range(max(1, int(retries))):
            try:
                os.replace(temporary, path)
                return
            except PermissionError:
                if attempt + 1 >= max(1, int(retries)):
                    raise
                time.sleep(min(0.2, 0.02 * (2 ** attempt)))

    @staticmethod
    def _atomic_write_json(path: Path, document: dict[str, Any]) -> tuple[int, str]:
        """Atomically encode a JSON document in chunks without a full-size string."""
        path.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary_name = tempfile.mkstemp(
            prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
        )
        temporary = Path(temporary_name)
        digest = hashlib.sha256()
        size_bytes = 0
        encoder = json.JSONEncoder(ensure_ascii=False, sort_keys=True)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as stream:
                for chunk in _iterencode_json_document(document, encoder):
                    encoded = chunk.encode("utf-8")
                    stream.write(chunk)
                    digest.update(encoded)
                    size_bytes += len(encoded)
                stream.write("\n")
                digest.update(b"\n")
                size_bytes += 1
                stream.flush()
                os.fsync(stream.fileno())
            AuditCheckpointStore._atomic_replace(temporary, path)
            return size_bytes, digest.hexdigest()
        finally:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                pass

    @staticmethod
    def _atomic_write(path: Path, payload: bytes) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
        try:
            with os.fdopen(descriptor, "wb") as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            AuditCheckpointStore._atomic_replace(temporary, path)
        finally:
            try:
                Path(temporary).unlink(missing_ok=True)
            except OSError:
                pass


STAGE_PERFORMANCE_CATEGORIES = {
    "player_logs": "parsing/serialização",
    "issue_deduplication": "agregação/SQLite",
    "composition_diagnostics": "diagnóstico de composição",
    "integrated_correlation": "agregação/SQLite",
    "decision_context_audit": "SQLite/contexto",
    "action_evaluator_decisions": "correlação de identidade",
    "end_to_end_decision_trace": "agregação multi-stream",
    "planner_controller_coverage": "cobertura/SQLite",
    "economic_controller_decisions": "agregação econômica",
    "strategic_planner_decisions": "agregação estratégica",
    "artifact_coverage": "filesystem/SQLite",
    "markdown_consolidation": "Markdown/agregação",
    "markdown_persistence": "Markdown/filesystem",
    "execution_status_publication": "publicação/filesystem",
    "temporary_store_cleanup": "filesystem/SQLite",
}


def format_audit_resource_metrics_markdown(metrics: dict[str, Any]) -> str:
    """Render bounded stage telemetry for the human-readable audit bundle."""
    stages = [
        stage for stage in metrics.get("stages", [])
        if isinstance(stage, dict)
    ]
    completed_duration = sum(
        float(stage["duration_seconds"])
        for stage in stages
        if stage.get("status") == "completed"
        and isinstance(stage.get("duration_seconds"), (int, float))
    )
    peak = metrics.get("observed_process_peak_rss_bytes")
    peak_label = (
        f"{peak / (1024 * 1024):.1f} MiB ({peak} bytes)"
        if isinstance(peak, (int, float)) else "indisponível"
    )
    persistence = metrics.get("telemetry_persistence", {})
    persistence_failures = int(persistence.get("write_failures", 0) or 0)
    lines = [
        "# Performance da geração da auditoria",
        "",
        f"- Etapas registradas: {len(stages)}.",
        f"- Soma das durações das etapas concluídas: {completed_duration:.3f} s.",
        f"- Pico de RSS observado pelo processo: {peak_label}.",
        f"- Telemetria das etapas listadas completa: {'sim' if metrics.get('complete') else 'não'}.",
        *(
            [f"- Falhas transitórias de persistência da telemetria: {persistence_failures}; "
             f"recuperada: {'sim' if persistence.get('recovered') else 'não'}; "
             f"último erro: {persistence.get('last_error') or 'indisponível'}."]
            if persistence_failures else []
        ),
        "",
        "| Etapa | Categoria | Estado | Duração (s) | CPU (s) | CPU/wall | Registros | Registros/s | Arquivos de entrada | Bytes de entrada | Cache hit |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for stage in stages:
        duration = stage.get("duration_seconds")
        records = stage.get("records_processed")
        throughput = stage.get("records_per_second")
        input_bytes = stage.get("input_bytes")
        lines.append(
            f"| {stage.get('name', 'unknown')} | {STAGE_PERFORMANCE_CATEGORIES.get(stage.get('name'), 'outras etapas')} | "
            f"{stage.get('status', 'unknown')} | "
            f"{duration if duration is not None else '—'} | "
            f"{stage.get('cpu_seconds', '—')} | "
            f"{stage.get('cpu_to_wall_ratio', '—')} | "
            f"{records if records is not None else '—'} | "
            f"{throughput if throughput is not None else '—'} | "
            f"{stage.get('input_file_count', '—')} | "
            f"{input_bytes if input_bytes is not None else '—'} | "
            f"{stage.get('checkpoint_hit', '—')} |"
        )
    slowest = sorted(
        (
            stage for stage in stages
            if isinstance(stage.get("duration_seconds"), (int, float))
        ),
        key=lambda stage: float(stage["duration_seconds"]),
        reverse=True,
    )[:5]
    largest_inputs = sorted(
        (
            stage for stage in stages
            if isinstance(stage.get("input_bytes"), (int, float))
        ),
        key=lambda stage: int(stage["input_bytes"]),
        reverse=True,
    )[:5]
    lines.extend([
        "",
        "## Etapas mais custosas",
        "",
        "| Etapa | Duração (s) | Arquivos de entrada | Bytes de entrada |",
        "|---|---:|---:|---:|",
    ])
    for stage in slowest:
        lines.append(
            f"| {stage.get('name', 'unknown')} ({STAGE_PERFORMANCE_CATEGORIES.get(stage.get('name'), 'outras etapas')}) | "
            f"{stage.get('duration_seconds')} | {stage.get('input_file_count', '—')} | {stage.get('input_bytes', '—')} |"
        )
    lines.extend([
        "",
        "## Maiores footprints de entrada",
        "",
        "| Etapa | Arquivos de entrada | Bytes de entrada | Duração (s) |",
        "|---|---:|---:|---:|",
    ])
    for stage in largest_inputs:
        lines.append(
            f"| {stage.get('name', 'unknown')} | {stage.get('input_file_count', '—')} | "
            f"{stage.get('input_bytes')} | {stage.get('duration_seconds', '—')} |"
        )
    player_profiles = [
        profile
        for stage in stages if stage.get("name") == "player_logs"
        for profile in stage.get("file_profiles", [])
        if isinstance(profile, dict)
    ]
    if player_profiles:
        lines.extend([
            "",
            "## Perfil de processamento por log de jogador",
            "",
            "| Jogador | Duração (s) | Registros | Registros/s | Bytes de entrada |",
            "|---|---:|---:|---:|---:|",
        ])
        for profile in sorted(
            player_profiles,
            key=lambda item: float(item.get("duration_seconds", 0) or 0),
            reverse=True,
        ):
            lines.append(
                f"| {profile.get('player_key', '—')} | "
                f"{profile.get('duration_seconds', '—')} | "
                f"{profile.get('records_processed', '—')} | "
                f"{profile.get('records_per_second', '—')} | "
                f"{profile.get('input_bytes', '—')} |"
            )
    lines.extend([
        "",
        "## Interpretação",
        "",
        "- As categorias são agrupamentos operacionais pela responsabilidade da etapa, não atribuição por call stack. Os rankings indicam hotspots por etapa e footprint; não atribuem causalidade a CPU, serialização, SQLite ou filesystem sem profiling de chamadas.",
        "- Bytes de entrada representam a soma do tamanho dos arquivos declarados para a etapa, não bytes efetivamente lidos pelo processo.",
        "- CPU (s) é tempo de CPU do processo durante a etapa; CPU/wall pode exceder 1 quando há trabalho paralelo em múltiplas threads.\n- O RSS é o high-water mark do processo, não uma medição isolada de memória por etapa.",
        "- Registros/s é calculado por etapa quando há contagem e duração disponíveis; etapas com escopo diferente não devem ser somadas como registros únicos.",
        "- A soma de duração cobre somente as etapas concluídas presentes neste snapshot; não equivale ao tempo total da geração do Viewer.",
        "- Este snapshot é feito após a persistência dos relatórios principais. A publicação do status, a limpeza final e a escrita deste próprio relatório são posteriores e aparecem no benchmark externo/telemetria final.",
        "- Nenhuma etapa deste relatório executa inferência adicional do PPO ou chama o Evaluator.",
    ])
    return redact_local_paths("\n".join(lines) + "\n")
