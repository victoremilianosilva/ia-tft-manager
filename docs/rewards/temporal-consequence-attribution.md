# Temporal consequence attribution — issue #665

## Implemented native evidence transport

The Engine emits a bounded, episode-scoped temporal event stream. The rollout sidecar now carries the sticky `temporal_history_complete` flag from the Engine, in addition to event identity, player ownership, ordering, source references and the incremental facts emitted by each step. A truncated native history is never treated as complete.

The source `ActionOutcomeEvent` is joined to its matching native `action_outcome` TemporalEvent by `event_id`. The latter is the authoritative source of the original round; the ActionOutcomeEvent itself does not contain a round. This prevents round attribution from being guessed from the consequence event or the current snapshot.

## Original PPO transition transport

`RolloutBuffer` indexes each action event ID to its exact `(step_index, agent_index)` row. The Trainer registers source rows immediately after adding the transition, then processes delayed facts against that locator before PPO optimization.

The temporal ledger is bounded and deduplicates consequence event IDs. It preserves source action evidence across rollout boundaries for audit, but it does not silently move delayed reward to the latest action. If the source transition belonged to a prior update, the PPO update has already optimized it and the event is marked `source_transition_already_optimized`; it cannot be retroactively injected into the current rollout without violating on-policy PPO alignment.

## Persistence and resume semantics

The ledger state, counters and processed event IDs are included in native checkpoints. The resume contract is version 3 and declares the exact boundary: Engine state is not serialized, so pending source actions are persisted for audit and then invalidated on resume. A fresh Engine instance/episode cannot inherit causal references from the old instance. This is intentional loss prevention, not an assumption that a resumed lobby continues the old match.

## Attribution classification

The classifier returns:

- `attributable`: complete history, matching Engine/episode/player identity, successful source action, valid source and observed sequences, source round joined from the matching `action_outcome` event, within the event-specific horizon, no intervening player action, no duplicate credit and no existing reward owner.
- `shared`: a known intervening player action or another same-player native temporal event between the source and consequence prevents exclusive attribution. When native `global_sequence` is available, the ledger counts these competing events rather than assuming the causal link is exclusive.
- `inconclusive`: incomplete history, missing/mismatched source, failed action, invalid sequence/round, expired horizon, duplicate event, invalid competing-event metadata, or an outcome already owned by another reward.

The Trainer records per-reason shadow diagnostics. It does not mutate the reward tensor from these diagnostics.

## Independent consequence valuation and PPO boundary

Current delayed facts are not an independent reward source:

- Combat damage, attacks, deaths and health transitions overlap the existing combat reward.
- Elimination overlaps placement reward.
- PvP result credit, economy resolution and level transitions overlap the economy reward.
- A composition identity/version transition is categorical evidence of a change, not a measurement of benefit or harm. It has no validated independent scalar value.

Therefore the temporal component remains neutral and is not added to `StepResult.rewards` or PPO returns/advantages. Adding a fabricated scalar, or reusing board/combat/economy values under a second name, would violate the no-double-counting and causal-value requirements. The RewardManager remains the only effective reward owner. A non-overlapping native value definition and a valid on-policy credit window are still required before effective PPO integration can be enabled.

## Remaining acceptance gate

The infrastructure now transports, locates, audits, deduplicates and checkpoints temporal evidence safely. Issue #665 is **not complete** until a native consequence with independent value is established and can be delivered to its original transition before that transition is optimized, with positive, negative and neutral tests through the effective PPO reward path. Cross-update retroactive reward is explicitly rejected rather than misaligned.

## Non-goals

- No Evaluator recommendation or score is a causal label.
- No combat/placement/economy reward is duplicated.
- No correlation-only attribution.
- No fabricated counterfactual state or unobserved outcome.
- No full Engine snapshot is inferred from `AuditSnapshot`.


## Provisional value scale and calibration

The initial engineering scale reuses the existing native strategic-coherence magnitudes so the temporal component starts in the same order of magnitude rather than introducing an unrelated scale:

| Confirmed native consequence | Provisional value |
|---|---:|
| Valid strategic continuity | +0.002 |
| Justified pivot | +0.006 |
| Confirmed unproductive pivot | -0.006 |
| Confirmed non-viable persistence | -0.004 |
| Missing, ambiguous, shared, expired or duplicate evidence | 0.000 |

The aggregate bound is `[-0.01, +0.01]` per source transition. These are initial hypotheses, not calibrated results. Calibration is tracked in issue #681 and must compare per-component frequency, distribution, variance, cumulative contribution, round/stage strata and seed stability against the existing board, economy, opportunity-cost, combat and placement components.

**Exactly-once constraint:** the native Engine currently adds the strategic-coherence value directly to the immediate action reward. A temporal implementation using the same coherence evidence must transfer/replace that immediate contribution before applying it through the temporal source locator. It must not add the same value again. A `composition_transition` event by itself is not enough to select a positive or negative value; the corresponding native confirmation must be present. Until the transfer is implemented and tested through the original RolloutBuffer row, this scale is documented but not active as an additional PPO reward.
