# Offline PPO logits and masks export

- Match: `ff1b8d0f-ccd6-4004-99fd-ca8ef5538d4b`
- SQLite schema: 2 · integrity: ok
- Canonical SQLite decision contexts: 746 · contexts with valid identity: 746 · exported: 453 · excluded by explicit filter: 293.
- Contexts without usable identity: 0.
- Filter: gold >= 50, critical HP <= 20, or BUY_XP/REROLL legal.
- Action-event reconciliation: matched=513, unmatched=233, ambiguous=0.

## Evidence coverage

- Action logits/masks: complete=746, partial=0, missing=0.
- Strategy logits/masks: complete=741, partial=0, missing=5.
- Exact strategy-head input provenance: {'complete': 741, 'invalid': 5}.

## Action distribution mathematical validation

- Validation status (all identity-valid contexts): {'incomplete': 746}.
- Probability source: {'unavailable': 746}.
- Validation errors: {'action_mask_missing_or_invalid': 746, 'masked_logits_missing_or_invalid': 746, 'probabilities_unavailable': 746, 'selected_action_missing_or_out_of_range': 62}.
- Strategy-head validation (independent): {'invalid': 5, 'valid': 741}.
- Strategy-head validation errors: {'strategy_logits_missing_or_invalid': 5, 'strategy_mask_missing_or_invalid': 5, 'strategy_probabilities_missing_or_invalid': 5}.
- Probabilities absent from the persisted record are reconstructed offline from the persisted post-mask logits and legal-action mask; the policy is never rerun.
- Entropy is calculated from the effective probability vector. Deterministic records are checked against masked argmax; stochastic records are checked for legal selection and selected-probability consistency only.
- Strategy-head probabilities are validated separately and are never substituted for action-head probabilities.

## Policy selections

| Action | Decisions |
|---|---:|
| BUY | 179 |
| CRAFT_AND_EQUIP | 41 |
| EQUIP_FROM_INVENTORY | 21 |
| MOVE_BENCH | 389 |
| PASS | 15 |
| SELL | 101 |

| Strategy | Decisions |
|---|---:|
| EMERGENCY_INVESTMENT | 372 |
| PRESERVE_LOSS_STREAK | 155 |
| PRESERVE_WIN_STREAK | 213 |
| STABILIZE_BOARD | 6 |

## Strategy boundary → PPO action distribution

| Strategy sampled at boundary | PPO action selected | Decisions |
|---|---|---:|
| EMERGENCY_INVESTMENT | BUY | 101 |
| EMERGENCY_INVESTMENT | CRAFT_AND_EQUIP | 29 |
| EMERGENCY_INVESTMENT | EQUIP_FROM_INVENTORY | 7 |
| EMERGENCY_INVESTMENT | MOVE_BENCH | 179 |
| EMERGENCY_INVESTMENT | PASS | 11 |
| EMERGENCY_INVESTMENT | SELL | 41 |
| PRESERVE_LOSS_STREAK | BUY | 16 |
| PRESERVE_LOSS_STREAK | CRAFT_AND_EQUIP | 7 |
| PRESERVE_LOSS_STREAK | EQUIP_FROM_INVENTORY | 8 |
| PRESERVE_LOSS_STREAK | MOVE_BENCH | 95 |
| PRESERVE_LOSS_STREAK | PASS | 4 |
| PRESERVE_LOSS_STREAK | SELL | 24 |
| PRESERVE_WIN_STREAK | BUY | 56 |
| PRESERVE_WIN_STREAK | CRAFT_AND_EQUIP | 5 |
| PRESERVE_WIN_STREAK | EQUIP_FROM_INVENTORY | 6 |
| PRESERVE_WIN_STREAK | MOVE_BENCH | 115 |
| PRESERVE_WIN_STREAK | SELL | 31 |
| STABILIZE_BOARD | BUY | 1 |
| STABILIZE_BOARD | SELL | 5 |

## Strategy-head provenance gaps by decision

- Incomplete/invalid provenance records: 5.
| Player | Engine match | Decision sequence | Player decision sequence | Active strategy provenance | Head provenance | Missing/invalid fields |
|---:|---:|---:|---:|---|---|---|
| 0 | 1 | 4 | 4 | retained_previous | invalid | strategy_head_input_contract, strategy_head_input, strategy_recurrent_features |
| 2 | 1 | 4 | 4 | retained_previous | invalid | strategy_head_input_contract, strategy_head_input, strategy_recurrent_features |
| 4 | 1 | 4 | 4 | retained_previous | invalid | strategy_head_input_contract, strategy_head_input, strategy_recurrent_features |
| 5 | 1 | 4 | 4 | retained_previous | invalid | strategy_head_input_contract, strategy_head_input, strategy_recurrent_features |
| 7 | 1 | 4 | 4 | retained_previous | invalid | strategy_head_input_contract, strategy_head_input, strategy_recurrent_features |

