# Hierarchical PPO rollout contract

**Contract:** `tft.ppo.hierarchical-rollout.v1`

This contract extends the existing per-player action timeline. It does not create
a second environment timeline or let the Evaluator/Controller choose a strategy.

## Per-transition data

All tensor fields are shaped `[time, agents]`, except strategy masks
(`[time, agents, 5]`). Plan identities are a parallel Python sidecar with one
SHA-256 identity or `None` per player and transition.

| Field | Meaning |
| --- | --- |
| `strategy_actions` | PPO-selected strategy index on strategic decision rows; `-1` otherwise. |
| `strategy_logprobs` | Behavior-policy log-probability on decision rows; zero otherwise. |
| `strategy_masks` | Valid strategy choices on decision rows; empty otherwise. |
| `strategy_context` | Normalized active-strategy age and EMA of recent factual reward, stored on every row for exact PPO replay. |
| `strategy_novelty` | Mean absolute semantic-state delta from the preceding observation, retained as boundary evidence. |
| `strategy_boundary_reason` | 0=none, 1=initial player/episode, 2=active board/bench champion/trait change, 3=urgent numeric change, 4=accumulated novelty. |
| `strategy_decision_valid` | Evidence-driven sparse mask for strategic policy loss. It must be a subset of valid action-training rows and exactly match nonzero boundary reasons. |
| `previous_strategies` | Strategy active immediately before the strategic decision. This is the policy input, never the selected label. |
| `active_strategies` | Strategy applied to the action on this transition, including maintained strategy on ordinary action rows. |
| `composition_plan_identities` | Stable SHA-256 identity for the active composition plan, or `None` when unavailable. |
| `composition_plan_versions` | Monotonic per-player plan revision; `-1` when unavailable. |
| `target_levels` | Known TFT target level (1–10), or `-1` when evidence is unavailable. |
| `plan_transition` | Marks a plan assignment, revision, or invalidation. Known revisions must increase the plan version. |
| `strategy_transition` | Exactly marks a change from `previous_strategies` to `active_strategies`; it requires a valid strategic decision. |

The five strategy indices follow `STRATEGY_CHOICES` in
`hierarchical_rollout_contract.py`. The native extension exports the same
ordered catalog under `tft.ppo.economic-strategy.v1`; Trainer rejects a
Python/native catalog mismatch before starting a run. The native enum is
`PpoEconomicStrategy`, deliberately separate from the shadow-only
`EconomicPosture` returned by EconomicController.

The PPO strategy head is queried only at strategic decision boundaries,
not on every low-level action. A first decision is mandatory for a new native
player/episode identity. Thereafter, a boundary is opened by urgent changes in active board/bench
champion or trait evidence, or by accumulated semantic-state novelty above a
threshold with a small noise deadband. Shop-offer rotation alone is not an
immediate boundary; it contributes to accumulated evidence instead. The detector only authorizes a new
policy decision: it never maps HP, gold, streak, stage, or another single
heuristic to a specific strategy. There is no fixed minimum strategy duration.
After a boundary, the novelty accumulator is reset, so an unchanged/noisy
observation cannot repeatedly reopen the decision.

The strategy head consumes the shared GRU latent, a five-element one-hot
encoding of the player's previous strategy (all zeros for the unknown
sentinel), normalized active-strategy age, and an EMA of the player's own
recent factual reward. Age/outcome context modulates the recurrent latent
without adding parameters or changing checkpoint tensor shapes. This keeps
the policy's historical evidence in its own rollout/recurrent path. The head
samples a masked categorical distribution during training and uses argmax for
deterministic inference. The current five behavioral postures are always
available, so the policy uses an all-true mask; an explicitly empty/invalid
mask fails closed rather than consulting the Evaluator or EconomicController.

The sampled strategy, behavior log-probability, mask, age and outcome context
are written to the same rollout transition as the ordinary PPO action. The
selected strategy is kept in per-agent Trainer state and reset only when the
native player/episode identity changes. It is never populated from the
EconomicController posture.

## Temporal credit

A strategic decision owns the factual reward interval beginning at its row and
ending immediately before the next strategic decision, at a terminal transition,
or at the rollout boundary. Segment GAE discounts each action reward by its
distance from the strategic decision. A later strategic decision supplies the
shared critic bootstrap; terminal and invalid boundaries cut credit. The result
is stored only on strategic decision rows in `strategy_advantages` and
`strategy_returns`.

Strategic advantages are normalized independently from action advantages.
Singleton sparse batches retain their absolute credit instead of being
normalized to zero. The existing shared critic remains the value objective unless
a future policy explicitly returns a separate strategic value estimate.

## Recurrent batching

