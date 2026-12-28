# Issue 843 — Economic investment decision audit

This change adds a decision-scoped diagnostic helper that lists legal/affordable shop purchases, reroll, and XP investment from the action masks and captured semantic evidence. It records gold above the interest cap, HP urgency, level/XP/target level, strategy, measured strength evidence, and missing data explicitly.

It does not prescribe spending, change RewardManager or PPO behavior, create a reward for spending, or use Evaluator/Controller recommendations as labels. Forced actions are not treated as policy decisions. Unknown evidence remains unknown instead of being coerced to zero/false.

Validation: `pytest tests/test_economic_alternatives_audit.py`.
