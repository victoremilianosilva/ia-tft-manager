# Action efficiency and unproductive-action evidence

## Current implementation

The training loop now records bounded, per-transition counters under the TensorBoard
namespace `action_efficiency_shadow/*`. The classifier consumes only native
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

## Reward safety boundary

This first stage is deliberately diagnostic. It does **not** add a scalar to
`RewardManager`, `StepResult.rewards`, RolloutBuffer or PPO. The currently available
event contract can prove execution status and several immediate state deltas, but it
cannot yet prove that a delayed benefit was absent, that a purchase was strategically
useless, or that a repeated movement cycle had no combat value.

Therefore:
- no penalty is assigned to blocked, partial, pass, or merely unchanged immediate
  outcomes;
- no evaluator/planner recommendation or score is read;
- board/economy reward magnitudes are not reused;
- no action is penalized solely due to frequency;
- the reward contract/checkpoint version is unchanged because the effective PPO
  objective has not changed.

## Remaining work before PPO activation

1. Add native, exact action/decision provenance for purchases, rerolls, item actions
   and movement cycles, including shop identity before/after where relevant.
2. Connect delayed combat/board consequences to candidate source actions without
   stealing combat, placement, board or economy reward ownership.
3. Validate the false-positive rate from real training traces, including exploration,
   stabilization, waiting and valid repositioning.
4. Define and calibrate a small bounded formula in the existing `RewardManager`.
5. Only then version reward/checkpoint contracts and prove the component reaches PPO
   through `StepResult.rewards → Trainer → RolloutBuffer → GAE → optimization`.

Until those conditions are met, issue #666 remains open and the diagnostic stage must
not be represented as a completed learning reward.


## Native hot-path export

The rollout carrier exposes `action_efficiency_rows()` as a compact, fixed-width projection. It validates the packed native carrier once and exports only eight-player action facts required by the shadow auditor: identity, execution classification, six action components, champion/item signature, economy before/after values, and two compact progress flags. It does not call `to_dict()`, copy trace arrays, materialize temporal-event histories, or serialize board/economic/strategic reward evidence. The projection is bounded to eight rows per lobby and uses tuples rather than per-event dictionaries at the C++ boundary; Python converts only these compact rows for the existing conservative classifier. Full diagnostic serialization remains available through the existing indexed getter for explicit consumers.
