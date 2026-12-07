# Opportunity-cost counterfactual replay

Status: native replay/evidence infrastructure is implemented, and opportunity-cost reward v1 is now consumed by the existing PPO action-reward path. Statistical scale calibration and broader valuation of board/flexibility residuals remain open.
The active v1 component is deliberately narrow and fail-closed; it does not claim to value unobservable future flexibility.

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
4. Restore validates all identities/fingerprints before mutation. It captures a rollback checkpoint and restores the prior state if any owner rejects or throws; if rollback itself cannot complete, the process terminates rather than continue with a mixed Engine.
5. Restoring the same snapshot twice and applying the same legal action must
   produce identical normalized action, state fingerprint, rewards, emitted
   factual events and next decision masks.
6. Counterfactual branches are isolated. Each branch starts by restoring the same immutable checkpoint before execution; branches are evaluated sequentially on the same Engine instance, so no branch inherits the prior branch's state.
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
- restore the exact same immutable checkpoint before each alternative (the current A1 API evaluates branches sequentially on one Engine instance);
- execute one action per branch, then follow a fixed continuation policy and identical exogenous RNG streams for the declared horizon;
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

## Online PPO reward v1 — native copy-progression opportunity

The existing RewardManager now calculates a bounded same-snapshot relative
opportunity signal for successful BUY actions only. For every legal shop BUY
candidate, the Engine derives a normalized marginal copy-progress value from
physical board/bench ownership and the native three-copy upgrade recipe:

- no owned copy: 1/3;
- one-star progression: 1 / (3 - owned_one_star_copies);
- progression toward another two-star unit: 1 / (3 * (3 - owned_one_star_copies));
- a three-star champion or invalid/missing facts: 0 / unavailable.

The selected offer is compared with the highest-valued other legal BUY offer
from the exact same pre-action shop snapshot:

opportunity_reward = 0.01 * tanh(2 * (selected_value - best_forgone_value))

The reward is bounded to [-0.01, 0.01]. A better selected offer receives a
small positive signal; choosing a weaker offer when a stronger legal copy
opportunity was available receives a negative signal. Equal values are neutral.
No signal is emitted for a failed purchase, a single available BUY, or a shop
without measurable copy progression.

The component is intentionally limited to BUY-vs-BUY comparisons. Reroll shop
opportunity remains owned by the existing economic reward; direct gold/interest
is never counted again; realized board quality remains owned by board reward.
BUY_XP, SELL, MOVE, item actions and future flexibility remain neutral until a
comparable native value can be measured without inventing one. The
ContextualActionEvaluator continues as diagnostic/Shadow logic only; its
opportunity estimates are no longer projected as authoritative PPO evidence.

The component is added to PlayerTransition.action_reward, then the existing
Engine StepResult.action_rewards carrier delivers it through Trainer,
RolloutBuffer, GAE/returns and PPO optimization. ActionOutcomeEvent carries
the selected/forgone candidate identities, values, margin and formula result.
RewardAuditLedger independently recomputes the formula and verifies the
action-reward decomposition. The PPO reward/checkpoint contract is bumped to
v5 so a checkpoint trained under the previous objective cannot be silently
resumed.

The initial scale is anchored below the existing board/economy components and
at the same maximum magnitude as strategic coherence. It can be calibrated
without a pre-existing PPO checkpoint by collecting native self-play/replay
reward audits and comparing opportunity-component frequency and quantiles
against the existing action components. Any coefficient change must update
the versioned reward/checkpoint contract and pass the audit tests.

## B — representative native dataset expansion (current implementation)

The native experiment runner now requires at least six independent episodes per split and assigns sample rounds 3–8 in a deterministic balanced rotation. The default workflow collects 12 episodes per split (36 total), covering each target round twice in every split. Train, validation and test continue to use disjoint seed ranges and episode identities. The manifest records the sampling design and explicitly labels the behavior policy as non-PPO.

This improves stage/round coverage, but it does **not** satisfy the PPO-policy collection gate: the repository does not contain a versioned trained PPO checkpoint artifact for this experiment, and the current native runner cannot honestly claim to sample the learned policy. The next required input is a checkpoint plus its exact lineage/semantic/catalog contracts; until then, all observed actions remain generated by the seeded legal exploratory behavior policy. No synthetic checkpoint or evaluator-derived action is substituted.

## B — offline multi-step replay and raw attribution evidence

The first executable replay runner is now implemented as
`counterfactual::CounterfactualReplayRunner` in
`cpp/include/counterfactual/CounterfactualReplayRunner.hpp`. It is an offline
API; it is not linked into `tft_engine` or called by PPO.

