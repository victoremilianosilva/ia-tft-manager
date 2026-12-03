<!-- source: audit_buy_xp.md; part: 1/1 -->
# BUY_XP coverage audit

> Shadow/read-only diagnostic. No action, score, PPO behavior, or gameplay is changed.

- BUY_XP candidates: **0**
- Selected BUY_XP candidates: **0**
- Final BUY_XP recommendations: **0**
- Candidates with positive total score: **0**
- Economic posture context matched: **0**
- Economic posture context missing: **0**

## Candidate classification

| Classification | Candidates |
|---|---:|

## Candidate score components

| Component | N | Mean | Min | Max |
|---|---:|---:|---:|---:|
| Δ ouro direto | 0 | None | None | None |
| Juros perdidos | 0 | None | None | None |
| Oportunidade | 0 | None | None | None |
| Board | 0 | None | None | None |
| Sobrevivência | 0 | None | None | None |
| Streak | 0 | None | None | None |
| Composição | 0 | None | None | None |
| Upgrade | 0 | None | None | None |
| Score custo direto | 0 | None | None | None |
| Score juros | 0 | None | None | None |
| Score oportunidade | 0 | None | None | None |
| Total | 0 | None | None | None |

## Selected recommendations by round

| Round | Selected BUY_XP |
|---|---:|

## Candidate coverage by round

| Round | Candidates | Positive score | Selected | Mean total |
|---|---:|---:|---:|---:|

## Limitations

- Positive score is evidence that the evaluator valued the candidate, not proof that buying XP was strategically optimal.
- Positive-but-outscored means another candidate had a higher score at the same decision; it is not a missed-opportunity label.
- The available candidate table does not expose raw current gold, level, XP-to-next-level, shop odds, or the counterfactual board after leveling.
- Economic posture is joined by player/round/step when the optional economic audit is supplied; it does not fill missing raw state.
- No target frequency is imposed. This report does not change scores, recommendations, PPO actions, training, or gameplay.
