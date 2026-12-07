# Temporal consequence attribution — issue #665

## Current native foundation

The Engine already emits a bounded, episode-scoped temporal event stream. It includes action outcomes, unit/item/resource transitions, combat facts, economy resolution, composition changes, elimination and round boundaries. Events carry Engine/episode identity, global ordering, player ownership and optional references to the source action.

The stream is retained in the native snapshot and copied incrementally into the rollout sidecar. It is not part of the policy observation and does not itself alter PPO rewards.

## Attribution classification

The first implementation step is a pure native classification contract with three outcomes:

- `attributable`: complete identity/history, successful source action, within the caller-defined horizon, no intervening player action, no competing consequence, no duplicate credit, and no existing reward owner.
- `shared`: a known intervening player action or competing consequence prevents exclusive attribution.
- `inconclusive`: identity/history is incomplete, source action failed, horizon expired, credit was already applied, or the consequence belongs to an existing reward component.

The classifier intentionally accepts no reward magnitude. Causal validity must not be conflated with valuation.

## Reward ownership and current limitation

The currently observable delayed facts include combat damage/deaths, PvP result credit, economy resolution, level transitions, health changes, elimination and composition transitions.

Several of these are already owned by combat, placement or contextual economy rewards. Crediting them again as a temporal component would double-count the same outcome. Other facts, such as a composition identity change, do not by themselves establish benefit or harm.

Therefore this foundation does not invent a scalar reward or enable a shadow-only component as a final state. A native consequence may enter the effective PPO reward only after a separate, non-overlapping value definition is supported by Engine evidence and its action linkage passes the attribution contract. Until then its contribution remains neutral.

## PPO and rollout requirements for the next implementation step

1. Keep the source action identity stable across Engine instance, episode, player and player-decision sequence.
2. Resolve delayed evidence to the originating transition only when the source transition is still available for valid credit assignment.
3. Treat cross-rollout references explicitly; never silently attach them to the current action. Pending references must either be checkpointed/deduplicated or expire as inconclusive.
4. Preserve the action/reward/next-state/terminated/truncated alignment. Delayed credit must not leak through invalid transitions or episode resets.
5. Keep the existing RewardManager as the only owner of effective reward calculation.
6. Version the reward/checkpoint contract when the effective objective changes.

## Non-goals

- No Evaluator recommendation or score is a causal label.
- No combat/placement/economy reward is duplicated.
- No correlation-only attribution.
- No fabricated counterfactual state or unobserved outcome.
- No PPO checkpoint is required to validate the native attribution contract.
