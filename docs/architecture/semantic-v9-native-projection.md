# Native semantic projection v9

## Contract

The production decision path consumes `tft.ppo.semantic-native-state.v9` from C++. The semantic projector reads only the player, strategy, unit and item facts required by v8; it does not serialize audit events, combat logs, shared-pool diagnostics or anti-loop history into the policy carrier.

The native batch keeps two distinct ownership paths:

- **Hot PPO projection:** contiguous numeric/ID carriers, semantic hashes, compact per-player identity rows, and a per-lobby `NativeDecisionIdentityBatch`. Item blocks are views whose NumPy base is the numeric carrier itself. None of these objects owns or pins `NativeDecisionBatch` or an `AuditSnapshot`.
- **Cold audit context:** the complete immutable `NativeAuditSnapshotHandle`, exposed only through explicit inspection APIs such as `native_context()`, `lobby_result()` and `action_context()`. It retains all public fields, event history, provenance and diagnostics.

Full audit capture is now explicit at the decision boundary. Direct `TFTEngine::reset/step`, standalone wrappers and Viewer retain the compatible default `capture_audit_snapshot=true`. The Trainer configures `LobbyVectorEnv(capture_audit_snapshot=False)`; its batch manager passes that choice through reset, step and terminal auto-reset, so PPO never allocates or pins a full `AuditSnapshot`. The semantic carrier and compact transition facts are still published from the same exact decision boundary. No public audit field or contract is removed: callers that request audit capture receive the complete v8 snapshot unchanged.

Within an immutable `NativeDecisionBatch`, the v9 projection is memoized by the pair of semantic contract hash and validated champion-catalog fingerprint. The fingerprint is part of the key because two catalog mappings can share a contract version while assigning different champion IDs. Repeated `semantic_projection()` and `ppo_input()` requests for the same batch/catalog reuse the same read-only numeric carrier, ID arrays, hashes and identity sidecars. A change to either key component triggers a fresh projection. This cache is batch-scoped (not process-global), so its lifetime is bounded by the batch and it cannot leak state across decisions.

The v9 numeric carrier is contiguous `float32` with shape `[lobby_count, 8, 7960]`. Its layout remains:

- 72 global features;
- 42 entity slots × 45 features (28 board, 9 bench, 5 shop);
- 5,998 item/anvil features.

The two new global features are `composition_target_level_available` and
`composition_target_level / 10`. They are nonzero only when a selected
composition target-level plan is attached to the active composition and its
same-snapshot evidence is complete. A stale plan remains visible in audit
provenance but is masked from PPO. The semantic identity hash also binds the
plan version, composition identity, selection round, previous target level,
revision rationale, evidence-current flag, evidence availability mask, and
factual evidence values. A selected but stale plan remains auditable while both
PPO features are zero until same-snapshot evidence is complete. Evaluator recommendations and
economic-controller posture labels are not part of this feature.

Champion IDs are transported separately as contiguous `int64` with shape `[lobby_count, 8, 42]`. Trait IDs are transported separately as contiguous `int64` with shape `[lobby_count, 8, 42, 10]`; the normalized trait values remain in the v9 numeric carrier for checkpoint and feature-layout compatibility.

## Strategic refresh boundary and freshness

The strategic refresh is published for the **next decision boundary**, not for
the combat round that has just resolved. In the lobby step lifecycle, reward
and economy resolution complete first; the engine then advances the public
round and stage (when at least two players remain), resets round-local
AntiLoop state, and only then refreshes the native strategic owners and
Composition Intelligence. On terminal rounds, the public round does not
advance, so the same refresh is bound to the final observed round/stage.

This ordering is part of the freshness contract:

- `StrategicSharedContext.round/stage` must describe the same public state as
  the next native observation.
- `CompositionTargetLevelEvidence.round/stage` must match the observation
  boundary before `evidence_current` can be true.
- The selected target-level plan remains separately versioned and attached to
  its active-composition identity. Missing evidence keeps the plan auditable
  but masks both PPO target-level features; no prior-round values are promoted
  to current evidence.
- The immutable semantic carrier is captured from the engine's post-refresh
  state. The native projection validates freshness against its round/stage,
  current level, gold, HP and board-strength facts; the binding transports that
  same carrier, and the PPO encoder consumes only the two gated target-level
  features.

