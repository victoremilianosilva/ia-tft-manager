<!-- source: audit_comparacao_contextual_ppo_evaluator.md; part: 1/1 -->
# Comparação contextual PPO × Evaluator

- Contextos analisados: 761

## Avaliação ex-ante no mesmo estado

| Classificação | Decisões |
|---|---:|
| inconclusive_legality_evidence | 47 |
| inconclusive_state_or_identity | 447 |
| legal_action_kind_agreement | 155 |
| legal_action_kind_divergence_inconclusive | 112 |

- Contextos stale identificados pelo status de origem: 212.

### Status de disponibilidade do Evaluator

| Status | Contextos |
|---|---:|
| available | 541 |
| stale | 212 |
| unavailable | 8 |

### Motivos de alinhamento

- action_not_emitted_by_ppo_policy: 227
- evaluator_snapshot_unavailable_or_stale: 220
- exact_native_decision_identity: 314

Vantagem de legalidade não significa superioridade estratégica. Quando ambas as ações são legais e divergem, a conclusão permanece inconclusiva. Contextos stale ou sem identidade exata ficam fora da comparação ex-ante.

## Por tipo de ação PPO

| Ação | Classificação | Decisões |
|---|---|---:|
| BUY_UNIT | inconclusive_state_or_identity | 106 |
| BUY_UNIT | legal_action_kind_agreement | 21 |
| BUY_UNIT | legal_action_kind_divergence_inconclusive | 22 |
| DEPLOY_OR_MOVE | inconclusive_state_or_identity | 73 |
| DEPLOY_OR_MOVE | legal_action_kind_agreement | 126 |
| DEPLOY_OR_MOVE | legal_action_kind_divergence_inconclusive | 57 |
| HOLD | inconclusive_state_or_identity | 200 |
| HOLD | legal_action_kind_agreement | 8 |
| HOLD | legal_action_kind_divergence_inconclusive | 3 |
| SELL_UNIT | inconclusive_state_or_identity | 56 |
| SELL_UNIT | legal_action_kind_divergence_inconclusive | 30 |
| UNKNOWN | inconclusive_legality_evidence | 47 |
| UNKNOWN | inconclusive_state_or_identity | 12 |

## Por estratégia observada

| Estratégia | Classificação | Decisões |
|---|---|---:|
| EMERGENCY_INVESTMENT | inconclusive_legality_evidence | 22 |
| EMERGENCY_INVESTMENT | inconclusive_state_or_identity | 105 |
| EMERGENCY_INVESTMENT | legal_action_kind_agreement | 72 |
| EMERGENCY_INVESTMENT | legal_action_kind_divergence_inconclusive | 48 |
| PRESERVE_LOSS_STREAK | inconclusive_legality_evidence | 16 |
| PRESERVE_LOSS_STREAK | inconclusive_state_or_identity | 56 |
| PRESERVE_LOSS_STREAK | legal_action_kind_agreement | 42 |
| PRESERVE_LOSS_STREAK | legal_action_kind_divergence_inconclusive | 17 |
| PRESERVE_WIN_STREAK | inconclusive_legality_evidence | 7 |
| PRESERVE_WIN_STREAK | inconclusive_state_or_identity | 58 |
| PRESERVE_WIN_STREAK | legal_action_kind_agreement | 41 |
| PRESERVE_WIN_STREAK | legal_action_kind_divergence_inconclusive | 46 |
| STABILIZE_BOARD | inconclusive_legality_evidence | 2 |
| STABILIZE_BOARD | inconclusive_state_or_identity | 1 |
| STABILIZE_BOARD | legal_action_kind_divergence_inconclusive | 1 |
| UNKNOWN | inconclusive_state_or_identity | 227 |

## Por rodada

