# Offline PPO logits and masks — export and structural validation
> Relatório mecânico de cobertura, schema e integridade matemática. Não avalia qualidade das decisões, oportunidade econômica, adequação estratégica nem resultado de gameplay; essas conclusões exigem auditoria manual dos logits brutos e dos logs dos jogadores.

- Match: `ff1b8d0f-ccd6-4004-99fd-ca8ef5538d4b`
- SQLite schema: 2 · integrity: ok
- Canonical SQLite decision contexts: 746 · contexts with valid identity: 746 · exported: 696 · excluded by explicit filter: 50.
- Contexts without usable identity: 0.
- Action contract catalog: 9 actions from tft.ppo-action.v1 v1; legacy 7-action records are accepted only when their logits and masks both have that width.
- Filter: gold >= 50, critical HP <= 20, or BUY_XP/REROLL legal.
- Action-event reconciliation: matched=513, unmatched=233, ambiguous=0.

## Evidence coverage

- Action logits/masks: complete=746, partial=0, missing=0.
- Strategy logits/masks: complete=741, partial=0, missing=5.
- Exact strategy-head input provenance: {'complete': 741, 'invalid': 5}.

## Action distribution mathematical validation

- Validation status (all identity-valid contexts): {'valid': 746}.
- Probability source: {'persisted': 746}.
- Validation errors: none.
- Strategy-head validation (independent): {'invalid': 5, 'valid': 741}.
- Strategy-head validation errors: {'strategy_logits_missing_or_invalid': 5, 'strategy_mask_missing_or_invalid': 5, 'strategy_probabilities_missing_or_invalid': 5}.
- Probabilities absent from the persisted record are reconstructed offline from the persisted post-mask logits and legal-action mask; the policy is never rerun.
- Entropy is calculated from the effective probability vector. Deterministic records are checked against masked argmax; stochastic records are checked for legal selection and selected-probability consistency only.
- Strategy-head probabilities are validated separately and are never substituted for action-head probabilities.

## Policy selections — all identity-valid SQLite contexts (not only the filtered JSONL)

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

- Coverage: {'strategy_contexts': 746, 'active_strategy_unknown': 0, 'active_strategy_invalid': 0, 'action_distributions_complete': 746, 'action_distributions_missing': 0, 'strategy_boundary_counts': {'EMERGENCY_INVESTMENT': 368, 'PRESERVE_LOSS_STREAK': 154, 'PRESERVE_WIN_STREAK': 213, 'STABILIZE_BOARD': 6}, 'strategy_retained_counts': {'EMERGENCY_INVESTMENT': 4, 'PRESERVE_LOSS_STREAK': 1}}.
- Unknown/invalid strategy identities are excluded from strategy-conditioned means and counted separately; no strategy is inferred from neighboring decisions.
- Rows are grouped by the strategy recorded as active in each decision context, including retained strategies; means are conditional on that action being legal under the captured mask.

