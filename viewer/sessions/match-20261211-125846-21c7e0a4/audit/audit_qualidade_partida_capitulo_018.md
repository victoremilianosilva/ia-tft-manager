<!-- source: audit_hold.md; part: 1/1 -->
# HOLD baseline audit

> Shadow/read-only diagnostic. This report does not change the HOLD baseline or any gameplay behavior.

- HOLD candidates: **0**
- Selected HOLD candidates: **0**
- Final HOLD recommendations: **0**
- Total score: **mean None / min None / max None / distinct values 0**
- Missing economic posture context: **0**

## Code-path review

- Baseline `strategy::ActionEvaluator`: HOLD receives a +0.24 posture component under `AccumulateResources`; the implementation does not add this bonus in the other posture branches.
- Independent `ContextualActionEvaluator`: HOLD total score is explicitly reset to 0.0 and retained as the fallback when no positive contextual candidate is selected.
- Therefore, the observed 0.240 is not a universal invariant across both evaluators. The report checks whether the reference session's constant value is explained by its observed economic-posture distribution.

## Score components

| Component | N | Mean | Min | Max | Distinct |
|---|---:|---:|---:|---:|---:|
| Score custo direto | 0 | None | None | None | 0 |
| Score juros | 0 | None | None | None | 0 |
| Score oportunidade | 0 | None | None | None | 0 |
| Board | 0 | None | None | None | 0 |
| Sobrevivência | 0 | None | None | None | 0 |
| Streak | 0 | None | None | None | 0 |
| Composição | 0 | None | None | None | 0 |
| Upgrade | 0 | None | None | None | 0 |
| Postura | 0 | None | None | None | 0 |

## Economic posture

| Posture | Candidates | HOLD score mean | Min | Max | Distinct |
|---|---:|---:|---:|---:|---:|

## Comparison against available alternatives

| Classification | Decisions |
|---|---:|

Mean HOLD-minus-best-alternative margin when HOLD is lower: **None** (N=0).

## Interpretation boundaries

- The exported score is a heuristic ranking value, not a calibrated utility or probability.
- A candidate score of zero may still be selected as the explicit fallback when no positive alternative wins.
- The table does not establish whether holding was strategically optimal; that requires counterfactual state and outcome evidence.
- Economic posture is joined by player/round/step. Missing matches remain explicit and are not inferred.
- This audit does not modify HOLD scoring, recommendations, PPO, training, observations, masks, rewards, rules, or execution.
