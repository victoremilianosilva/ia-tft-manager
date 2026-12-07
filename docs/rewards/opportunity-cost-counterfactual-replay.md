# Opportunity-cost counterfactual replay

Status: design contract; native restore/replay is not implemented yet.
Reward activation remains disabled until every gate below is executable and tested.

## Why the current audit snapshot is not a replay snapshot

`TFTEngine::get_audit_snapshot()` is a read-only projection. It contains useful
decision facts (board, bench, shop, economy, unit identity, masks and decision
sequences), but it does not own enough mutable state to restore an Engine and
execute a competing action in isolation.

The Engine currently owns additional mutable state that changes future outcomes:

- lobby state: round/stage, player decision sequences, temporal event sequence,
  matchup history, matchmaking RNG and winner/ranking state;
- shared resources: champion pool and its availability, catalog identity and
  unit factory state;
- per-player state: shop offers and shop RNG/revisions, board and bench unit
  instances, economy/streak state, item engine and PvE component pool;
- decision state: action masks/generation, move preflight, anti-loop history,
  movement sequence and board-move ages;
- reward/strategic state: reward potentials and pending coherence evidence,
  strategic runtimes/commitments/sequences, pending combat prediction evidence,
  board-evaluation caches and composition outcome baselines;
- combat state and any RNG/state owned by the combat simulator.

Copying only `AuditSnapshot` and replaying an action would silently omit some
of these inputs. Such a run would not be a valid same-state counterfactual.

## Required native contract

The implementation must add a versioned, owning `CounterfactualEngineSnapshot`
with the following properties:

1. Capture is performed by `TFTEngine` at a published decision boundary,
   under the same synchronization boundary as observations and action masks.
2. The snapshot records engine instance, episode, global snapshot sequence,
   player decision sequences, round/stage, catalog fingerprints and contract
   versions.
3. It owns every mutable field listed above, including serialized RNG states.
   Immutable catalogs may be referenced only by verified content fingerprint.
4. Restore validates all identities/fingerprints before mutating the target
   Engine. A mismatch rejects the restore; it must never partially restore.
5. Restoring the same snapshot twice and applying the same legal action must
   produce identical normalized action, state fingerprint, rewards, emitted
   factual events and next decision masks.
6. Counterfactual branches are isolated. Running branch B cannot mutate the
   original Engine or branch A.
7. The alternatives are enumerated from native action masks and factual shop,
   board, bench, item and economy state. Evaluator recommendations/scores are
   forbidden inputs.
8. Each branch records its source snapshot fingerprint, action, legality proof,
   resulting state fingerprint, horizon and expiry. Missing evidence is
   unavailable, never a zero-valued opportunity.

## Experiment protocol

For each source decision snapshot:

- preserve the actually selected legal action as the observed branch;
- enumerate only legal competing actions supported by the snapshot;
- restore an independent Engine clone from the exact same snapshot for each
  alternative;
- execute one action per branch, then follow a fixed continuation policy and
  identical exogenous RNG streams for the declared horizon;
- compare factual deltas for gold/interest, copy progression/upgrades,
  immediate native board quality and future legal-action flexibility;
- retain raw component deltas and provenance; do not collapse them into a
  reward coefficient during data collection.

The experiment must use immutable manifests with code/catalog/config hashes,
seed, snapshot identities, branch actions, horizon, and train/validation/test
episode assignments. Episode identities must be disjoint across splits.

## No-double-counting boundary

- Economic reward owns realized gold/interest and its existing actionable shop
  opportunity component.
- Board-quality reward owns realized native board-strength improvement.
- Opportunity cost may contribute only a separately evidenced residual:
  foregone progression, upgrade potential, or future flexibility not already
  represented by those two components.
- Each raw evidence item must have one owner. The attribution report must fail
  if the same evidence identifier is credited to more than one reward component.

## Acceptance gates

- [ ] Full snapshot capture/restore includes all mutable Engine and RNG state.
- [ ] Restore is atomic and rejects incompatible catalog/contract versions.
- [ ] Deterministic replay test passes across repeated restores.
- [ ] Branch isolation test proves no cross-branch mutation.
- [ ] Alternative enumeration is based only on native legality and snapshot facts.
- [ ] Replay outputs contain identity, provenance, horizon and expiry.
- [ ] Economic/board/opportunity attribution is disjoint and tested.
- [ ] A/B/C training comparison (baseline, opportunity, opportunity ablations)
      uses reproducible seeds and disjoint episode splits.
