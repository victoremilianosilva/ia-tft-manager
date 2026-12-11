# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **516**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 732; status={"context_matched":732,"identity_unavailable":242,"matched":1063,"stale":167,"temporally_linked":463,"unavailable":218,"unmatched":43}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":732},"board_bench_shop_and_unit_identity":{"present":732},"board_quality_and_positioning_evidence":{"present":732},"economy_and_progression":{"present":732},"items_inventory_and_target_fit":{"present":732},"lineup_selection_entry_exit_and_deferred_units":{"present":732},"strategic_direction_and_pivot_references":{"present":732},"unit_priorities_and_opportunity_costs":{"present":732}}.
- action_evaluator_decision_metrics: {"decision_context_count":732,"evaluator_reason_counts":{"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":724,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":506,"ppo_action_count":516,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":8,"action_identity_unavailable":2,"action_source_unavailable":0,"action_without_context":2,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"context_identity_unavailable":0,"evaluator_available_for_action":506,"forced_o….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.7766798418972332,"composition_identity_matched_count":495,"controller_execution_count":724,"correlated_action_count":506,"correlated_controller_execution_count":506,"correlated_status_counts":{"available":393,"insufficient_evidence":54,"stale":59},"decision_context_count":732,"execution_rate_over_correlated_actions":1.0,"posture_available_count":557,"records_with_identity":732,"schema_version":1,"status_counts":{"available":557,"insufficient_evidence":54,"not_evaluated":8,"stale":113}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":495,"correlated_status_counts":{"available":495},"identity_unavailable_count":0,"record_count":983,"schema_version":1,"status_counts":{"available":983}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"decision_context_count":732,"evaluator_reason_counts":{"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":724,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":506,"ppo_action_count":516,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":8,"action_identity_unavailable":2,"action_source_unavailable":0,"action_without_context":2,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"context_identity_unavailable":0,"evaluato….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 55 decisões; 10 detalhadas; 45 omitidas; ações={"BUY":14,"BUY_XP":26,"MOVE_BENCH":3,"MOVE_BOARD":12}.
- [Jogador 2](audit_contexto_player_2.md) — 79 decisões; 10 detalhadas; 69 omitidas; ações={"BUY":15,"BUY_XP":50,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":2,"MOVE_BOARD":11}.
- [Jogador 3](audit_contexto_player_3.md) — 47 decisões; 10 detalhadas; 37 omitidas; ações={"BUY":15,"BUY_XP":22,"MOVE_BENCH":3,"MOVE_BOARD":7}.
- [Jogador 4](audit_contexto_player_4.md) — 58 decisões; 10 detalhadas; 48 omitidas; ações={"BUY":18,"BUY_XP":27,"CRAFT_AND_EQUIP":5,"MOVE_BENCH":4,"MOVE_BOARD":1,"SELL":3}.
- [Jogador 5](audit_contexto_player_5.md) — 38 decisões; 10 detalhadas; 28 omitidas; ações={"BUY":9,"BUY_XP":1,"MOVE_BENCH":3,"MOVE_BOARD":25}.
- [Jogador 6](audit_contexto_player_6.md) — 86 decisões; 10 detalhadas; 76 omitidas; ações={"BUY":14,"BUY_XP":49,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":2,"MOVE_BOARD":19,"PASS":1}.
- [Jogador 7](audit_contexto_player_7.md) — 86 decisões; 10 detalhadas; 76 omitidas; ações={"BUY":15,"BUY_XP":49,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":3,"PASS":3,"SELL":8}.
- [Jogador 8](audit_contexto_player_8.md) — 67 decisões; 10 detalhadas; 57 omitidas; ações={"BUY":11,"BUY_XP":37,"MOVE_BENCH":3,"MOVE_BOARD":14,"PASS":1,"SELL":1}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