For each source decision it:

1. Pins the source audit identity and captures the common source metrics.
2. Builds the observed branch from the action supplied by the caller and derives
   competing branches through `NativeOpportunityContext` plus
   `NativeOpportunityEnumerator` (native masks and same-snapshot facts only).
3. Restores the same full-lobby checkpoint before every branch and verifies
   Engine, episode, snapshot, round/stage and player-sequence identity.
4. Preserves the observed joint action batch for every other player and replaces
   only the acting player's action in the competing branch. After that first
   joint transition, every branch follows the same fixed PASS-with-forced-anvil continuation
   until the acting player's decision-sequence horizon is reached (bounded to
   4096 decisions).
5. Requires native preflight acceptance and handler application, and records
   the action event, temporal event IDs, source fingerprint, action payload,
   expiry sequence, elapsed horizon and final audit-projection fingerprint.
6. Emits raw deltas from the common source state for economy, board quality,
   unit-copy progression and survival, plus the final concrete legal-opportunity
   count. No coefficient, weighted score or scalar opportunity cost is inferred.

Attribution is explicit and fail-closed: realized gold/interest remain owned by
the economic reward; realized board quality/power remain owned by the board
quality reward; HP remains owned by survival/placement. Only copy progression
and future legal-opportunity count are marked as possible opportunity residuals,
and both remain `unvalued_raw_delta_only`. Evidence IDs are unique per source,
branch and metric. Missing native opportunity evidence remains unavailable,
not a zero-valued opportunity. The JSON report always declares
`reward_activation_allowed=false` and `scalar_opportunity_cost=null`.

The native integration regression exercises the runner with a selected REROLL
and the factual alternatives available at the same prepared decision, verifies
that all branches reach the same declared horizon from the same source identity,
and checks evidence ownership/identity separation. The fingerprint is
intentionally named an audit-projection fingerprint: it is not advertised as a
hash of every byte of the complete Engine snapshot.

This completes the replay-execution and raw-attribution portion of B. It does
**not** complete the later A/B/C training comparison, statistical calibration,
coefficient approval, or PPO reward activation. Those remain blocked until
independent valuation and comparable multi-episode evidence exist.

## Acceptance gates

- [x] Full snapshot capture/restore includes all mutable Engine and RNG state.
- [x] Restore is failure-atomic and rejects incompatible catalog/contract versions.
- [x] Deterministic replay test passes across repeated restores.
- [x] Sequential branch isolation test proves alternative branches start from the same checkpoint.
- [x] Alternative enumeration is based only on native legality and snapshot facts.
- [x] Replay outputs contain identity, provenance, horizon and expiry.
- [x] Economic/board/opportunity attribution is disjoint and tested.
- [ ] A/B/C training comparison (baseline, opportunity, opportunity ablations)
      uses reproducible seeds and disjoint episode splits.
- [ ] Native reward-audit/self-play distributions are collected to calibrate the
      initial 0.01 scale against existing action-reward components.
- [ ] Broader residual valuation (including future legal-action flexibility)
      receives independent native evidence before it is added to the formula.
- [x] The approved v1 copy-progression signal reaches PPO through the existing
      RewardManager and StepResult → Trainer → RolloutBuffer → GAE/returns → PPO path.

The v1 component is active for successful BUY-vs-BUY comparisons; all unsupported
or unavailable evidence remains neutral.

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
draws or later rounds. The multi-step counterfactual runner remains a separate offline/experimental capability and must not run on the normal PPO hot path.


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

This is the architectural seam for A1/A2 and the later offline runner. Full snapshot capture/restore and one-step sequential branch replay are now implemented by the native Engine API. The multi-step continuation runner, evidence report and statistical experiment remain unimplemented. No target is
added to the training loop, and no reward is activated by this change.


## A1 — complete native checkpoint and sequential replay foundation

A1's native state-coverage requirement is implemented.

### Captured mutable owners

- TFTEngine: engine/episode/decision identity, seed, round/stage, terminal/ranking state, all global and per-player sequences, and lifecycle flags.
- PlayerEnv for all eight players: economy, board/bench physical units, shop and shop RNG/revisions/offers, action masks/generation, move preflight, anti-loop history, reward potentials/accumulators, coherence evidence, movement ages/sequences, item action audit, item inventory/equipment/anvils/retirement, and PvE component pool.
- Shared UnitPool and UnitInstanceFactory: champion availability, factory RNG and issued UUID ledger.
- Matchmaking RNG and previous-matchup exclusion set.
- Temporal event ledger, truncation flag, global sequence and per-player causal anchors.
- Combat damage/attack/death evidence, combat sequence, round economy resolutions and PvP credits. CombatEngine is stateless; mutable evidence belongs to the lobby.
- Composition Intelligence runtime/diagnostic state, active composition, transition hysteresis, strategic pivot/discovery/runtime state, commitments, action-executor idempotency ledger, pending combat evidence, opportunity-cost evidence and board contribution evidence.

