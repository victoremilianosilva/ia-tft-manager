<!-- source: audit_comparacao_contextual_ppo_evaluator.md; part: 1/1 -->
# Comparação contextual PPO × Evaluator

- Contextos analisados: 725

## Avaliação ex-ante no mesmo estado

| Classificação | Decisões |
|---|---:|
| inconclusive_legality_evidence | 41 |
| inconclusive_state_or_identity | 436 |
| legal_action_kind_agreement | 150 |
| legal_action_kind_divergence_inconclusive | 98 |

- Contextos stale identificados pelo status de origem: 204.

### Status de disponibilidade do Evaluator

| Status | Contextos |
|---|---:|
| available | 513 |
| stale | 204 |
| unavailable | 8 |

### Motivos de alinhamento

- evaluator_snapshot_unavailable_or_stale: 212
- exact_native_decision_identity: 289
- ppo_action_not_exactly_correlated: 224

Vantagem de legalidade não significa superioridade estratégica. Quando ambas as ações são legais e divergem, a conclusão permanece inconclusiva. Contextos stale ou sem identidade exata ficam fora da comparação ex-ante.

## Cobertura de BUY_XP e HOLD

Classificação restrita a snapshots native-v2 com identidade exata e conjunto legal PPO disponível. Ausência não é tratada como ilegalidade; stale e comparação inconclusiva permanecem separados.

| Ação | Status de cobertura | Decisões |
|---|---|---:|
| BUY_XP | action_illegal | 41 |
| BUY_XP | candidate_eligible | 248 |
| BUY_XP | comparison_inconclusive | 232 |
| BUY_XP | stale_context | 204 |
| HOLD | candidate_eligible | 289 |
| HOLD | comparison_inconclusive | 232 |
| HOLD | stale_context | 204 |

### Motivos

- BUY_XP / action_absent_from_exact_ppo_legal_action_set: 41
- BUY_XP / candidate_present_and_eligible: 248
- BUY_XP / diagnostic_round_does_not_match_current_native_snapshot: 204
- BUY_XP / evaluator_comparison_unavailable: 8
- BUY_XP / ppo_action_not_exactly_correlated: 224
- HOLD / candidate_present_and_eligible: 289
- HOLD / diagnostic_round_does_not_match_current_native_snapshot: 204
- HOLD / evaluator_comparison_unavailable: 8
- HOLD / ppo_action_not_exactly_correlated: 224

## Por tipo de ação PPO

| Ação | Classificação | Decisões |
|---|---|---:|
| BUY_UNIT | inconclusive_state_or_identity | 104 |
| BUY_UNIT | legal_action_kind_agreement | 24 |
| BUY_UNIT | legal_action_kind_divergence_inconclusive | 21 |
| DEPLOY_OR_MOVE | inconclusive_state_or_identity | 35 |
| DEPLOY_OR_MOVE | legal_action_kind_agreement | 118 |
| DEPLOY_OR_MOVE | legal_action_kind_divergence_inconclusive | 45 |
| HOLD | inconclusive_state_or_identity | 6 |
| HOLD | legal_action_kind_agreement | 8 |
| HOLD | legal_action_kind_divergence_inconclusive | 2 |
| SELL_UNIT | inconclusive_state_or_identity | 55 |
| SELL_UNIT | legal_action_kind_divergence_inconclusive | 30 |
| UNKNOWN | inconclusive_legality_evidence | 41 |
| UNKNOWN | inconclusive_state_or_identity | 236 |

## Por estratégia observada