| Active strategy | PPO action | Legal decisions | Mean P(action) when legal | Selected | Mean P(action) when selected |
|---|---|---:|---:|---:|---:|
| EMERGENCY_INVESTMENT | BUY | 341 | 0.208329 | 105 | 0.245142 |
| EMERGENCY_INVESTMENT | BUY_XP | 319 | 0.079201 | 0 | n/a |
| EMERGENCY_INVESTMENT | CRAFT_AND_EQUIP | 311 | 0.174287 | 29 | 0.263760 |
| EMERGENCY_INVESTMENT | EQUIP_FROM_INVENTORY | 8 | 0.290961 | 7 | 0.304829 |
| EMERGENCY_INVESTMENT | MOVE_BENCH | 312 | 0.217016 | 179 | 0.252719 |
| EMERGENCY_INVESTMENT | MOVE_BOARD | 368 | 0.060979 | 0 | n/a |
| EMERGENCY_INVESTMENT | PASS | 372 | 0.163207 | 11 | 0.431408 |
| EMERGENCY_INVESTMENT | REROLL | 344 | 0.059078 | 0 | n/a |
| EMERGENCY_INVESTMENT | SELL | 312 | 0.153777 | 41 | 0.191776 |
| PRESERVE_LOSS_STREAK | BUY | 145 | 0.184464 | 17 | 0.352401 |
| PRESERVE_LOSS_STREAK | BUY_XP | 126 | 0.077872 | 0 | n/a |
| PRESERVE_LOSS_STREAK | CRAFT_AND_EQUIP | 97 | 0.149241 | 7 | 0.279939 |
| PRESERVE_LOSS_STREAK | EQUIP_FROM_INVENTORY | 12 | 0.410213 | 8 | 0.491031 |
| PRESERVE_LOSS_STREAK | MOVE_BENCH | 121 | 0.266945 | 95 | 0.288967 |
| PRESERVE_LOSS_STREAK | MOVE_BOARD | 153 | 0.073006 | 0 | n/a |
| PRESERVE_LOSS_STREAK | PASS | 155 | 0.153142 | 4 | 0.410888 |
| PRESERVE_LOSS_STREAK | REROLL | 138 | 0.068579 | 0 | n/a |
| PRESERVE_LOSS_STREAK | SELL | 121 | 0.184882 | 24 | 0.209753 |
| PRESERVE_WIN_STREAK | BUY | 204 | 0.187449 | 56 | 0.220859 |
| PRESERVE_WIN_STREAK | BUY_XP | 207 | 0.071307 | 0 | n/a |
| PRESERVE_WIN_STREAK | CRAFT_AND_EQUIP | 190 | 0.157733 | 5 | 0.239465 |
| PRESERVE_WIN_STREAK | EQUIP_FROM_INVENTORY | 7 | 0.380416 | 6 | 0.410920 |
| PRESERVE_WIN_STREAK | MOVE_BENCH | 197 | 0.212590 | 115 | 0.244028 |
| PRESERVE_WIN_STREAK | MOVE_BOARD | 211 | 0.056777 | 0 | n/a |
| PRESERVE_WIN_STREAK | PASS | 213 | 0.141447 | 0 | n/a |
| PRESERVE_WIN_STREAK | REROLL | 208 | 0.057539 | 0 | n/a |
| PRESERVE_WIN_STREAK | SELL | 197 | 0.159447 | 31 | 0.193216 |
| STABILIZE_BOARD | BUY | 5 | 0.163088 | 1 | 0.177808 |
| STABILIZE_BOARD | BUY_XP | 6 | 0.070992 | 0 | n/a |
| STABILIZE_BOARD | CRAFT_AND_EQUIP | 6 | 0.163865 | 0 | n/a |
| STABILIZE_BOARD | MOVE_BENCH | 6 | 0.164355 | 0 | n/a |
| STABILIZE_BOARD | MOVE_BOARD | 6 | 0.050149 | 0 | n/a |
| STABILIZE_BOARD | PASS | 6 | 0.159661 | 0 | n/a |
| STABILIZE_BOARD | REROLL | 6 | 0.059682 | 0 | n/a |
| STABILIZE_BOARD | SELL | 6 | 0.195389 | 5 | 0.199111 |

## Interpretation guardrails

