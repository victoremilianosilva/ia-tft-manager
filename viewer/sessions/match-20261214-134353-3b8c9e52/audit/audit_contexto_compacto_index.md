# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **555**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 790; status={"available":638,"context_matched":790,"controller_shadow_available":782,"controller_shadow_unavailable":8,"identity_unavailable":245,"matched":1191,"stale":144,"strategy_available":790,"target_level_available":347,"target_level_stale":291,"target_level_unavailable":152,"temporally_linked":544,"unavailable":389,"unmatched":9}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":790},"board_bench_shop_and_unit_identity":{"present":790},"board_quality_and_positioning_evidence":{"present":790},"economy_and_progression":{"present":790},"items_inventory_and_target_fit":{"present":790},"lineup_selection_entry_exit_and_deferred_units":{"present":790},"strategic_direction_and_pivot_references":{"present":790},"unit_priorities_and_opportunity_costs":{"present":790}}.
- action_evaluator_decision_metrics: {"decision_context_count":790,"evaluator_reason_counts":{"diagnostic_round_does_not_match_current_native_snapshot":190,"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":592,"stale":190,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":553,"ppo_action_count":555,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":0,"action_identity_unavailable":2,"action_source_unavailable":0,"action_without_context":2,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"cont….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.4665461121157324,"composition_identity_matched_count":549,"controller_execution_count":782,"correlated_action_count":553,"correlated_controller_execution_count":553,"correlated_status_counts":{"available":258,"insufficient_evidence":43,"stale":252},"decision_context_count":790,"execution_rate_over_correlated_actions":1.0,"posture_available_count":448,"records_with_identity":790,"schema_version":1,"status_counts":{"available":448,"insufficient_evidence":43,"not_evaluated":8,"stale":291}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":549,"correlated_status_counts":{"available":549},"identity_unavailable_count":0,"record_count":1030,"schema_version":1,"status_counts":{"available":1030}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"decision_context_count":790,"evaluator_reason_counts":{"diagnostic_round_does_not_match_current_native_snapshot":190,"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":592,"stale":190,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":553,"ppo_action_count":555,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":0,"action_identity_unavailable":2,"action_source_unavailable":0,"action_without_context":2,"action_without_context_source_unknown":0,"ambiguous_action_identity":0….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 98 decisões; 10 detalhadas; 88 omitidas; ações={"BUY":26,"BUY_XP":45,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":5,"MOVE_BOARD":1,"SELL":12}.
- [Jogador 2](audit_contexto_player_2.md) — 40 decisões; 11 detalhadas; 29 omitidas; ações={"BUY":2,"BUY_XP":5,"MOVE_BENCH":2,"MOVE_BOARD":9,"PASS":1,"REROLL":21}.
- [Jogador 3](audit_contexto_player_3.md) — 102 decisões; 9 detalhadas; 93 omitidas; ações={"BUY":21,"BUY_XP":49,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":11,"MOVE_BENCH":5,"SELL":9}.
- [Jogador 4](audit_contexto_player_4.md) — 102 decisões; 9 detalhadas; 93 omitidas; ações={"BUY":31,"BUY_XP":47,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":5,"SELL":10}.
- [Jogador 5](audit_contexto_player_5.md) — 60 decisões; 10 detalhadas; 50 omitidas; ações={"BUY":12,"BUY_XP":29,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":2,"MOVE_BOARD":6,"SELL":2}.
- [Jogador 6](audit_contexto_player_6.md) — 40 decisões; 11 detalhadas; 29 omitidas; ações={"BUY":2,"BUY_XP":10,"CRAFT_AND_EQUIP":2,"MOVE_BOARD":7,"PASS":1,"REROLL":18}.
- [Jogador 7](audit_contexto_player_7.md) — 70 decisões; 10 detalhadas; 60 omitidas; ações={"BUY":9,"BUY_XP":38,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":5,"MOVE_BOARD":8,"SELL":1}.
- [Jogador 8](audit_contexto_player_8.md) — 43 decisões; 10 detalhadas; 33 omitidas; ações={"BUY":2,"BUY_XP":24,"CRAFT_AND_EQUIP":4,"MOVE_BENCH":1,"MOVE_BOARD":12}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