## Strategy selection → best legal alternative

- Coverage: {'boundary_evidence_complete': 741, 'strategy_boundaries': 741}.
- Margins compare the selected strategy's captured probability/logit with the strongest other legal strategy at the same fresh boundary; this measures the policy's preference, not causal feature attribution.

| Selected strategy | Decisions | Mean P(selected) | Mean P(best alternative) | Mean probability margin | Mean logit margin |
|---|---:|---:|---:|---:|---:|
| EMERGENCY_INVESTMENT | 368 | 0.288776 | 0.221116 | 0.067660 | 0.255890 |
| PRESERVE_LOSS_STREAK | 154 | 0.254356 | 0.227108 | 0.027249 | 0.111326 |
| PRESERVE_WIN_STREAK | 213 | 0.247903 | 0.221971 | 0.025932 | 0.108982 |
| STABILIZE_BOARD | 6 | 0.266160 | 0.256507 | 0.009653 | 0.036507 |

## Active strategy → PPO action probabilities

- Coverage: {'strategy_contexts': 746, 'active_strategy_unknown': 0, 'active_strategy_invalid': 0, 'action_distributions_complete': 0, 'action_distributions_missing': 746, 'strategy_boundary_counts': {'EMERGENCY_INVESTMENT': 368, 'PRESERVE_LOSS_STREAK': 154, 'PRESERVE_WIN_STREAK': 213, 'STABILIZE_BOARD': 6}, 'strategy_retained_counts': {'EMERGENCY_INVESTMENT': 4, 'PRESERVE_LOSS_STREAK': 1}}.
- Unknown/invalid strategy identities are excluded from strategy-conditioned means and counted separately; no strategy is inferred from neighboring decisions.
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

## Contextos individuais excluídos do JSONL

