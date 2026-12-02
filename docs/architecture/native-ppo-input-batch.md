# Native PPO input batch

## Contract

The policy boundary consumes `tft.native-ppo-input` v2. Reset batches use
`NativeDecisionBatch::ppo_input(catalog_map, contract_hash)`; step batches use
`NativeAutoResetBatch::ppo_input(catalog_map, contract_hash)`. The composite
step carrier keeps immutable transition facts separate from the aligned next
decision state. It does not infer game facts in Python.

The payload contains:

- contiguous `observations[L, 8, obs_dim]` and `action_masks[L, 8, 1280]`
  from the next-state owner (StepResult rows for active lobbies, ResetResult
  rows for terminal lobbies);
- semantic-state v8 projection, including numeric features, champion/trait
  IDs, stable row identities, physical entity identities and projection hashes.
  Hot carriers and compact decision identities are separate from the cold
  audit owner. Direct Engine APIs and Viewer keep full audit capture enabled by
  default; the Trainer configures `LobbyVectorEnv(capture_audit_snapshot=False)`,
  so its reset/step/terminal-reset batches never allocate a full `AuditSnapshot`.
  The semantic carrier, compact identity and rollout transition events remain
  published at every decision boundary; full inspection capture is opt-in;
- one compact rollout ActionContext per lobby from the transition on step
  batches. The PPO payload carries compact `decision_identities`, not
  `decision_contexts`; full audit context is available through cold native
  inspection APIs only when the batch was created with audit capture enabled;
- no eager spatial wrappers in the PPO payload; a `NativeSpatialContext` is created on demand from its lobby's `NativeDecisionContext`, sharing the immutable snapshot owner;
- for step batches, reward components, player dones and lobby-done flags.

## Producer-to-consumer matrix

| Field | Native producer | Contract | Python buffer | Consumer |
|---|---|---|---|---|
| Observations | `NativeDecisionBatch` / `NativeAutoResetBatch` | `tft.native-ppo-input` v2 | CPU tensor view `[batch, 1]` | `TFTPolicy.encode` (neutral carrier only) |
| Packed masks | `NativeDecisionBatch` / `NativeAutoResetBatch` | `tft.action-masks.packed` v1 | One packed Rollout carrier; named minibatch views | Actor heads and Critic mask encoder |
| Semantic-state contract ID | `NativePPOInputBatch` / `RolloutBuffer` | Semantic v8 | Static minibatch metadata | `TFTPolicy` version guard |
| Numeric semantic features | `SemanticProjectionV8` | `tft.ppo.semantic-native-state` v8 | CPU tensor view | Semantic/global encoders |
| Champion IDs | `SemanticProjectionV8` | Semantic v8 | CPU int64 tensor view | Champion embedding |
| Trait IDs | `SemanticProjectionV8` | Semantic v8 | CPU int64 tensor view | Trait embedding |
| Entity identity and projection hashes | `SemanticProjectionV8` | Semantic v8 provenance | Compact identity sidecar | Rollout validation and audit |
| Compact rollout ActionContext and events | `NativeAutoResetBatch::transition` | ActionContext v1 / ActionOutcomeEvent v1 | Compact per-lobby mapping | Rollout validation and provenance audit |
| Strategic/economic/temporal context | Engine decision boundary / cold native context | `tft.native-state-snapshot` + `tft.engine.temporal-history` | Compact decision identity in hot PPO; full owner-backed audit handle in cold APIs | Explicit inspection and audit consumers |
| Positional relationships | `NativeDecisionContext::spatial_context(player_index)` | `tft.native-spatial-context` v1 | Lazy owner-backed handle, created only on explicit spatial access | Spatial consumers and audit |
| Reward components and dones | `NativeAutoResetBatch::transition` / `StepResult` | Native step result | Contiguous arrays, then rollout tensors | Reward audit and GAE |
| Terminal placements, ranking and terminal snapshot | `NativeAutoResetBatch::transition` | Terminal result arrays + StepResult snapshot | `int32[L, 8]` arrays and a lightweight per-lobby snapshot | Trainer outcome metrics and paired evaluation |

## Ownership and conversion rules

- Native arrays remain pinned by their owning `NativeDecisionBatch`,
  `NativeAutoResetBatch` or snapshot/context handles.
- On nonterminal steps, `NativeAutoResetBatch::next_state` shares the exact
  observation and mask arrays with the transition owner. When audit capture is
  enabled, immutable snapshot mappings are shared too; when disabled, no audit
  snapshot mapping or owner is created. This common numeric path is zero-copy.
