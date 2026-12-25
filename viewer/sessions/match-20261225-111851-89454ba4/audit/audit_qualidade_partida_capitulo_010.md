<!-- source: audit_comparacao_contextual_ppo_evaluator.md; part: 1/1 -->
# Comparação contextual PPO × Evaluator

- Contextos analisados: 1210

## Avaliação ex-ante no mesmo estado

| Classificação | Decisões |
|---|---:|
| inconclusive_legality_evidence | 58 |
| inconclusive_state_or_identity | 223 |
| legal_action_kind_agreement | 392 |
| legal_action_kind_divergence_inconclusive | 537 |

- Contextos stale identificados pelo status de origem: 0.

### Status de disponibilidade do Evaluator

| Status | Contextos |
|---|---:|
| available | 1202 |
| unavailable | 8 |

### Motivos de alinhamento

- action_not_emitted_by_ppo_policy: 215
- evaluator_snapshot_unavailable_or_stale: 8
- exact_native_decision_identity: 987

Vantagem de legalidade não significa superioridade estratégica. Quando ambas as ações são legais e divergem, a conclusão permanece inconclusiva. Contextos stale ou sem identidade exata ficam fora da comparação ex-ante.

## Cobertura de BUY_XP e HOLD

Classificação restrita a snapshots native-v2 com identidade exata e conjunto legal PPO disponível. Ausência não é tratada como ilegalidade; stale e comparação inconclusiva permanecem separados.

| Ação | Status de cobertura | Decisões |
|---|---|---:|
| BUY_XP | action_illegal | 51 |
| BUY_XP | candidate_eligible | 936 |
| BUY_XP | comparison_inconclusive | 223 |
| HOLD | candidate_eligible | 987 |
| HOLD | comparison_inconclusive | 223 |

### Motivos

- BUY_XP / action_absent_from_exact_ppo_legal_action_set: 51
- BUY_XP / action_not_emitted_by_ppo_policy: 215
- BUY_XP / candidate_present_and_eligible: 936
- BUY_XP / evaluator_comparison_unavailable: 8
- HOLD / action_not_emitted_by_ppo_policy: 215
- HOLD / candidate_present_and_eligible: 987
- HOLD / evaluator_comparison_unavailable: 8

## Por tipo de ação PPO

| Ação | Classificação | Decisões |
|---|---|---:|
| BUY_UNIT | legal_action_kind_agreement | 10 |
| BUY_UNIT | legal_action_kind_divergence_inconclusive | 44 |
| BUY_XP | legal_action_kind_divergence_inconclusive | 11 |
| DEPLOY_OR_MOVE | inconclusive_state_or_identity | 23 |
| DEPLOY_OR_MOVE | legal_action_kind_agreement | 382 |
| DEPLOY_OR_MOVE | legal_action_kind_divergence_inconclusive | 481 |
| HOLD | inconclusive_state_or_identity | 200 |
| SELL_UNIT | legal_action_kind_divergence_inconclusive | 1 |
| UNKNOWN | inconclusive_legality_evidence | 58 |

## Por estratégia observada

| Estratégia | Classificação | Decisões |
|---|---|---:|
| EMERGENCY_INVESTMENT | legal_action_kind_agreement | 3 |
| EMERGENCY_INVESTMENT | legal_action_kind_divergence_inconclusive | 1 |
| PRESERVE_LOSS_STREAK | inconclusive_legality_evidence | 29 |
| PRESERVE_LOSS_STREAK | inconclusive_state_or_identity | 8 |
| PRESERVE_LOSS_STREAK | legal_action_kind_agreement | 204 |
| PRESERVE_LOSS_STREAK | legal_action_kind_divergence_inconclusive | 187 |
| PRESERVE_WIN_STREAK | inconclusive_legality_evidence | 24 |
| PRESERVE_WIN_STREAK | legal_action_kind_agreement | 166 |
| PRESERVE_WIN_STREAK | legal_action_kind_divergence_inconclusive | 315 |
| STABILIZE_BOARD | inconclusive_legality_evidence | 5 |
| STABILIZE_BOARD | legal_action_kind_agreement | 19 |
| STABILIZE_BOARD | legal_action_kind_divergence_inconclusive | 34 |
| UNKNOWN | inconclusive_state_or_identity | 215 |

## Por rodada

