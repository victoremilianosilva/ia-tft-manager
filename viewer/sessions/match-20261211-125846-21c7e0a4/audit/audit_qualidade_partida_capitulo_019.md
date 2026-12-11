<!-- source: audit_planner_controller_cobertura.md; part: 1/1 -->
# Auditoria de cobertura — Strategic Planner e Economic Controller

- Decisões na trilha: **732**
- Artefato de composição encontrado: **sim**
- Registros de composição parseados: **983**
- Erros de parse: **0**

## Strategic Planner

- Status de decisão: {'available': 724, 'not_evaluated': 8}
- Qualidade da evidência: {'complete': 557, 'partial': 167, 'unknown': 8}
- Estado da recomendação: {'decision_present': 724, 'not_observable': 8}
- Invocação observável: {'None': 8, 'True': 724}
- Ciclo de observabilidade: {'available:False': 8, 'available:True': 724, 'consumed:None': 8, 'consumed:True': 724, 'emitted:False': 8, 'emitted:True': 724, 'invoked:None': 8, 'invoked:True': 724, 'parsed:None': 8, 'parsed:True': 724, 'persisted:None': 8, 'persisted:True': 724}

## Economic Controller

- Status de decisão: {'available': 724, 'not_observable': 8}
- Qualidade da evidência: {'unknown': 8, 'valid': 724}
- Estado da recomendação: {'not_observable': 8, 'recommendation_present': 724}
- Lacunas na telemetria de uso: {'stage_affects_invest_experience_score_but_is_absent_from_evidence_used': 724}
- Invocação observável: {'None': 8, 'True': 724}
- Ciclo de observabilidade: {'available:False': 8, 'available:True': 724, 'consumed:None': 8, 'consumed:True': 724, 'emitted:False': 8, 'emitted:True': 724, 'invoked:None': 8, 'invoked:True': 724, 'parsed:None': 8, 'parsed:True': 724, 'persisted:None': 8, 'persisted:True': 724}

## Entrega para a PPO

- Estados do carrier semântico: {'composition_record_unmatched': 8, 'gold:delivered_and_value_matched': 724, 'gold_before_interest:carrier_field_present_reference_unavailable': 724, 'hp:delivered_and_value_matched': 724, 'interest_if_resolved_now:delivered_and_value_matched': 724, 'level:delivered_and_value_matched': 724, 'loss_streak:delivered_and_value_matched': 724, 'matched': 724, 'stage:delivered_and_value_matched': 691, 'stage:delivered_value_mismatch': 33, 'win_streak:delivered_and_value_matched': 724, 'xp:delivered_and_value_matched': 724}

| Campo factual | Contagem por status de entrega |
|---|---|
| hp | {'hp:delivered_and_value_matched': 724} |
| gold | {'gold:delivered_and_value_matched': 724} |
| level | {'level:delivered_and_value_matched': 724} |
| xp | {'xp:delivered_and_value_matched': 724} |
| win_streak | {'win_streak:delivered_and_value_matched': 724} |
| loss_streak | {'loss_streak:delivered_and_value_matched': 724} |
| gold_before_interest | {'gold_before_interest:carrier_field_present_reference_unavailable': 724} |
| interest_if_resolved_now | {'interest_if_resolved_now:delivered_and_value_matched': 724} |
| stage | {'stage:delivered_and_value_matched': 691, 'stage:delivered_value_mismatch': 33} |

Campos não entregues diretamente no semantic-v8 aparecem em cada trilha por decisão; valores ausentes não são substituídos por zeros.
As recomendações do Planner, Controller e Evaluator não são ações-alvo da PPO. A auditoria verifica a entrega das evidências factuais e dos recursos semânticos.

## Decisões rastreáveis

- Jogador 0 / round 1 / decisão 1: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 1 / round 1 / decisão 1: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 2 / round 1 / decisão 1: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 3 / round 1 / decisão 1: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 4 / round 1 / decisão 1: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 5 / round 1 / decisão 1: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 6 / round 1 / decisão 1: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 7 / round 1 / decisão 1: Planner not_evaluated, Controller not_observable, PPO carrier composition_record_unmatched.
- Jogador 0 / round 1 / decisão 2: Planner available, Controller available, PPO carrier matched.
- Jogador 1 / round 1 / decisão 2: Planner available, Controller available, PPO carrier matched.
- Jogador 2 / round 1 / decisão 2: Planner available, Controller available, PPO carrier matched.
- Jogador 3 / round 1 / decisão 2: Planner available, Controller available, PPO carrier matched.

## Limitações e interpretação

- not_observable não significa não executado; significa que não há payload nem marcador explícito de invocação.
- persisted/parsed são confirmados somente quando a composição correspondente foi encontrada no artefato já lido.
- erros de parse sem identidade recuperável são contabilizados globalmente e não atribuídos a uma decisão.
- um carrier semantic-v8 correspondente prova entrega no limite de decisão, não o peso causal de cada feature na rede.
- recomendações de Planner, Controller e Evaluator permanecem excluídas da entrada da PPO.