- At terminal boundaries, C++ resets only completed Engines and creates a
  separate next-state row from each ResetResult. Active rows retain their
  StepResult snapshot. The transition owner is never overwritten.
- On CPU, `torch.as_tensor` creates tensor views over contiguous NumPy
  carriers. The policy treats observations and masks as read-only inputs.
- A device transfer is performed only when the configured PPO device differs
  from the CPU producer.
- The adapter validates shape, dtype, contiguity, contract version and row
  alignment, including the seven item/anvil views and their shared-carrier
  strides. It does not rebuild state from player dictionaries.
- Packed masks are exposed through a lazy read-only `Mapping` over the single
  packed tensor. Named mask tensors are materialized as views only when
  requested; no per-player mask dictionaries or second packed carrier are
  assembled in the native path.
- `NativePPOInputBatch` is the single semantic boundary validator. The Trainer
  does not run a second projection/validation pass over the same native batch.
  `TFTPolicy` and `RolloutBuffer` additionally require the v8 contract ID and
  the neutral observation carrier `[batch, 1]`; neither accepts a flat feature
  vector or an alternate semantic version.
- Terminal auto-reset is a per-lobby revision boundary inside
  `NativeAutoResetBatch`: `transition` preserves rewards, dones, events and
  terminal results, while `next_state` supplies the next policy observations,
  masks and contexts. Mixed terminal/nonterminal lobbies remain aligned.
- The Python Trainer hot path disables full audit capture, requests no
  per-lobby infos and performs no wrapper reset or snapshot reconstruction at
  terminal boundaries. The vector environment invalidates wrapper-local audit
  views in this mode and rejects requests for full infos/terminal audit snapshots.
  Inspection consumers use the default audit-enabled path; this is not an
  alternate training transport.
- PPO actions cross the vector boundary only as one contiguous `[lobby, 8, 6]`
  int64 carrier. `LobbyBatchManager::step_array_autoreset` validates and
  decodes it through the native step path, then resets only terminal Engines
  in C++; `LobbyVectorEnv` requires this native manager and exposes no adapter fallback.
- Lobby completion flags and player-done rows are read from the native batch.
  Active-agent updates are vectorized, and anti-loop counters are aggregated
  once in the C++ batch manager rather than dispatched through each wrapper.

## Current rollout boundary

The policy path accepts the aggregate typed input and a lazy indexed carrier
for native context handles. Rollout indexes only the context needed to validate
the aligned next-state identity; other lobby wrappers are never materialized
unless an explicit consumer requests them. The underlying native batch owner
remains pinned by the carrier. Rollout copies policy tensors into its
training-owned buffers. For masks,
the native packed carrier is copied with one contiguous operation per
transition; it is not expanded into twelve named tensors or copied through
twelve separate segment operations. Named mask views are exposed only when a
PPO minibatch requests them. Rollout retains the compact transition action context and identity/hash/
entity-provenance rows. It validates compact next-state decision identities
against semantic player identities; it does not construct or retain a
`NativeDecisionContext` for this hot-path validation. It does not retain either
full `NativePPOInputBatch` object, so decision/next observation and mask
carriers are not pinned for the entire rollout a second time. Terminal result
evidence and post-auto-reset next-state identity remain distinct.

### Production removal boundary

The production Trainer passes the native transition sidecar directly to `RolloutBuffer.add`; it does not expand lobby snapshots into eight Python metadata dictionaries or attach Engine action events by rebuilding player rows. C++ emits only the rollout-only compact ActionContext in the PPO payload, so the Trainer does not perform per-lobby Python compaction. The full ActionContext remains available through explicit transition accessors and is not retained by the policy adapter. The Trainer no longer contains the Python snapshot-expansion, action-trace attachment, mask-hash, mask-flattening, list/dict action-transport, or terminal semantic-projection fallback paths. The native PPO payload remains available when item-action ablation is enabled: only the packed mask carrier is copied and modified, while semantic and identity contexts remain native. Tests exercise mixed terminal/nonterminal auto-reset, the zero-copy nonterminal path, typed `NativePPOInputBatch`, packed mask views, and the compact RolloutBuffer sidecar. The initial reset and all ordinary steps reuse the current typed native PPO batch, including across update boundaries. On aggregate native reset, wrapper identity envelopes are deferred and materialized only when the expanded snapshot metadata API is explicitly requested.

## Checkpoint transport lineage

The checkpoint lineage is version 2 and includes the independently hashed
`tft.native-ppo-input` v2 transport contract. This contract records how
observations, masks and auxiliary native context handles cross the C++/Python
boundary; it does not alter the neural feature schema or policy tensor shapes.

