<!-- source: audit_comparacao_contextual_ppo_evaluator.md; part: 1/1 -->
# Comparação contextual PPO × Evaluator

- Contextos analisados: 685

## Avaliação ex-ante no mesmo estado

| Classificação | Decisões |
|---|---:|
| inconclusive_legality_evidence | 30 |
| inconclusive_state_or_identity | 474 |
| legal_action_kind_agreement | 96 |
| legal_action_kind_divergence_inconclusive | 85 |

- Contextos stale identificados pelo status de origem: 212.

### Status de disponibilidade do Evaluator

| Status | Contextos |
|---|---:|
| available | 465 |
| stale | 212 |
| unavailable | 8 |

### Motivos de alinhamento

- action_not_emitted_by_ppo_policy: 262
- evaluator_snapshot_unavailable_or_stale: 212
- exact_native_decision_identity: 211

Vantagem de legalidade não significa superioridade estratégica. Quando ambas as ações são legais e divergem, a conclusão permanece inconclusiva. Contextos stale ou sem identidade exata ficam fora da comparação ex-ante.

## Por tipo de ação PPO

| Ação | Classificação | Decisões |
|---|---|---:|
| BUY_UNIT | inconclusive_state_or_identity | 102 |
| BUY_UNIT | legal_action_kind_agreement | 26 |
| BUY_UNIT | legal_action_kind_divergence_inconclusive | 12 |
| DEPLOY_OR_MOVE | inconclusive_state_or_identity | 75 |
| DEPLOY_OR_MOVE | legal_action_kind_agreement | 69 |
| DEPLOY_OR_MOVE | legal_action_kind_divergence_inconclusive | 51 |
| HOLD | inconclusive_state_or_identity | 227 |
| HOLD | legal_action_kind_agreement | 1 |
| SELL_UNIT | inconclusive_state_or_identity | 55 |
| SELL_UNIT | legal_action_kind_divergence_inconclusive | 22 |
| UNKNOWN | inconclusive_legality_evidence | 30 |
| UNKNOWN | inconclusive_state_or_identity | 15 |

## Por estratégia observada

| Estratégia | Classificação | Decisões |
|---|---|---:|
| EMERGENCY_INVESTMENT | inconclusive_legality_evidence | 9 |
| EMERGENCY_INVESTMENT | inconclusive_state_or_identity | 104 |
| EMERGENCY_INVESTMENT | legal_action_kind_agreement | 49 |
| EMERGENCY_INVESTMENT | legal_action_kind_divergence_inconclusive | 32 |
| PRESERVE_LOSS_STREAK | inconclusive_legality_evidence | 11 |
| PRESERVE_LOSS_STREAK | inconclusive_state_or_identity | 53 |
| PRESERVE_LOSS_STREAK | legal_action_kind_agreement | 18 |
| PRESERVE_LOSS_STREAK | legal_action_kind_divergence_inconclusive | 22 |
| PRESERVE_WIN_STREAK | inconclusive_legality_evidence | 10 |
| PRESERVE_WIN_STREAK | inconclusive_state_or_identity | 55 |
| PRESERVE_WIN_STREAK | legal_action_kind_agreement | 29 |
| PRESERVE_WIN_STREAK | legal_action_kind_divergence_inconclusive | 31 |
| UNKNOWN | inconclusive_state_or_identity | 262 |

## Por rodada

