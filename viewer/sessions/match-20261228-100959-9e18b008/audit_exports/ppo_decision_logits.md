# Offline PPO logits and masks export

- Match: `9e18b008-519b-48b1-9873-2119d4962e6f`
- SQLite schema: 2 · integrity: ok
- Decision contexts: 725 · filtered exports: 675
- Filter: gold >= 50, critical HP <= 20, or BUY_XP/REROLL legal.
- Action-event reconciliation: matched=501, unmatched=224, ambiguous=0.

## Evidence coverage

- Action logits/masks: complete=725, partial=0, missing=0.
- Strategy logits/masks: complete=714, partial=0, missing=11.
- Exact strategy-head input provenance: {'complete': 714, 'invalid': 11}.

## Policy selections

| Action | Decisions |
|---|---:|
| BUY | 167 |
| CRAFT_AND_EQUIP | 61 |
| EQUIP_FROM_INVENTORY | 30 |
| MOVE_BENCH | 351 |
| PASS | 16 |
| SELL | 100 |

| Strategy | Decisions |
|---|---:|
| EMERGENCY_INVESTMENT | 364 |
| PRESERVE_LOSS_STREAK | 165 |
| PRESERVE_WIN_STREAK | 196 |

## Strategy boundary → PPO action distribution

| Strategy sampled at boundary | PPO action selected | Decisions |
|---|---|---:|
| EMERGENCY_INVESTMENT | BUY | 96 |
| EMERGENCY_INVESTMENT | CRAFT_AND_EQUIP | 38 |
| EMERGENCY_INVESTMENT | EQUIP_FROM_INVENTORY | 8 |
| EMERGENCY_INVESTMENT | MOVE_BENCH | 147 |
| EMERGENCY_INVESTMENT | PASS | 13 |
| EMERGENCY_INVESTMENT | SELL | 52 |
| PRESERVE_LOSS_STREAK | BUY | 19 |
| PRESERVE_LOSS_STREAK | CRAFT_AND_EQUIP | 14 |
| PRESERVE_LOSS_STREAK | EQUIP_FROM_INVENTORY | 14 |
| PRESERVE_LOSS_STREAK | MOVE_BENCH | 99 |
| PRESERVE_LOSS_STREAK | PASS | 2 |
| PRESERVE_LOSS_STREAK | SELL | 16 |
| PRESERVE_WIN_STREAK | BUY | 45 |
| PRESERVE_WIN_STREAK | CRAFT_AND_EQUIP | 6 |
| PRESERVE_WIN_STREAK | EQUIP_FROM_INVENTORY | 8 |
| PRESERVE_WIN_STREAK | MOVE_BENCH | 105 |
| PRESERVE_WIN_STREAK | SELL | 32 |

## Strategy selection → best legal alternative

- Coverage: {'boundary_evidence_complete': 714, 'strategy_boundaries': 714}.
- Margins compare the selected strategy's captured probability/logit with the strongest other legal strategy at the same fresh boundary; this measures the policy's preference, not causal feature attribution.

| Selected strategy | Decisions | Mean P(selected) | Mean P(best alternative) | Mean probability margin | Mean logit margin |
|---|---:|---:|---:|---:|---:|
| EMERGENCY_INVESTMENT | 354 | 0.308902 | 0.212046 | 0.096856 | 0.363630 |
| PRESERVE_LOSS_STREAK | 164 | 0.262668 | 0.223746 | 0.038922 | 0.156607 |
| PRESERVE_WIN_STREAK | 196 | 0.251059 | 0.221045 | 0.030014 | 0.125129 |

## Active strategy → PPO action probabilities

- Coverage: {'strategy_contexts': 725, 'action_distributions_complete': 0, 'action_distributions_missing': 725, 'strategy_boundary_counts': {'EMERGENCY_INVESTMENT': 354, 'PRESERVE_LOSS_STREAK': 164, 'PRESERVE_WIN_STREAK': 196}, 'strategy_retained_counts': {'EMERGENCY_INVESTMENT': 10, 'PRESERVE_LOSS_STREAK': 1}}.
- Rows are grouped by the strategy recorded as active in each decision context, including retained strategies; means are conditional on that action being legal under the captured mask.

| Active strategy | PPO action | Legal decisions | Mean P(action) when legal | Selected | Mean P(action) when selected |
|---|---|---:|---:|---:|---:|

## Interpretation guardrails

- Logits are the persisted decision-time values; probabilities are reported as captured by the policy.
- With deterministic inference, the selected action is the masked argmax; a legal action with low probability is not the same as an illegal action.
- Event reconciliation is exact only when identity is unique. Ambiguous or missing matches are retained as such, never guessed.
- Missing historical strategy logits/masks or exact head inputs are reported as unavailable; this exporter does not recompute the policy or invent values.
- The boundary cross-tab counts actions on the same decision as a fresh strategy sample; the probability table above instead groups all rows by the active strategy, including retained strategies.
- Mean action probabilities are computed only across decisions where the action was legal; selected-action probability is averaged only where that action was selected.
- The persisted strategy-head input is the exact concatenated feature vector consumed by strategy_head; recurrent/previous-strategy/context components are retained separately when captured.
- This export is offline and read-only. It does not alter rewards, masks, policy weights, or Evaluator/Controller inputs.

## SQLite record counts

- composition_diagnostics: 1000
- decision_context: 725
- persistence_errors: 0
- player_events: 3665
- session_events: 294
- strategic_direction_pivots: 774

## Reconciliation counters

- action_evidence_complete: 725
- contexts: 725
- event_matched: 501
- event_unmatched: 224
- strategy_evidence_complete: 714
- strategy_evidence_not_persisted: 11
- strategy_selection_catalog_valid_mask_not_persisted: 11
- strategy_selection_catalog_valid_mask_valid: 714

## Files

- `ppo_decision_logits.jsonl`: filtered decision records with full vectors.
- `ppo_decision_logits.csv`: compact economic/action comparison.
- `ppo_decision_logits.md`: coverage and reconciliation summary.
