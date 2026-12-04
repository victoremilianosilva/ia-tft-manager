# Viewer audit runtime: memory, streaming and checkpoints

## Memory budget

The Viewer audit accepts `--max-memory-mb N`. The limit is enforced against the process high-water resident set size (RSS), not a per-stage allocation delta. On Linux, `ru_maxrss` is reported in KiB and normalized to bytes; on macOS it is already bytes. On Windows, the implementation uses psutil's `peak_wset`. If the platform cannot provide a reliable high-water value while a limit is configured, the stage fails closed as `incomplete`.

The limit is checked at stage completion. It does not act as an operating-system hard cap and cannot prevent a transient allocation from occurring before the stage boundary. Use a process/container memory limit as an additional hard guard in production.

## Resource telemetry

The report's `resource_metrics` object contains:
- `input_file_count` and `input_bytes`: the sum of current source file sizes known at stage start. For partitioned artifacts this includes the pointer/manifest and all referenced parts supplied to the stage.
- `records_processed`: records explicitly counted by that stage; null means the stage does not yet expose a reliable count.
- `duration_seconds`: elapsed wall-clock time measured with a monotonic clock.
- `process_peak_rss_before_bytes`, `process_peak_rss_after_bytes`, and `process_peak_rss_bytes`: process-wide high-water RSS observations. These are not stage-local memory deltas.
- `status`: `completed`, `failed`, or `incomplete`. A report must not be represented as complete when a stage is incomplete.

## Streaming readers

Partitioned JSONL and legacy/partitioned `.tft` logs expose line/record iterators. The older document/string readers remain available for callers that explicitly require a complete in-memory value; they are not the bounded-memory path.

## Checkpoints

JSON checkpoints are atomically written and fingerprint every supplied input by resolved path, byte size and SHA-256. For partitioned artifacts, include the pointer (when present), manifest, referenced parts and discovered orphan parts. Any source change invalidates the cached stage. Checkpoints are local working artifacts; they are not a substitute for publishing the original session evidence.

## Required representative load test

A synthetic fixture is useful for regression and parser stress tests, but it does not satisfy the acceptance requirement for a representative Viewer session of at least 462 MB. Record the session manifest identity, total source bytes, configured budget, peak RSS, elapsed time, stage record counts and report completeness for that real run. Compare semantic outputs against smaller reference fixtures before closing issue #638.
