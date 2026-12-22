# Semantic feature scale and gradient audit

## Purpose

This explicit offline diagnostic supports issue #799. It distinguishes malformed/non-finite values, scale and constant-feature signals, gradient connectivity for a supplied PPO batch, and the limits of what one batch can say about training coverage or learned strategy.

It does not change the semantic contract, policy architecture, RewardManager, optimizer, or normal training path. The existing native semantic projection regression compares the C++ v9 carrier against the Python oracle exactly in `tests/test_semantic_native_projection.py` (`test_native_semantic_v9_projection_matches_python_oracle_exactly`).

## Batch artifact format

Create a batch artifact explicitly with torch.save(mapping, path). Required keys:

- observations: float32 [batch, 1] neutral carrier.
- numeric: float32 [batch, SEMANTIC_NUMERIC_DIM] semantic v9 numeric carrier.
- champion_ids: int64 [batch, 42].
- masks: complete native boolean mask mapping with exact keys/shapes from action_contract.py.
- actions: int64 [batch, 6], recorded PPO actions.
- old_logprobs: float32 [batch], log probabilities recorded when those actions were sampled.
- advantages and returns: float32 [batch].
- trait_ids: optional int64 [batch, 42, 10]; otherwise decoded from canonical entity trait-hash columns.
- recurrent_state: optional float32 [batch, hidden_size]; defaults to zeros only for a deliberately stateless probe.
- episode_start: optional bool [batch]; defaults to false.

Rows must preserve one exact observation/action/mask/semantic/recurrent-state correlation boundary. Do not combine rows from different decisions. The loader rejects incorrect tensor dtypes instead of silently coercing them, so the report can expose contract violations.

## Run

From PowerShell:

    & .\.venv\Scripts\python.exe scripts\audit_semantic_feature_scales.py --checkpoint .\native_ppo_checkpoint.pt --batch .\semantic_audit_batch.pt --output-dir .\artifacts\semantic-feature-audit

The output directory is created only after an explicit invocation. It contains JSON and Markdown reports with checkpoint and batch SHA-256 identities.

## Interpretation

- Global features retain their individual v9 scales. The audit does not apply a blanket [0,1] constraint: gold/200 and derived excess-gold can exceed one.
- Entity and item numeric blocks are checked against their normalized [0,1] contract.
- A constant-zero feature is not automatically missing. Empty slots, unavailable evidence, and legitimate zero states are expected; review availability flags and dataset coverage.
- The gradient probe computes a PPO clipped policy surrogate, value loss, and entropy term from the supplied batch, then calls backward once. It never calls optimizer.step().
- Gradient magnitude is local sensitivity for this batch. It is not evidence that a feature has been learned, that an action is strategically correct, or that the full training dataset contains adequate economic/context diversity.
- A zero-initialized semantic residual can intentionally delay upstream semantic-encoder gradients at initialization. Interpret gradients alongside checkpoint update and parameter state.
- No diagnostic runs during ordinary training; no per-batch telemetry or hot-path instrumentation is added.
