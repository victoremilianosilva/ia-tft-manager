# Offline PPO logits and masks export

- Match: `89454ba4-db2e-4d0a-a61d-b5c5794c2606`
- SQLite schema: 2 · integrity: ok
- Decision contexts: 1210 · filtered exports: 1158
- Filter: gold >= 50, critical HP <= 20, or BUY_XP/REROLL legal.
- Action-event reconciliation: matched=1008, unmatched=202, ambiguous=0.

## Evidence coverage

- Action logits/masks: complete=1210, partial=0, missing=0.
- Strategy logits/masks: complete=1205, partial=0, missing=5.
- Exact strategy-head input provenance: {'complete': 1205, 'invalid': 5}.

## Policy selections

| Action | Decisions |
|---|---:|
| BUY | 67 |
| BUY_XP | 14 |
| CRAFT_AND_EQUIP | 53 |
| EQUIP_FROM_INVENTORY | 8 |
| MOVE_BENCH | 1058 |
| PASS | 9 |
| SELL | 1 |

| Strategy | Decisions |
|---|---:|
| EMERGENCY_INVESTMENT | 6 |
| PRESERVE_LOSS_STREAK | 514 |
| PRESERVE_WIN_STREAK | 622 |
| STABILIZE_BOARD | 68 |

## Strategy boundary → PPO action distribution

| Strategy sampled at boundary | PPO action selected | Decisions |
|---|---|---:|
| EMERGENCY_INVESTMENT | MOVE_BENCH | 6 |
| PRESERVE_LOSS_STREAK | BUY | 37 |
| PRESERVE_LOSS_STREAK | BUY_XP | 13 |
| PRESERVE_LOSS_STREAK | CRAFT_AND_EQUIP | 28 |
| PRESERVE_LOSS_STREAK | EQUIP_FROM_INVENTORY | 3 |
| PRESERVE_LOSS_STREAK | MOVE_BENCH | 427 |
| PRESERVE_LOSS_STREAK | PASS | 4 |
| PRESERVE_WIN_STREAK | BUY | 20 |
| PRESERVE_WIN_STREAK | BUY_XP | 1 |
| PRESERVE_WIN_STREAK | CRAFT_AND_EQUIP | 20 |
| PRESERVE_WIN_STREAK | EQUIP_FROM_INVENTORY | 5 |
| PRESERVE_WIN_STREAK | MOVE_BENCH | 568 |
| PRESERVE_WIN_STREAK | PASS | 5 |
| STABILIZE_BOARD | BUY | 5 |
| STABILIZE_BOARD | CRAFT_AND_EQUIP | 5 |
| STABILIZE_BOARD | MOVE_BENCH | 57 |
| STABILIZE_BOARD | SELL | 1 |

## Strategy selection → best legal alternative

- Coverage: {'boundary_evidence_complete': 1205, 'strategy_boundaries': 1205}.
- Margins compare the selected strategy's captured probability/logit with the strongest other legal strategy at the same fresh boundary; this measures the policy's preference, not causal feature attribution.

| Selected strategy | Decisions | Mean P(selected) | Mean P(best alternative) | Mean probability margin | Mean logit margin |
|---|---:|---:|---:|---:|---:|
| EMERGENCY_INVESTMENT | 6 | 0.224378 | 0.212335 | 0.012043 | 0.054990 |
| PRESERVE_LOSS_STREAK | 512 | 0.340773 | 0.258280 | 0.082493 | 0.267409 |
| PRESERVE_WIN_STREAK | 619 | 0.351599 | 0.256179 | 0.095420 | 0.304386 |
| STABILIZE_BOARD | 68 | 0.267051 | 0.240944 | 0.026107 | 0.102563 |

## Active strategy → PPO action probabilities

- Coverage: {'strategy_contexts': 1210, 'action_distributions_complete': 0, 'action_distributions_missing': 1210, 'strategy_boundary_counts': {'EMERGENCY_INVESTMENT': 6, 'PRESERVE_LOSS_STREAK': 512, 'PRESERVE_WIN_STREAK': 619, 'STABILIZE_BOARD': 68}, 'strategy_retained_counts': {'PRESERVE_LOSS_STREAK': 2, 'PRESERVE_WIN_STREAK': 3}}.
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

- composition_diagnostics: 1596
- decision_context: 1210
- persistence_errors: 0
- player_events: 4880
- session_events: 528
- strategic_direction_pivots: 1181

## Reconciliation counters

- action_evidence_complete: 1210
- contexts: 1210
- event_matched: 1008
- event_unmatched: 202
- strategy_evidence_complete: 1205
- strategy_evidence_not_persisted: 5
- strategy_selection_catalog_valid_mask_not_persisted: 5
- strategy_selection_catalog_valid_mask_valid: 1205

## Files

- `ppo_decision_logits.jsonl`: filtered decision records with full vectors.
- `ppo_decision_logits.csv`: compact economic/action comparison.
- `ppo_decision_logits.md`: coverage and reconciliation summary.
