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

Therefore no independent scalar is added to `StepResult`. The already-computed native strategic-coherence value is transferred through the Trainer only when a composition transition is exclusively attributable and the original source row is still in the current rollout. That exact value reaches the original RolloutBuffer row before GAE; otherwise the original immediate value is restored before GAE. The RewardManager remains the sole value authority. This avoids inventing a second value or double-counting board/combat/economy outcomes.

## Remaining acceptance gate

The infrastructure now transports, locates, audits, deduplicates and checkpoints temporal evidence safely. The existing native strategic-coherence value now has an exactly-once temporal transfer path to its original transition before GAE/PPO, with fallback preserving the immediate value when attribution is not exclusive or timely. No separate consequence scalar is inferred from composition identity. Remaining acceptance gates are CI validation and quantitative calibration in #681; cross-update retroactive reward remains explicitly rejected.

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



## Effective PPO transfer of the existing strategic-coherence value

The temporal path transfers the already-existing native strategic-coherence reward rather than creating a second scalar from the same evidence. When a source action has valid native strategic-coherence evidence, the Trainer temporarily removes that contribution from the immediate reward row and retains its value with the source event. If an exclusively attributable native composition transition arrives while the source row is still in the current unoptimized rollout, the exact same value is applied to that original (step_index, agent_index) row. This occurs before GAE and PPO optimization.

If no exclusive consequence arrives before the rollout closes, or the event is shared, ambiguous, expired, or otherwise inconclusive, the original value is restored to its original row before GAE. Therefore the effective objective is preserved, no source reward is lost, and no event can credit a later action. Events arriving after the source update remain audit-only because the source transition has already been optimized.

This is an exactly-once transfer of an existing reward, not an additional reward component. The provisional magnitudes remain the native coherence values (+0.002, +0.006, -0.006, -0.004) and are still subject to calibration in #681. That temporal-reward change originally bumped the contract to v6; issue #666 subsequently adds the native action-efficiency component and advances the current contract to v7.

The transfer is deliberately conservative: if the temporal evidence cannot establish exclusive attribution in time, the original immediate reward is preserved. It does not invent a consequence value from composition identity or reuse combat/economy/placement outcomes.


## Strategic decision ownership — issue #724

The hierarchical rollout now keeps a separate `strategy_rewards` carrier alongside the ordinary action reward tensor. When native strategic-coherence evidence is exclusively attributable to a source action and a valid strategic decision row for the same player/episode is still present in the current unoptimized rollout, the ledger transfers that existing value from the action row to the owning strategic decision row. It does not create a second reward value.

The ordinary action GAE consumes only the action reward. Strategic segment GAE consumes the action rewards accumulated between strategic boundaries plus the separate strategic reward carrier. Consequently, concrete action feedback remains available to the action policy, while the confirmed strategic-coherence component is owned by the strategic decision. Strategy switches and plan revisions bound the strategic segment; a reward cannot leak across an episode reset or a later strategic boundary.

If the strategic decision row is unavailable, the delayed event is ambiguous/shared/expired, or the source is outside the current unoptimized rollout, the original coherence value is restored to its original action row before GAE. No retroactive PPO update is attempted. The transfer preserves the exact scalar and sign and is exactly once.

Economic reward components and opportunity cost remain owned by their existing native reward paths. Economy-resolution and level-transition facts are not assigned a second scalar: their already-computed economic/action rewards continue to contribute to the strategic segment return over the active strategy interval, while the action policy retains its immediate action-level feedback. Evaluator recommendations remain excluded from all reward targets.
