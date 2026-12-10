<!-- source: audit_planner_controller_cobertura.md; part: 1/1 -->
# Auditoria de cobertura — Strategic Planner e Economic Controller

- Decisões na trilha: **156**
- Artefato de composição encontrado: **sim**
- Registros de composição parseados: **1157**
- Erros de parse: **0**

## Strategic Planner

- Status de decisão: {'not_evaluated': 156}
- Qualidade da evidência: {'unknown': 156}
- Estado da recomendação: {'not_observable': 156}
- Invocação observável: {'None': 156}
- Ciclo de observabilidade: {'available:False': 156, 'consumed:None': 156, 'emitted:False': 156, 'invoked:None': 156, 'parsed:None': 156, 'persisted:None': 156}

## Economic Controller

- Status de decisão: {'not_observable': 156}
- Qualidade da evidência: {'unknown': 156}
- Estado da recomendação: {'not_observable': 156}
- Lacunas na telemetria de uso: {}
- Invocação observável: {'None': 156}
- Ciclo de observabilidade: {'available:False': 156, 'consumed:None': 156, 'emitted:False': 156, 'invoked:None': 156, 'parsed:None': 156, 'persisted:None': 156}

## Entrega para a PPO

- Estados do carrier semântico: {'composition_record_unmatched': 156}

| Campo factual | Contagem por status de entrega |
|---|---|
| hp | {} |
| gold | {} |
| level | {} |
| xp | {} |
| win_streak | {} |
| loss_streak | {} |
| gold_before_interest | {} |
| interest_if_resolved_now | {} |
| stage | {} |

Campos não entregues diretamente no semantic-v8 aparecem em cada trilha por decisão; valores ausentes não são substituídos por zeros.
As recomendações do Planner, Controller e Evaluator não são ações-alvo da PPO. A auditoria verifica a entrega das evidências factuais e dos recursos semânticos.

## Decisões rastreáveis

- Jogador 0 / round 1 / decisão 1: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 1 / decisão 2: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 2 / decisão 3: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 2 / decisão 4: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 2 / decisão 5: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 2 / decisão 6: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 3 / decisão 7: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 3 / decisão 8: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 1 / round 3 / decisão 9: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 1 / round 3 / decisão 10: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 4 / decisão 11: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 4 / decisão 12: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.

## Limitações e interpretação

- not_observable não significa não executado; significa que não há payload nem marcador explícito de invocação.
- persisted/parsed são confirmados somente quando a composição correspondente foi encontrada no artefato já lido.
- erros de parse sem identidade recuperável são contabilizados globalmente e não atribuídos a uma decisão.
- um carrier semantic-v8 correspondente prova entrega no limite de decisão, não o peso causal de cada feature na rede.
- recomendações de Planner, Controller e Evaluator permanecem excluídas da entrada da PPO.