Derived board/item-fit caches are invalidated after restore rather than treated as authoritative state. The matchmaking, per-player shop and unit-factory RNG streams are stored using the mt19937_64 state codec. Each restore parses into a temporary engine and commits only after the complete stream is valid; the text format is tied to the same standard-library/runtime build and is not advertised as cross-toolchain persistence. Immutable champion catalog content is fingerprinted; item-set identity and sidecar configuration are bound to the same Engine instance. The checkpoint is in-memory and intentionally rejects restore into another Engine instance.

### Cross-owner validation

Before the first mutation, the Engine validates:
- checkpoint and component contract versions plus Engine/catalog/config identity;
- all eight player snapshots and strategic owner consistency;
- canonical composition identity/version agreement between Composition Intelligence and the strategic pivot runtime;
- uniqueness of physical unit UUIDs across every shop, bench and board;
- every active UUID's provenance in the factory issuance ledger;
- every equipped-item owner UUID exists in the active physical-unit set;
- exact champion-pool conservation: available + active shop/bench/board copies == initial stock.

### Failure-atomic restore

The Engine captures a rollback checkpoint before applying a validated target checkpoint. If any owner restore fails or throws, it restores the rollback checkpoint before returning failure. If rollback itself cannot complete, it terminates rather than leave a live Engine in a mixed state. Invalid snapshots are rejected before mutation.

### Regression proof

The native integration test:
1. resets an Engine and prepares two legal alternatives (REROLL and BUY_XP);
2. captures one immutable checkpoint;
3. runs each alternative from that same checkpoint and confirms the branches differ;
4. restores and replays each branch twice;
5. compares observations, reward decomposition, normalized/effective actions, next action masks, temporal event identity and decision sequences.

Component tests additionally cover RNG continuation, shop/pool/factory joint restore, item/PvE restore, anti-loop history, Composition Intelligence runtime restore and unified strategic runtime/pivot restore.

A1 remains isolated from PPO: the checkpoint API is an explicit offline capability and is not called from RewardManager, Trainer, RolloutBuffer or the PPO optimization loop. No opportunity-cost reward is activated by this work.

### Deliberate boundary

The checkpoint is an owning in-memory object and current branch isolation is sequential on one Engine instance: restore the same checkpoint before each alternative. It is not a portable serialized artifact and does not create parallel Engine clones. This is sufficient for isolated A1 branch execution; a multi-step fixed-continuation runner, horizon/expiry evidence reports, attribution, A/B/C training comparison and statistical calibration belong to later gates and remain pending.


## C1 — episode-clustered marginal-effect evidence (instrumentation)

The offline analysis module now exposes
`analyze_counterfactual_valuation_reports`. It accepts complete native replay
reports separated into train, validation and test episode sets, validates
source/branch identity and horizon completion, rejects cross-split episode
leakage, and summarizes only the residual opportunity dimensions:
`owned_copy_equivalent`, `copies_toward_next_star` and
`final_legal_opportunity_count`.

Repeated source decisions and alternatives are first averaged within each
episode and metric. The summary then reports episode count, comparison count,
mean episode effect, sample deviation and an approximate 95% descriptive
interval. This prevents episodes with many decisions from dominating the
estimate. Economic, board-quality and survival-owned evidence is excluded and
rejected if marked eligible for opportunity cost.

The legal-opportunity comparison now captures its baseline count from the
same immutable native decision context as the source audit; the branch metric
is the final count minus that baseline. It no longer treats an absolute final
count as a delta from zero.

This is **measurement infrastructure**, not an approved valuation: the replay
continuation is fixed PASS-with-forced-anvil, intervals are descriptive, and no coefficient
or scalar reward is fitted. C1 remains open until actual multi-episode
counterfactual datasets exist, independent validation confirms the direction
and stability of each residual dimension, and statistical review accepts the
limitations. No reward is activated by this analyzer.


## Reproducible native dataset workflow

