# BUY_XP and HOLD evaluator coverage — issue #827

## Root causes

The native candidate builder already had a BUY_XP path, but it required optional `level` and `xp_to_next` evidence in addition to the exact native BUY_XP action mask. That duplicated legality preconditions and could suppress a candidate even when the mask had already validated BUY_XP for the same snapshot. In addition, the contextual evaluator marked the entire result stale when there was no active composition and no anchor hypothesis, even though economy-only candidates do not depend on either.

HOLD was emitted only when PASS was enabled. This conflated two independent facts: a neutral baseline is useful for comparing alternatives, while executing PASS is legal only when the native PASS mask allows it. The contextual evaluator's final fallback also needed to check HOLD eligibility before selecting it.

## Changes

- BUY_XP candidate generation now follows the exact native BUY_XP mask and same-snapshot gold. Missing auxiliary level/XP evidence lowers evidence quality and is recorded; it no longer erases a mask-validated legal alternative.
- Contextual evaluation can assess economy-only alternatives without an active composition or anchor hypothesis. Composition/lineup identity checks remain mandatory whenever an active composition is present; unit BUY candidates without a valid anchor remain ineligible.
- If native BUY_XP legality conflicts with same-snapshot affordability, the candidate is retained as unavailable and the conflict is explicit.
- HOLD is always materialized as a neutral comparison baseline on a valid, alive snapshot. Its `available` field reflects native PASS legality.
- Contextual evaluation may select HOLD only when the candidate is eligible. A baseline retained for analysis cannot become an illegal recommendation.
- Native diagnostic JSON records explicit BUY_XP and HOLD coverage reasons. A baseline-only snapshot with no legal action candidate is not counted as a PPO-vs-Evaluator divergence; the comparison is explicitly unavailable with reason `no_legal_action_candidates`.
- Offline reports classify each action as candidate eligible, candidate present but ineligible, candidate absent, action illegal, stale context, or comparison inconclusive. They require exact native-v2 identity and a same-state PPO legal-action set before comparing coverage.

## PPO isolation

The candidate builder and contextual evaluator remain in the isolated native shadow path. Their outputs are not part of the semantic PPO observation, action masks, logits, rollout, policy loss, or RewardManager. The evaluator remains diagnostic-only; no evaluator recommendation is used as teacher, target, reward, or ground truth.

## Validation coverage

C++ tests exercise BUY_XP with missing auxiliary progression evidence, HOLD retained when PASS is disabled, and rejection of an illegal HOLD recommendation. Python tests cover eligible candidate, absent candidate, illegal action, stale context, and inconclusive identity. An architecture test guards the evaluator's exclusion from the PPO and reward data plane.

No training, Viewer match, or benchmark is part of this issue.
