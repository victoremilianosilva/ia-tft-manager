# Native PPO input batch

## Contract

The policy boundary consumes `tft.native-ppo-input` v1 from
`NativeDecisionBatch::ppo_input(catalog_map, contract_hash)`. The batch is
produced from the same pinned Engine revision as the observation and packed
action masks. It is not a second observation projection and it does not infer
game facts in Python.

The payload contains:

- contiguous `observations[L, 8, obs_dim]` and `action_masks[L, 8, 1280]`;
- semantic-state v8 projection, including numeric features, champion/trait
  IDs, stable row identities, physical entity identities and projection hashes;
- one ActionContext and NativeDecisionContext per lobby;
- one NativeSpatialContext handle per player;
- for step batches, reward components, player dones and lobby-done flags.

## Producer-to-consumer matrix

| Field | Native producer | Contract | Python buffer | Consumer |
|---|---|---|---|---|
| Observations | `NativeDecisionBatch` | `tft.native-ppo-input` v1 | CPU tensor view | `TFTPolicy.encode` |
| Packed masks | `NativeDecisionBatch` | `tft.action-masks.packed` v1 | One packed Rollout carrier; named minibatch views | Actor heads and Critic mask encoder |
| Numeric semantic features | `SemanticProjectionV8` | `tft.ppo.semantic-native-state` v8 | CPU tensor view | Semantic/global encoders |
| Champion IDs | `SemanticProjectionV8` | Semantic v8 | CPU int64 tensor view | Champion embedding |
| Trait IDs | `SemanticProjectionV8` | Semantic v8 | CPU int64 tensor view | Trait embedding |
| Entity identity and projection hashes | `SemanticProjectionV8` | Semantic v8 provenance | Compact identity sidecar | Rollout validation and audit |
| ActionContext and action events | `NativeDecisionBatch::action_context` | ActionContext v1 / ActionOutcomeEvent v1 | Pinned native context | Action provenance and audit |
| Strategic/economic/temporal context | `NativeDecisionContext` | `tft.native-state-snapshot` + `tft.engine.temporal-history` | Pinned native context | Auxiliary context and audit |
| Positional relationships | `NativeSpatialContext` | `tft.native-spatial-context` v1 | Pinned per-player handles | Spatial consumers and audit |
| Reward components and dones | `NativeDecisionBatch` / `StepResult` | Native step result | Contiguous arrays, then rollout tensors | Reward audit and GAE |

## Ownership and conversion rules

- Native arrays remain pinned by their owning `NativeDecisionBatch` or
  snapshot/context handles.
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
- Terminal auto-reset is a revision boundary. The terminal StepResult and the
  newly reset observation are projected separately; the old batch is never
  reused for the new episode's masks or features.
- PPO actions cross the vector boundary only as one contiguous `[lobby, 8, 6]`
  int64 carrier. `LobbyBatchManager::step_array` validates and decodes it in
  C++; the Trainer rejects adapters that do not expose this native batch transport.
- Lobby completion flags and player-done rows are read from the native batch.
  Active-agent updates are vectorized, and anti-loop counters are aggregated
  once in the C++ batch manager rather than dispatched through each wrapper.

## Current rollout boundary

The policy path accepts the aggregate typed input and native context handles.
Rollout copies policy tensors into its training-owned buffers. For masks,
the native packed carrier is copied with one contiguous operation per
transition; it is not expanded into twelve named tensors or copied through
twelve separate segment operations. Named mask views are exposed only when a
PPO minibatch requests them. Rollout retains only compact
identity/hash/entity-provenance rows plus one action-context and next-snapshot
owner per lobby. It does not retain either full
`NativePPOInputBatch` object, so decision/next observation and mask carriers are
not pinned for the entire rollout a second time. Terminal result evidence and
post-auto-reset next-snapshot evidence remain distinct.

### Production removal boundary

The production Trainer passes the native transition sidecar directly to `RolloutBuffer.add`; it does not expand lobby snapshots into eight Python metadata dictionaries or attach Engine action events by rebuilding player rows. C++ emits the rollout-only compact ActionContext alongside the full policy context, so the Trainer does not perform per-lobby Python compaction. The Trainer no longer contains the Python snapshot-expansion, action-trace attachment, mask-hash, mask-flattening, or list/dict action-transport adapters. Tests exercise the native producer, typed `NativePPOInputBatch`, packed mask views, and compact RolloutBuffer sidecar instead of invoking those removed helpers. The only projection fallback retained is the terminal auto-reset boundary: it requests the new snapshot's semantic projection from the native Engine and fails closed if that projection is unavailable; it never rebuilds semantic state from Python player dictionaries. The initial reset and all ordinary steps reuse the current typed native PPO batch, including across update boundaries. On aggregate native reset, wrapper identity envelopes are deferred and materialized only when the compatibility snapshot API is explicitly requested.

## Checkpoint transport lineage

The checkpoint lineage is version 2 and includes the independently hashed
`tft.native-ppo-input` v1 transport contract. This contract records how
observations, masks and auxiliary native context handles cross the C++/Python
boundary; it does not alter the neural feature schema or policy tensor shapes.

Historical lineage-v1 checkpoints are accepted only through an explicit
transport-only migration: their own manifest digest must validate, all prior
action-mask, critic-mask, semantic-state and reward contracts must match
exactly, and the policy signature must match (apart from the already retired
`global_mlp.*` weights). A missing transport contract is rejected for
lineage-v2 checkpoints. The next checkpoint save writes lineage v2 and the
explicit native transport contract.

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