| Rodada | Classificação | Decisões |
|---:|---|---:|
| 1 | inconclusive_state_or_identity | 16 |
| 10 | inconclusive_state_or_identity | 10 |
| 10 | legal_action_kind_agreement | 16 |
| 10 | legal_action_kind_divergence_inconclusive | 11 |
| 11 | inconclusive_legality_evidence | 3 |
| 11 | inconclusive_state_or_identity | 5 |
| 11 | legal_action_kind_agreement | 8 |
| 11 | legal_action_kind_divergence_inconclusive | 16 |
| 12 | inconclusive_state_or_identity | 7 |
| 12 | legal_action_kind_agreement | 18 |
| 12 | legal_action_kind_divergence_inconclusive | 13 |
| 13 | inconclusive_legality_evidence | 1 |
| 13 | inconclusive_state_or_identity | 8 |
| 13 | legal_action_kind_agreement | 10 |
| 13 | legal_action_kind_divergence_inconclusive | 13 |
| 14 | inconclusive_legality_evidence | 1 |
| 14 | inconclusive_state_or_identity | 7 |
| 14 | legal_action_kind_agreement | 16 |
| 14 | legal_action_kind_divergence_inconclusive | 14 |
| 15 | inconclusive_state_or_identity | 5 |
| 15 | legal_action_kind_agreement | 13 |
| 15 | legal_action_kind_divergence_inconclusive | 10 |
| 16 | inconclusive_legality_evidence | 2 |
| 16 | inconclusive_state_or_identity | 5 |
| 16 | legal_action_kind_agreement | 14 |
| 16 | legal_action_kind_divergence_inconclusive | 14 |
| 17 | inconclusive_legality_evidence | 2 |
| 17 | inconclusive_state_or_identity | 4 |
| 17 | legal_action_kind_agreement | 15 |
| 17 | legal_action_kind_divergence_inconclusive | 8 |
| 18 | inconclusive_state_or_identity | 7 |
| 18 | legal_action_kind_agreement | 13 |
| 18 | legal_action_kind_divergence_inconclusive | 18 |
| 19 | inconclusive_legality_evidence | 14 |
| 19 | inconclusive_state_or_identity | 8 |
| 19 | legal_action_kind_agreement | 9 |
| 19 | legal_action_kind_divergence_inconclusive | 9 |
| 2 | inconclusive_state_or_identity | 9 |
| 2 | legal_action_kind_agreement | 18 |
| 2 | legal_action_kind_divergence_inconclusive | 13 |
| 20 | inconclusive_state_or_identity | 9 |
| 20 | legal_action_kind_agreement | 12 |
| 20 | legal_action_kind_divergence_inconclusive | 14 |
| 21 | inconclusive_legality_evidence | 4 |
| 21 | inconclusive_state_or_identity | 7 |
| 21 | legal_action_kind_agreement | 9 |
| 21 | legal_action_kind_divergence_inconclusive | 16 |
| 22 | inconclusive_state_or_identity | 8 |
| 22 | legal_action_kind_agreement | 11 |
| 22 | legal_action_kind_divergence_inconclusive | 19 |
| 23 | inconclusive_state_or_identity | 6 |
| 23 | legal_action_kind_agreement | 5 |
| 23 | legal_action_kind_divergence_inconclusive | 19 |
| 24 | inconclusive_legality_evidence | 2 |
| 24 | inconclusive_state_or_identity | 7 |
| 24 | legal_action_kind_agreement | 10 |
| 24 | legal_action_kind_divergence_inconclusive | 16 |
| 25 | inconclusive_state_or_identity | 5 |
| 25 | legal_action_kind_agreement | 2 |
| 25 | legal_action_kind_divergence_inconclusive | 25 |
| 26 | inconclusive_legality_evidence | 5 |
| 26 | inconclusive_state_or_identity | 6 |
| 26 | legal_action_kind_agreement | 3 |
| 26 | legal_action_kind_divergence_inconclusive | 16 |
| 27 | inconclusive_legality_evidence | 2 |
| 27 | inconclusive_state_or_identity | 5 |
| 27 | legal_action_kind_agreement | 9 |
| 27 | legal_action_kind_divergence_inconclusive | 14 |
| 28 | inconclusive_state_or_identity | 3 |
| 28 | legal_action_kind_agreement | 10 |
| 28 | legal_action_kind_divergence_inconclusive | 12 |
| 29 | inconclusive_legality_evidence | 2 |
| 29 | inconclusive_state_or_identity | 4 |
| 29 | legal_action_kind_agreement | 9 |
| 29 | legal_action_kind_divergence_inconclusive | 12 |
| 3 | inconclusive_state_or_identity | 3 |
| 3 | legal_action_kind_agreement | 13 |
| 3 | legal_action_kind_divergence_inconclusive | 7 |
| 30 | inconclusive_legality_evidence | 1 |
| 30 | inconclusive_state_or_identity | 3 |
| 30 | legal_action_kind_agreement | 5 |
| 30 | legal_action_kind_divergence_inconclusive | 17 |
| 31 | inconclusive_state_or_identity | 3 |
| 31 | legal_action_kind_agreement | 7 |
| 31 | legal_action_kind_divergence_inconclusive | 15 |
| 32 | inconclusive_state_or_identity | 4 |
| 32 | legal_action_kind_agreement | 5 |
| 32 | legal_action_kind_divergence_inconclusive | 15 |
| 33 | inconclusive_legality_evidence | 4 |
| 33 | inconclusive_state_or_identity | 3 |
| 33 | legal_action_kind_agreement | 2 |
| 33 | legal_action_kind_divergence_inconclusive | 12 |
| 34 | inconclusive_state_or_identity | 3 |
| 34 | legal_action_kind_divergence_inconclusive | 15 |
| 35 | inconclusive_state_or_identity | 1 |
| 35 | legal_action_kind_divergence_inconclusive | 14 |
| 36 | inconclusive_state_or_identity | 2 |
| 36 | legal_action_kind_divergence_inconclusive | 14 |
| 37 | inconclusive_state_or_identity | 2 |
| 37 | legal_action_kind_divergence_inconclusive | 14 |
| 38 | inconclusive_state_or_identity | 2 |
| 38 | legal_action_kind_agreement | 2 |
| 38 | legal_action_kind_divergence_inconclusive | 12 |
| 39 | inconclusive_state_or_identity | 2 |
| 39 | legal_action_kind_agreement | 5 |
| 39 | legal_action_kind_divergence_inconclusive | 9 |
| 4 | inconclusive_state_or_identity | 5 |
| 4 | legal_action_kind_agreement | 19 |
| 4 | legal_action_kind_divergence_inconclusive | 9 |
| 40 | inconclusive_legality_evidence | 1 |
| 40 | inconclusive_state_or_identity | 2 |
| 40 | legal_action_kind_agreement | 6 |
| 40 | legal_action_kind_divergence_inconclusive | 7 |
| 41 | inconclusive_state_or_identity | 1 |
| 41 | legal_action_kind_agreement | 2 |
| 41 | legal_action_kind_divergence_inconclusive | 7 |
| 42 | inconclusive_state_or_identity | 2 |
| 42 | legal_action_kind_agreement | 6 |
| 42 | legal_action_kind_divergence_inconclusive | 6 |
| 43 | inconclusive_legality_evidence | 1 |
| 43 | inconclusive_state_or_identity | 2 |
| 43 | legal_action_kind_agreement | 3 |
| 43 | legal_action_kind_divergence_inconclusive | 8 |
| 44 | inconclusive_state_or_identity | 2 |
| 44 | legal_action_kind_agreement | 5 |
| 44 | legal_action_kind_divergence_inconclusive | 7 |
| 5 | inconclusive_legality_evidence | 2 |
| 5 | inconclusive_state_or_identity | 4 |
| 5 | legal_action_kind_agreement | 22 |
| 6 | inconclusive_legality_evidence | 9 |
| 6 | inconclusive_state_or_identity | 8 |
| 6 | legal_action_kind_agreement | 11 |
| 6 | legal_action_kind_divergence_inconclusive | 12 |
| 7 | inconclusive_state_or_identity | 8 |
| 7 | legal_action_kind_agreement | 20 |
| 7 | legal_action_kind_divergence_inconclusive | 10 |
| 8 | inconclusive_legality_evidence | 2 |
| 8 | inconclusive_state_or_identity | 6 |
| 8 | legal_action_kind_agreement | 13 |
| 8 | legal_action_kind_divergence_inconclusive | 13 |
| 9 | inconclusive_state_or_identity | 4 |
| 9 | legal_action_kind_agreement | 16 |
| 9 | legal_action_kind_divergence_inconclusive | 12 |

