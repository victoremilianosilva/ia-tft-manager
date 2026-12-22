# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **792**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 761; status={"available":644,"context_matched":761,"controller_shadow_available":753,"controller_shadow_unavailable":8,"identity_unavailable":8,"matched":1405,"stale":109,"strategy_available":761,"target_level_available":385,"target_level_stale":259,"target_level_unavailable":117,"temporally_linked":488,"unavailable":117,"unmatched":273}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":761},"board_bench_shop_and_unit_identity":{"present":761},"board_quality_and_positioning_evidence":{"present":761},"economy_and_progression":{"present":761},"items_inventory_and_target_fit":{"present":761},"lineup_selection_entry_exit_and_deferred_units":{"present":761},"strategic_direction_and_pivot_references":{"present":761},"unit_priorities_and_opportunity_costs":{"present":761}}.
- action_evaluator_decision_metrics: {"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":99,"1":128,"2":103,"3":77,"4":63,"5":131,"6":63,"7":128},"actions_by_round":{"1":24,"10":24,"11":24,"12":24,"13":23,"14":23,"15":24,"16":24,"17":24,"18":24,"19":24,"2":24,"20":24,"21":24,"22":18,"23":18,"24":24,"25":18,"26":18,"27":20,"28":15,"29":15,"3":24,"30":15,"31":18,"32":14,"33":19,"34":8,"35":8,"36":8,"37":8,"38":12,"39":12,"4":24,"40":12,"41":10,"5":24,"6":24,"7":24,"8":24,"9":24},"actions_by_source":{"forced_or_fallback":2,"policy":534,"unavailable":256},"by_player_sequence":{"0:1":{"actions":1,"contexts….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.5676741130091985,"composition_identity_matched_count":505,"controller_execution_count":753,"correlated_action_count":761,"correlated_controller_execution_count":753,"correlated_status_counts":{"available":432,"insufficient_evidence":36,"not_evaluated":8,"stale":285},"decision_context_count":761,"execution_rate_over_correlated_actions":0.9894875164257556,"posture_available_count":432,"records_with_identity":761,"schema_version":1,"status_counts":{"available":432,"insufficient_evidence":36,"not_evaluated":8,"stale":285}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":505,"correlated_status_counts":{"available":505},"identity_unavailable_count":0,"record_count":1063,"schema_version":1,"status_counts":{"available":1063}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":99,"1":128,"2":103,"3":77,"4":63,"5":131,"6":63,"7":128},"actions_by_round":{"1":24,"10":24,"11":24,"12":24,"13":23,"14":23,"15":24,"16":24,"17":24,"18":24,"19":24,"2":24,"20":24,"21":24,"22":18,"23":18,"24":24,"25":18,"26":18,"27":20,"28":15,"29":15,"3":24,"30":15,"31":18,"32":14,"33":19,"34":8,"35":8,"36":8,"37":8,"38":12,"39":12,"4":24,"40":12,"41":10,"5":24,"6":24,"7":24,"8":24,"9":24},"actions_by_source":{"forced_or_fallback":2,"policy":534,"unavailable":256},"by_player_se….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 99 decisões; 11 detalhadas; 88 omitidas; ações={"BUY":16,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":3,"MOVE_BENCH":29,"PASS":33,"SELL":11}.
- [Jogador 2](audit_contexto_player_2.md) — 128 decisões; 11 detalhadas; 117 omitidas; ações={"BUY":14,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":4,"MOVE_BENCH":54,"PASS":42,"SELL":7}.
- [Jogador 3](audit_contexto_player_3.md) — 103 decisões; 10 detalhadas; 93 omitidas; ações={"BUY":24,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":4,"MOVE_BENCH":22,"PASS":29,"SELL":17}.
- [Jogador 4](audit_contexto_player_4.md) — 77 decisões; 11 detalhadas; 66 omitidas; ações={"BUY":23,"MOVE_BENCH":16,"PASS":24,"SELL":14}.
- [Jogador 5](audit_contexto_player_5.md) — 63 decisões; 11 detalhadas; 52 omitidas; ações={"BUY":12,"MOVE_BENCH":29,"PASS":18,"SELL":4}.
- [Jogador 6](audit_contexto_player_6.md) — 131 decisões; 10 detalhadas; 121 omitidas; ações={"BUY":18,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":9,"MOVE_BENCH":50,"PASS":36,"SELL":11}.
- [Jogador 7](audit_contexto_player_7.md) — 63 decisões; 11 detalhadas; 52 omitidas; ações={"BUY":15,"MOVE_BENCH":23,"PASS":18,"SELL":7}.
- [Jogador 8](audit_contexto_player_8.md) — 128 decisões; 10 detalhadas; 118 omitidas; ações={"BUY":27,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":4,"MOVE_BENCH":34,"PASS":41,"SELL":15}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