| Rodada | Classificação | Decisões |
|---:|---|---:|
| 1 | inconclusive_state_or_identity | 8 |
| 1 | legal_action_kind_agreement | 8 |
| 10 | inconclusive_state_or_identity | 15 |
| 10 | legal_action_kind_agreement | 8 |
| 10 | legal_action_kind_divergence_inconclusive | 1 |
| 11 | inconclusive_state_or_identity | 15 |
| 11 | legal_action_kind_agreement | 7 |
| 11 | legal_action_kind_divergence_inconclusive | 2 |
| 12 | inconclusive_state_or_identity | 15 |
| 12 | legal_action_kind_agreement | 7 |
| 12 | legal_action_kind_divergence_inconclusive | 2 |
| 13 | inconclusive_state_or_identity | 13 |
| 13 | legal_action_kind_agreement | 6 |
| 13 | legal_action_kind_divergence_inconclusive | 2 |
| 14 | inconclusive_state_or_identity | 14 |
| 14 | legal_action_kind_agreement | 6 |
| 14 | legal_action_kind_divergence_inconclusive | 2 |
| 15 | inconclusive_state_or_identity | 15 |
| 15 | legal_action_kind_agreement | 4 |
| 15 | legal_action_kind_divergence_inconclusive | 5 |
| 16 | inconclusive_legality_evidence | 1 |
| 16 | inconclusive_state_or_identity | 15 |
| 16 | legal_action_kind_agreement | 5 |
| 16 | legal_action_kind_divergence_inconclusive | 3 |
| 17 | inconclusive_state_or_identity | 15 |
| 17 | legal_action_kind_agreement | 5 |
| 17 | legal_action_kind_divergence_inconclusive | 4 |
| 18 | inconclusive_legality_evidence | 2 |
| 18 | inconclusive_state_or_identity | 15 |
| 18 | legal_action_kind_agreement | 3 |
| 18 | legal_action_kind_divergence_inconclusive | 4 |
| 19 | inconclusive_legality_evidence | 1 |
| 19 | inconclusive_state_or_identity | 15 |
| 19 | legal_action_kind_agreement | 5 |
| 19 | legal_action_kind_divergence_inconclusive | 3 |
| 2 | inconclusive_state_or_identity | 11 |
| 2 | legal_action_kind_agreement | 10 |
| 2 | legal_action_kind_divergence_inconclusive | 3 |
| 20 | inconclusive_legality_evidence | 1 |
| 20 | inconclusive_state_or_identity | 14 |
| 20 | legal_action_kind_agreement | 4 |
| 20 | legal_action_kind_divergence_inconclusive | 4 |
| 21 | inconclusive_state_or_identity | 15 |
| 21 | legal_action_kind_agreement | 5 |
| 21 | legal_action_kind_divergence_inconclusive | 4 |
| 22 | inconclusive_legality_evidence | 1 |
| 22 | inconclusive_state_or_identity | 11 |
| 22 | legal_action_kind_agreement | 2 |
| 22 | legal_action_kind_divergence_inconclusive | 4 |
| 23 | inconclusive_legality_evidence | 2 |
| 23 | inconclusive_state_or_identity | 10 |
| 23 | legal_action_kind_agreement | 1 |
| 23 | legal_action_kind_divergence_inconclusive | 4 |
| 24 | inconclusive_legality_evidence | 3 |
| 24 | inconclusive_state_or_identity | 9 |
| 24 | legal_action_kind_agreement | 1 |
| 24 | legal_action_kind_divergence_inconclusive | 7 |
| 25 | inconclusive_legality_evidence | 2 |
| 25 | inconclusive_state_or_identity | 10 |
| 25 | legal_action_kind_agreement | 2 |
| 25 | legal_action_kind_divergence_inconclusive | 3 |
| 26 | inconclusive_legality_evidence | 2 |
| 26 | inconclusive_state_or_identity | 11 |
| 26 | legal_action_kind_agreement | 2 |
| 26 | legal_action_kind_divergence_inconclusive | 3 |
| 27 | inconclusive_legality_evidence | 6 |
| 27 | inconclusive_state_or_identity | 9 |
| 27 | legal_action_kind_divergence_inconclusive | 5 |
| 28 | inconclusive_legality_evidence | 2 |
| 28 | inconclusive_state_or_identity | 9 |
| 28 | legal_action_kind_agreement | 2 |
| 28 | legal_action_kind_divergence_inconclusive | 2 |
| 29 | inconclusive_legality_evidence | 2 |
| 29 | inconclusive_state_or_identity | 9 |
| 29 | legal_action_kind_divergence_inconclusive | 4 |
| 3 | inconclusive_state_or_identity | 15 |
| 3 | legal_action_kind_agreement | 9 |
| 30 | inconclusive_legality_evidence | 4 |
| 30 | inconclusive_state_or_identity | 9 |
| 30 | legal_action_kind_divergence_inconclusive | 2 |
| 31 | inconclusive_legality_evidence | 3 |
| 31 | inconclusive_state_or_identity | 8 |
| 31 | legal_action_kind_agreement | 2 |
| 31 | legal_action_kind_divergence_inconclusive | 4 |
| 32 | inconclusive_legality_evidence | 3 |
| 32 | inconclusive_state_or_identity | 8 |
| 32 | legal_action_kind_divergence_inconclusive | 2 |
| 33 | inconclusive_legality_evidence | 7 |
| 33 | inconclusive_state_or_identity | 8 |
| 33 | legal_action_kind_divergence_inconclusive | 3 |
| 34 | inconclusive_legality_evidence | 2 |
| 34 | inconclusive_state_or_identity | 4 |
| 35 | inconclusive_legality_evidence | 1 |
| 35 | inconclusive_state_or_identity | 4 |
| 35 | legal_action_kind_divergence_inconclusive | 1 |
| 36 | inconclusive_state_or_identity | 4 |
| 36 | legal_action_kind_divergence_inconclusive | 2 |
| 37 | inconclusive_legality_evidence | 2 |
| 37 | inconclusive_state_or_identity | 4 |
| 38 | inconclusive_state_or_identity | 6 |
| 38 | legal_action_kind_agreement | 3 |
| 38 | legal_action_kind_divergence_inconclusive | 3 |
| 39 | inconclusive_state_or_identity | 6 |
| 39 | legal_action_kind_agreement | 2 |
| 39 | legal_action_kind_divergence_inconclusive | 4 |
| 4 | inconclusive_state_or_identity | 15 |
| 4 | legal_action_kind_agreement | 8 |
| 4 | legal_action_kind_divergence_inconclusive | 1 |
| 40 | inconclusive_state_or_identity | 6 |
| 40 | legal_action_kind_agreement | 2 |
| 40 | legal_action_kind_divergence_inconclusive | 4 |
| 41 | inconclusive_state_or_identity | 4 |
| 41 | legal_action_kind_agreement | 2 |
| 41 | legal_action_kind_divergence_inconclusive | 4 |
| 5 | inconclusive_state_or_identity | 15 |
| 5 | legal_action_kind_agreement | 6 |
| 5 | legal_action_kind_divergence_inconclusive | 3 |
| 6 | inconclusive_state_or_identity | 15 |
| 6 | legal_action_kind_agreement | 7 |
| 6 | legal_action_kind_divergence_inconclusive | 2 |
| 7 | inconclusive_state_or_identity | 14 |
| 7 | legal_action_kind_agreement | 6 |
| 7 | legal_action_kind_divergence_inconclusive | 3 |
| 8 | inconclusive_state_or_identity | 14 |
| 8 | legal_action_kind_agreement | 8 |
| 8 | legal_action_kind_divergence_inconclusive | 1 |
| 9 | inconclusive_state_or_identity | 15 |
| 9 | legal_action_kind_agreement | 7 |
| 9 | legal_action_kind_divergence_inconclusive | 2 |