- Logits and masks are the persisted decision-time values. Probabilities are validated from the persisted vector when present; when absent, they are reconstructed offline from the post-mask logits and matching legal-action mask. The policy is never rerun.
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
| 0 | 1 | 1 | 1 | excluded_below_gold_threshold_without_legal_economic_action |
| 0 | 1 | 2 | 2 | excluded_below_gold_threshold_without_legal_economic_action |
| 0 | 1 | 5 | 5 | excluded_below_gold_threshold_without_legal_economic_action |
| 0 | 1 | 6 | 6 | excluded_below_gold_threshold_without_legal_economic_action |
| 0 | 1 | 8 | 8 | excluded_below_gold_threshold_without_legal_economic_action |
| 0 | 1 | 9 | 9 | excluded_below_gold_threshold_without_legal_economic_action |
| 1 | 1 | 1 | 1 | excluded_below_gold_threshold_without_legal_economic_action |
| 1 | 1 | 2 | 2 | excluded_below_gold_threshold_without_legal_economic_action |
| 1 | 1 | 5 | 5 | excluded_below_gold_threshold_without_legal_economic_action |
| 1 | 1 | 6 | 6 | excluded_below_gold_threshold_without_legal_economic_action |
| 1 | 1 | 8 | 8 | excluded_below_gold_threshold_without_legal_economic_action |
| 1 | 1 | 9 | 9 | excluded_below_gold_threshold_without_legal_economic_action |
| 2 | 1 | 1 | 1 | excluded_below_gold_threshold_without_legal_economic_action |
| 2 | 1 | 2 | 2 | excluded_below_gold_threshold_without_legal_economic_action |
| 2 | 1 | 5 | 5 | excluded_below_gold_threshold_without_legal_economic_action |
| 2 | 1 | 6 | 6 | excluded_below_gold_threshold_without_legal_economic_action |
| 2 | 1 | 8 | 8 | excluded_below_gold_threshold_without_legal_economic_action |
| 2 | 1 | 9 | 9 | excluded_below_gold_threshold_without_legal_economic_action |
| 3 | 1 | 1 | 1 | excluded_below_gold_threshold_without_legal_economic_action |
| 3 | 1 | 2 | 2 | excluded_below_gold_threshold_without_legal_economic_action |
| 3 | 1 | 5 | 5 | excluded_below_gold_threshold_without_legal_economic_action |
| 3 | 1 | 6 | 6 | excluded_below_gold_threshold_without_legal_economic_action |
| 3 | 1 | 8 | 8 | excluded_below_gold_threshold_without_legal_economic_action |
| 3 | 1 | 9 | 9 | excluded_below_gold_threshold_without_legal_economic_action |
| 4 | 1 | 1 | 1 | excluded_below_gold_threshold_without_legal_economic_action |
| 4 | 1 | 2 | 2 | excluded_below_gold_threshold_without_legal_economic_action |
| 4 | 1 | 5 | 5 | excluded_below_gold_threshold_without_legal_economic_action |
| 4 | 1 | 6 | 6 | excluded_below_gold_threshold_without_legal_economic_action |
| 4 | 1 | 8 | 8 | excluded_below_gold_threshold_without_legal_economic_action |
| 4 | 1 | 9 | 9 | excluded_below_gold_threshold_without_legal_economic_action |
| 4 | 1 | 11 | 11 | excluded_below_gold_threshold_without_legal_economic_action |
| 4 | 1 | 12 | 12 | excluded_below_gold_threshold_without_legal_economic_action |
| 5 | 1 | 1 | 1 | excluded_below_gold_threshold_without_legal_economic_action |
| 5 | 1 | 2 | 2 | excluded_below_gold_threshold_without_legal_economic_action |
| 5 | 1 | 5 | 5 | excluded_below_gold_threshold_without_legal_economic_action |
| 5 | 1 | 6 | 6 | excluded_below_gold_threshold_without_legal_economic_action |
| 5 | 1 | 8 | 8 | excluded_below_gold_threshold_without_legal_economic_action |
| 5 | 1 | 9 | 9 | excluded_below_gold_threshold_without_legal_economic_action |
| 5 | 1 | 11 | 11 | excluded_below_gold_threshold_without_legal_economic_action |
| 5 | 1 | 12 | 12 | excluded_below_gold_threshold_without_legal_economic_action |
| 6 | 1 | 1 | 1 | excluded_below_gold_threshold_without_legal_economic_action |
| 6 | 1 | 2 | 2 | excluded_below_gold_threshold_without_legal_economic_action |
| 6 | 1 | 5 | 5 | excluded_below_gold_threshold_without_legal_economic_action |
| 6 | 1 | 6 | 6 | excluded_below_gold_threshold_without_legal_economic_action |
| 6 | 1 | 8 | 8 | excluded_below_gold_threshold_without_legal_economic_action |
| 6 | 1 | 9 | 9 | excluded_below_gold_threshold_without_legal_economic_action |
| 7 | 1 | 1 | 1 | excluded_below_gold_threshold_without_legal_economic_action |
| 7 | 1 | 2 | 2 | excluded_below_gold_threshold_without_legal_economic_action |
| 7 | 1 | 5 | 5 | excluded_below_gold_threshold_without_legal_economic_action |
| 7 | 1 | 6 | 6 | excluded_below_gold_threshold_without_legal_economic_action |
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

- excluded_below_gold_threshold_without_legal_economic_action: 50
- included_buy_xp_or_reroll_legal: 243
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