| Rodada | Classificação | Decisões |
|---:|---|---:|
| 1 | inconclusive_state_or_identity | 8 |
| 10 | inconclusive_state_or_identity | 21 |
| 10 | legal_action_kind_divergence_inconclusive | 3 |
| 11 | inconclusive_state_or_identity | 15 |
| 11 | legal_action_kind_agreement | 7 |
| 11 | legal_action_kind_divergence_inconclusive | 2 |
| 12 | inconclusive_state_or_identity | 14 |
| 12 | legal_action_kind_agreement | 6 |
| 12 | legal_action_kind_divergence_inconclusive | 3 |
| 13 | inconclusive_state_or_identity | 13 |
| 13 | legal_action_kind_agreement | 6 |
| 13 | legal_action_kind_divergence_inconclusive | 2 |
| 14 | inconclusive_state_or_identity | 14 |
| 14 | legal_action_kind_divergence_inconclusive | 1 |
| 15 | inconclusive_state_or_identity | 15 |
| 15 | legal_action_kind_agreement | 5 |
| 15 | legal_action_kind_divergence_inconclusive | 4 |
| 16 | inconclusive_legality_evidence | 1 |
| 16 | inconclusive_state_or_identity | 15 |
| 16 | legal_action_kind_agreement | 2 |
| 16 | legal_action_kind_divergence_inconclusive | 6 |
| 17 | inconclusive_legality_evidence | 1 |
| 17 | inconclusive_state_or_identity | 15 |
| 17 | legal_action_kind_agreement | 2 |
| 17 | legal_action_kind_divergence_inconclusive | 6 |
| 18 | inconclusive_state_or_identity | 15 |
| 18 | legal_action_kind_divergence_inconclusive | 1 |
| 19 | inconclusive_legality_evidence | 3 |
| 19 | inconclusive_state_or_identity | 15 |
| 19 | legal_action_kind_agreement | 1 |
| 19 | legal_action_kind_divergence_inconclusive | 5 |
| 2 | inconclusive_state_or_identity | 11 |
| 2 | legal_action_kind_agreement | 10 |
| 2 | legal_action_kind_divergence_inconclusive | 3 |
| 20 | inconclusive_state_or_identity | 22 |
| 20 | legal_action_kind_agreement | 1 |
| 21 | inconclusive_legality_evidence | 1 |
| 21 | inconclusive_state_or_identity | 15 |
| 21 | legal_action_kind_agreement | 5 |
| 21 | legal_action_kind_divergence_inconclusive | 3 |
| 22 | inconclusive_state_or_identity | 15 |
| 22 | legal_action_kind_agreement | 1 |
| 23 | inconclusive_legality_evidence | 2 |
| 23 | inconclusive_state_or_identity | 16 |
| 23 | legal_action_kind_agreement | 3 |
| 23 | legal_action_kind_divergence_inconclusive | 3 |
| 24 | inconclusive_state_or_identity | 13 |
| 24 | legal_action_kind_agreement | 1 |
| 25 | inconclusive_state_or_identity | 13 |
| 25 | legal_action_kind_agreement | 3 |
| 25 | legal_action_kind_divergence_inconclusive | 5 |
| 26 | inconclusive_state_or_identity | 13 |
| 26 | legal_action_kind_divergence_inconclusive | 1 |
| 27 | inconclusive_legality_evidence | 1 |
| 27 | inconclusive_state_or_identity | 11 |
| 27 | legal_action_kind_divergence_inconclusive | 6 |
| 28 | inconclusive_legality_evidence | 3 |
| 28 | inconclusive_state_or_identity | 10 |
| 28 | legal_action_kind_agreement | 1 |
| 28 | legal_action_kind_divergence_inconclusive | 1 |
| 29 | inconclusive_legality_evidence | 3 |
| 29 | inconclusive_state_or_identity | 8 |
| 29 | legal_action_kind_divergence_inconclusive | 1 |
| 3 | inconclusive_state_or_identity | 23 |
| 3 | legal_action_kind_agreement | 1 |
| 30 | inconclusive_legality_evidence | 3 |
| 30 | inconclusive_state_or_identity | 8 |
| 30 | legal_action_kind_divergence_inconclusive | 1 |
| 31 | inconclusive_legality_evidence | 2 |
| 31 | inconclusive_state_or_identity | 6 |
| 31 | legal_action_kind_agreement | 3 |
| 31 | legal_action_kind_divergence_inconclusive | 1 |
| 32 | inconclusive_legality_evidence | 2 |
| 32 | inconclusive_state_or_identity | 6 |
| 32 | legal_action_kind_divergence_inconclusive | 1 |
| 33 | inconclusive_legality_evidence | 2 |
| 33 | inconclusive_state_or_identity | 6 |
| 33 | legal_action_kind_divergence_inconclusive | 1 |
| 34 | inconclusive_legality_evidence | 3 |
| 34 | inconclusive_state_or_identity | 6 |
| 34 | legal_action_kind_divergence_inconclusive | 3 |
| 35 | inconclusive_state_or_identity | 3 |
| 35 | legal_action_kind_divergence_inconclusive | 2 |
| 36 | inconclusive_legality_evidence | 2 |
| 36 | inconclusive_state_or_identity | 3 |
| 37 | inconclusive_state_or_identity | 2 |
| 37 | legal_action_kind_agreement | 1 |
| 38 | inconclusive_state_or_identity | 4 |
| 38 | legal_action_kind_divergence_inconclusive | 2 |
| 39 | inconclusive_state_or_identity | 4 |
| 39 | legal_action_kind_divergence_inconclusive | 2 |
| 4 | inconclusive_state_or_identity | 15 |
| 4 | legal_action_kind_agreement | 8 |
| 4 | legal_action_kind_divergence_inconclusive | 1 |
| 40 | inconclusive_legality_evidence | 1 |
| 40 | inconclusive_state_or_identity | 4 |
| 40 | legal_action_kind_divergence_inconclusive | 3 |
| 41 | inconclusive_state_or_identity | 3 |
| 41 | legal_action_kind_divergence_inconclusive | 4 |
| 5 | inconclusive_state_or_identity | 15 |
| 5 | legal_action_kind_agreement | 7 |
| 5 | legal_action_kind_divergence_inconclusive | 2 |
| 6 | inconclusive_state_or_identity | 15 |
| 6 | legal_action_kind_agreement | 7 |
| 6 | legal_action_kind_divergence_inconclusive | 2 |
| 7 | inconclusive_state_or_identity | 15 |
| 7 | legal_action_kind_agreement | 6 |
| 7 | legal_action_kind_divergence_inconclusive | 3 |
| 8 | inconclusive_state_or_identity | 15 |
| 8 | legal_action_kind_agreement | 1 |
| 9 | inconclusive_state_or_identity | 14 |
| 9 | legal_action_kind_agreement | 8 |
| 9 | legal_action_kind_divergence_inconclusive | 1 |

