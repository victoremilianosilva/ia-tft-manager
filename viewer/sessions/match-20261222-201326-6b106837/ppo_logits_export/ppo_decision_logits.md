# Offline PPO logits and masks export

- Match: `6b106837-db48-4e13-94cd-32ea0c3fbafd`
- SQLite schema: 2 · integrity: ok
- Decision contexts: 685 · filtered exports: 642
- Filter: gold >= 50, critical HP <= 20, or BUY_XP/REROLL legal.
- Action-event reconciliation: matched=446, unmatched=239, ambiguous=0.

## Evidence coverage

- Action logits/masks: complete=685, partial=0, missing=0.
- Strategy logits/masks: complete=0, partial=0, missing=685.

## Policy selections

| Action | Decisions |
|---|---:|
| BUY | 179 |
| CRAFT_AND_EQUIP | 59 |
| EQUIP_FROM_INVENTORY | 20 |
| MOVE_BENCH | 327 |
| PASS | 11 |
| SELL | 89 |

| Strategy | Decisions |
|---|---:|
| EMERGENCY_INVESTMENT | 307 |
| PRESERVE_LOSS_STREAK | 173 |
| PRESERVE_WIN_STREAK | 205 |

## Interpretation guardrails

- Logits are the persisted decision-time values; probabilities are reported as captured by the policy.
- With deterministic inference, the selected action is the masked argmax; a legal action with low probability is not the same as an illegal action.
- Event reconciliation is exact only when identity is unique. Ambiguous or missing matches are retained as such, never guessed.
- Missing historical strategy logits/masks are reported as unavailable; this exporter does not recompute the policy or invent values.
- This export is offline and read-only. It does not alter rewards, masks, policy weights, or Evaluator/Controller inputs.

## SQLite record counts

- composition_diagnostics: 947
- decision_context: 685
- persistence_errors: 0
- player_events: 3689
- session_events: 287
- strategic_direction_pivots: 711

## Reconciliation counters

- action_evidence_complete: 685
- contexts: 685
- event_matched: 446
- event_unmatched: 239
- strategy_evidence_not_persisted: 685

## Files

- `ppo_decision_logits.jsonl`: filtered decision records with full vectors.
- `ppo_decision_logits.csv`: compact economic/action comparison.
- `ppo_decision_logits.md`: coverage and reconciliation summary.
