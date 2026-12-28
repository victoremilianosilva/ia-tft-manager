# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **759**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 725; status={"available":607,"context_matched":725,"controller_shadow_available":717,"controller_shadow_unavailable":8,"forced_or_fallback_execution":224,"identity_unavailable":232,"matched":1108,"stale":110,"strategy_available":725,"target_level_available":357,"target_level_stale":250,"target_level_unavailable":118,"temporally_linked":497,"unavailable":118,"unmatched":4}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":725},"board_bench_shop_and_unit_identity":{"present":725},"board_quality_and_positioning_evidence":{"present":725},"economy_and_progression":{"present":725},"items_inventory_and_target_fit":{"present":725},"lineup_selection_entry_exit_and_deferred_units":{"present":725},"strategic_direction_and_pivot_references":{"present":725},"unit_priorities_and_opportunity_costs":{"present":725}}.
- action_evaluator_decision_metrics: {"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":99,"1":103,"2":99,"3":78,"4":63,"5":127,"6":63,"7":127},"actions_by_round":{"1":24,"10":24,"11":24,"12":24,"13":24,"14":24,"15":24,"16":24,"17":24,"18":24,"19":24,"2":24,"20":24,"21":24,"22":18,"23":18,"24":18,"25":18,"26":18,"27":15,"28":15,"29":15,"3":24,"30":15,"31":15,"32":15,"33":15,"34":12,"35":8,"36":8,"37":8,"38":8,"39":8,"4":24,"40":8,"5":24,"6":24,"7":24,"8":24,"9":24},"actions_by_source":{"forced_or_fallback":258,"policy":501},"by_player_sequence":{"0:1":{"actions":1,"contexts":1,"matched":1},"0:10":{"a….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.42115768463073855,"composition_identity_matched_count":477,"controller_execution_count":717,"correlated_action_count":501,"correlated_controller_execution_count":493,"correlated_status_counts":{"available":211,"insufficient_evidence":36,"not_evaluated":8,"stale":246},"decision_context_count":725,"execution_rate_over_correlated_actions":0.9840319361277445,"posture_available_count":403,"records_with_identity":725,"schema_version":1,"status_counts":{"available":403,"insufficient_evidence":36,"not_evaluated":8,"stale":278}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":477,"correlated_status_counts":{"available":477},"identity_unavailable_count":0,"record_count":1000,"schema_version":1,"status_counts":{"available":1000}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":99,"1":103,"2":99,"3":78,"4":63,"5":127,"6":63,"7":127},"actions_by_round":{"1":24,"10":24,"11":24,"12":24,"13":24,"14":24,"15":24,"16":24,"17":24,"18":24,"19":24,"2":24,"20":24,"21":24,"22":18,"23":18,"24":18,"25":18,"26":18,"27":15,"28":15,"29":15,"3":24,"30":15,"31":15,"32":15,"33":15,"34":12,"35":8,"36":8,"37":8,"38":8,"39":8,"4":24,"40":8,"5":24,"6":24,"7":24,"8":24,"9":24},"actions_by_source":{"forced_or_fallback":258,"policy":501},"by_player_sequence":{"0:1":{"actions":1….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 99 decisões; 10 detalhadas; 89 omitidas; ações={"BUY":17,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":3,"MOVE_BENCH":28,"PASS":32,"SELL":12}.
- [Jogador 2](audit_contexto_player_2.md) — 103 decisões; 10 detalhadas; 93 omitidas; ações={"BUY":13,"CRAFT_AND_EQUIP":4,"EQUIP_FROM_INVENTORY":3,"MOVE_BENCH":44,"PASS":31,"SELL":8}.
- [Jogador 3](audit_contexto_player_3.md) — 99 decisões; 10 detalhadas; 89 omitidas; ações={"BUY":24,"CRAFT_AND_EQUIP":5,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":22,"PASS":29,"SELL":17}.
- [Jogador 4](audit_contexto_player_4.md) — 78 decisões; 11 detalhadas; 67 omitidas; ações={"BUY":24,"MOVE_BENCH":15,"PASS":26,"SELL":13}.
- [Jogador 5](audit_contexto_player_5.md) — 63 decisões; 11 detalhadas; 52 omitidas; ações={"BUY":12,"MOVE_BENCH":29,"PASS":18,"SELL":4}.
- [Jogador 6](audit_contexto_player_6.md) — 127 decisões; 10 detalhadas; 117 omitidas; ações={"BUY":17,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":11,"MOVE_BENCH":47,"PASS":35,"SELL":10}.
- [Jogador 7](audit_contexto_player_7.md) — 63 decisões; 11 detalhadas; 52 omitidas; ações={"BUY":15,"MOVE_BENCH":23,"PASS":18,"SELL":7}.
- [Jogador 8](audit_contexto_player_8.md) — 127 decisões; 10 detalhadas; 117 omitidas; ações={"BUY":27,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":4,"MOVE_BENCH":27,"PASS":48,"SELL":14}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