| Estratégia | Classificação | Decisões |
|---|---|---:|
| EMERGENCY_INVESTMENT | inconclusive_legality_evidence | 23 |
| EMERGENCY_INVESTMENT | inconclusive_state_or_identity | 112 |
| EMERGENCY_INVESTMENT | legal_action_kind_agreement | 75 |
| EMERGENCY_INVESTMENT | legal_action_kind_divergence_inconclusive | 47 |
| PRESERVE_LOSS_STREAK | inconclusive_legality_evidence | 13 |
| PRESERVE_LOSS_STREAK | inconclusive_state_or_identity | 49 |
| PRESERVE_LOSS_STREAK | legal_action_kind_agreement | 35 |
| PRESERVE_LOSS_STREAK | legal_action_kind_divergence_inconclusive | 16 |
| PRESERVE_WIN_STREAK | inconclusive_legality_evidence | 5 |
| PRESERVE_WIN_STREAK | inconclusive_state_or_identity | 51 |
| PRESERVE_WIN_STREAK | legal_action_kind_agreement | 40 |
| PRESERVE_WIN_STREAK | legal_action_kind_divergence_inconclusive | 35 |
| unknown | inconclusive_state_or_identity | 224 |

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
| 24 | inconclusive_legality_evidence | 1 |
| 24 | inconclusive_state_or_identity | 9 |
| 24 | legal_action_kind_agreement | 1 |
| 24 | legal_action_kind_divergence_inconclusive | 5 |
| 25 | inconclusive_legality_evidence | 2 |
| 25 | inconclusive_state_or_identity | 10 |
| 25 | legal_action_kind_agreement | 1 |
| 25 | legal_action_kind_divergence_inconclusive | 4 |
| 26 | inconclusive_legality_evidence | 3 |
| 26 | inconclusive_state_or_identity | 11 |
| 26 | legal_action_kind_agreement | 2 |
| 26 | legal_action_kind_divergence_inconclusive | 2 |
| 27 | inconclusive_legality_evidence | 3 |
| 27 | inconclusive_state_or_identity | 9 |
| 27 | legal_action_kind_divergence_inconclusive | 3 |
| 28 | inconclusive_legality_evidence | 3 |
| 28 | inconclusive_state_or_identity | 9 |
| 28 | legal_action_kind_agreement | 1 |
| 28 | legal_action_kind_divergence_inconclusive | 2 |
| 29 | inconclusive_legality_evidence | 3 |
| 29 | inconclusive_state_or_identity | 9 |
| 29 | legal_action_kind_divergence_inconclusive | 3 |
| 3 | inconclusive_state_or_identity | 15 |
| 3 | legal_action_kind_agreement | 9 |
| 30 | inconclusive_legality_evidence | 3 |
| 30 | inconclusive_state_or_identity | 9 |
| 30 | legal_action_kind_agreement | 2 |
| 30 | legal_action_kind_divergence_inconclusive | 1 |
| 31 | inconclusive_legality_evidence | 2 |
| 31 | inconclusive_state_or_identity | 9 |
| 31 | legal_action_kind_agreement | 1 |
| 31 | legal_action_kind_divergence_inconclusive | 3 |
| 32 | inconclusive_legality_evidence | 2 |
| 32 | inconclusive_state_or_identity | 8 |
| 32 | legal_action_kind_agreement | 1 |
| 32 | legal_action_kind_divergence_inconclusive | 3 |
| 33 | inconclusive_legality_evidence | 4 |
| 33 | inconclusive_state_or_identity | 8 |
| 33 | legal_action_kind_agreement | 1 |
| 33 | legal_action_kind_divergence_inconclusive | 1 |
| 34 | inconclusive_legality_evidence | 2 |
| 34 | inconclusive_state_or_identity | 5 |
| 34 | legal_action_kind_divergence_inconclusive | 2 |
| 35 | inconclusive_legality_evidence | 2 |
| 35 | inconclusive_state_or_identity | 3 |
| 36 | inconclusive_state_or_identity | 3 |
| 36 | legal_action_kind_agreement | 1 |
| 36 | legal_action_kind_divergence_inconclusive | 1 |
| 37 | inconclusive_legality_evidence | 2 |
| 37 | inconclusive_state_or_identity | 3 |
| 38 | inconclusive_legality_evidence | 1 |
| 38 | inconclusive_state_or_identity | 4 |
| 38 | legal_action_kind_divergence_inconclusive | 3 |
| 39 | inconclusive_state_or_identity | 4 |
| 39 | legal_action_kind_divergence_inconclusive | 4 |
| 4 | inconclusive_state_or_identity | 15 |
| 4 | legal_action_kind_agreement | 8 |
| 4 | legal_action_kind_divergence_inconclusive | 1 |
| 40 | inconclusive_state_or_identity | 4 |
| 40 | legal_action_kind_agreement | 2 |
| 40 | legal_action_kind_divergence_inconclusive | 2 |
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
| unknown | inconclusive_legality_evidence | 41 |
| unknown | inconclusive_state_or_identity | 436 |
| unknown | legal_action_kind_agreement | 150 |
| unknown | legal_action_kind_divergence_inconclusive | 98 |

## Relação entre conjuntos de tipos de ação legais

| Relação | Decisões |
|---|---:|
| equal | 4 |
| ppo_superset | 285 |
| state_not_aligned | 436 |

## Comparação de posicionamento PPO × proposta nativa

| Resultado | Decisões |
|---|---:|
| divergence | 148 |
| inconclusive | 577 |

A comparação usa a identidade exata do snapshot nativo e só classifica correspondência/divergência de origem e destino. Evidência ausente ou desalinhada permanece inconclusiva; a proposta não é enviada à política.

## Identidade dos snapshots de combate

- Decisões avaliadas: 725
- Correlacionados por identidade nativa exata: 0
- Inconclusivos: 725

| Estado | Decisões |
|---|---:|
| missing | 725 |

### Motivos

- combat_snapshot_not_recorded: 725
Snapshots só são associados por identidade nativa explícita; proximidade temporal nunca substitui identidade.

