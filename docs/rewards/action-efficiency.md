# Action efficiency and unproductive-action evidence

## Current implementation

The training loop records bounded per-transition diagnostics under `action_efficiency_shadow/*`, including the number and magnitude of native penalties actually applied. The classifier consumes only native
`ActionOutcomeEvent` facts already aligned to Engine instance, episode, player and
decision sequence.

The diagnostic taxonomy distinguishes:

- **Applied:** native handler reports successful execution.
- **Applied without immediate observable progress:** execution succeeded, but the
  current event does not expose a recognized state delta. This is *not* considered
  unproductive; delayed or strategic value may exist.
- **No effect:** handler reports no state effect and the action was not identified as
  blocked. Exact action signatures are tracked in a bounded per-player window;
  repeated no-effect signatures increment a separate counter.
- **Blocked:** action mask, preflight or explicit native block reason rejected the
  action. This is never counted as a no-op and never penalized.
- **Partial:** handler reports a partial result.
- **Not processed:** player was already eliminated.
- **Neutral pass:** explicit PASS is separated from no-op classification.
- **Inconclusive:** malformed or identity-misaligned evidence.

The signature preserves all six effective action parameters plus champion/item
identities when present, so actions with different parameters are not collapsed into
one repetition bucket. History is bounded per player and scoped to Engine/episode.

## Effective reward boundary

The native `RewardManager` now owns a small, bounded repeated-no-effect component.
It is intentionally narrower than the diagnostic taxonomy: only a third-or-later
exact repetition of the same native action with the same candidate identities and
the same pre-action gold/XP/level state and the same native no-effect reason can receive a penalty.

The per-player history is scoped to the Engine episode, stores the last eight
decisions, and is included in the Engine decision snapshot. A successful instance
of the same action breaks its previous no-effect chain. The signature includes all
six effective action parameters, candidate unit UUIDs, champion/item identity and
the pre-action economy state. The no-effect reason must also match. A changed action,
candidate, state, or failure reason is not the same repetition.

Initial bounded calibration values:

| Prior exact no-effect repetitions | Current penalty |
| ---: | ---: |
| 0–1 | 0.000 |
| 2 (third occurrence) | -0.002 |
| 3 (fourth occurrence) | -0.004 |
| 4 or more | -0.006 |

The penalty is added by the existing `RewardManager` to the native action reward.
It reaches `StepResult.action_rewards` and `StepResult.rewards`, then follows the
existing Trainer → RolloutBuffer → GAE/returns → PPO optimization path. The
`ActionOutcomeEvent` carries the versioned evidence, prior-repeat count and scalar;
the native carrier and Python reward contract validate its bounds and eligibility.
The reward/checkpoint contract is now v7 so older checkpoints cannot silently
resume with a different objective.

The following remain neutral: PASS/waiting, successful actions with no immediate
observable progress (including exploration and stabilization), blocked or
anti-loop-rejected actions, partial actions, overridden actions, eliminated-player
rows, and actions without exact native identity/state evidence. No evaluator or
planner recommendation is read. Delayed combat/economy/composition events remain
provenance diagnostics and do not generate a second scalar. Purchases, rerolls,
item targeting and movement reversals are not penalized merely because their
diagnostic evidence is inconclusive.

This is an initial conservative active weight, not a completed calibration.
The issue remains open until comparable real training traces quantify its
false-positive rate and confirm that the small penalty improves behavior without
degrading valid exploration, stabilization or repositioning.

## Remaining work before issue closure

1. Evaluate the active penalty on real traces, including exploration, stabilization,
   waiting, valid repositioning and naturally repeated attempts after state changes.
2. Compare matched training runs with the component enabled/disabled and calibrate
   the starting values from reward distributions and outcome metrics.
3. Expand native integration coverage for complete movement cycles and ensure no
   action family with delayed value is incorrectly classified as a no-op.
4. Retain the end-to-end PPO contract tests and verify the effective reward
   decomposition has no double counting.

## Native hot-path export

The rollout carrier exposes `action_efficiency_rows()` as a compact, fixed-width projection. It validates the packed native carrier once and exports only eight-player action facts required by the efficiency auditor and active reward contract: identity, execution classification, six action components, champion/item signature, economy before/after values, compact movement/shop evidence, and the bounded efficiency reward fields. It does not call `to_dict()`, copy trace arrays, materialize full temporal-event histories, or serialize board/economic/strategic reward evidence. The projection is bounded to eight rows per lobby and uses tuples rather than per-event dictionaries at the C++ boundary; Python converts only these compact rows for diagnostics and TensorBoard counters. Full diagnostic serialization remains available through the existing indexed getter for explicit consumers.


## Additional compact evidence (issue #666 follow-up)

The native projection now includes exact shop-offer UUIDs before/after only for rerolls, candidate and affected unit UUIDs, item identifiers, action cost/sale/merge facts, and source/target unit UUIDs before/after bench-to-board and board-to-board movement. The auditor emits diagnostics for observed purchase targets, shop refresh changes, item-target evidence, and exact inverse moves of the same unit between the same two slots. These counters do not assert strategic quality.

The same projection includes only recent (current/previous round) delayed facts with a non-empty native causal event ID, limited to combat, economy, health, elimination and composition transitions. The auditor links a fact only when Engine, episode, player, causal action ID, source sequence and later observed sequence all match; temporal IDs are deduplicated. If the native temporal history is marked incomplete, unmatched facts are not counted. This is provenance association, not a claim of causal reward ownership. No delayed fact changes PPO reward.

Performance safeguards: shop UUID snapshots are collected only for rerolls; movement identity snapshots only for deploy/positioning actions; delayed exports are restricted to relevant event types and the current/previous round; Python histories and deduplication maps are bounded. No full snapshot or `to_dict()` conversion is introduced.
