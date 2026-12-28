# Issue #845 — composition pivot provenance audit

## Scope
Read-only reconstruction from CompositionDiagnosticRecorder snapshots. No planner,
Evaluator, PPO, reward, or training behavior is changed.

## Classification
- `confirmed`: a published transition has a valid match/player/round/sequence/version
  identity, distinct source and destination composition IDs, and increasing versions.
- `candidate`: a source-to-target transition plan exists but no published transition
  confirms it.
- `canceled`: an explicit rejection/cancel/abort decision exists with `approved=false`.
- `inconclusive`: snapshot is stale, identity is incomplete, or source/destination
  endpoints are missing or identical.

## Decision evidence
Each pivot row preserves source/destination versions, removed/added/shared unit IDs,
transition cost, estimated gold cost, strategic advantage, confidence (not probability),
explicit opportunity-cost fields only when the producer supplied them, unit availability
from lineup target states, and evidence quality for economy/board/items. Missing
opportunity-cost values remain unavailable; no priors or derived estimates are inserted.

## Reversals and identity
A reversal is marked only for the same match/player, a later sequence, exact endpoint
reversal, and a version link where the next source version equals the previous
destination version. Unrelated or incompatible records are not joined by nearby round
or timing. Reversals are review signals, not automatic errors.

## Performance and boundaries
The audit stores a compact pivot-only projection while consuming the JSONL stream once.
No source envelopes or full snapshots are retained by the pivot analyzer. The Viewer
report is diagnostic-only; no training hot-path instrumentation, match, training, or
benchmark is added.