- [ ] Calibration and statistical review approve coefficients before activation.
- [ ] Approved signal reaches PPO through the existing RewardManager and
      StepResult → Trainer → RolloutBuffer → GAE/returns → PPO path.

Until all gates pass, the opportunity component must remain neutral and
audit-only. This document does not authorize reward activation.

## Performance-oriented decision path (implemented foundation)

The PPO decision path now pins the already-published semantic projection and
legal action masks in the existing immutable `NativeDecisionState` owner.
`NativeOpportunityContext` is a zero-copy per-player view over that owner.

This deliberately avoids:

- cloning `TFTEngine` per alternative or per PPO action;
- copying the champion catalog or shared pool into each decision;
- capturing `AuditSnapshot` when the PPO caller has audit capture disabled;
- copying board, bench, shop and economy facts into another opportunity-only
  object—the view references the existing semantic projection;
- retaining temporal/combat audit histories for a one-decision consumer.

The only added per-publication payload is the fixed-size action-mask array
(8 players, approximately 10 KiB before alignment), copied once alongside the
already-existing immutable decision owner. Per-player consumers then read
state and masks by const reference while pinning the shared owner.

This is a compact **decision-evidence view**, not a restorable simulation.
It supports legal-alternative enumeration from the exact published state but
does not claim that a one-step projection reproduces future combat, RNG, shop
draws or later rounds. Full deterministic multi-step counterfactual replay
remains a separate offline/experimental capability and must not run on the
normal PPO hot path.


## Native factual alternative enumeration (Part A)

`NativeOpportunityEnumerator` consumes `NativeOpportunityContext` and emits
concrete action tuples only when the exact decision's type mask and conditional
mask agree with occupied same-snapshot facts:

- BUY: enabled BUY type, enabled shop slot, occupied offer, positive cost and
  sufficient observed gold. The offer's direct gold cost and exact one-step lost interest (via
  `EconomyEngine::get_interest`) are retained.
- REROLL and BUY_XP: emitted only when their native action-type masks are enabled
  and observed gold covers the engine-defined price; direct gold and lost
  interest are computed from the same observed gold balance.
- SELL: enabled SELL type, enabled bench-source mask, occupied bench unit and
  non-empty unit UUID.
- MOVE_BENCH: enabled type plus the exact enabled
  [bench-source, board-target] matrix cell and identified source unit.
- MOVE_BOARD: enabled type plus the exact enabled
  [board-source, board-target] matrix cell and identified source unit.

Fallback categorical mask entries are not treated as actions: each conditional
candidate also requires its source offer/unit facts. PASS is deliberately not
emitted as a forgone alternative; it is the neutral baseline. Item actions are
not emitted by this first enumerator because their conditional target/recipe
contracts require a separate fully typed action payload and must not be guessed.

Each candidate carries engine/episode/player-decision identity, round/stage,
source contract and a validity boundary equal to the originating player
decision sequence. It expires as soon as the player advances to another
decision; no candidate is carried across a reroll, shop refresh, round or
subsequent action.

Enumeration is on-demand and read-only. It scans fixed-size native masks and
the already-published semantic projection, allocates only the returned
candidate list, and performs no catalog lookup, evaluator call, Engine clone,
RNG operation or state mutation. This establishes factual availability, not
alternative value: candidates intentionally contain no invented board,
upgrade, survival or future-flexibility score. Those values remain unavailable
until an independently validated causal measurement exists.

## Offline execution boundary (implemented foundation)

The build now exposes an explicit `TFT_BUILD_COUNTERFACTUAL_TOOLS` option,
defaulting to `OFF`. The opt-in `cpp/counterfactual` subdirectory builds
`tft_counterfactual_contract` as a separate static library. The normal
`tft_engine` target does not link this library, and the option does not change
the PPO runtime or its per-decision work.

The first offline-only contract is `ExperimentManifest`. It records the
source revision, catalog/configuration fingerprints, seed, declared decision
horizon, source snapshot fingerprints and episode-level dataset assignments.
Its validator rejects missing provenance, duplicate source snapshots and an
episode assigned to multiple dataset splits. The manifest is metadata only:
it is explicitly not a restorable Engine snapshot and does not claim replay
capability or statistical approval.

The manifest contract test runs in regular CI. The optional static library is
built only with:

```sh
cmake -S cpp -B build/counterfactual -DTFT_BUILD_COUNTERFACTUAL_TOOLS=ON
cmake --build build/counterfactual --target tft_counterfactual_contract
```

