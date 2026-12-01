# Native semantic projection v8

## Contract

The production decision path consumes `tft.ppo.semantic-native-state.v8` from C++. The semantic projector reads only the player, strategy, unit and item facts required by v8; it does not serialize audit events, combat logs, shared-pool diagnostics or anti-loop history into the policy carrier.

The native batch keeps two distinct ownership paths:

- **Hot PPO projection:** contiguous numeric/ID carriers, semantic hashes, compact per-player identity rows, and a per-lobby `NativeDecisionIdentityBatch`. Item blocks are views whose NumPy base is the numeric carrier itself. None of these objects owns or pins `NativeDecisionBatch` or an `AuditSnapshot`.
- **Cold audit context:** the complete immutable `NativeAuditSnapshotHandle`, exposed only through explicit inspection APIs such as `native_context()`, `lobby_result()` and `action_context()`. It retains all public fields, event history, provenance and diagnostics.

The Engine still captures the full `AuditSnapshot` at its observation boundary to preserve the existing `ResetResult`/`StepResult` and public audit contracts. The separation prevents PPO tensors and Rollout from extending that full snapshot's lifetime; it does not claim that the Engine stopped producing the public snapshot.

Within an immutable `NativeDecisionBatch`, the v8 projection is memoized by the pair of semantic contract hash and validated champion-catalog fingerprint. The fingerprint is part of the key because two catalog mappings can share a contract version while assigning different champion IDs. Repeated `semantic_projection()` and `ppo_input()` requests for the same batch/catalog reuse the same read-only numeric carrier, ID arrays, hashes and identity sidecars. A change to either key component triggers a fresh projection. This cache is batch-scoped (not process-global), so its lifetime is bounded by the batch and it cannot leak state across decisions.

The v8 numeric carrier is contiguous `float32` with shape `[lobby_count, 8, 7958]`. Its layout remains:

- 70 global features;
- 42 entity slots × 45 features (28 board, 9 bench, 5 shop);
- 5,998 item/anvil features.

Champion IDs are transported separately as contiguous `int64` with shape `[lobby_count, 8, 42]`. Trait IDs are transported separately as contiguous `int64` with shape `[lobby_count, 8, 42, 10]`; the normalized trait values remain in the v8 numeric carrier for checkpoint and feature-layout compatibility.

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

The `anvil_state` view has shape `[3]` per player. Every block shares the numeric carrier allocation and retains it through its NumPy base owner. Because lobby/player rows are separated by the full 7958-feature row stride, these views are intentionally strided and are not globally C-contiguous. Their inner feature dimensions retain their canonical row-major strides. The Trainer validates dtype, shape, read-only status, exact strides and shared memory before flattening lobby/player dimensions; flattening must not introduce a copy.

The carrier is materialized once as `float32` for the Torch-facing contract. This does not claim that CPU→device transfer is zero-copy. Item-block views retain only this numeric allocation as their base; they do not retain the native batch or its cold audit snapshots.

## Identity and hashes

The producer returns:
- per-player decision identity (engine instance, episode, snapshot sequence, player decision sequence, player and round);
- one compact per-lobby decision identity (engine instance, episode, snapshot sequence and player count) for Rollout correlation;
- physical entity identity (42 occupancy flags, UUIDs and five shop-offer revisions);
- item-state identity and item catalog fingerprint;
- strategic-owner provenance;
- semantic SHA-256 hashes.

The full audit context is not part of `tft.native-ppo-input` v2. That payload carries `decision_identities`, not `decision_contexts`; the full snapshot remains accessible through the cold native batch API. Rollout validates compact identity against semantic player identity and does not retain a full next-state snapshot.

Canonical JSON uses sorted object keys, compact separators and UTF-8 strings without ASCII escaping, matching the Python reference. Shared Python/C++ fixtures cover Unicode, empty arrays, null optionals, integer limits and float formatting. The snapshot parity test compares full numeric rows, champion IDs, trait IDs, semantic hashes and identities.

## Field-to-consumer matrix

| Field family | Native producer | Hot PPO / Rollout consumer | Cold audit / diagnostic consumer |
| --- | --- | --- | --- |
| Engine/episode/snapshot/player sequences | TFTEngine decision boundary | Semantic identity rows; compact per-lobby decision identity | Full snapshot envelope and provenance |
| HP, economy, placement, round/stage and board metrics | Native player facts | v8 numeric projection | Viewer and audit snapshot |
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

`ResetResult` and `StepResult` now publish two immutable products from the same decision boundary. `TFTEngine::get_audit_snapshot(SemanticProjectionCarrier*)` fills the policy carrier directly from `Impl` / `PlayerEnv` facts while it fills the full audit record; it does not adapt a completed `AuditSnapshot` into a carrier. `NativeDecisionBatch` retains a separate `shared_ptr<const SemanticProjectionCarrier>` and `semantic_projection()` consumes that handle. The complete `AuditSnapshot` remains available on the cold inspection path. The parity test now compares Engine-produced reset and step carriers against the audit projection for all eight players, including hashes, item identity, numeric values and entity identity.

**Remaining cost in #604:** reset/step still construct the complete `AuditSnapshot` at publication. This change removes the PPO dependency on that snapshot but does not yet eliminate its eager allocation. The next implementation slice must make full audit capture lazy/explicit without weakening the immutable inspection contract or losing the exact decision-boundary data.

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
2. Invoke that builder once at the exact reset/step observation boundary and publish an immutable `SemanticProjectionCarrier` alongside the full audit snapshot. Both objects must carry the same Engine/episode/decision identity.
3. Retain the full `AuditSnapshot` unchanged for Viewer, audit, terminal inspection and public context APIs.
4. Change `NativeDecisionBatch` to own the immutable semantic carrier independently and route only PPO semantic projection through it. Keep audit handles on the cold inspection path.
5. Replace test-only carrier adapters with Engine-produced carrier tests. Compare v8 hash, item catalog hash, item-state identity, numeric values, champion/trait IDs, unit identities and revisions for ordinary, empty and boundary states.
6. Add lifetime/owner tests for carrier-backed views and run all four required workflows. Do not benchmark or close #604 in this sequence.

A conversion from `AuditSnapshot` to `SemanticProjectionCarrier` at the binding boundary is explicitly not an acceptable implementation: it preserves the full snapshot allocation and merely moves the copy.
