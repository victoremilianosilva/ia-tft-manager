# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **536**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 761; status={"available":644,"context_matched":761,"controller_shadow_available":753,"controller_shadow_unavailable":8,"identity_unavailable":251,"matched":1170,"stale":109,"strategy_available":761,"target_level_available":385,"target_level_stale":259,"target_level_unavailable":117,"temporally_linked":488,"unavailable":344,"unmatched":38}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":761},"board_bench_shop_and_unit_identity":{"present":761},"board_quality_and_positioning_evidence":{"present":761},"economy_and_progression":{"present":761},"items_inventory_and_target_fit":{"present":761},"lineup_selection_entry_exit_and_deferred_units":{"present":761},"strategic_direction_and_pivot_references":{"present":761},"unit_priorities_and_opportunity_costs":{"present":761}}.
- action_evaluator_decision_metrics: {"decision_context_count":761,"evaluator_reason_counts":{"diagnostic_round_does_not_match_current_native_snapshot":212,"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":541,"stale":212,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":526,"ppo_action_count":536,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":8,"action_identity_unavailable":2,"action_source_unavailable":0,"action_without_context":2,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"cont….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.44866920152091255,"composition_identity_matched_count":505,"controller_execution_count":753,"correlated_action_count":526,"correlated_controller_execution_count":526,"correlated_status_counts":{"available":236,"insufficient_evidence":36,"stale":254},"decision_context_count":761,"execution_rate_over_correlated_actions":1.0,"posture_available_count":432,"records_with_identity":761,"schema_version":1,"status_counts":{"available":432,"insufficient_evidence":36,"not_evaluated":8,"stale":285}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":505,"correlated_status_counts":{"available":505},"identity_unavailable_count":0,"record_count":1063,"schema_version":1,"status_counts":{"available":1063}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"decision_context_count":761,"evaluator_reason_counts":{"diagnostic_round_does_not_match_current_native_snapshot":212,"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":541,"stale":212,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":526,"ppo_action_count":536,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":8,"action_identity_unavailable":2,"action_source_unavailable":0,"action_without_context":2,"action_without_context_source_unknown":0,"ambiguous_action_identity":0….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 66 decisões; 10 detalhadas; 56 omitidas; ações={"BUY":16,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":3,"MOVE_BENCH":25,"PASS":4,"SELL":11}.
- [Jogador 2](audit_contexto_player_2.md) — 87 decisões; 10 detalhadas; 77 omitidas; ações={"BUY":14,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":4,"MOVE_BENCH":49,"PASS":6,"SELL":7}.
- [Jogador 3](audit_contexto_player_3.md) — 70 decisões; 10 detalhadas; 60 omitidas; ações={"BUY":24,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":4,"MOVE_BENCH":17,"PASS":1,"SELL":17}.
- [Jogador 4](audit_contexto_player_4.md) — 51 decisões; 10 detalhadas; 41 omitidas; ações={"BUY":23,"MOVE_BENCH":11,"PASS":3,"SELL":14}.
- [Jogador 5](audit_contexto_player_5.md) — 42 decisões; 10 detalhadas; 32 omitidas; ações={"BUY":12,"MOVE_BENCH":25,"PASS":1,"SELL":4}.
- [Jogador 6](audit_contexto_player_6.md) — 91 decisões; 10 detalhadas; 81 omitidas; ações={"BUY":18,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":9,"MOVE_BENCH":44,"PASS":2,"SELL":11}.
- [Jogador 7](audit_contexto_player_7.md) — 42 decisões; 10 detalhadas; 32 omitidas; ações={"BUY":15,"MOVE_BENCH":19,"PASS":1,"SELL":7}.
- [Jogador 8](audit_contexto_player_8.md) — 87 decisões; 10 detalhadas; 77 omitidas; ações={"BUY":27,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":4,"MOVE_BENCH":29,"PASS":5,"SELL":15}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