Previously the refresh ran before `round` and `stage` advanced. It therefore
attached the completed round's planner/controller stage and target-level
evidence to the next observation. The fix moves only the refresh boundary;
it does not add fields, change feature layout, change target-level heuristics,
or run diagnostic work in the training hot path. The native target-level
planner remains a small existing strategic calculation, and Viewer/audit
instrumentation remains opt-in.

Offline decision-trace reports now group target-level availability by both status
and recorded reason (for example, a missing evidence field versus an
unavailable carry/source). The Planner/Controller delivery audit also emits a
specific `stage:mismatch:adjacent_stage_boundary_lag` count when the decoded
semantic stage differs from its recorded reference by exactly one stage.
This category identifies an adjacent boundary mismatch; it is a diagnostic
classification, not by itself proof of causality. It lets later audits compare
the producer's round/stage, the snapshot boundary, and the exact reference
source without treating every stage mismatch as the same failure.
For the historical session `match-20261222-201326-6b106837`, the baseline
counts were 346 valid target-level deliveries, 251 stale target-level
contexts, 88 unavailable contexts, and 36 stage-value mismatches among 677
matched planner/controller decisions. These are the reproducible pre-fix
counts from the committed audit artifacts, not post-fix measurements. The
code-level root cause for the round/stage lag is the pre-advance refresh
ordering. Unavailable plans can also be legitimate when active-composition or
required target-unit/carry evidence is absent; those are not filled with
defaults. The representative planner/projection fixtures now cover a
stage transition, missing stage evidence, and rejection of target evidence
from a prior round or stage.

## PPO economic decision context

The native v9 carrier continues to provide factual gold, gold-before-interest and
interest-if-resolved-now values. The action policy derives an additional
`gold_above_interest_cap` input from the authoritative gold feature:
`max(gold - 50, 0)`, normalized on the same 200-gold scale. This is a
policy-side derived feature, so it does not alter the native carrier shape or
the semantic-state v9 transport contract.

This value describes excess above the interest cap; it is **not** a mandatory
spending amount or desired ending balance. PPO must evaluate it together with
the active economic strategy, composition, target level, shop, board strength,
HP, stage and other opportunity evidence. Retaining more than 50 may be
strategically justified, and spending below 50 may be justified when the
investment benefit exceeds the lost interest.

Existing v9 checkpoints are warm-start compatible: the new encoder input
column is initialized neutrally while all prior semantic encoder weights and
Adam moments retain their positions. v8 migrations also preserve the previous
global/entity/item and categorical-intent columns, leaving the new derived
column neutral.

## Item views and ownership

The native binding exposes six named item feature blocks as read-only NumPy views into the numeric carrier:

| Block | Shape per player |
| --- | --- |
| `components` | `[10]` |
| `inventory` | `[9, 17]` |
| `recipes` | `[100, 17]` |
| `inventory_target_fit` | `[9, 37]` |
| `recipe_target_fit` | `[100, 37]` |
| `anvil_options` | `[9, 11]` |

The `anvil_state` view has shape `[3]` per player. Every block shares the numeric carrier allocation and retains it through its NumPy base owner. Because lobby/player rows are separated by the full 7960-feature row stride, these views are intentionally strided and are not globally C-contiguous. Their inner feature dimensions retain their canonical row-major strides. The Trainer validates dtype, shape, read-only status, exact strides and shared memory before flattening lobby/player dimensions; flattening must not introduce a copy.

The carrier is materialized once as `float32` for the Torch-facing contract. This does not claim that CPU→device transfer is zero-copy. Item-block views retain only this numeric allocation as their base; they do not retain the native batch or its cold audit snapshots.

## Identity and hashes

The producer returns:
- per-player decision identity (engine instance, episode, snapshot sequence, player decision sequence, player and round);
- one compact per-lobby decision identity (engine instance, episode, snapshot sequence and player count) for Rollout correlation;
- physical entity identity (42 occupancy flags, UUIDs and five shop-offer revisions);
- item-state identity and item catalog fingerprint;
- strategic-owner provenance, including target-level plan evidence;
- semantic SHA-256 hashes.