## Por fase

| Fase | Classificação | Decisões |
|---|---|---:|
| unknown | inconclusive_legality_evidence | 58 |
| unknown | inconclusive_state_or_identity | 223 |
| unknown | legal_action_kind_agreement | 392 |
| unknown | legal_action_kind_divergence_inconclusive | 537 |

## Relação entre conjuntos de tipos de ação legais

| Relação | Decisões |
|---|---:|
| equal | 17 |
| ppo_superset | 970 |
| state_not_aligned | 223 |

## Comparação de posicionamento PPO × proposta nativa

| Resultado | Decisões |
|---|---:|
| divergence | 454 |
| inconclusive | 756 |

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
| 0 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 1 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 2 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 3 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 4 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 5 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 6 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 7 | 1 | PASS | 100.0/0/2 | MOVE_BOARD, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 0 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#9:True:0.11249999999999999; 1#0:True:0.11249999999999999; 1#1:True:0.11249999999999999; 1#7:True:0.11249999999999999; 1#2:True:0.11249999999999999 | legal_action_kind_agreement |
| 1 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 3#-1:True:-0.18; 5#11:True:1.1430000000000002 | legal_action_kind_divergence_inconclusive |
| 2 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#6:True:0.11249999999999999; 1#13:True:0.11249999999999999; 1#8:True:0.11249999999999999; 1#2:True:0.11249999999999999; 1#6:True:0.11249999999999999 | legal_action_kind_agreement |
| 3 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#13:True:-0.40800000000000003; 3#-1:True:-0.18; 5#7:True:0.5055000000000001 | legal_action_kind_divergence_inconclusive |
| 4 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#4:True:0.11249999999999999; 1#17:True:0.0225; 1#6:True:0.11249999999999999; 1#11:True:0.11249999999999999 | legal_action_kind_agreement |
| 5 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#10:True:0.11249999999999999; 1#12:True:0.11249999999999999; 1#26:True:0.0225; 1#13:True:0.11249999999999999; 1#13:True:0.11249999999999999 | legal_action_kind_agreement |
| 6 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#10:True:-0.40800000000000003; 3#-1:True:-0.18; 5#0:True:0.5055000000000001 | legal_action_kind_divergence_inconclusive |
| 7 | 2 | BUY | 100.0/2/3 | BUY, REROLL, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#11:True:0.11249999999999999; 1#5:True:0.11249999999999999; 1#4:True:0.11249999999999999; 1#3:True:0.11249999999999999; 1#5:True:0.11249999999999999 | legal_action_kind_agreement |
| 0 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#9:True:-0.861; 5#2:True:0.9 | legal_action_kind_agreement |
| 1 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0 | legal_action_kind_divergence_inconclusive |
| 2 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#6:True:0.9650000000000001 | legal_action_kind_agreement |
| 3 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#13:True:0.40700000000000003; 5#7:True:-0.40700000000000003 | legal_action_kind_agreement |
| 4 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#11:True:-0.905; 5#8:True:0.9440000000000001 | legal_action_kind_agreement |
| 5 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#12:True:-1.061; 5#10:True:1.1 | legal_action_kind_agreement |
| 6 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#10:True:0.4234999999999999; 5#0:True:-0.4234999999999999 | legal_action_kind_agreement |
| 7 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#3:True:-0.861; 5#11:True:0.9 | legal_action_kind_agreement |
| 0 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#9:True:-1.0830000000000002; 5#2:True:1.1220000000000003 | legal_action_kind_agreement |
| 1 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0 | legal_action_kind_divergence_inconclusive |
| 2 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#6:True:0.558 | legal_action_kind_agreement |
| 3 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#7:True:0.40700000000000003; 5#13:True:-0.40700000000000003 | legal_action_kind_agreement |
| 4 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#11:True:-0.49800000000000005; 5#8:True:0.537 | legal_action_kind_agreement |
| 5 | 2 | BUY | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#12:True:-0.9895; 5#10:True:1.0285000000000002 | legal_action_kind_divergence_inconclusive |
| 6 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#10:True:-0.021999999999999797; 5#0:True:0.021999999999999797 | legal_action_kind_agreement |
| 7 | 2 | MOVE_BENCH | 100.0/1/3 | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 1#3:True:-1.0830000000000002; 5#11:True:1.1220000000000003 | legal_action_kind_agreement |
| 0 | 2 | BUY | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#9:True:-1.0830000000000002; 5#2:True:1.1220000000000003 | legal_action_kind_divergence_inconclusive |
| 1 | 2 | BUY | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0 | legal_action_kind_divergence_inconclusive |
| 2 | 2 | BUY | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 5#6:True:0.558 | legal_action_kind_divergence_inconclusive |
| 3 | 2 | BUY | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 5#7:True:-0.17600000000000005; 5#13:True:0.17600000000000005 | legal_action_kind_divergence_inconclusive |
| 4 | 2 | BUY | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#11:True:-0.49800000000000005; 5#8:True:0.537 | legal_action_kind_divergence_inconclusive |
| 5 | 2 | MOVE_BENCH | 100.0/0/3 | MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#10:True:0.12850000000000006; 5#12:True:-0.12850000000000006 | inconclusive_state_or_identity |
| 6 | 2 | BUY | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 5#10:True:0.7610000000000002; 5#0:True:-0.7610000000000002 | legal_action_kind_divergence_inconclusive |
| 7 | 2 | BUY | 100.0/1/3 | BUY, MOVE_BOARD, PASS | 6#-1:True:0.0; 1#3:True:-1.0830000000000002; 5#11:True:1.1220000000000003 | legal_action_kind_divergence_inconclusive |
| 0 | 2 | PASS | 100.0/0/3 | MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0; 5#2:True:0.2220000000000002; 5#9:True:-0.2220000000000002 | inconclusive_state_or_identity |
| 1 | 2 | PASS | 100.0/0/3 | MOVE_BENCH, MOVE_BOARD, SELL, PASS | 6#-1:True:0.0 | inconclusive_state_or_identity |