This is the architectural seam for A1/A2 and the later offline runner. Snapshot
capture, restore, branch execution and replay remain unimplemented until their
complete mutable-state and RNG coverage can be demonstrated. No target is
added to the training loop, and no reward is activated by this change.

## A1 — RNG serialization primitive

Added a generic `mt19937_64`-compatible state codec for offline snapshot
components. Restore parses into a temporary engine and commits only after the
entire serialized state is valid, so malformed input cannot partially advance
or corrupt a live random stream. Regression coverage compares 128 subsequent
draws after restoration and verifies invalid/trailing input leaves the
destination stream unchanged.

This is a necessary primitive, not a claim that A1 is complete. The current
Engine owns additional mutable state in the matchmaking stream, each player's
shop and unit factory, shared champion-pool availability, player state,
anti-loop history, item/PvE state, strategic runtimes, temporal ledgers and
other transition data. Those owners still need explicit snapshot/restore
contracts and an end-to-end coverage inventory before a full Engine snapshot
can be published. No training target calls this codec.

## A1 — component snapshots: shared pool, shop and UUID factory

The native component owners now expose versioned, owning in-memory snapshots:

- `UnitPool::Snapshot`: captures the current count for every champion ID in stable sorted order. Validation requires exact catalog-key coverage, unique IDs and counts within the immutable initial-stock bounds. Restore builds a replacement map before swapping it into the live pool.
- `ShopEngine::Snapshot`: captures the complete `std::mt19937_64` stream, all five optional offers (including physical unit identity/items), offer revisions, lock state and pending deterministic test fixture. Restore validates the version, offer identities/stars and duplicate UUIDs before replacing state.
- `UnitInstanceFactory::Snapshot`: captures its RNG stream and full issued-UUID ledger. Restore validates the ledger and prepares its replacement before committing.

Regression tests now restore the three owners together at a branch point, rerun the same shop roll and compare the resulting offer UUIDs. Additional tests reject invalid pool/shop/factory snapshots and verify that factory restore reproduces the next UUID.

These snapshots are component-level in-memory contracts, not yet a serialized complete Engine snapshot. They must be captured/restored as one coordinated lobby boundary: restoring the shop without its shared pool and UUID factory is not a valid branch restore. Cross-owner invariants (every shop/board/bench UUID exists in the factory ledger; stock equals all owned unit instances; no duplicate physical UUID across owners) still need a lobby-level validator.

### Remaining A1 inventory

Still not covered: the full `PlayerEnv` transition state (economy, board/bench, anti-loop, move preflight, masks/generations, reward potentials and pending evidence), matchmaking RNG and previous matchups, player/lobby sequences and temporal history, item engine and PvE component pool, strategic runtimes/executors/commitments, combat-related mutable evidence, and atomic whole-lobby restore. Immutable catalog/config fingerprints also need to be checked by the future envelope before any owner is mutated.

No component snapshot is captured by PPO training. A1 remains open until the full inventory is covered and one lobby-level capture/restore can prove cross-owner invariants.

### Additional A1 owner — anti-loop history

`AntiLoopEngine::Snapshot` now owns its version, configuration and complete history: position signatures, move/blocked-move records, state visits, last state/move, metrics and round window. Validation checks configured bounds and verifies the state-visit index. Restore rebuilds that index from the authoritative ordered visit records instead of trusting a serialized cache. Regression coverage verifies restoration of history and metrics and rejects unsupported versions.

This closes the anti-loop component contract only; the enclosing PlayerEnv still needs to coordinate it with board/bench identities, move preflight, masks and action sequences.

### Player-owned item and PvE state

- `ItemEngine::Snapshot` now captures loose components, completed inventory, equipment keyed by physical unit UUID, item metrics, pending anvils, the monotonic anvil sequence and retirement ledger. Validation is against the immutable item catalog/component IDs; restore prepares replacement containers before swapping.
- `Set18ComponentPool::Snapshot` captures the exact remaining component sequence. It validates version/non-empty IDs and restores by replacement swap.
- `PlayerEnv::Snapshot` now captures the complete per-player transition state: ShopEngine, ItemEngine, PvE pool, board/bench physical instances, move ages, action count, anti-loop, PlayerInfo, masks and generation, move preflight, economy, reward potentials/accumulators, coherence-pending evidence, movement-sequence state and last item action audit.
- Player snapshot validation checks component presence and the embedded owner snapshots before applying the restore. The per-player restore is not yet the lobby-wide atomic transaction: shared pool/factory and other players must be coordinated by the lobby envelope, and allocation failure across independent owners still needs a prepare/commit protocol.