## Por fase

| Fase | Classificação | Decisões |
|---|---|---:|
| unknown | inconclusive_legality_evidence | 47 |
| unknown | inconclusive_state_or_identity | 447 |
| unknown | legal_action_kind_agreement | 155 |
| unknown | legal_action_kind_divergence_inconclusive | 112 |

## Relação entre conjuntos de tipos de ação legais

| Relação | Decisões |
|---|---:|
| equal | 3 |
| ppo_superset | 311 |
| state_not_aligned | 447 |

## Comparação de posicionamento PPO × proposta nativa

| Resultado | Decisões |
|---|---:|
| divergence | 157 |
| inconclusive | 604 |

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
| 0 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | legal_action_kind_agreement |
| 1 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | legal_action_kind_agreement |
| 2 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | legal_action_kind_agreement |
| 3 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | legal_action_kind_agreement |
| 4 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | legal_action_kind_agreement |
| 5 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | legal_action_kind_agreement |
| 6 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | legal_action_kind_agreement |
| 7 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | legal_action_kind_agreement |
| 0 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#9:True:0.11249999999999999; 1#0:True:0.11249999999999999; 1#1:True:0.11249999999999999; 1#7:True:0.11249999999999999; 1#2:True:0.11249999999999999 | legal_action_kind_agreement |
| 1 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.18; 5#11:True:1.0605000000000002 | inconclusive_state_or_identity |
| 2 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#6:True:0.11249999999999999; 1#13:True:0.11249999999999999; 1#8:True:0.11249999999999999; 1#2:True:0.11249999999999999; 1#6:True:0.11249999999999999 | legal_action_kind_agreement |
| 3 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#13:True:-0.24300000000000002; 3#-1:True:-0.18; 5#7:True:0.3405 | inconclusive_state_or_identity |
| 4 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#4:True:0.11249999999999999; 1#17:True:0.0225; 1#6:True:0.11249999999999999; 1#11:True:0.11249999999999999 | legal_action_kind_agreement |
| 5 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#10:True:0.11249999999999999; 1#12:True:0.11249999999999999; 1#26:True:0.0225; 1#13:True:0.11249999999999999; 1#13:True:0.11249999999999999 | legal_action_kind_agreement |
| 6 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#10:True:-0.782; 3#-1:True:-0.18; 5#0:True:0.8795000000000001 | inconclusive_state_or_identity |
| 7 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#11:True:0.11249999999999999; 1#5:True:0.11249999999999999; 1#4:True:0.11249999999999999; 1#3:True:0.11249999999999999; 1#5:True:0.11249999999999999 | legal_action_kind_agreement |
| 0 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#0:True:0.045; 1#1:True:0.045; 1#7:True:0.045; 1#2:True:0.045 | legal_action_kind_divergence_inconclusive |
| 1 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#11:True:1.0605000000000002 | legal_action_kind_agreement |
| 2 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#6:True:0.9650000000000001 | legal_action_kind_agreement |
| 3 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#13:True:-0.333; 5#7:True:0.372 | legal_action_kind_agreement |
| 4 | 2 | MOVE_BENCH | 100.0/0/3 | MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0 | legal_action_kind_divergence_inconclusive |
| 5 | 2 | MOVE_BENCH | 100.0/0/3 | MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0 | legal_action_kind_divergence_inconclusive |
| 6 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#10:True:-0.8720000000000001; 5#0:True:0.911 | legal_action_kind_agreement |
| 7 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#3:True:-0.861; 5#11:True:0.9 | legal_action_kind_agreement |
| 0 | 2 | PASS | 100.0/1/3 | indisponível | 6#-1:True:0.0; 1#0:True:0.045; 1#1:True:0.045; 1#7:True:0.045; 1#2:True:0.045 | inconclusive_state_or_identity |
| 1 | 2 | MOVE_BENCH | 100.0/1/3 | indisponível | 6#-1:True:0.0; 5#11:True:0.921 | inconclusive_state_or_identity |
| 2 | 2 | MOVE_BENCH | 100.0/1/3 | indisponível | 6#-1:True:0.0; 5#6:True:0.393 | inconclusive_state_or_identity |
| 3 | 2 | MOVE_BENCH | 100.0/1/3 | indisponível | 6#-1:True:0.0; 1#13:True:-0.905; 5#7:True:0.9440000000000001 | inconclusive_state_or_identity |
| 4 | 2 | MOVE_BENCH | 100.0/0/3 | indisponível | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 5 | 2 | MOVE_BENCH | 100.0/0/3 | indisponível | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 6 | 2 | MOVE_BENCH | 100.0/1/3 | indisponível | 6#-1:True:0.0; 1#10:True:-0.905; 5#0:True:0.9440000000000001 | inconclusive_state_or_identity |
| 7 | 2 | MOVE_BENCH | 100.0/1/3 | indisponível | 6#-1:True:0.0; 1#3:True:-1.0005000000000002; 5#11:True:1.0395000000000003 | inconclusive_state_or_identity |
| 0 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#12:True:0.135; 1#18:True:0.075; 1#3:True:0.135; 1#5:True:0.135; 1#5:True:0.135 | legal_action_kind_agreement |
| 1 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.12; 5#11:True:0.593 | inconclusive_state_or_identity |
| 2 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.12; 5#6:True:0.393 | inconclusive_state_or_identity |
| 3 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.12; 5#7:True:0.9430000000000001 | inconclusive_state_or_identity |
| 4 | 3 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#26:True:-0.883; 3#-1:True:-0.18; 5#13:True:0.922 | inconclusive_state_or_identity |
| 5 | 3 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#24:True:-0.5329999999999999; 3#-1:True:-0.18; 5#2:True:0.572 | inconclusive_state_or_identity |
| 6 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.12; 5#0:True:0.9430000000000001 | inconclusive_state_or_identity |
| 7 | 3 | BUY | 100.0/3/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#3:True:-0.8805000000000003; 3#-1:True:-0.12; 5#11:True:0.9975000000000003 | inconclusive_state_or_identity |
| 0 | 3 | BUY | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#12:True:0.045; 1#3:True:0.045; 1#5:True:0.045; 1#5:True:0.045 | legal_action_kind_agreement |
| 1 | 3 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#11:True:0.593 | legal_action_kind_agreement |

