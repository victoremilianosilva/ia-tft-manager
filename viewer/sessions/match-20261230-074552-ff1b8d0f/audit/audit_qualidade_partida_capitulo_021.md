<!-- source: audit_planner_controller_cobertura.md; part: 1/1 -->
# Auditoria de cobertura — Strategic Planner e Economic Controller

- Decisões na trilha: **746**
- Artefato de composição encontrado: **sim**
- Registros de composição parseados: **1024**
- Erros de parse: **0**

## Strategic Planner

- Status de decisão: {'available': 738, 'not_evaluated': 8}
- Qualidade da evidência: {'complete': 721, 'partial': 17, 'unknown': 8}
- Estado da recomendação: {'decision_present': 738, 'not_observable': 8}
- Invocação observável: {'None': 8, 'True': 738}
- Ciclo de observabilidade: {'available:False': 8, 'available:True': 738, 'composition_features_consumed_by_ppo:None': 8, 'composition_features_consumed_by_ppo:True': 738, 'consumed:None': 8, 'consumed:True': 738, 'consumed_by_ppo:False': 738, 'consumed_by_ppo:None': 8, 'emitted:False': 8, 'emitted:True': 738, 'factual_evidence_consumed_by_ppo:None': 746, 'invoked:None': 8, 'invoked:True': 738, 'parsed:None': 8, 'parsed:True': 738, 'persisted:None': 8, 'persisted:True': 738, 'posture_consumed_by_ppo:None': 746, 'recommendation_excluded_from_policy_input:False': 8, 'recommendation_excluded_from_policy_input:True': 738}

## Economic Controller

- Status de decisão: {'available': 738, 'not_observable': 8}
- Qualidade da evidência: {'unknown': 8, 'valid': 738}
- Estado da recomendação: {'not_observable': 8, 'recommendation_present': 738}
- Lacunas na telemetria de uso: {}
- Invocação observável: {'None': 8, 'True': 738}
- Ciclo de observabilidade: {'available:False': 8, 'available:True': 738, 'composition_features_consumed_by_ppo:None': 746, 'consumed:None': 8, 'consumed:True': 738, 'consumed_by_ppo:False': 738, 'consumed_by_ppo:None': 8, 'emitted:False': 8, 'emitted:True': 738, 'factual_evidence_consumed_by_ppo:None': 8, 'factual_evidence_consumed_by_ppo:True': 738, 'invoked:None': 8, 'invoked:True': 738, 'parsed:None': 8, 'parsed:True': 738, 'persisted:None': 8, 'persisted:True': 738, 'posture_consumed_by_ppo:False': 738, 'posture_consumed_by_ppo:None': 8, 'recommendation_excluded_from_policy_input:None': 746}

## Entrega para a PPO

- Estados do carrier semântico: {'composition_record_unmatched': 8, 'gold:delivered_and_value_matched': 738, 'gold_before_interest:carrier_field_present_reference_unavailable': 738, 'hp:delivered_and_value_matched': 738, 'interest_if_resolved_now:delivered_and_value_matched': 738, 'level:delivered_and_value_matched': 738, 'loss_streak:delivered_and_value_matched': 738, 'matched': 738, 'stage:delivered_and_value_matched': 702, 'stage:delivered_value_mismatch': 36, 'stage:mismatch:adjacent_stage_boundary_lag': 36, 'win_streak:delivered_and_value_matched': 738, 'xp:delivered_and_value_matched': 738}
- Recomendação Strategic Planner → PPO: 738 não entregues diretamente
- Features Composition Intelligence → PPO: 738 decisões com features entregues
- Postura Economic Controller → PPO: 738 não entregues diretamente
- Evidências econômicas factuais → PPO: 738 decisões com fatos entregues

| Campo factual | Contagem por status de entrega e classificação de divergência |
|---|---|
| hp | {'hp:delivered_and_value_matched': 738} |
| gold | {'gold:delivered_and_value_matched': 738} |
| level | {'level:delivered_and_value_matched': 738} |
| stage | {'stage:delivered_and_value_matched': 702, 'stage:delivered_value_mismatch': 36, 'stage:mismatch:adjacent_stage_boundary_lag': 36} |
| xp | {'xp:delivered_and_value_matched': 738} |
| win_streak | {'win_streak:delivered_and_value_matched': 738} |
| loss_streak | {'loss_streak:delivered_and_value_matched': 738} |
| gold_before_interest | {'gold_before_interest:carrier_field_present_reference_unavailable': 738} |
| interest_if_resolved_now | {'interest_if_resolved_now:delivered_and_value_matched': 738} |

Campos não entregues diretamente no semantic-v8/v9 aparecem em cada trilha por decisão; valores ausentes não são substituídos por zeros.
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
- um carrier semantic-v8/v9 correspondente prova entrega no limite de decisão, não o peso causal de cada feature na rede.
- recomendações de Planner, Controller e Evaluator permanecem excluídas da entrada da PPO.