Only lineage-v2 checkpoints with the explicit native transport contract
are accepted. Historical lineage-v1 manifests and checkpoints containing
retired `global_mlp.*` policy weights are rejected; the Trainer does not
infer missing transport metadata or adapt obsolete policy structures.

## Final performance validation

The final profile uses one sequential CPU runner and the same seed/workload for
three revisions: the 573-1 performance baseline, the immediately preceding
589 temporal-history revision, and the completed 590 cutover. It runs 1, 2 and
4 lobbies with PPO updates enabled.

`scripts/profile_training_pipeline.py` records total and mean step time,
player decisions/second, per-boundary p50/p95/p99, process CPU, RSS, glibc
native-heap samples, Python traced memory/live blocks, native PPO carrier
count/bytes, and the exact tensor payload bytes copied into RolloutBuffer.
`scripts/compare_native_ppo_profiles.py` checks workload parity and reports
only the final result against 589 and 573-1, with a 10% wall/step regression
gate. Native heap samples are live allocator measurements, not a count of
every allocation performed internally by the Engine.


## Paired evaluation consumer

The economic paired evaluator uses the same `NativePPOInputBatch` boundary
as training for reset and every step. It groups the eight player rows by policy
once, then gathers the corresponding observation, packed-mask and already
prepared semantic item tensors for deterministic policy inference. It does not
call the Python semantic projector, expand player snapshots or rebuild item
features.

When a lobby terminates, the evaluator reads its terminal placements/ranking
and requests only that lobby's lightweight terminal snapshot through
`get_terminal_lobby_snapshot`. The returned native audit snapshot belongs to
the StepResult; no next-state snapshot, observations, masks or full ActionContext
are materialized. Active lobbies cannot be queried through the terminal
snapshot accessor. This inspection path is cold and does not change the
Trainer's `return_infos=False` hot path.


## Trainer/PPO audit follow-up — 2026-11-30

The post-cutover audit added the following production-path changes without
changing the semantic-state v8, action, reward, or checkpoint contracts:

- LobbyVectorEnv now validates native observation/mask dtypes and, on StepResult,
  exact reward/done shapes, dtypes and contiguity. It exposes the native reward
  and done arrays directly; no dtype-coercion copy is performed at this boundary.
- Trainer flattens reward/done carriers only after checking their native dtype,
  shape and contiguity. The flatten must share memory with the source carrier;
  unexpected copies are rejected instead of silently accepted.
- The C++ batch manager aggregates anti-loop counters as native
  AntiLoopMetrics values across Engines and players, then materializes one
  Python result mapping. It no longer creates and re-aggregates a Python mapping
  for each lobby.
- LobbyVectorEnv returns that already-created aggregate mapping directly,
  without an additional dict copy.
- PackedActionMaskViews memoizes each requested named tensor view in a compact
  indexed cache. Repeated policy access reuses the same view over the one packed
  carrier; no per-player mask mappings or duplicate mask storage are introduced.
- TFTPolicy.encode now computes the semantic encoder's first projection once
  and reuses its hidden result for both fusion and the residual output.
- RolloutBuffer writes GAE returns into its preallocated tensor instead of
  replacing it with a newly allocated sum tensor. Reset continues to reuse the
  same storage.
- Trainer episode-return telemetry now retains only the latest 100 returns and
  uses a monotonic episode counter, rather than growing an unbounded history.
- Periodic and final checkpoint saves share one builder, so the same exact
  lineage, transport, reward and resume contracts are serialized at both save
  boundaries.
- Removed two unused boolean tensors derived from the anvil-state carrier;
  the consumed anvil_pending and two-value anvil_kind_features remain.

### Remaining audit targets

The cutover still has two concrete conversion candidates that are not marked
complete:

1. NativeDecisionBatch::semantic_projection reparses the Python champion
   catalog mapping into a native ordered map for each batch projection. A
   manager-lifetime typed catalog owner could remove this repeated parse, but
   must bind the catalog fingerprint and semantic contract hash to the owner
   before changing the boundary.
2. The semantic binding still materializes compact per-player identity and
   entity-identity Python sidecar rows. They are not full player-state
   reconstructions, and Rollout retains them as provenance, but a typed
   owner-backed sidecar remains a possible next step if it preserves exact
   UUID/revision identity and hash parity.

The checkpoint path is strict: missing or incompatible transport/reward/
semantic/lineage contracts are rejected. No legacy runtime adapter or
unversioned checkpoint fallback is reintroduced.

No benchmark was run as part of this audit follow-up. End-to-end profiling
remains reserved for the final #590 validation after code, tests and CI are
complete.
