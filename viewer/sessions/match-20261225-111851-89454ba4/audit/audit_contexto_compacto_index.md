# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **1343**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 1210; status={"available":1189,"context_matched":1210,"controller_shadow_available":1202,"controller_shadow_unavailable":8,"identity_unavailable":8,"matched":2399,"stale":13,"strategy_available":1210,"target_level_available":1146,"target_level_stale":43,"target_level_unavailable":21,"temporally_linked":1184,"unavailable":21,"unmatched":26}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":1210},"board_bench_shop_and_unit_identity":{"present":1210},"board_quality_and_positioning_evidence":{"present":1210},"economy_and_progression":{"present":1210},"items_inventory_and_target_fit":{"present":1210},"lineup_selection_entry_exit_and_deferred_units":{"present":1210},"strategic_direction_and_pivot_references":{"present":1210},"unit_priorities_and_opportunity_costs":{"present":1210}}.
- action_evaluator_decision_metrics: {"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":154,"1":113,"2":124,"3":180,"4":166,"5":249,"6":249,"7":108},"actions_by_round":{"1":16,"10":40,"11":40,"12":40,"13":32,"14":40,"15":32,"16":40,"17":40,"18":40,"19":40,"2":40,"20":40,"21":40,"22":40,"23":32,"24":35,"25":36,"26":30,"27":30,"28":30,"29":30,"3":40,"30":30,"31":30,"32":24,"33":24,"34":21,"35":21,"36":16,"37":16,"38":16,"39":16,"4":40,"40":16,"41":16,"42":14,"43":14,"44":14,"5":32,"6":40,"7":40,"8":40,"9":40},"actions_by_source":{"forced_or_fallback":348,"policy":995},"by_player_sequence":{"0:1":{"acti….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.9826446280991735,"composition_identity_matched_count":1202,"controller_execution_count":1202,"correlated_action_count":1210,"correlated_controller_execution_count":1202,"correlated_status_counts":{"available":1189,"not_evaluated":8,"stale":13},"decision_context_count":1210,"execution_rate_over_correlated_actions":0.9933884297520661,"posture_available_count":1189,"records_with_identity":1210,"schema_version":1,"status_counts":{"available":1189,"not_evaluated":8,"stale":13}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":1202,"correlated_status_counts":{"available":1202},"identity_unavailable_count":0,"record_count":1596,"schema_version":1,"status_counts":{"available":1596}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":154,"1":113,"2":124,"3":180,"4":166,"5":249,"6":249,"7":108},"actions_by_round":{"1":16,"10":40,"11":40,"12":40,"13":32,"14":40,"15":32,"16":40,"17":40,"18":40,"19":40,"2":40,"20":40,"21":40,"22":40,"23":32,"24":35,"25":36,"26":30,"27":30,"28":30,"29":30,"3":40,"30":30,"31":30,"32":24,"33":24,"34":21,"35":21,"36":16,"37":16,"38":16,"39":16,"4":40,"40":16,"41":16,"42":14,"43":14,"44":14,"5":32,"6":40,"7":40,"8":40,"9":40},"actions_by_source":{"forced_or_fallback":348,"policy":99….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 154 decisões; 9 detalhadas; 145 omitidas; ações={"BUY":8,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":94,"PASS":43}.
- [Jogador 2](audit_contexto_player_2.md) — 113 decisões; 10 detalhadas; 103 omitidas; ações={"BUY":8,"CRAFT_AND_EQUIP":5,"MOVE_BENCH":77,"PASS":23}.
- [Jogador 3](audit_contexto_player_3.md) — 124 decisões; 10 detalhadas; 114 omitidas; ações={"BUY":6,"CRAFT_AND_EQUIP":5,"MOVE_BENCH":81,"PASS":32}.
- [Jogador 4](audit_contexto_player_4.md) — 180 decisões; 9 detalhadas; 171 omitidas; ações={"BUY":7,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":120,"PASS":44,"SELL":1}.
- [Jogador 5](audit_contexto_player_5.md) — 166 decisões; 10 detalhadas; 156 omitidas; ações={"BUY":6,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":109,"PASS":43}.
- [Jogador 6](audit_contexto_player_6.md) — 249 decisões; 9 detalhadas; 240 omitidas; ações={"BUY":7,"BUY_XP":2,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":183,"PASS":48}.
- [Jogador 7](audit_contexto_player_7.md) — 249 decisões; 9 detalhadas; 240 omitidas; ações={"BUY":7,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":177,"PASS":56}.
- [Jogador 8](audit_contexto_player_8.md) — 108 decisões; 11 detalhadas; 97 omitidas; ações={"BUY":5,"BUY_XP":9,"CRAFT_AND_EQUIP":5,"MOVE_BENCH":57,"PASS":32}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