### Proveniência e identidade observada

| Jogador | Round | Seq. esperada | Estado | Engine match | Seq. snapshot | Origem | Schema | Timestamp lógico | Motivo |
|---:|---:|---:|---|---|---:|---|---|---:|---|
| 0 | 1 | — | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 1 | — | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 1 | — | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 1 | — | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 1 | — | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 1 | — | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 1 | — | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 1 | — | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 1 | 1 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 1 | 1 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 1 | 1 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 1 | 1 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 1 | 1 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 1 | 1 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 1 | 1 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 1 | 1 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 2 | 4 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 2 | 4 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 2 | 4 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 2 | 4 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 2 | 4 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 2 | 4 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 2 | 4 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 2 | 4 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 2 | 5 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 2 | 5 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 2 | 5 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 2 | 5 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 2 | 5 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 2 | 5 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 2 | 5 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 2 | 5 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 2 | 6 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 2 | 6 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 2 | 6 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 2 | 6 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 2 | 6 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 2 | 6 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 2 | 6 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 2 | 6 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 3 | 8 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 3 | 8 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 3 | 8 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 3 | 8 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 3 | 8 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 3 | 8 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 3 | 8 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 3 | 8 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 3 | 9 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 3 | 9 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 3 | 9 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 3 | 9 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 3 | 9 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 3 | 9 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 3 | 9 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 3 | 9 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 3 | 10 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 3 | 10 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 3 | 10 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 3 | 10 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 3 | 10 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 3 | 10 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 3 | 10 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 3 | 10 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 4 | 12 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 4 | 12 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 4 | 12 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 4 | 12 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 4 | 12 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 4 | 12 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 4 | 12 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 4 | 12 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 4 | 13 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 4 | 13 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 4 | 13 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 4 | 13 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 4 | 13 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 4 | 13 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 4 | 13 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 4 | 13 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 4 | 14 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 4 | 14 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 4 | 14 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 4 | 14 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 4 | 14 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 4 | 14 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 4 | 14 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 4 | 14 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 5 | 16 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 5 | 16 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 5 | 16 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 5 | 16 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 4 | 5 | 16 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 5 | 5 | 16 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 6 | 5 | 16 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 7 | 5 | 16 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 0 | 5 | 17 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 1 | 5 | 17 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 2 | 5 | 17 | missing | — | — | — | — | — | combat_snapshot_not_recorded |
| 3 | 5 | 17 | missing | — | — | — | — | — | combat_snapshot_not_recorded |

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
| 0 | 2 | — | —/—/— | indisponível | 6#-1:True:0.0; 1#0:True:0.045; 1#1:True:0.045; 1#7:True:0.045; 1#2:True:0.045 | inconclusive_state_or_identity |
| 1 | 2 | — | —/—/— | indisponível | 6#-1:True:0.0; 5#11:True:0.921 | inconclusive_state_or_identity |
| 2 | 2 | — | —/—/— | indisponível | 6#-1:True:0.0; 5#6:True:0.393 | inconclusive_state_or_identity |
| 3 | 2 | — | —/—/— | indisponível | 6#-1:True:0.0; 1#13:True:-0.905; 5#7:True:0.9440000000000001 | inconclusive_state_or_identity |
| 4 | 2 | — | —/—/— | indisponível | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 5 | 2 | — | —/—/— | indisponível | 6#-1:True:0.0 | inconclusive_state_or_identity |
| 6 | 2 | — | —/—/— | indisponível | 6#-1:True:0.0; 1#10:True:-0.905; 5#0:True:0.9440000000000001 | inconclusive_state_or_identity |
| 7 | 2 | — | —/—/— | indisponível | 6#-1:True:0.0; 1#3:True:-1.0005000000000002; 5#11:True:1.0395000000000003 | inconclusive_state_or_identity |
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
| 0 | 2 | 6 | — | — | 1 | — | inconclusive_state_or_identity | — | None | None |
| 1 | 2 | 6 | — | — | 5 | 11 | inconclusive_state_or_identity | — | None | None |
| 2 | 2 | 6 | — | — | 5 | 6 | inconclusive_state_or_identity | — | None | None |
| 3 | 2 | 6 | — | — | 5 | 7 | inconclusive_state_or_identity | — | None | None |
| 4 | 2 | 6 | — | — | 6 | -1 | inconclusive_state_or_identity | — | None | None |
| 5 | 2 | 6 | — | — | 6 | -1 | inconclusive_state_or_identity | — | None | None |
| 6 | 2 | 6 | — | — | 5 | — | inconclusive_state_or_identity | — | None | None |
| 7 | 2 | 6 | — | — | 5 | 11 | inconclusive_state_or_identity | — | None | None |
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