## Por fase

| Fase | Classificação | Decisões |
|---|---|---:|
| unknown | inconclusive_legality_evidence | 30 |
| unknown | inconclusive_state_or_identity | 474 |
| unknown | legal_action_kind_agreement | 96 |
| unknown | legal_action_kind_divergence_inconclusive | 85 |

## Relação entre conjuntos de tipos de ação legais

| Relação | Decisões |
|---|---:|
| equal | 3 |
| ppo_superset | 208 |
| state_not_aligned | 474 |

## Comparação de posicionamento PPO × proposta nativa

| Resultado | Decisões |
|---|---:|
| divergence | 88 |
| inconclusive | 597 |

A comparação usa a identidade exata do snapshot nativo e só classifica correspondência/divergência de origem e destino. Evidência ausente ou desalinhada permanece inconclusiva; a proposta não é enviada à política.

## Evidência contextual das decisões

| Jogador | Rodada | PPO | Estado antes (HP/ouro/nível) | Ações legais PPO | Alternativas Evaluator (ação/campeão/elegível/score) | Avaliação |
|---:|---:|---|---|---|---|---|
| 0 | 1 | MOVE_BENCH | 100.0/0/2 | MOVE_BENCH, SELL, PASS | indisponíveis | inconclusive_state_or_identity |
| 1 | 1 | MOVE_BENCH | 100.0/0/2 | MOVE_BENCH, SELL, PASS | indisponíveis | inconclusive_state_or_identity |
| 2 | 1 | MOVE_BENCH | 100.0/0/2 | MOVE_BENCH, SELL, PASS | indisponíveis | inconclusive_state_or_identity |
| 3 | 1 | MOVE_BENCH | 100.0/0/2 | MOVE_BENCH, SELL, PASS | indisponíveis | inconclusive_state_or_identity |
| 4 | 1 | MOVE_BENCH | 100.0/0/2 | MOVE_BENCH, SELL, PASS | indisponíveis | inconclusive_state_or_identity |
| 5 | 1 | MOVE_BENCH | 100.0/0/2 | MOVE_BENCH, SELL, PASS | indisponíveis | inconclusive_state_or_identity |
| 6 | 1 | MOVE_BENCH | 100.0/0/2 | MOVE_BENCH, SELL, PASS | indisponíveis | inconclusive_state_or_identity |
| 7 | 1 | MOVE_BENCH | 100.0/0/2 | MOVE_BENCH, SELL, PASS | indisponíveis | inconclusive_state_or_identity |
| 0 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#9:True:0.11249999999999999; 1#0:True:0.11249999999999999; 1#1:True:0.11249999999999999; 1#7:True:0.11249999999999999; 1#2:True:0.11249999999999999 | legal_action_kind_agreement |
| 1 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.18; 5#11:True:0.593 | inconclusive_state_or_identity |
| 2 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#6:True:0.11249999999999999; 1#13:True:0.11249999999999999; 1#8:True:0.11249999999999999; 1#2:True:0.11249999999999999; 1#6:True:0.11249999999999999 | legal_action_kind_agreement |
| 3 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#13:True:-0.793; 3#-1:True:-0.18; 5#7:True:0.8905000000000001 | inconclusive_state_or_identity |
| 4 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#4:True:0.11249999999999999; 1#17:True:0.0225; 1#6:True:0.11249999999999999; 1#11:True:0.11249999999999999 | legal_action_kind_agreement |
| 5 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#10:True:0.11249999999999999; 1#12:True:0.11249999999999999; 1#26:True:0.0225; 1#13:True:0.11249999999999999; 1#13:True:0.11249999999999999 | legal_action_kind_agreement |
| 6 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#10:True:-0.793; 3#-1:True:-0.18; 5#0:True:0.8905000000000001 | inconclusive_state_or_identity |
| 7 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#11:True:0.11249999999999999; 1#5:True:0.11249999999999999; 1#4:True:0.11249999999999999; 1#3:True:0.11249999999999999; 1#5:True:0.11249999999999999 | legal_action_kind_agreement |
| 0 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#0:True:0.045; 1#1:True:0.045; 1#7:True:0.045; 1#2:True:0.045 | legal_action_kind_divergence_inconclusive |
| 1 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#11:True:0.593 | legal_action_kind_agreement |
| 2 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#6:True:0.9650000000000001 | legal_action_kind_agreement |
| 3 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#13:True:-0.883; 5#7:True:0.922 | legal_action_kind_agreement |
| 4 | 2 | MOVE_BENCH | 100.0/0/3 | MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0 | legal_action_kind_divergence_inconclusive |
| 5 | 2 | MOVE_BENCH | 100.0/0/3 | MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0 | legal_action_kind_divergence_inconclusive |
| 6 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#10:True:-0.883; 5#0:True:0.922 | legal_action_kind_agreement |
| 7 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#3:True:-0.861; 5#11:True:0.9 | legal_action_kind_agreement |
| 0 | 2 | PASS | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#0:True:0.045; 1#1:True:0.045; 1#7:True:0.045; 1#2:True:0.045 | inconclusive_state_or_identity |
| 1 | 2 | PASS | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 5#11:True:0.593 | inconclusive_state_or_identity |
| 2 | 2 | PASS | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 5#6:True:0.393 | inconclusive_state_or_identity |
| 3 | 2 | PASS | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#13:True:-0.883; 5#7:True:0.922 | inconclusive_state_or_identity |
| 4 | 2 | PASS | 100.0/0/3 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 5 | 2 | PASS | 100.0/0/3 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 6 | 2 | PASS | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#10:True:-0.883; 5#0:True:0.922 | inconclusive_state_or_identity |
| 7 | 2 | PASS | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#3:True:-1.0005000000000002; 5#11:True:1.0395000000000003 | inconclusive_state_or_identity |
| 0 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#12:True:0.135; 1#18:True:0.075; 1#3:True:0.135; 1#5:True:0.135; 1#5:True:0.135 | legal_action_kind_agreement |
| 1 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.12; 5#11:True:0.593 | inconclusive_state_or_identity |
| 2 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.12; 5#6:True:0.393 | inconclusive_state_or_identity |
| 3 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.12; 5#7:True:0.9430000000000001 | inconclusive_state_or_identity |
| 4 | 3 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#26:True:-0.883; 3#-1:True:-0.18; 5#13:True:0.922 | inconclusive_state_or_identity |
| 5 | 3 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#24:True:-0.5329999999999999; 3#-1:True:-0.18; 5#2:True:0.572 | inconclusive_state_or_identity |
| 6 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.12; 5#0:True:0.9430000000000001 | inconclusive_state_or_identity |
| 7 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#3:True:-0.8805000000000003; 3#-1:True:-0.12; 5#11:True:0.9975000000000003 | inconclusive_state_or_identity |
| 0 | 3 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#12:True:0.045; 1#3:True:0.045; 1#5:True:0.045; 1#5:True:0.045 | inconclusive_state_or_identity |
| 1 | 3 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#11:True:0.593 | inconclusive_state_or_identity |
| 2 | 3 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#6:True:0.393 | inconclusive_state_or_identity |
| 3 | 3 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#7:True:0.9430000000000001 | inconclusive_state_or_identity |
| 4 | 3 | MOVE_BENCH | 100.0/0/3 | MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#26:False:0.0; 5#13:True:0.9430000000000001 | inconclusive_state_or_identity |
| 5 | 3 | MOVE_BENCH | 100.0/0/3 | MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#2:True:0.593 | inconclusive_state_or_identity |
| 6 | 3 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#0:True:0.9430000000000001 | inconclusive_state_or_identity |
| 7 | 3 | MOVE_BENCH | 100.0/2/3 | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#3:True:-0.9105000000000002; 3#-1:True:-0.18; 5#11:True:1.0080000000000002 | inconclusive_state_or_identity |
| 0 | 3 | PASS | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#12:True:0.045; 1#3:True:0.045; 1#5:True:0.045; 1#5:True:0.045 | inconclusive_state_or_identity |
| 1 | 3 | PASS | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 5#11:True:0.593 | inconclusive_state_or_identity |