The opt-in executable \`counterfactual_experiment_runner\` produces actual reports
from \`TFTEngine\` and \`CounterfactualReplayRunner\`; it does not use synthetic
fixtures or Viewer logs. Build it with:

\`\`\`bash
cmake -S cpp -B build-counterfactual -DCMAKE_BUILD_TYPE=Release \\
  -DBUILD_TESTING=OFF -DTFT_BUILD_COUNTERFACTUAL_TOOLS=ON
cmake --build build-counterfactual --target counterfactual_experiment_runner --parallel 2
./build-counterfactual/bin/counterfactual_experiment_runner \\
  data/units_gerado.json data/itens.json artifacts/opportunity-cost \\
  20261207 3 3 "$(git rev-parse HEAD)"
python scripts/analyze_counterfactual_valuation_reports.py \\
  --input-dir artifacts/opportunity-cost
\`\`\`

The GitHub Actions workflow \`Native opportunity-cost experiments\` performs
these steps and uploads \`opportunity-cost-experiments-<run_id>\` as a 30-day
artifact. It is manually configurable for base seed, episodes per split and
decision horizon; a push to the issue branch also runs the default configuration.
The default is three independent episodes in each of train, validation and
test. The same Engine instance is reused across resets so episode identities
remain globally unique; seed ranges are disjoint (\`base\`, \`base + 1,000,000\`,
\`base + 2,000,000\`). Each episode records one native decision boundary for
player 0, the observed legal PASS/forced-anvil action and all alternatives
enumerated from that boundary, followed by the declared fixed PASS-with-forced-anvil horizon.

Artifact contents:
- \`train.json\`, \`validation.json\`, \`test.json\`: arrays of complete raw native
  replay reports, one independent episode per report.
- \`manifest.json\`: seed-to-episode assignments, code revision, catalog
  fingerprints, configuration fingerprint and replay horizon.
- \`valuation_summary.json\`: validated episode-clustered descriptive effects.
  It explicitly leaves coefficients unfit/unapproved and reward activation off.

Important scope boundary: these are **counterfactual replay data partitions**,
not three PPO training arms. They do not yet constitute the requested baseline
vs opportunity-reward vs ablation A/B/C training comparison, and the observed
action in this first producer is a deterministic legal PASS/forced-anvil
baseline, not a learned-policy action. The artifacts are suitable for
validating the native replay/reporting pipeline and collecting initial
conditional marginal evidence only. They must not be interpreted as approval
for a coefficient or as evidence of policy-level training improvement.



## Latest dataset-quality correction — rollout sampling

The initial workflow artifact exposed a sampling defect: every report was captured immediately after reset, so changing the seed changed the identity/RNG stream but not the meaningful starting-state profile. That dataset was useful as a pipeline smoke test, not as representative valuation evidence.

The producer now performs a native warmup before sampling each episode:
- runs nine deterministic exploratory decision batches per preparation window, then resolves the window through the Engine's explicit timer-expiry contract (with a legal forced-anvil choice if required);
- chooses only concrete actions emitted by `NativeOpportunityEnumerator` for the exact native state;
- resolves preparation through legal PASS/forced-anvil actions;
- varies the target source round deterministically between rounds 3 and 8;
- selects the player with the largest set of currently legal alternatives;
- records the sampled player, warmup target/decision count, actual source round/stage and source identity in the manifest.

The observed-action policy is explicitly named `seeded_native_legal_behavior_v1`. It is a reproducible legal exploratory behavior policy, **not PPO inference**. It exists to generate varied native states and validate the replay/measurement path without pretending that an unavailable or unverified checkpoint was used. A PPO-observed dataset still requires a pinned PPO checkpoint and a validated inference adapter with the exact policy/action-mask contract.

The replay horizon default is now eight acting-player decisions. Every branch uses the same fixed PASS continuation, selecting a native forced-anvil option only when PASS is masked out; therefore the result remains conditional on that continuation policy, not on a learned closed-loop policy.

The dataset manifest is version 2. The analyzer now cross-checks report identity against each manifest assignment and computes state profiles from round/stage, economy, level, HP, board/bench occupancy and unit-copy progression. Each split must contain at least two distinct non-temporal source-state profiles (economy/level/HP/board/bench/copy progression); differences in round or stage alone do not satisfy the gate. The summary reports per-split state coverage alongside the episode-clustered marginal effects.

The workflow defaults to four episodes per split and an eight-decision horizon. These defaults improve diversity and pipeline coverage, but four episodes per split are still a small exploratory sample—not enough for final coefficient calibration or policy-level claims. Reward activation, coefficient fitting and coefficient approval remain disabled.