The full audit context is not part of `tft.native-ppo-input` v2. That payload carries `decision_identities`, not `decision_contexts`; the full snapshot remains accessible through the cold native batch API. Rollout validates compact identity against semantic player identity and does not retain a full next-state snapshot.

Canonical JSON uses sorted object keys, compact separators and UTF-8 strings without ASCII escaping, matching the Python reference. Shared Python/C++ fixtures cover Unicode, empty arrays, null optionals, integer limits and float formatting. The snapshot parity test compares full numeric rows, champion IDs, trait IDs, semantic hashes and identities.

## Field-to-consumer matrix

| Field family | Native producer | Hot PPO / Rollout consumer | Cold audit / diagnostic consumer |
| --- | --- | --- | --- |
| Engine/episode/snapshot/player sequences | TFTEngine decision boundary | Semantic identity rows; compact per-lobby decision identity | Full snapshot envelope and provenance |
| HP, economy, placement, round/stage and board metrics | Native player facts | v9 numeric projection | Viewer and audit snapshot |
| Board, bench, shop, unit UUIDs, traits and champion IDs | Native unit/player facts | v8 entity projection, IDs and entity identity | Full player snapshot and diagnostics |
| Strategy ownership, priorities, lineup and opportunity costs | Strategic owner snapshot | v8 features, semantic hash and provenance | Full strategic audit record |
| Item inventory, components, recipes, target fit and anvil | Native item engine/player facts | v8 item features, item identity and catalog fingerprint | Full item ownership/audit record |
| Action traces, outcomes and temporal events | Native StepResult event producers | Compact rollout action sidecar for transition validation | Full ActionContext and event diagnostics |
| Combat damage/attack/death, economy resolution and PvP credit events | Engine/combat event ledgers | Not copied into semantic policy features | Full AuditSnapshot and audit consumers |
| Shared champion pool and anti-loop history | Pool and AntiLoop owners | Not copied into semantic policy features | Full AuditSnapshot / NativeDecisionContext |

Static catalog fingerprints and trait IDs are cached by immutable catalog identity. The per-projection ItemFitCache token validates each unit profile once per projection generation; a later generation revalidates the profile before reusing cached fits.

## Production and reference paths

The Trainer requires native projection whenever the vector environment advertises native support. If the native producer is unavailable or returns an invalid carrier, production fails closed; it does not fall back to `project_native_player_state` or `build_semantic_batch`.

The Python projector remains only as a test oracle/reference implementation. It is not a runtime compatibility path and is not part of the production native hot path. Python still performs lightweight boundary validation and rollout metadata bookkeeping; loops over native players and entity slots remain in C++ and are not described as eliminated globally.

## Compatibility

The contract remains v8. Numeric feature order, normalization, champion IDs, normalized trait slots, item-state identity and semantic hash inputs are preserved. Checkpoint compatibility and the existing explicit warm-start migrations remain unchanged.

## Hot-path copy and loop audit

- `project_semantic_batch` receives native NumPy arrays and uses `np.asarray` with the already-canonical dtype. This is a view/reference operation for these buffers, not a dtype conversion or feature reconstruction.
- Reshaping the contiguous numeric, champion-ID and trait-ID carriers preserves their backing allocations. The item block adapter checks exact strides and shared memory; flattening is accepted only when it remains a view.
- The native item blocks are validated as views but are not separately copied to Torch. The Policy derives item slices from the semantic numeric tensor, so there is one CPU carrier rather than one transfer per item block.
- `torch.as_tensor(..., device=...)` reuses the CPU allocation when the requested device is CPU and dtype already matches. When training on an accelerator, the CPU→device transfer is an intentional device transfer, not a zero-copy operation.
- Python iteration remains for per-player identity/metadata envelopes and Rollout ownership/validation. It does not traverse board/bench/shop slots or reconstruct item/global/entity feature values. The native C++ producer owns those loops.
- Rollout storage intentionally copies each transition into its time-indexed owned tensors. Minibatch indexing then gathers the selected training rows. Those are temporal-storage and optimization-boundary copies, not duplicate semantic projection buffers.
- The Python semantic projector and its scalar/list construction remain reference-oracle code for tests and compatibility fixtures; native production environments fail closed rather than entering that fallback.