## Resultados ex-post observados após a ação PPO

Os campos abaixo descrevem somente o que ocorreu após a ação PPO executada; não são contrafactuais para a recomendação do Evaluator.

| Jogador | Rodada | Seq. jogador | PPO | PPO params | Evaluator | Campeão evaluator | Classificação ex-ante | Reward observado | HP depois | Colocação depois |
|---:|---:|---:|---|---|---|---:|---|---:|---:|---:|
| 0 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | — | — | inconclusive_state_or_identity | 0.01809396967291832 | 100.0 | None |
| 1 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | — | — | inconclusive_state_or_identity | -0.0012451701331883669 | 100.0 | None |
| 2 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | — | — | inconclusive_state_or_identity | 0.025681883096694946 | 100.0 | None |
| 3 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | — | — | inconclusive_state_or_identity | 0.025681883096694946 | 100.0 | None |
| 4 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | — | — | inconclusive_state_or_identity | 0.023252759128808975 | 100.0 | None |
| 5 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | — | — | inconclusive_state_or_identity | -0.006626097485423088 | 100.0 | None |
| 6 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 26, 0, 0] | — | — | inconclusive_state_or_identity | 0.00916248094290495 | 100.0 | None |
| 7 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | — | — | inconclusive_state_or_identity | 0.025681883096694946 | 100.0 | None |
| 0 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | legal_action_kind_agreement | 0.0 | 100.0 | None |
| 1 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | legal_action_kind_agreement | 0.0 | 100.0 | None |
| 2 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | legal_action_kind_agreement | 0.0 | 100.0 | None |
| 3 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | legal_action_kind_agreement | 0.0 | 100.0 | None |
| 4 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | legal_action_kind_agreement | 0.0 | 100.0 | None |
| 5 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | legal_action_kind_agreement | 0.0 | 100.0 | None |
| 6 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | legal_action_kind_agreement | 0.0 | 100.0 | None |
| 7 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | legal_action_kind_agreement | 0.0 | 100.0 | None |
| 0 | 2 | 4 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 9 | legal_action_kind_agreement | 0.002291889861226082 | 100.0 | None |
| 1 | 2 | 4 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 11 | inconclusive_state_or_identity | -0.0009232374140992761 | 100.0 | None |
| 2 | 2 | 4 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 6 | legal_action_kind_agreement | 0.0058278292417526245 | 100.0 | None |
| 3 | 2 | 4 | BUY | [0, 1, 0, 0, 0, 0] | 5 | 7 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 4 | 2 | 4 | BUY | [0, 2, 0, 0, 0, 0] | 1 | 4 | legal_action_kind_agreement | 0.002291889861226082 | 100.0 | None |
| 5 | 2 | 4 | BUY | [0, 2, 0, 0, 0, 0] | 1 | 10 | legal_action_kind_agreement | 0.002291889861226082 | 100.0 | None |
| 6 | 2 | 4 | BUY | [0, 0, 0, 0, 0, 0] | 5 | — | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 7 | 2 | 4 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 11 | legal_action_kind_agreement | 0.0058278292417526245 | 100.0 | None |
| 0 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 26, 0, 0] | 1 | — | legal_action_kind_divergence_inconclusive | 0.005277404095977545 | 100.0 | None |
| 1 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 5 | 11 | legal_action_kind_agreement | 0.019295666366815567 | 100.0 | None |
| 2 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 5 | 6 | legal_action_kind_agreement | -0.007957697845995426 | 100.0 | None |
| 3 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 5 | 7 | legal_action_kind_agreement | -0.007957697845995426 | 100.0 | None |
| 4 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 6 | -1 | legal_action_kind_divergence_inconclusive | 0.00010927611583610997 | 100.0 | None |
| 5 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 6 | -1 | legal_action_kind_divergence_inconclusive | 0.00013693237269762903 | 100.0 | None |
| 6 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 26, 0, 0] | 5 | — | legal_action_kind_agreement | -0.0025833987165242434 | 100.0 | None |
| 7 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 5 | 11 | legal_action_kind_agreement | -0.026841219514608383 | 100.0 | None |
| 0 | 2 | 6 | PASS | [6, 0, 0, 0, 0, 0] | 1 | — | inconclusive_state_or_identity | — | 100.0 | None |
| 1 | 2 | 6 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | 5 | 11 | inconclusive_state_or_identity | — | 100.0 | None |
| 2 | 2 | 6 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | 5 | 6 | inconclusive_state_or_identity | — | 100.0 | None |
| 3 | 2 | 6 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | 5 | 7 | inconclusive_state_or_identity | — | 100.0 | None |
| 4 | 2 | 6 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | 6 | -1 | inconclusive_state_or_identity | — | 100.0 | None |
| 5 | 2 | 6 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | 6 | -1 | inconclusive_state_or_identity | — | 100.0 | None |
| 6 | 2 | 6 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | 5 | — | inconclusive_state_or_identity | — | 100.0 | None |
| 7 | 2 | 6 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | 5 | 11 | inconclusive_state_or_identity | — | 100.0 | None |
| 0 | 3 | 7 | BUY | [0, 1, 0, 0, 0, 0] | 1 | 12 | legal_action_kind_agreement | 0.002291889861226082 | 100.0 | None |
| 1 | 3 | 7 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 11 | inconclusive_state_or_identity | -0.0009232374140992761 | 100.0 | None |
| 2 | 3 | 7 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 6 | inconclusive_state_or_identity | -0.0009232374140992761 | 100.0 | None |
| 3 | 3 | 7 | BUY | [0, 2, 0, 0, 0, 0] | 5 | 7 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 4 | 3 | 7 | BUY | [0, 2, 0, 0, 0, 0] | 5 | 13 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 5 | 3 | 7 | BUY | [0, 4, 0, 0, 0, 0] | 5 | 2 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 6 | 3 | 7 | BUY | [0, 0, 0, 0, 0, 0] | 5 | — | inconclusive_state_or_identity | -0.0009232374140992761 | 100.0 | None |
| 7 | 3 | 7 | BUY | [0, 1, 0, 0, 0, 0] | 5 | 11 | inconclusive_state_or_identity | 0.002291889861226082 | 100.0 | None |
| 0 | 3 | 8 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 12 | legal_action_kind_agreement | 0.002291889861226082 | 100.0 | None |
| 1 | 3 | 8 | MOVE_BENCH | [3, 0, 0, 7, 0, 0] | 5 | 11 | legal_action_kind_agreement | 0.0026121039409190416 | 100.0 | None |

## Limitações

- Vantagem PPO/Evaluator neste relatório significa somente evidência de legalidade da ação no mesmo estado, não superioridade estratégica.
- A reconciliação dos conjuntos compara tipos de ação; a validade de parâmetros e campeões depende das evidências específicas preservadas por decisão.
- Divergências entre duas ações legais são inconclusivas sem um contrafactual independente.
- Reward, HP e colocação são resultados observados após a ação PPO; não estimam o resultado que a recomendação do Evaluator teria produzido.
- A recomendação do Evaluator nunca é tratada como label, verdade de referência ou alvo de treinamento.
