# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **657**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 156; status={"context_matched":156,"identity_unavailable":43,"matched":114,"temporally_linked":87,"unavailable":41,"unmatched":183}.
- Cobertura de domínios: {"active_composition_and_core_units":{"not_observable":156},"board_bench_shop_and_unit_identity":{"present":156},"board_quality_and_positioning_evidence":{"not_observable":156},"economy_and_progression":{"present":156},"items_inventory_and_target_fit":{"present":156},"lineup_selection_entry_exit_and_deferred_units":{"not_observable":156},"strategic_direction_and_pivot_references":{"present":156},"unit_priorities_and_opportunity_costs":{"not_observable":156}}.
- action_evaluator_decision_metrics: {"decision_context_count":156,"evaluator_reason_counts":{"evaluator_comparison_unavailable":1},"evaluator_status_counts":{"available":155,"unavailable":1},"identity_mismatch_count":0,"matched_action_count":114,"ppo_action_count":657,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":1,"action_identity_unavailable":29,"action_source_unavailable":0,"action_without_context":542,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"context_identity_unavailable":0,"evaluator_available_for_action":114,"force….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.34210526315789475,"composition_identity_matched_count":1,"controller_execution_count":155,"correlated_action_count":114,"correlated_controller_execution_count":114,"correlated_status_counts":{"available":39,"insufficient_evidence":75},"decision_context_count":156,"execution_rate_over_correlated_actions":1.0,"posture_available_count":52,"records_with_identity":156,"schema_version":1,"status_counts":{"available":52,"insufficient_evidence":102,"not_evaluated":1,"stale":1}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":115,"correlated_status_counts":{"available":115},"identity_unavailable_count":0,"record_count":1157,"schema_version":1,"status_counts":{"available":1157}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"decision_context_count":156,"evaluator_reason_counts":{"evaluator_comparison_unavailable":1},"evaluator_status_counts":{"available":155,"unavailable":1},"identity_mismatch_count":0,"matched_action_count":114,"ppo_action_count":657,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":1,"action_identity_unavailable":29,"action_source_unavailable":0,"action_without_context":542,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"context_identity_unavailable":0,"evalu….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 76 decisões; 11 detalhadas; 65 omitidas; ações={"BUY":1,"BUY_XP":3,"CRAFT_AND_EQUIP":3,"MOVE_BENCH":2,"MOVE_BOARD":61,"PASS":6}.
- [Jogador 2](audit_contexto_player_2.md) — 57 decisões; 17 detalhadas; 40 omitidas; ações={"MOVE_BENCH":1,"MOVE_BOARD":56}.
- [Jogador 3](audit_contexto_player_3.md) — 112 decisões; 14 detalhadas; 98 omitidas; ações={"BUY":16,"BUY_XP":20,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":60,"MOVE_BOARD":1,"PASS":6}.
- [Jogador 4](audit_contexto_player_4.md) — 79 decisões; 17 detalhadas; 62 omitidas; ações={"BUY":3,"BUY_XP":1,"CRAFT_AND_EQUIP":3,"MOVE_BENCH":5,"MOVE_BOARD":62,"PASS":5}.
- [Jogador 5](audit_contexto_player_5.md) — 65 decisões; 18 detalhadas; 47 omitidas; ações={"MOVE_BENCH":1,"MOVE_BOARD":60,"PASS":4}.
- [Jogador 6](audit_contexto_player_6.md) — 65 decisões; 18 detalhadas; 47 omitidas; ações={"MOVE_BENCH":1,"MOVE_BOARD":63,"PASS":1}.
- [Jogador 7](audit_contexto_player_7.md) — 115 decisões; 17 detalhadas; 98 omitidas; ações={"BUY":13,"BUY_XP":7,"CRAFT_AND_EQUIP":6,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":63,"MOVE_BOARD":23,"PASS":1}.
- [Jogador 8](audit_contexto_player_8.md) — 88 decisões; 18 detalhadas; 70 omitidas; ações={"BUY":2,"BUY_XP":14,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":2,"MOVE_BOARD":54,"PASS":8}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
