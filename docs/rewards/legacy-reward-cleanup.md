# Legacy reward cleanup

## Decision

The legacy reward helpers are retired rather than migrated as independent PPO signals. The native reward path already owns the useful concepts with stronger evidence and clearer credit assignment.

| Legacy helper | Decision | Replacement / rationale |
| --- | --- | --- |
| `calculate_combat_reward` | Replaced | `calculate_native_combat_reward` exposes outcome, damage, and survivor terms as a versioned native breakdown. |
| `calculate_power_reward` | Removed | Native board-quality potential already measures board changes. |
| `calculate_synergy_reward` | Removed | Active synergy remains an input to board quality; no independent delta bonus. |
| `calculate_positioning_reward` | Removed | Positional evaluation remains owned by board quality. |
| `calculate_level_reward` | Removed | Contextual economy evaluates productive XP/level progress with capacity and health pressure. |
| `calculate_economy_reward` | Removed | Replaced by contextual interest, XP, and actionable shop-opportunity evidence. |
| `calculate_streak_reward` | Removed | Streak is context for stabilization pressure, not an independent reward. |
| `calculate_board_reward` | Removed | Occupancy alone is not board quality. |
| `calculate_action_reward` | Removed | Generic success/failure bonuses are not causal; native components own measured consequences. |
| `calculate_total_reward` | Removed | The Engine composes the validated components directly into the PPO carriers. |
| `RewardManagerState` / `get_state` | Removed | The old accumulator and previous-value state are no longer part of RewardManager. Engine-owned diagnostic state remains where it has active consumers. |

## Native combat contract

Contract: `tft.ppo.combat-native`, version 1.

The breakdown retains the established combat formula but makes each term explicit:
- Outcome: +2 for a win, -2 for a loss.
- Damage dealt: `min(tanh(damage_dealt / 10), 1)`.
- Own survivors: `min(own_alive * 0.05, 0.25)`.
- Enemy survivors: `-min(enemy_alive * 0.05, 0.25)`.
- Damage taken: `-min(tanh(damage_taken / 15), 0.75)`.

Missing or invalid native evidence yields a neutral result. The formula is not independently added to the action reward; it remains a combat outcome credit once per player per resolved PvP round.

## Checkpoint compatibility

The aggregate PPO reward contract is now `tft.ppo.outcome-reward.v9`. Its hash changes, so checkpoints carrying the prior v8 contract are intentionally rejected by strict contract validation. This prevents resuming optimizer state under a different reward definition without an explicit migration.

## Retained native components

Board quality, contextual economy, opportunity cost, strategic coherence, action efficiency, item assignment, combat, and terminal placement remain the active reward concepts. Python audit and calibration modules remain diagnostic; they do not own the active scalar.
