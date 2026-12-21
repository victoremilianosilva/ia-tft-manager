<!-- source: audit_reconciliacao_metricas.md; part: 1/1 -->
# Reconciliação de métricas da auditoria

- Estado da reconciliação de sequências: `distinct_scopes_not_expected_to_match`.

## Sequências por domínio

| Domínio | Origem | Lacunas | O que mede |
|---|---|---:|---|
| player_decision_sequence | decision_context_metrics | 51 | gaps within each player's PPO decision sequence |
| engine_global_sequence | integrated_audit_metrics | 0 | missing values in the global Engine event sequence |
| session_event_sequence | session_event_metrics | 0 | missing values in the persisted Viewer session-event sequence |

## Pareamento de decisões

| Métrica | Registros |
|---|---:|
| context_stream_record_count | 761 |
| policy_decision_context_count | 761 |
| context_stream_minus_policy_context_delta | 0 |
| ppo_action_count | 534 |
| total_action_event_count | 536 |
| forced_or_fallback_action_count | 2 |
| action_source_unavailable_count | indisponível |
| matched_action_count | 534 |
| native_v2_matched_action_count | 534 |
| legacy_matched_action_count | 0 |
| action_minus_matched_delta | 0 |
| unmatched_action_count | 0 |
| overmatched_action_count | 0 |
| identity_mismatch_count | 0 |
| origem da ação: forced_or_fallback | 2 |
| origem da ação: policy | 534 |
| reconciliação: action_context_identity_mismatch | 0 |
| reconciliação: action_context_identity_unavailable | 0 |
| reconciliação: action_identity_unavailable | 2 |
| reconciliação: action_source_unavailable | 0 |
| reconciliação: action_without_context | 0 |
| reconciliação: action_without_context_source_unknown | 0 |
| reconciliação: ambiguous_action_identity | 0 |
| reconciliação: ambiguous_context_identity | 0 |
| reconciliação: composition_identity_mismatch | 0 |
| reconciliação: composition_identity_unavailable | 8 |
| reconciliação: context_identity_unavailable | 0 |
| reconciliação: evaluator_available_for_action | 314 |
| reconciliação: forced_or_fallback_actions | 2 |
| reconciliação: forced_or_fallback_without_context | 2 |
| reconciliação: inference_without_action | 227 |
| reconciliação: legacy_identity_actions | 0 |
| reconciliação: legacy_identity_contexts | 0 |
| reconciliação: matched_context_action | 534 |
| reconciliação: native_v2_identity_actions | 534 |
| reconciliação: native_v2_identity_contexts | 761 |
| reconciliação: partial_native_identity_actions | 0 |
| reconciliação: partial_native_identity_contexts | 0 |
| reconciliação: policy_action_without_context | 0 |
| reconciliação: policy_actions | 534 |
| inferência sem ação: no_counterpart_for_player_sequence | 227 |

## Disponibilidade do Evaluator

- Contextos stale explicitamente identificados: 212.

| Status do contexto | Quantidade |
|---|---:|
| available | 541 |
| stale | 212 |
| unavailable | 8 |

### Status no correlator de decisão exata

| Status | Decisões |
|---|---:|
| available | 541 |
| stale | 212 |
| unavailable | 8 |

### Motivos reportados pelo correlator

- diagnostic_round_does_not_match_current_native_snapshot: 212
- evaluator_comparison_unavailable: 8

### Motivos de desalinhamento

- evaluator_snapshot_unavailable_or_stale: 220
- exact_native_decision_identity: 314
- ppo_action_not_exactly_correlated: 227

## Escopo e interpretação

- Lacunas de player_decision_sequence são calculadas separadamente por jogador e contam apenas sequências PPO observadas.
- Lacunas de engine_global_sequence pertencem ao contador global de eventos do Engine; não são o mesmo domínio da sequência local do jogador.
- Lacunas de session_event_sequence pertencem ao contador de persistência do Viewer.
- Esses contadores não devem ser somados nem comparados como se compartilhassem a mesma origem, início ou granularidade.
- O contador do stream de contexto e o número de policy_decision_context são exibidos separadamente; qualquer delta permanece visível para investigação.
- Decisões sem pareamento são detalhadas pelas categorias do reconciliation do correlator, além da diferença entre ações PPO e pares exatos; não são promovidas a pareamentos por proximidade temporal.
- Contagens de identidade native-v2 e legacy permanecem separadas; identidade legacy nunca é promovida a pareamento exato.
- Contextos stale permanecem indisponíveis para comparação ex-ante e nunca são tratados como dados válidos ou como zero.
