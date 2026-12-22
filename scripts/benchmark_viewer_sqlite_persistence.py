#!/usr/bin/env python3
"""A/B benchmark for the legacy partitioned JSONL writer and Viewer SQLite store.

Run from the repository root:
    python scripts/benchmark_viewer_sqlite_persistence.py --records 100000
"""
from __future__ import annotations

import argparse
import json
import tempfile
import time
import tracemalloc
from pathlib import Path

from viewer.partitioned_artifacts import PartitionedJsonlWriter
from viewer.sqlite_store import ViewerSQLiteStore


def make_record(index: int, payload: str) -> dict:
    player_id = index % 8
    return {
        "player_id": player_id,
        "decision_sequence": index + 1,
        "player_decision_sequence": index // 8 + 1,
        "engine_match_id": 1,
        "engine_instance_id": "benchmark-engine",
        "round": 1 + index // 80,
        "stage": 1,
        "timestamp": f"benchmark:{index}",
        "policy_input": {"observation_payload": payload, "index": index},
    }


def measure_jsonl(records: int, payload: str) -> dict:
    with tempfile.TemporaryDirectory(prefix="viewer-jsonl-benchmark-") as temp:
        root = Path(temp)
        writer = PartitionedJsonlWriter(
            root / "decision_context.jsonl",
            max_bytes=1024 * 1024,
            max_records=2000,
            metadata={"benchmark": True},
        )
        tracemalloc.start()
        wall_start, cpu_start = time.perf_counter(), time.process_time()
        for index in range(records):
            writer.append(make_record(index, payload))
        writer.close()
        wall_seconds = time.perf_counter() - wall_start
        cpu_seconds = time.process_time() - cpu_start
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        bytes_written = sum(path.stat().st_size for path in root.rglob("*") if path.is_file())
        parts = len(list(root.glob("*.part-*"))) + 1
        return {
            "wall_seconds": wall_seconds,
            "cpu_seconds": cpu_seconds,
            "tracemalloc_peak_bytes": peak_bytes,
            "bytes_written": bytes_written,
            "part_count": parts,
            "records": records,
        }


def measure_sqlite(records: int, payload: str, batch_size: int) -> dict:
    with tempfile.TemporaryDirectory(prefix="viewer-sqlite-benchmark-") as temp:
        root = Path(temp)
        store = ViewerSQLiteStore(root / "viewer_session.sqlite3", match_id="benchmark")
        tracemalloc.start()
        wall_start, cpu_start = time.perf_counter(), time.process_time()
        batch = []
        for index in range(records):
            batch.append(make_record(index, payload))
            if len(batch) >= batch_size:
                store.append_decision_context(batch)
                batch.clear()
        if batch:
            store.append_decision_context(batch)
        counts = store.counts()
        integrity = store.integrity_check()
        store.close()
        wall_seconds = time.perf_counter() - wall_start
        cpu_seconds = time.process_time() - cpu_start
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        bytes_written = sum(path.stat().st_size for path in root.rglob("*") if path.is_file())
        return {
            "wall_seconds": wall_seconds,
            "cpu_seconds": cpu_seconds,
            "tracemalloc_peak_bytes": peak_bytes,
            "bytes_written": bytes_written,
            "records": counts["decision_context"],
            "integrity_check": integrity,
            "batch_size": batch_size,
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", type=int, default=10000)
    parser.add_argument("--payload-bytes", type=int, default=512)
    parser.add_argument("--batch-size", type=int, default=256)
    args = parser.parse_args()
    if args.records < 1 or args.payload_bytes < 0 or args.batch_size < 1:
        parser.error("records/batch-size must be positive and payload-bytes non-negative")
    payload = "x" * args.payload_bytes
    result = {
        "configuration": {
            "records": args.records,
            "payload_bytes": args.payload_bytes,
            "sqlite_batch_size": args.batch_size,
            "sqlite_synchronous": "FULL",
            "jsonl_writer": "PartitionedJsonlWriter (fsync per record + manifest)",
        },
        "partitioned_jsonl": measure_jsonl(args.records, payload),
        "sqlite": measure_sqlite(args.records, payload, args.batch_size),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
