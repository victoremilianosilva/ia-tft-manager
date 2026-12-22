# PPO performance optimization review — issue #800

## Decision

Do not add a new optimization based only on operator frequency or intuition. The existing evidence shows that the principal low-risk candidates in the issue scope have already been implemented and validated in the merged performance work from PR #776. The remaining measured matrix operations are expected model computation; no safe reduction has yet been demonstrated without changing the policy architecture or its semantics.

This document records the audit decision. It does not replace the final consolidated benchmark against the existing baseline.

## Previously implemented optimizations

PR #776 (merged into `new-arquiteture`) already contains the following work:

- Reuses shop opportunity logits between the BUY opportunity signal and candidate scoring, avoiding a duplicate projection. Regression coverage: `tests/test_policy_shop_opportunity_reuse.py`, including output and gradient parity.
- Computes active target-level features directly rather than materializing the full `[B, 10, 16]` candidate tensor. Regression coverage: `tests/test_policy_active_target_level_features.py`, including exact output and gradient parity.
- Reduces critic mask conversion to one cast. Regression coverage: `tests/test_policy_tensor_cast_optimizations.py`, with exact output and gradient parity.
- Uses compact candidate scoring for sparse masks and dense scoring for sufficiently dense masks. The selection is backed by a dedicated benchmark and parity tests in `tests/test_policy_composition_candidate_compaction.py`.
- Retains RolloutBuffer ownership copies where required to prevent aliasing. These copies must not be removed without proving that the consumer lifetime and mutation contract remain safe.

These changes address repeated projections, avoidable materialization, repeated dtype conversion, candidate scoring work, and copy/ownership concerns without adding runtime telemetry.

## Rejected candidates

### Adam foreach

The isolated A/B benchmark from the PR #776 work compared `Adam(foreach=False)` and `Adam(foreach=True)` using the TFTPolicy parameter shapes and training hyperparameters on CPU / PyTorch 2.15.0+cpu.

| Metric | Adam default | Adam foreach |
| --- | ---: | ---: |
| Median update | 38.0077 ms | 39.8789 ms |
| Mean update | 38.1397 ms | 40.2518 ms |

Foreach was approximately 4.9232% slower. Parameters, `exp_avg`, and `exp_avg_sq` had maximum absolute difference 0.0 (tolerance 1e-6).

**Decision:** retain the default Adam implementation. The aggregate optimizer cost in a profile does not override a direct A/B result showing a regression for this workload.

### Compiled recurrent sequence replay

The end-to-end comparison in PR #776 used three eager and three compiled runs, ten PPO updates per run, CPU / Windows / PyTorch 2.15.0+cpu. Compiled replay was approximately 4.9% slower in training wall/mean step and approximately 4.6% lower in throughput. Action and reward hashes matched; log probabilities and advantages had floating-point differences.

**Decision:** keep `TFT_GRU_SEQUENCE_COMPILE=0` as the default. Do not enable compilation as a performance optimization for this workload.

## Interpreting the profiler

- `aten::mm` and `aten::addmm` are primarily associated with linear projections and recurrent computation. Their presence and aggregate duration alone do not identify redundant work. Reducing them by changing hidden dimensions, layer count, or recurrent architecture would change the model and is outside this issue's low-risk scope.
- `aten::copy_` call count alone is not proof of avoidable copying. Some copies enforce ownership boundaries in rollout storage and protect temporal/recurrent data from aliasing.
- The prior optimization work already targeted specific redundant projections, feature materialization, and dtype conversions with output/gradient parity tests. Do not repeat those changes or weaken ownership guarantees.
- No logging, serialization, JSONL, SQLite, per-decision telemetry, or additional profiler hooks should be added to the training hot path.

## Final validation still required

The consolidated performance comparison remains a separate final gate after the issue's code review and CI. It must use the existing baseline's machine, Python/PyTorch versions, device, workload dimensions, warmup, and iteration settings wherever available. Compare end-to-end wall time, throughput, and memory under equivalent conditions, then investigate any regression before accepting the result.

The historical `policy.evaluate_actions` baseline of 147.26245 ms (CPU, PyTorch 2.15.0+cpu, 16 time steps, 8 agents, warmup 5, 30 iterations) is a component benchmark, not an Adam benchmark and not a substitute for the consolidated training-pipeline comparison.

## Conclusion

At this review point, no additional code optimization is justified by the available evidence. The safe action is to preserve the already validated optimizations, keep the two slower candidates disabled, and run the planned consolidated benchmark before closing issue #800. If that comparison exposes a new regression or a measurable remaining bottleneck, open a narrowly scoped follow-up with a reproducer and parity test rather than making speculative changes here.
