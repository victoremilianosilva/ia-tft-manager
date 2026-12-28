<!-- source: audit_planner_controller_cobertura.md; part: 1/1 -->
# Auditoria de cobertura — Strategic Planner e Economic Controller

- Decisões na trilha: **725**
- Artefato de composição encontrado: **sim**
- Registros de composição parseados: **1000**
- Erros de parse: **0**

## Strategic Planner

- Status de decisão: {'available': 717, 'not_evaluated': 8}
- Qualidade da evidência: {'complete': 700, 'partial': 17, 'unknown': 8}
- Estado da recomendação: {'decision_present': 717, 'not_observable': 8}
- Invocação observável: {'None': 8, 'True': 717}
- Ciclo de observabilidade: {'available:False': 8, 'available:True': 717, 'composition_features_consumed_by_ppo:None': 8, 'composition_features_consumed_by_ppo:True': 717, 'consumed:None': 8, 'consumed:True': 717, 'consumed_by_ppo:False': 717, 'consumed_by_ppo:None': 8, 'emitted:False': 8, 'emitted:True': 717, 'factual_evidence_consumed_by_ppo:None': 725, 'invoked:None': 8, 'invoked:True': 717, 'parsed:None': 8, 'parsed:True': 717, 'persisted:None': 8, 'persisted:True': 717, 'posture_consumed_by_ppo:None': 725, 'recommendation_excluded_from_policy_input:False': 8, 'recommendation_excluded_from_policy_input:True': 717}

## Economic Controller

- Status de decisão: {'available': 717, 'not_observable': 8}
- Qualidade da evidência: {'unknown': 8, 'valid': 717}
- Estado da recomendação: {'not_observable': 8, 'recommendation_present': 717}
- Lacunas na telemetria de uso: {}
- Invocação observável: {'None': 8, 'True': 717}
- Ciclo de observabilidade: {'available:False': 8, 'available:True': 717, 'composition_features_consumed_by_ppo:None': 725, 'consumed:None': 8, 'consumed:True': 717, 'consumed_by_ppo:False': 717, 'consumed_by_ppo:None': 8, 'emitted:False': 8, 'emitted:True': 717, 'factual_evidence_consumed_by_ppo:None': 8, 'factual_evidence_consumed_by_ppo:True': 717, 'invoked:None': 8, 'invoked:True': 717, 'parsed:None': 8, 'parsed:True': 717, 'persisted:None': 8, 'persisted:True': 717, 'posture_consumed_by_ppo:False': 717, 'posture_consumed_by_ppo:None': 8, 'recommendation_excluded_from_policy_input:None': 725}

## Entrega para a PPO

- Estados do carrier semântico: {'composition_record_unmatched': 8, 'gold:delivered_and_value_matched': 717, 'gold_before_interest:carrier_field_present_reference_unavailable': 717, 'hp:delivered_and_value_matched': 717, 'interest_if_resolved_now:delivered_and_value_matched': 717, 'level:delivered_and_value_matched': 717, 'loss_streak:delivered_and_value_matched': 717, 'matched': 717, 'stage:delivered_and_value_matched': 680, 'stage:delivered_value_mismatch': 37, 'stage:mismatch:adjacent_stage_boundary_lag': 37, 'win_streak:delivered_and_value_matched': 717, 'xp:delivered_and_value_matched': 717}
- Recomendação Strategic Planner → PPO: 717 não entregues diretamente
- Features Composition Intelligence → PPO: 717 decisões com features entregues
- Postura Economic Controller → PPO: 717 não entregues diretamente
- Evidências econômicas factuais → PPO: 717 decisões com fatos entregues

| Campo factual | Contagem por status de entrega e classificação de divergência |
|---|---|
| hp | {'hp:delivered_and_value_matched': 717} |
| gold | {'gold:delivered_and_value_matched': 717} |
| level | {'level:delivered_and_value_matched': 717} |
| stage | {'stage:delivered_and_value_matched': 680, 'stage:delivered_value_mismatch': 37, 'stage:mismatch:adjacent_stage_boundary_lag': 37} |
| xp | {'xp:delivered_and_value_matched': 717} |
| win_streak | {'win_streak:delivered_and_value_matched': 717} |
| loss_streak | {'loss_streak:delivered_and_value_matched': 717} |
| gold_before_interest | {'gold_before_interest:carrier_field_present_reference_unavailable': 717} |
| interest_if_resolved_now | {'interest_if_resolved_now:delivered_and_value_matched': 717} |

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
