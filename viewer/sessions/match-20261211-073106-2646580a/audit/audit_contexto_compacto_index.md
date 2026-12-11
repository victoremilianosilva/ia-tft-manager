# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **415**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 619; status={"context_matched":619,"identity_unavailable":214,"matched":547,"stale":477,"temporally_linked":335,"unavailable":206,"unmatched":78}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":619},"board_bench_shop_and_unit_identity":{"present":619},"board_quality_and_positioning_evidence":{"present":619},"economy_and_progression":{"present":619},"items_inventory_and_target_fit":{"present":619},"lineup_selection_entry_exit_and_deferred_units":{"present":619},"strategic_direction_and_pivot_references":{"present":619},"unit_priorities_and_opportunity_costs":{"present":619}}.
- action_evaluator_decision_metrics: {"decision_context_count":619,"evaluator_reason_counts":{"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":611,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":413,"ppo_action_count":415,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":0,"action_identity_unavailable":2,"action_source_unavailable":0,"action_without_context":2,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"context_identity_unavailable":0,"evaluator_available_for_action":413,"forced_o….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.23728813559322035,"composition_identity_matched_count":362,"controller_execution_count":611,"correlated_action_count":413,"correlated_controller_execution_count":413,"correlated_status_counts":{"available":98,"insufficient_evidence":186,"stale":129},"decision_context_count":619,"execution_rate_over_correlated_actions":1.0,"posture_available_count":134,"records_with_identity":619,"schema_version":1,"status_counts":{"available":134,"insufficient_evidence":186,"not_evaluated":8,"stale":291}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":362,"correlated_status_counts":{"available":362},"identity_unavailable_count":0,"record_count":947,"schema_version":1,"status_counts":{"available":947}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"decision_context_count":619,"evaluator_reason_counts":{"evaluator_comparison_unavailable":8},"evaluator_status_counts":{"available":611,"unavailable":8},"identity_mismatch_count":0,"matched_action_count":413,"ppo_action_count":415,"reconciliation":{"action_context_identity_mismatch":0,"action_context_identity_unavailable":0,"action_identity_unavailable":2,"action_source_unavailable":0,"action_without_context":2,"action_without_context_source_unknown":0,"ambiguous_action_identity":0,"ambiguous_context_identity":0,"context_identity_unavailable":0,"evaluato….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 49 decisões; 11 detalhadas; 38 omitidas; ações={"CRAFT_AND_EQUIP":3,"MOVE_BOARD":46}.
- [Jogador 2](audit_contexto_player_2.md) — 37 decisões; 11 detalhadas; 26 omitidas; ações={"MOVE_BOARD":37}.
- [Jogador 3](audit_contexto_player_3.md) — 72 decisões; 10 detalhadas; 62 omitidas; ações={"BUY":12,"BUY_XP":2,"CRAFT_AND_EQUIP":2,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":45,"MOVE_BOARD":3,"PASS":6}.
- [Jogador 4](audit_contexto_player_4.md) — 51 decisões; 11 detalhadas; 40 omitidas; ações={"BUY":12,"BUY_XP":2,"CRAFT_AND_EQUIP":3,"MOVE_BENCH":5,"MOVE_BOARD":7,"PASS":22}.
- [Jogador 5](audit_contexto_player_5.md) — 41 decisões; 11 detalhadas; 30 omitidas; ações={"MOVE_BOARD":41}.
- [Jogador 6](audit_contexto_player_6.md) — 45 decisões; 11 detalhadas; 34 omitidas; ações={"MOVE_BOARD":45}.
- [Jogador 7](audit_contexto_player_7.md) — 51 decisões; 11 detalhadas; 40 omitidas; ações={"BUY_XP":4,"CRAFT_AND_EQUIP":3,"MOVE_BOARD":44}.
- [Jogador 8](audit_contexto_player_8.md) — 69 decisões; 11 detalhadas; 58 omitidas; ações={"BUY_XP":4,"CRAFT_AND_EQUIP":3,"MOVE_BOARD":62}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