Regression coverage checks ItemEngine pre-craft restoration, invalid-version rejection without mutation, PvE pool sequence restoration, and deterministic shop/pool/factory branch restoration.

### A1 remaining integration boundary

The internal PlayerEnv snapshot is not yet exposed as a public complete Engine snapshot. The lobby envelope still must capture matchmaking RNG + previous matchup set, all global and per-player sequences, bounded temporal ledger and causal anchors, combat event/economy ledgers, shared UnitPool/UnitInstanceFactory, composition intelligence state, strategic runtime/executor/commitment state, immutable catalog/config fingerprints, and terminal ranking/winner state. CombatEngine itself is stateless; the mutable combat state is the lobby's sequence and retained event/evidence ledgers.

### Matchmaking, temporal and combat ledgers

The lobby implementation now has versioned in-memory snapshot owners for:
- matchmaking RNG and the previous-matchup exclusion set;
- the bounded temporal event ledger, truncation flag, global event sequence and per-player board/economy causal anchors;
- retained combat damage/attack/death events, their truncation flags, combat sequence, and round-income/PvP-credit ledgers.

Validation binds temporal rows to the same engine/episode and checks monotonic event IDs/sequences and player-sequence bounds. Combat rows cannot reference a future combat sequence. `CombatEngine` itself is stateless: deterministic simulation input is supplied per call; the mutable combat history is lobby-owned and now captured.

### Strategic owner snapshots

Versioned snapshots now cover:
- active composition publication;
- transition-manager pending hysteresis by (match, player);
- Composition Intelligence diagnostic recorder cursor/dedup fingerprint and per-player runtime state;
- pivot coordinator anchors/history/streak/cooldown;
- unified strategic discovery phase, previous direction, strategic commitment, runtime memoization and strategic audit recorder cursor;
- StrategicActionExecutor's consumed-recommendation idempotency ledger.

The pivot snapshot includes its canonical ActiveCompositionManager state so restoring a pivot checkpoint restores composition identity/version and anchor state together. Runtime tests exercise a branch, restore the checkpoint and replay the next evidence to verify the same hysteresis count.

### Whole-lobby transaction status

PlayerEnv, shared pool/factory, matchmaking, temporal/combat ledgers and strategic owner components now have capture/validation/restore contracts. The final whole-lobby transaction still needs to compose those owners into one externally usable checkpoint envelope, validate cross-player physical UUID/stock/equipment invariants, bind all immutable catalog/config fingerprints, and perform a no-fail prepare/commit across every owner. Until that envelope and replay equivalence test exist, A1 is not complete and no counterfactual replay result is considered valid.

### Whole-lobby checkpoint envelope — implemented

`TFTEngine::capture_counterfactual_snapshot()` now returns an owning, immutable in-memory checkpoint handle, and `restore_counterfactual_snapshot()` validates/restores it on the same Engine instance. The envelope includes:
- Engine/episode/decision identity, seed, round/stage, winner/ranking and lifecycle flags;
- all eight PlayerEnv snapshots;
- shared UnitPool and UnitInstanceFactory state;
- matchmaking RNG and matchup exclusion history;
- temporal ledger and causal anchors;
- combat/economy/PvP evidence ledgers;
- Composition Intelligence runtime state, strategic pivot/runtime state, commitments, executor idempotency ledgers and pending combat/board-contribution evidence;
- immutable champion catalog fingerprint, item set identity and strategic sidecar configuration.

Before mutation, validation checks the engine/catalog/config identity, all component versions, every player's sub-snapshot, canonical composition identity/version agreement across both strategic owners, physical UUID uniqueness, UUID issuance provenance, equipped-item ownership, and exact shared-pool conservation:
`available copies + active shop/bench/board copies == initial champion stock`.

The integration regression captures a checkpoint after reset, executes a complete action batch, restores, replays the same batch and compares the exact observation vector, reward decomposition and decision/temporal sequences.

**Important limitation:** this checkpoint is deliberately in-memory and same-Engine-instance only; it is not a portable serialized snapshot and does not yet provide a separate cloned Engine for parallel branches. Restore prevalidates the entire ownership graph before applying it, but the final no-fail prepare/commit guarantee under allocation failure still needs a staged-owner transaction. A1 should not be marked complete until that commit protocol and repeated restore equivalence across multiple alternative branches are proven.