| Player | Engine match | Decision sequence | Player decision sequence | Classification |
|---:|---:|---:|---:|---|
| 0 | 1 | 1 | 1 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 2 | 2 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 4 | 4 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 5 | 5 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 6 | 6 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 7 | 7 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 8 | 8 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 9 | 9 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 10 | 10 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 11 | 11 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 12 | 12 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 13 | 13 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 14 | 14 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 15 | 15 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 16 | 16 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 17 | 17 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 18 | 18 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 19 | 19 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 20 | 20 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 21 | 21 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 22 | 22 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 23 | 23 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 24 | 24 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 25 | 25 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 26 | 26 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 27 | 27 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 28 | 28 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 29 | 29 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 30 | 30 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 31 | 31 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 32 | 32 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 33 | 33 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 34 | 34 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 35 | 35 | excluded_action_mask_missing_or_invalid |
| 0 | 1 | 36 | 36 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 1 | 1 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 2 | 2 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 4 | 4 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 5 | 5 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 6 | 6 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 7 | 7 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 8 | 8 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 9 | 9 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 10 | 10 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 11 | 11 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 12 | 12 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 13 | 13 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 14 | 14 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 15 | 15 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 16 | 16 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 17 | 17 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 18 | 18 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 19 | 19 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 20 | 20 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 21 | 21 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 22 | 22 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 23 | 23 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 24 | 24 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 25 | 25 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 26 | 26 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 27 | 27 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 28 | 28 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 29 | 29 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 30 | 30 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 31 | 31 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 32 | 32 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 33 | 33 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 34 | 34 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 35 | 35 | excluded_action_mask_missing_or_invalid |
| 1 | 1 | 36 | 36 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 1 | 1 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 2 | 2 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 4 | 4 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 5 | 5 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 6 | 6 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 7 | 7 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 8 | 8 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 9 | 9 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 10 | 10 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 11 | 11 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 12 | 12 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 13 | 13 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 14 | 14 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 15 | 15 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 16 | 16 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 17 | 17 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 18 | 18 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 19 | 19 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 20 | 20 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 21 | 21 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 22 | 22 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 23 | 23 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 24 | 24 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 25 | 25 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 26 | 26 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 27 | 27 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 28 | 28 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 29 | 29 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 30 | 30 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 31 | 31 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 32 | 32 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 33 | 33 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 34 | 34 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 35 | 35 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 36 | 36 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 37 | 37 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 38 | 38 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 39 | 39 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 40 | 40 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 41 | 41 | excluded_action_mask_missing_or_invalid |
| 2 | 1 | 42 | 42 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 1 | 1 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 2 | 2 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 4 | 4 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 5 | 5 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 6 | 6 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 7 | 7 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 8 | 8 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 9 | 9 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 10 | 10 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 11 | 11 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 12 | 12 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 13 | 13 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 14 | 14 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 15 | 15 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 16 | 16 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 17 | 17 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 18 | 18 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 19 | 19 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 20 | 20 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 21 | 21 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 22 | 22 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 23 | 23 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 24 | 24 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 25 | 25 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 26 | 26 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 27 | 27 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 28 | 28 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 29 | 29 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 30 | 30 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 31 | 31 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 32 | 32 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 33 | 33 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 34 | 34 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 35 | 35 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 36 | 36 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 37 | 37 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 38 | 38 | excluded_action_mask_missing_or_invalid |
| 3 | 1 | 39 | 39 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 1 | 1 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 2 | 2 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 4 | 4 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 5 | 5 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 6 | 6 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 7 | 7 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 8 | 8 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 9 | 9 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 10 | 10 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 11 | 11 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 12 | 12 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 13 | 13 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 14 | 14 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 15 | 15 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 16 | 16 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 17 | 17 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 18 | 18 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 19 | 19 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 20 | 20 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 22 | 22 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 23 | 23 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 24 | 24 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 25 | 25 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 26 | 26 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 27 | 27 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 28 | 28 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 29 | 29 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 30 | 30 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 31 | 31 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 32 | 32 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 33 | 33 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 34 | 34 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 35 | 35 | excluded_action_mask_missing_or_invalid |
| 4 | 1 | 36 | 36 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 1 | 1 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 2 | 2 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 4 | 4 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 5 | 5 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 6 | 6 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 7 | 7 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 8 | 8 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 9 | 9 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 10 | 10 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 11 | 11 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 12 | 12 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 13 | 13 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 14 | 14 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 15 | 15 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 16 | 16 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 17 | 17 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 18 | 18 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 19 | 19 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 20 | 20 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 21 | 21 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 22 | 22 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 23 | 23 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 25 | 25 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 26 | 26 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 27 | 27 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 28 | 28 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 29 | 29 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 30 | 30 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 31 | 31 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 32 | 32 | excluded_action_mask_missing_or_invalid |
| 5 | 1 | 33 | 33 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 1 | 1 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 2 | 2 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 4 | 4 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 5 | 5 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 6 | 6 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 7 | 7 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 8 | 8 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 9 | 9 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 10 | 10 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 11 | 11 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 12 | 12 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 13 | 13 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 14 | 14 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 15 | 15 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 16 | 16 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 17 | 17 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 18 | 18 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 19 | 19 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 20 | 20 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 21 | 21 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 22 | 22 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 23 | 23 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 24 | 24 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 25 | 25 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 26 | 26 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 27 | 27 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 28 | 28 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 29 | 29 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 30 | 30 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 31 | 31 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 32 | 32 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 33 | 33 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 34 | 34 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 35 | 35 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 36 | 36 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 37 | 37 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 38 | 38 | excluded_action_mask_missing_or_invalid |
| 6 | 1 | 39 | 39 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 1 | 1 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 2 | 2 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 4 | 4 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 5 | 5 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 6 | 6 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 7 | 7 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 8 | 8 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 9 | 9 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 10 | 10 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 11 | 11 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 12 | 12 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 13 | 13 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 14 | 14 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 15 | 15 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 16 | 16 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 17 | 17 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 18 | 18 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 19 | 19 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 20 | 20 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 21 | 21 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 22 | 22 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 23 | 23 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 24 | 24 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 25 | 25 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 26 | 26 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 27 | 27 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 28 | 28 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 29 | 29 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 30 | 30 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 31 | 31 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 32 | 32 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 33 | 33 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 34 | 34 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 35 | 35 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 36 | 36 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 37 | 37 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 38 | 38 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 39 | 39 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 40 | 40 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 41 | 41 | excluded_action_mask_missing_or_invalid |
| 7 | 1 | 42 | 42 | excluded_action_mask_missing_or_invalid |
- Contextos sem identidade utilizável não podem ser listados por identidade; sua contagem aparece na reconciliação de identidade.
- Staleness não é inferida: sem marcador temporal/proveniência explícito, o status permanece não verificável.

## SQLite record counts

- composition_diagnostics: 1024
- decision_context: 746
- persistence_errors: 0
- player_events: 3857
- session_events: 311
- strategic_direction_pivots: 790

## Export filter reconciliation

- excluded_action_mask_missing_or_invalid: 293
- included_high_gold: 453

## Reconciliation counters

- action_evidence_complete: 746
- contexts: 746
- event_matched: 513
- event_unmatched: 233
- strategy_evidence_complete: 741
- strategy_evidence_not_persisted: 5
- strategy_selection_catalog_valid_mask_not_persisted: 5
- strategy_selection_catalog_valid_mask_valid: 741

## Files

- `ppo_decision_logits.jsonl`: filtered decision records with full vectors.
- `ppo_decision_logits.csv`: compact economic/action comparison.
- `ppo_decision_logits.md`: coverage and reconciliation summary.
