# Issue 843 — Economic investment decision audit

This change adds a decision-scoped diagnostic helper that lists legal/affordable shop purchases, reroll, and XP investment from the action masks and captured semantic evidence. It records gold above the interest cap, HP urgency, level/XP/target level, strategy, measured strength evidence, and missing data explicitly.

It does not prescribe spending, change RewardManager or PPO behavior, create a reward for spending, or use Evaluator/Controller recommendations as labels. Forced actions are not treated as policy decisions. Unknown evidence remains unknown instead of being coerced to zero/false.

Validation: `pytest tests/test_economic_alternatives_audit.py`.


## Integração no Viewer

A exportação compacta da auditoria agora percorre a timeline de decisões e produz `audit_economia_investimento_por_decisao.md`, com estado econômico, alternativas legais/affordability, custo de referência, estratégia, evidência de custo de oportunidade, proveniência PPO versus forced/fallback e lacunas por decisão. O resumo de métricas fica no `audit_report.json` sob `economic_investment_audit_metrics`. Campos ausentes permanecem desconhecidos; ganho esperado e risco não são inventados quando não há estimativa capturada. Evaluator/Controller não alimentam o diagnóstico. Testes cobrem integração no exportador, decisões forçadas, alternativas com HP crítico e evidência ausente.


## Cobertura de alternativas e contexto estratégico

A leitura das máscaras segue o contrato canônico `tft.ppo-action.v1`: BUY=0, REROLL=1, BUY_XP=2, SELL=5 e PASS=6. SELL é detalhada com os alvos válidos de `bench_source_mask`; BUY usa os slots legais da loja. O relatório também preserva streak de vitória/derrota, transição de rodada/estágio, projeção futura, ganho esperado, risco e motivo quando esses dados existem no snapshot da decisão.

A ausência desses dados é registrada como lacuna específica. Não se conclui que uma compra seria boa apenas por ser legal ou acessível; nem se presume que a manutenção de ouro seja erro. A auditoria distingue ausência de opção útil demonstrada de ausência de opção legal. As ações forced/fallback ou não executadas recebem `excluded_forced_or_unconfirmed` e nunca são contabilizadas como decisão PPO elegível para aprendizado.

Testes adicionais cobrem SELL/PASS, IDs canônicos, winstreak/lossstreak, transição de estágio/rodada, alvo de nível atingido, HP crítico, inexistência de opção útil e exclusão de fallback. Nenhum teste executa treinamento, partida ou benchmark.
