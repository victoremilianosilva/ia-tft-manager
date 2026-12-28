# Issue 843 — Economic investment decision audit

This change adds a decision-scoped diagnostic helper that lists legal/affordable shop purchases, reroll, and XP investment from the action masks and captured semantic evidence. It records gold above the interest cap, HP urgency, level/XP/target level, strategy, measured strength evidence, and missing data explicitly.

It does not prescribe spending, change RewardManager or PPO behavior, create a reward for spending, or use Evaluator/Controller recommendations as labels. Forced actions are not treated as policy decisions. Unknown evidence remains unknown instead of being coerced to zero/false.

Validation: `pytest tests/test_economic_alternatives_audit.py`.


## Integração no Viewer

A exportação compacta da auditoria agora percorre a timeline de decisões e produz `audit_economia_investimento_por_decisao.md`, com estado econômico, alternativas legais/affordability, custo de referência, estratégia, evidência de custo de oportunidade, proveniência PPO versus forced/fallback e lacunas por decisão. O resumo de métricas fica no `audit_report.json` sob `economic_investment_audit_metrics`. Campos ausentes permanecem desconhecidos; ganho esperado e risco não são inventados quando não há estimativa capturada. Evaluator/Controller não alimentam o diagnóstico. Testes cobrem integração no exportador, decisões forçadas, alternativas com HP crítico e evidência ausente.