## Issue #604 — audit boundary and implementation sequence

`ResetResult` and `StepResult` publish an immutable semantic carrier at every decision boundary and hold the full audit snapshot through a separate `shared_ptr<const AuditSnapshot>` only when capture is requested. The semantic producer reads directly from `Impl` / `PlayerEnv`; it does not adapt a completed `AuditSnapshot`. `NativeDecisionBatch` retains the semantic carrier independently and consumes it for v9 projection. Direct Engine/Viewer APIs keep the audit-enabled default, while the Trainer explicitly disables audit capture across reset, step and terminal auto-reset. This removes the full audit construction and its inline storage from the PPO hot path without reducing the public audit contract. The parity tests compare Engine-produced reset/step carriers against the full audit projection for all eight players when capture is enabled, including hashes, item identity, numeric values and entity identity; separate tests assert that semantic-only captures preserve exact identity while omitting the audit owner.

**Stage 3 result in #604:** the PPO path no longer materializes full audit snapshots or inspection-only player/event mappings. The full snapshot is allocated only for callers that opt into audit capture; its v7 fields, temporal history, provenance, pool diagnostics and ownership remain unchanged. The native batch keeps compact identity and rollout event sidecars available in semantic-only mode. There is no deferred callback that reads a mutated Engine later, and no mid-match Engine serialization/resume mechanism.

### Consumer classification

| Data group | Semantic v8 / PPO | Viewer, audit, or explicit inspection | Required treatment |
| --- | --- | --- | --- |
| Engine/episode/decision identity, player decision sequence, round/stage | Yes | Yes | Capture in both contracts at the same decision boundary; preserve exact values. |
| Player economy, placement/opponent, board diagnostics and move ages | Yes | Yes | Capture only the v8 fields in the policy carrier; retain the complete player snapshot for inspection. |
| Board, bench, shop identities and shop offer revisions | Yes | Yes | Preserve slot order, UUIDs, champion IDs, traits and revisions exactly. |
| Strategic owner contract, composition/direction/pivot, planner rows and provenance | Yes | Yes | Preserve contract id/version, producer, namespace, sequence binding and all hash inputs. |
| Item inventory, equipped items, catalog IDs, anvil and precomputed feature blocks | Yes | Yes | Keep the exact v8 feature layout and item-state identity. Share immutable catalog-derived values only with an explicit catalog-version owner. |
| Anti-loop histories and visit/move evidence | No | Yes | Keep exclusively in the full audit snapshot. |
| Temporal history and causal anchors | No | Yes | Keep exclusively in the full audit snapshot. |
| Combat damage/attack/death and economy/PvP resolution events | No | Yes | Keep exclusively in the full audit snapshot. |
| Shared champion pool and catalog diagnostics | No | Yes | Keep exclusively in the full audit snapshot unless a separately specified policy consumer is found. |

### Required production sequence

1. Extract the v8 field production into a shared, typed per-player builder whose destination is a semantic row. The builder must read the live Engine state and must not call `get_audit_snapshot()` or construct an `AuditPlayerSnapshot` as an intermediate.
2. Invoke that builder once at the exact reset/step observation boundary and publish an immutable `SemanticProjectionCarrier`. Capture the full audit snapshot at that same boundary only when requested; both products must carry the same Engine/episode/decision identity.
3. Retain the full `AuditSnapshot` unchanged for Viewer, audit, terminal inspection and public context APIs. Direct Engine/Viewer defaults remain audit-enabled.
4. Change `NativeDecisionBatch` to own the immutable semantic carrier independently and route PPO projection through it. Omit audit handles entirely when the batch opts out; preserve owner-backed handles on the cold inspection path when enabled.
5. Replace test-only carrier adapters with Engine-produced carrier tests. Compare v8 hash, item catalog hash, item-state identity, numeric values, champion/trait IDs, unit identities and revisions for ordinary, empty and boundary states.
6. Add lifetime/owner tests for carrier-backed views and run all four required workflows. Benchmark remains out of scope and is reserved for the final performance issue; close #604 only after all four workflows are green.

A conversion from `AuditSnapshot` to `SemanticProjectionCarrier` at the binding boundary is explicitly not an acceptable implementation: it preserves the full snapshot allocation and merely moves the copy.
