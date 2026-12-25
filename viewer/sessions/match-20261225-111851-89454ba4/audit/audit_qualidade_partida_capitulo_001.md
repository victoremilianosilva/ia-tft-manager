<!-- source: audit_acoes.md; part: 1/1 -->
# Action Evaluator — recomendações e scores

O Action Evaluator classifica candidatos disponíveis; a coluna PPO mostra o que realmente foi executado.

> Recomendações em shadow mode são diagnósticos heurísticos. Elas não foram executadas nem alteraram a ação do PPO.

| Jogador | Round | Step | PPO executou | Recomendação | Campeão recomendado | Δ board (proxy) | Δ ouro direto | Juros perdidos | Custo oportunidade | Custo econômico líquido | HP (proxy) | Streak (proxy) | Confiança | Motivo |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|

**Dados do Action Evaluator indisponíveis** nesta sessão.

Recomendações disponíveis: **0 / 1343**.

### Scores dos candidatos (proxies heurísticos)

| Jogador | Round | Step | Ação | Campeão | Disponível | Δ ouro direto | Juros perdidos | Oportunidade | Board | Sobrevivência | Streak | Composição | Upgrade | Postura | Score custo direto | Score juros | Score oportunidade | Total | Selecionado |
|---|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|

### Integridade da seleção

- Consistentes: **0**
- Inconsistentes: **0**
- Incompletos: **0**
- Não aplicáveis (sem candidatos e sem seleção): **0**

| Jogador | Round | Step | Candidatos | Selecionados | Campeão recomendado | Campeão selecionado | Status |
|---|---|---:|---:|---:|---:|---|---|

Board delta, HP e streak são proxies heurísticos, não previsões calibradas. Custo direto, juros perdidos e custo de oportunidade são exibidos separadamente. A integridade verifica a correspondência entre o candidato marcado como selecionado e o campeão recomendado; não recalcula nem altera o score nativo.