## Resultados ex-post observados após a ação PPO

Os campos abaixo descrevem somente o que ocorreu após a ação PPO executada; não são contrafactuais para a recomendação do Evaluator.

| Jogador | Rodada | Seq. jogador | PPO | PPO params | Evaluator | Campeão evaluator | Classificação ex-ante | Reward observado | HP depois | Colocação depois |
|---:|---:|---:|---|---|---|---:|---|---:|---:|---:|
| 0 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | — | — | inconclusive_state_or_identity | -0.0002854402409866452 | 100.0 | None |
| 1 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | — | — | inconclusive_state_or_identity | 0.010486784391105175 | 100.0 | None |
| 2 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | — | — | inconclusive_state_or_identity | 0.007674001157283783 | 100.0 | None |
| 3 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | — | — | inconclusive_state_or_identity | 0.007674001157283783 | 100.0 | None |
| 4 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | — | — | inconclusive_state_or_identity | 0.005100714508444071 | 100.0 | None |
| 5 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | — | — | inconclusive_state_or_identity | 0.005130387376993895 | 100.0 | None |
| 6 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | — | — | inconclusive_state_or_identity | 0.007674001157283783 | 100.0 | None |
| 7 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | — | — | inconclusive_state_or_identity | 0.007674001157283783 | 100.0 | None |
| 0 | 2 | 2 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 9 | legal_action_kind_agreement | 0.002291889861226082 | 100.0 | None |
| 1 | 2 | 2 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 11 | inconclusive_state_or_identity | -0.0009232374140992761 | 100.0 | None |
| 2 | 2 | 2 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 6 | legal_action_kind_agreement | 0.0058278292417526245 | 100.0 | None |
| 3 | 2 | 2 | BUY | [0, 1, 0, 0, 0, 0] | 5 | 7 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 4 | 2 | 2 | BUY | [0, 2, 0, 0, 0, 0] | 1 | 4 | legal_action_kind_agreement | 0.002291889861226082 | 100.0 | None |
| 5 | 2 | 2 | BUY | [0, 2, 0, 0, 0, 0] | 1 | 10 | legal_action_kind_agreement | 0.002291889861226082 | 100.0 | None |
| 6 | 2 | 2 | BUY | [0, 0, 0, 0, 0, 0] | 5 | — | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 7 | 2 | 2 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 11 | legal_action_kind_agreement | 0.0058278292417526245 | 100.0 | None |
| 0 | 2 | 3 | MOVE_BENCH | [3, 0, 0, 26, 0, 0] | 1 | — | legal_action_kind_divergence_inconclusive | 0.011309442110359669 | 100.0 | None |
| 1 | 2 | 3 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 5 | 11 | legal_action_kind_agreement | 0.014672055840492249 | 100.0 | None |
| 2 | 2 | 3 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 5 | 6 | legal_action_kind_agreement | 0.014971657656133175 | 100.0 | None |
| 3 | 2 | 3 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 5 | 7 | legal_action_kind_agreement | 0.014971657656133175 | 100.0 | None |
| 4 | 2 | 3 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 6 | -1 | legal_action_kind_divergence_inconclusive | 0.019486287608742714 | 100.0 | None |
| 5 | 2 | 3 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 6 | -1 | legal_action_kind_divergence_inconclusive | -0.003301044926047325 | 100.0 | None |
| 6 | 2 | 3 | MOVE_BENCH | [3, 0, 0, 26, 0, 0] | 5 | — | legal_action_kind_agreement | 0.0024299677461385727 | 100.0 | None |
| 7 | 2 | 3 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 5 | 11 | legal_action_kind_agreement | -0.00020639770082198083 | 100.0 | None |
| 0 | 2 | 4 | PASS | [6, 0, 0, 0, 0, 0] | 1 | — | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 1 | 2 | 4 | PASS | [6, 0, 0, 0, 0, 0] | 5 | 11 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 2 | 2 | 4 | PASS | [6, 0, 0, 0, 0, 0] | 5 | 6 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 3 | 2 | 4 | PASS | [6, 0, 0, 0, 0, 0] | 5 | 7 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 4 | 2 | 4 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 5 | 2 | 4 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 6 | 2 | 4 | PASS | [6, 0, 0, 0, 0, 0] | 5 | — | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 7 | 2 | 4 | PASS | [6, 0, 0, 0, 0, 0] | 5 | 11 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 0 | 3 | 5 | BUY | [0, 1, 0, 0, 0, 0] | 1 | 12 | legal_action_kind_agreement | 0.002291889861226082 | 100.0 | None |
| 1 | 3 | 5 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 11 | inconclusive_state_or_identity | -0.0009232374140992761 | 100.0 | None |
| 2 | 3 | 5 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 6 | inconclusive_state_or_identity | -0.0009232374140992761 | 100.0 | None |
| 3 | 3 | 5 | BUY | [0, 2, 0, 0, 0, 0] | 5 | 7 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 4 | 3 | 5 | BUY | [0, 2, 0, 0, 0, 0] | 5 | 13 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 5 | 3 | 5 | BUY | [0, 4, 0, 0, 0, 0] | 5 | 2 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 6 | 3 | 5 | BUY | [0, 0, 0, 0, 0, 0] | 5 | — | inconclusive_state_or_identity | -0.0009232374140992761 | 100.0 | None |
| 7 | 3 | 5 | BUY | [0, 1, 0, 0, 0, 0] | 5 | 11 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 0 | 3 | 6 | MOVE_BENCH | [3, 0, 0, 22, 0, 0] | 1 | 12 | inconclusive_state_or_identity | 0.005030820611864328 | 100.0 | None |
| 1 | 3 | 6 | MOVE_BENCH | [3, 0, 0, 22, 0, 0] | 5 | 11 | inconclusive_state_or_identity | 0.003008113941177726 | 100.0 | None |
| 2 | 3 | 6 | MOVE_BENCH | [3, 0, 0, 22, 0, 0] | 5 | 6 | inconclusive_state_or_identity | -0.00028919128817506135 | 100.0 | None |
| 3 | 3 | 6 | MOVE_BENCH | [3, 0, 0, 22, 0, 0] | 5 | 7 | inconclusive_state_or_identity | 0.0039032429922372103 | 100.0 | None |
| 4 | 3 | 6 | MOVE_BENCH | [3, 0, 0, 22, 0, 0] | 5 | 13 | inconclusive_state_or_identity | -0.0005749121773988008 | 100.0 | None |
| 5 | 3 | 6 | MOVE_BENCH | [3, 0, 0, 22, 0, 0] | 5 | 2 | inconclusive_state_or_identity | 0.002930943388491869 | 100.0 | None |
| 6 | 3 | 6 | MOVE_BENCH | [3, 0, 0, 22, 0, 0] | 5 | — | inconclusive_state_or_identity | 0.0009984687203541398 | 100.0 | None |
| 7 | 3 | 6 | MOVE_BENCH | [3, 0, 0, 22, 0, 0] | 5 | 11 | inconclusive_state_or_identity | -0.0004086972330696881 | 100.0 | None |
| 0 | 3 | 7 | PASS | [6, 0, 0, 0, 0, 0] | 1 | 12 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 1 | 3 | 7 | PASS | [6, 0, 0, 0, 0, 0] | 5 | 11 | inconclusive_state_or_identity | 0.0 | 100.0 | None |

## Limitações

- Vantagem PPO/Evaluator neste relatório significa somente evidência de legalidade da ação no mesmo estado, não superioridade estratégica.
- A reconciliação dos conjuntos compara tipos de ação; a validade de parâmetros e campeões depende das evidências específicas preservadas por decisão.
- Divergências entre duas ações legais são inconclusivas sem um contrafactual independente.
- Reward, HP e colocação são resultados observados após a ação PPO; não estimam o resultado que a recomendação do Evaluator teria produzido.
- A recomendação do Evaluator nunca é tratada como label, verdade de referência ou alvo de treinamento.
