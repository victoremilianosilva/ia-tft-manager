# Detailed PPO training profiling

The existing `scripts/profile_training_pipeline.py` remains the single entry point.
Its normal timing mode is unchanged. Add `--torch-profiler` to collect a bounded
PyTorch operator trace for each repeat/lobby run.

## What is measured

The existing report keeps inclusive timings for native PPO input adaptation and
batch production, rollout insertion and recurrent batch generation, PPO update,
loss evaluation, policy evaluation, optimizer steps, semantic processing, and
audit consumers. It also reports call counts, mean/median/P95/P99, memory
samples, copied tensor bytes, and throughput.

The optional PyTorch trace adds operator-level CPU/device time, call counts,
input shapes, and memory attribution. It records one warm-up PPO update and up
to two active PPO updates (or the available number for shorter runs). Each run
writes:

- `torch-profiler.trace.json`: Chrome trace, openable in Perfetto or
  `chrome://tracing`.
- `torch-profiler-operators.json`: machine-readable top operators.
- `torch-profiler-operators.txt`: PyTorch operator table.

The trace is deliberately bounded because shape and memory recording add
substantial overhead. It is diagnostic, not a performance benchmark. Use a
second run without `--torch-profiler` to compare wall time and throughput.

## Suggested Windows PowerShell command

Run from the repository root with the project virtual environment active:

```powershell
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$profileDir = "artifacts/profiles/detailed-$stamp"
python scripts/profile_training_pipeline.py `
  --output-dir $profileDir `
  --report "$profileDir/profile.json" `
  --seed 20261217 `
  --repeats 3 `
  --updates 4 `
  --lobbies 1 2 4 `
  --rollout-steps 16 `
  --batch-size 256 `
  --ppo-epochs 4 `
  --device auto `
  --torch-profiler
```

For an apples-to-apples baseline, keep the same machine, native Release build,
seeds, lobby counts, rollout size, batch size, PPO epochs, device, and GRU
compile setting on both revisions. The profiler records the revision and
runtime configuration in the JSON report.

## Interpretation

- `ppo.update_total`, `rollout.add`, and native batch timings are inclusive
  wall-clock measurements from the existing profiler.
- The PyTorch operator table reports self and total operator times. Do not add
  parent and child operator times together.
- CPU and device time are separate columns; do not compare or sum them as if
  they were the same clock.
- Compare the trace-enabled run only against another trace-enabled diagnostic
  run. Use trace-disabled runs for actual throughput comparisons.
- The detailed trace does not change policy inputs, actions, rewards, random
  number generation, gradients, optimizer configuration, or training schedule.
- Profiling output under `artifacts/profiles/` is local and ignored by Git.
