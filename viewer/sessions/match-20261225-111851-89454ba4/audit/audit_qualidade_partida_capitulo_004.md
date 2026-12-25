<!-- source: audit_action_evaluator_por_decisao.md; part: 3/3 -->
## Limitações

- Identidade native-v2 usa Viewer match + Engine episode + jogador + rodada + sequência global + sequência do jogador; identidades legadas ficam em namespace separado.
- Contextos sem ação, ações sem contexto e identidades ambíguas permanecem separados.
- Recomendação Shadow é evidência diagnóstica, não ground truth nem substituto da ação PPO.