The sampler keeps each player's timesteps contiguous and shuffles chunks, never
individual transitions. Chunks of different final lengths are emitted separately;
the current contract does not pad sequences, so no synthetic rows can enter a
loss. `episode_start` remains the reset mask inside a chunk, and the stored
pre-decision hidden state is the initial GRU state for that chunk. Both action
and strategic GAE stop at terminal, invalid, and explicit episode-start/auto-reset
boundaries, even when the Engine's per-player done bit is false.

## PPO strategy-head interface

When a batch contains strategic decisions, `PPOTrainer` calls
`policy.evaluate_strategy_actions(...)` with the full ordered sequence,
`strategy_actions`, `strategy_masks`, `decision_valid`,
`previous_strategies`, plan version/identity, target level, semantic state,
initial recurrent state, and episode-start mask.

The method returns a mapping containing `logprobs` and `entropy`, each shaped
`[time, agents]`. Optional `values` enables a separate strategic value loss;
otherwise the existing shared critic remains authoritative. PPO ratio, clipping,
entropy, and KL are reduced only over `strategy_decision_valid` rows. A rollout
containing strategic decisions fails loudly if the policy has no strategy-head
evaluation method.

## Checkpoint compatibility

Rollout tensors are ephemeral and are not serialized at update boundaries.
Action-only checkpoints without this metadata migrate explicitly to rollout
contract v1. The same reviewed warm start appends only the new strategy-head
weights (initialized from the current seeded policy) and empty Adam slots;
every pre-existing policy tensor, Adam moment, scheduler state, and RNG state
is preserved. The checkpoint lineage and run manifest record this migration.
Any checkpoint containing a strategic policy head must include this contract;
omitting it is an error. The rollout/policy migration never silently resets
training from zero.


## Action-policy conditioning

Concrete action logits are conditioned on the strategy active when the
action is sampled. At a valid strategic boundary, the Trainer first samples and
applies the new PPO strategy, then samples the concrete action from that same
state using the resulting active strategy. Rollout keeps the pre-decision value
in `previous_strategies` for strategic-policy replay and the post-decision value
in `active_strategies` for action-policy replay. The reward from the concrete
action therefore belongs to the strategy that actually conditioned it.

The actor reuses the strategic head's learned per-strategy directions as a
strategy embedding, avoiding new checkpoint tensors or optimizer-state
migration. Unknown strategy IDs are neutral. The target-level and active
composition signals remain factual semantic-state inputs, while unit candidate
scorers additionally receive local priority, intent and lineup-target features.
These signals alter learned preferences only: native legality masks and action
validation are unchanged and never encode economic desirability.

Rollout plan metadata is sourced from the exact semantic snapshot provenance:
active composition identity/version and the selected target-level plan are
stored from native validity flags. The policy's semantic target-level features
remain gated by current evidence. Composition and target-level revision
counters are packed monotonically for rollout transition validation. Plan
revision markers are derived from native metadata changes, not evaluator actions.


## Native transition and reward provenance

The native transition sidecar remains version 3 on the default training path.
Only when `TFT_PPO_ROLLOUT_AUDIT_PATH` is set before training does the producer
emit `tft.native-rollout-transition` version 4. In that opt-in mode it pairs
the exact pre-action decision identity/hash with the post-step identity/hash
and the immutable ActionContext for that Engine step. It validates shape,
finiteness and `total = action + combat + placement` once, then copies only
the four tiny float32 [lobby, player] reward carriers into one compact owner.
This avoids pinning the much larger native auto-reset snapshot for the rollout
lifetime. The compact sidecar does not enter policy tensors or transfer to the
training device. When audit is disabled, no reward-array copies or audit writes
are performed.

Each per-agent transition accessor validates the ActionOutcomeEvent event ID,
Engine/episode/player identity and source player-decision sequence against the
pre-action PPO row. RewardManager subterms already emitted by that event are
kept as source evidence. Strategy attribution uses the exact strategy-boundary
row indexed by RolloutBuffer for the same agent and episode.

The optional `TFT_PPO_ROLLOUT_AUDIT_PATH` export is invoked only after a
rollout has completed and temporal attribution has been finalized. It writes
the native reward decomposition, RewardManager event evidence, PPO action,
effective execution, exact strategy source, next-state identity and any
explicitly causal TemporalEvents. The final PPO reward is separate from native
reward components because delayed temporal attribution may adjust it. No
Evaluator recommendation is used.

The native transition sidecar is provenance only: it is not passed to the
policy, loss, reward calculation, or Evaluator. Rollout tensors remain
ephemeral; the optional JSONL/Markdown artifacts are explicit diagnostic
exports and are not checkpoint state.


For auto-reset transitions, the post-action outcome snapshot identity is
kept separately from `next_identity`: the latter can already describe the
new episode's reset observation. ActionOutcomeEvent's outcome player sequence
must match the exact per-player sequence in the ActionContext. Reports use
`outcome_snapshot_identity` for the state that emitted the reward and retain
`next_identity` only as the next observation/bootstrap provenance.
