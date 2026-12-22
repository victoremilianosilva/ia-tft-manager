# Item assignment reward

## Ownership and integration

The native `RewardManager` owns the item-assignment shaping component. It is added to the same successful action transition that performed the inventory equip or craft-and-equip operation:

`action_reward = board_quality + economy + opportunity_cost + item_assignment + action_efficiency + strategic_coherence`

The resulting `PlayerTransition.action_reward` is copied into `action_rewards`, accumulated into `round_rewards`, published through `StepResult.rewards`, and consumed by the existing Trainer → RolloutBuffer → GAE → PPO path.

## Evidence and eligibility

The score is computed only after `ItemEngine::apply_action` succeeds and the resulting equipped catalog item and target unit profile are available. Inputs come from native item definitions and the selected unit profile:

- `immediate_strength`: modeled numeric item stats combined with explicitly simulated item effects, without additive double counting
- `composition_fit`: native fit of the selected item to the target unit
- `role_alignment`: catalog role weights for the target unit's native role
- `stage`: current game stage

Only action types 7 (inventory equip) and 8 (craft-and-equip) are eligible. Anvil grants/selections are not equipment assignments and remain neutral.

## Formula

`quality = 0.45 * immediate_strength + 0.35 * composition_fit + 0.20 * role_alignment`

`stage_factor = clamp(0.90 + 0.04 * (stage - 1), 0.90, 1.20)`

`item_assignment_reward = clamp(0.012 * tanh(2 * (quality - 0.45) * stage_factor), -0.012, 0.012)`

The component is signed: strong, well-matched assignments receive a small positive signal; weak assignments receive a small negative signal. Finite input values are clamped to the normalized range [0,1]. Missing, non-finite, unsupported, or unsuccessful evidence produces exactly zero.

Crafting has no additional bonus. The resulting equipped item is scored once, avoiding a second reward for the same item. Combat and placement remain responsible for realized downstream outcomes, while board-quality, economy, and opportunity-cost rewards retain their existing ownership.

## Versioning

The PPO reward contract is `tft.ppo.outcome-reward.v8`. The action-reward bounds include the new component and are now `[-0.188, 0.182]`.
