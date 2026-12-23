# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **704**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 685; status={"available":597,"context_matched":685,"controller_shadow_available":677,"controller_shadow_unavailable":8,"identity_unavailable":8,"matched":1282,"stale":80,"strategy_available":685,"target_level_available":346,"target_level_stale":251,"target_level_unavailable":88,"temporally_linked":674,"unavailable":88,"unmatched":11}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":685},"board_bench_shop_and_unit_identity":{"present":685},"board_quality_and_positioning_evidence":{"present":685},"economy_and_progression":{"present":685},"items_inventory_and_target_fit":{"present":685},"lineup_selection_entry_exit_and_deferred_units":{"present":685},"strategic_direction_and_pivot_references":{"present":685},"unit_priorities_and_opportunity_costs":{"present":685}}.
- action_evaluator_decision_metrics: {"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":73,"1":96,"2":76,"3":63,"4":82,"5":122,"6":122,"7":70},"actions_by_round":{"1":8,"10":24,"11":24,"12":24,"13":24,"14":16,"15":24,"16":24,"17":24,"18":16,"19":24,"2":24,"20":24,"21":24,"22":16,"23":24,"24":14,"25":21,"26":14,"27":18,"28":15,"29":12,"3":24,"30":12,"31":12,"32":9,"33":9,"34":12,"35":8,"36":8,"37":8,"38":6,"39":6,"4":24,"40":8,"41":8,"5":24,"6":24,"7":24,"8":16,"9":24},"actions_by_source":{"forced_or_fallback":281,"policy":423},"by_player_sequence":{"0:1":{"actions":1,"contexts":1,"matched":1},"0:10":….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.5620437956204379,"composition_identity_matched_count":435,"controller_execution_count":677,"correlated_action_count":685,"correlated_controller_execution_count":677,"correlated_status_counts":{"available":385,"insufficient_evidence":30,"not_evaluated":8,"stale":262},"decision_context_count":685,"execution_rate_over_correlated_actions":0.9883211678832117,"posture_available_count":385,"records_with_identity":685,"schema_version":1,"status_counts":{"available":385,"insufficient_evidence":30,"not_evaluated":8,"stale":262}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":435,"correlated_status_counts":{"available":435},"identity_unavailable_count":0,"record_count":947,"schema_version":1,"status_counts":{"available":947}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":73,"1":96,"2":76,"3":63,"4":82,"5":122,"6":122,"7":70},"actions_by_round":{"1":8,"10":24,"11":24,"12":24,"13":24,"14":16,"15":24,"16":24,"17":24,"18":16,"19":24,"2":24,"20":24,"21":24,"22":16,"23":24,"24":14,"25":21,"26":14,"27":18,"28":15,"29":12,"3":24,"30":12,"31":12,"32":9,"33":9,"34":12,"35":8,"36":8,"37":8,"38":6,"39":6,"4":24,"40":8,"41":8,"5":24,"6":24,"7":24,"8":16,"9":24},"actions_by_source":{"forced_or_fallback":281,"policy":423},"by_player_sequence":{"0:1":{"actions….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 73 decisões; 10 detalhadas; 63 omitidas; ações={"BUY":21,"CRAFT_AND_EQUIP":2,"MOVE_BENCH":12,"PASS":25,"SELL":13}.
- [Jogador 2](audit_contexto_player_2.md) — 96 decisões; 10 detalhadas; 86 omitidas; ações={"BUY":17,"CRAFT_AND_EQUIP":6,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":27,"PASS":32,"SELL":12}.
- [Jogador 3](audit_contexto_player_3.md) — 76 decisões; 10 detalhadas; 66 omitidas; ações={"BUY":20,"CRAFT_AND_EQUIP":3,"MOVE_BENCH":13,"PASS":29,"SELL":11}.
- [Jogador 4](audit_contexto_player_4.md) — 63 decisões; 10 detalhadas; 53 omitidas; ações={"BUY":18,"MOVE_BENCH":17,"PASS":21,"SELL":7}.
- [Jogador 5](audit_contexto_player_5.md) — 82 decisões; 10 detalhadas; 72 omitidas; ações={"BUY":15,"CRAFT_AND_EQUIP":4,"EQUIP_FROM_INVENTORY":4,"MOVE_BENCH":25,"PASS":28,"SELL":6}.
- [Jogador 6](audit_contexto_player_6.md) — 122 decisões; 10 detalhadas; 112 omitidas; ações={"BUY":14,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":6,"MOVE_BENCH":48,"PASS":40,"SELL":7}.
- [Jogador 7](audit_contexto_player_7.md) — 122 decisões; 10 detalhadas; 112 omitidas; ações={"BUY":21,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":3,"MOVE_BENCH":31,"PASS":48,"SELL":12}.
- [Jogador 8](audit_contexto_player_8.md) — 70 decisões; 10 detalhadas; 60 omitidas; ações={"BUY":14,"CRAFT_AND_EQUIP":1,"MOVE_BENCH":22,"PASS":24,"SELL":9}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
