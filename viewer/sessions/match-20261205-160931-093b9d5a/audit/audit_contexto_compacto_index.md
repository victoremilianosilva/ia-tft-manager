# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **725**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 688; status={"action_reference_missing":613,"context_matched":688,"identity_unavailable":1384,"unavailable":67}.
- Cobertura de domínios: {"active_composition_and_core_units":{"not_observable":688},"board_bench_shop_and_unit_identity":{"present":688},"board_quality_and_positioning_evidence":{"not_observable":688},"economy_and_progression":{"present":688},"items_inventory_and_target_fit":{"present":688},"lineup_selection_entry_exit_and_deferred_units":{"not_observable":688},"strategic_direction_and_pivot_references":{"present":688},"unit_priorities_and_opportunity_costs":{"not_observable":688}}.
- action_evaluator_decision_metrics: {"decision_context_count":688,"evaluator_reason_counts":{"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":680,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":613,"ppo_action_count":725,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":8,"action_identity_unavailable":104,"action_source_unavailable":0,"action_without_context":104,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"context_identity_unavailable":0,"evaluator_available_for_action":613,"forc….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.0,"composition_identity_matched_count":1,"controller_execution_count":680,"correlated_action_count":613,"correlated_controller_execution_count":613,"correlated_status_counts":{"insufficient_evidence":612,"stale":1},"decision_context_count":688,"execution_rate_over_correlated_actions":1.0,"posture_available_count":0,"records_with_identity":688,"schema_version":1,"status_counts":{"insufficient_evidence":679,"not_evaluated":8,"stale":1}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":406,"correlated_status_counts":{"available":406},"identity_unavailable_count":0,"record_count":1469,"schema_version":1,"status_counts":{"available":1469}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"decision_context_count":688,"evaluator_reason_counts":{"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":680,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":613,"ppo_action_count":725,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":8,"action_identity_unavailable":104,"action_source_unavailable":0,"action_without_context":104,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"context_identity_unavailable":0,"eval….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 96 decisões; 13 detalhadas; 83 omitidas; ações={"BUY":1,"BUY_XP":9,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":2,"MOVE_BOARD":66,"PASS":17}.
- [Jogador 2](audit_contexto_player_2.md) — 72 decisões; 13 detalhadas; 59 omitidas; ações={"BUY_XP":6,"MOVE_BENCH":1,"MOVE_BOARD":50,"PASS":15}.
- [Jogador 3](audit_contexto_player_3.md) — 111 decisões; 12 detalhadas; 99 omitidas; ações={"BUY":1,"BUY_XP":21,"CRAFT_AND_EQUIP":2,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":2,"MOVE_BOARD":70,"PASS":13}.
- [Jogador 4](audit_contexto_player_4.md) — 94 decisões; 13 detalhadas; 81 omitidas; ações={"BUY_XP":19,"CRAFT_AND_EQUIP":2,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":1,"MOVE_BOARD":59,"PASS":12}.
- [Jogador 5](audit_contexto_player_5.md) — 81 decisões; 13 detalhadas; 68 omitidas; ações={"BUY_XP":14,"CRAFT_AND_EQUIP":3,"MOVE_BENCH":1,"MOVE_BOARD":51,"PASS":12}.
- [Jogador 6](audit_contexto_player_6.md) — 75 decisões; 13 detalhadas; 62 omitidas; ações={"BUY_XP":9,"MOVE_BENCH":1,"MOVE_BOARD":49,"PASS":16}.
- [Jogador 7](audit_contexto_player_7.md) — 110 decisões; 12 detalhadas; 98 omitidas; ações={"BUY":1,"BUY_XP":28,"CRAFT_AND_EQUIP":2,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":2,"MOVE_BOARD":65,"PASS":10}.
- [Jogador 8](audit_contexto_player_8.md) — 86 decisões; 13 detalhadas; 73 omitidas; ações={"BUY_XP":17,"CRAFT_AND_EQUIP":3,"MOVE_BENCH":1,"MOVE_BOARD":53,"PASS":12}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