## Resultados ex-post observados após a ação PPO

Os campos abaixo descrevem somente o que ocorreu após a ação PPO executada; não são contrafactuais para a recomendação do Evaluator.

| Jogador | Rodada | Seq. jogador | PPO | PPO params | Evaluator | Campeão evaluator | Classificação ex-ante | Reward observado | HP depois | Colocação depois |
|---:|---:|---:|---|---|---|---:|---|---:|---:|---:|
| 0 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | — | — | inconclusive_state_or_identity | 0.019600996747612953 | 100.0 | None |
| 1 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | — | — | inconclusive_state_or_identity | -0.011195768602192402 | 100.0 | None |
| 2 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | — | — | inconclusive_state_or_identity | 0.027135441079735756 | 100.0 | None |
| 3 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | — | — | inconclusive_state_or_identity | 0.027135441079735756 | 100.0 | None |
| 4 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | — | — | inconclusive_state_or_identity | 0.02472537010908127 | 100.0 | None |
| 5 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | — | — | inconclusive_state_or_identity | -0.016481764614582062 | 100.0 | None |
| 6 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | — | — | inconclusive_state_or_identity | 0.027135441079735756 | 100.0 | None |
| 7 | 1 | 1 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | — | — | inconclusive_state_or_identity | 0.027135441079735756 | 100.0 | None |
| 0 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 1 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 2 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 3 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 4 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 5 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 6 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 7 | 1 | 2 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 0 | 2 | 3 | BUY | [0, 4, 0, 0, 0, 0] | 1 | 9 | legal_action_kind_agreement | 0.0058278292417526245 | 100.0 | None |
| 1 | 2 | 3 | BUY | [0, 4, 0, 0, 0, 0] | 5 | 11 | legal_action_kind_divergence_inconclusive | 0.010831069201231003 | 100.0 | None |
| 2 | 2 | 3 | BUY | [0, 4, 0, 0, 0, 0] | 1 | 6 | legal_action_kind_agreement | 0.0058278292417526245 | 100.0 | None |
| 3 | 2 | 3 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 7 | legal_action_kind_divergence_inconclusive | 0.0058278292417526245 | 100.0 | None |
| 4 | 2 | 3 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 4 | legal_action_kind_agreement | 0.0058278292417526245 | 100.0 | None |
| 5 | 2 | 3 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 10 | legal_action_kind_agreement | 0.0058278292417526245 | 100.0 | None |
| 6 | 2 | 3 | BUY | [0, 3, 0, 0, 0, 0] | 5 | — | legal_action_kind_divergence_inconclusive | 0.0058278292417526245 | 100.0 | None |
| 7 | 2 | 3 | BUY | [0, 0, 0, 0, 0, 0] | 1 | 11 | legal_action_kind_agreement | 0.0058278292417526245 | 100.0 | None |
| 0 | 2 | 4 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | 5 | 2 | legal_action_kind_agreement | -0.03495355695486069 | 100.0 | None |
| 1 | 2 | 4 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | 6 | -1 | legal_action_kind_divergence_inconclusive | 0.0 | 100.0 | None |
| 2 | 2 | 4 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | 5 | 6 | legal_action_kind_agreement | -0.007957697845995426 | 100.0 | None |
| 3 | 2 | 4 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | 5 | 13 | legal_action_kind_agreement | -0.0025833987165242434 | 100.0 | None |
| 4 | 2 | 4 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | 5 | 8 | legal_action_kind_agreement | 0.0 | 100.0 | None |
| 5 | 2 | 4 | MOVE_BENCH | [3, 0, 0, 12, 0, 0] | 5 | 10 | legal_action_kind_agreement | 0.010202761739492416 | 100.0 | None |
| 6 | 2 | 4 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | 5 | 10 | legal_action_kind_agreement | -0.03720103204250336 | 100.0 | None |
| 7 | 2 | 4 | MOVE_BENCH | [3, 0, 0, 6, 0, 0] | 5 | 11 | legal_action_kind_agreement | -0.03720103204250336 | 100.0 | None |
| 0 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 12, 0, 0] | 5 | 2 | legal_action_kind_agreement | 0.027619043365120888 | 100.0 | None |
| 1 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 12, 0, 0] | 6 | -1 | legal_action_kind_divergence_inconclusive | 0.002175266621634364 | 100.0 | None |
| 2 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 12, 0, 0] | 5 | 6 | legal_action_kind_agreement | 0.01201055571436882 | 100.0 | None |
| 3 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 12, 0, 0] | 5 | 7 | legal_action_kind_agreement | 0.00707295723259449 | 100.0 | None |
| 4 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 12, 0, 0] | 5 | 8 | legal_action_kind_agreement | 0.006668316200375557 | 100.0 | None |
| 5 | 2 | 5 | BUY | [0, 1, 0, 0, 0, 0] | 5 | 10 | legal_action_kind_divergence_inconclusive | 0.0058278292417526245 | 100.0 | None |
| 6 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 12, 0, 0] | 5 | — | legal_action_kind_agreement | 0.026376528665423393 | 100.0 | None |
| 7 | 2 | 5 | MOVE_BENCH | [3, 0, 0, 12, 0, 0] | 5 | 11 | legal_action_kind_agreement | 0.026376528665423393 | 100.0 | None |
| 0 | 2 | 6 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 2 | legal_action_kind_divergence_inconclusive | 0.0058278292417526245 | 100.0 | None |
| 1 | 2 | 6 | BUY | [0, 0, 0, 0, 0, 0] | 6 | -1 | legal_action_kind_divergence_inconclusive | 0.002291889861226082 | 100.0 | None |
| 2 | 2 | 6 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 6 | legal_action_kind_divergence_inconclusive | 0.010831069201231003 | 100.0 | None |
| 3 | 2 | 6 | BUY | [0, 1, 0, 0, 0, 0] | 5 | 13 | legal_action_kind_divergence_inconclusive | 0.002291889861226082 | 100.0 | None |
| 4 | 2 | 6 | BUY | [0, 4, 0, 0, 0, 0] | 5 | 8 | legal_action_kind_divergence_inconclusive | 0.0058278292417526245 | 100.0 | None |
| 5 | 2 | 6 | MOVE_BENCH | [3, 0, 0, 21, 0, 0] | 5 | 10 | inconclusive_state_or_identity | 0.004530066624283791 | 100.0 | None |
| 6 | 2 | 6 | BUY | [0, 0, 0, 0, 0, 0] | 5 | 10 | legal_action_kind_divergence_inconclusive | 0.002291889861226082 | 100.0 | None |
| 7 | 2 | 6 | BUY | [0, 3, 0, 0, 0, 0] | 5 | 11 | legal_action_kind_divergence_inconclusive | 0.0058278292417526245 | 100.0 | None |
| 0 | 2 | 7 | PASS | [6, 0, 0, 0, 0, 0] | 5 | 2 | inconclusive_state_or_identity | 0.0 | 100.0 | None |
| 1 | 2 | 7 | PASS | [6, 0, 0, 0, 0, 0] | 6 | -1 | inconclusive_state_or_identity | 0.0 | 100.0 | None |

## Limitações

- Vantagem PPO/Evaluator neste relatório significa somente evidência de legalidade da ação no mesmo estado, não superioridade estratégica.
- A reconciliação dos conjuntos compara tipos de ação; a validade de parâmetros e campeões depende das evidências específicas preservadas por decisão.
- Divergências entre duas ações legais são inconclusivas sem um contrafactual independente.
- Reward, HP e colocação são resultados observados após a ação PPO; não estimam o resultado que a recomendação do Evaluator teria produzido.
- A recomendação do Evaluator nunca é tratada como label, verdade de referência ou alvo de treinamento.
