# PPO strategy and composition-plan audit

The Viewer records the hierarchical PPO decision path in the session SQLite database.
This instrumentation is opt-in with Viewer session recording and is not imported by
or executed from the Trainer hot path.

## Ownership and separation

- The economic strategy is selected by the PPO strategy head at the same evidence
  boundary used by training. The selected strategy is then passed to the action
  policy as its active-strategy conditioning input.
- The composition and target-level plan are captured from the native strategic-owner
  snapshot. The audit preserves the native provenance and does not relabel a native
  planner output as an independent PPO head selection.
- Composition identity, revision, target level, target-level evidence, and their
  semantic delivery values are recorded alongside the exact policy decision identity.
  The report distinguishes diagnostic composition identity from the validity and
  unit-membership features actually consumed by the semantic encoder; it does not
  claim that the identity string itself is a neural policy feature.
- Evaluator recommendations remain under a separate diagnostic namespace. They are
  never passed to the strategy head, action policy, masks, reward calculation, or
  fallback action path.
- Controller posture and other native shadow diagnostics remain separate from PPO's
  selected strategy and from factual state features.

## Decision identity and stale evidence

Every decision is scoped by Viewer match, engine instance, engine episode, player,
round, player decision sequence, and global decision sequence. Plan snapshots are
not joined by round proximity. Missing, invalid, mismatched, or stale target-level
evidence is reported as unavailable/stale; the audit does not fill it from a nearby
snapshot.

The strategy trace includes the previous and active strategy, whether a new
boundary was reached, the boundary reason, the sampled strategy, strategy log
probability/entropy, age/outcome context, and whether the action policy was
conditioned by the active strategy.

## Outcomes and trade-offs

The per-decision trace keeps concrete PPO actions, reward components, opportunity
cost evidence, native composition/target-level context, and temporally later
outcomes. Temporal links are evidence of ordering/correlation, not proof of
causality or correctness. Strategy quality is not inferred from a single positive
or negative result.

The audit reads the completed session SQLite database and emits Markdown. It does
not create session JSONL sidecars or publish artifacts to GitHub.
