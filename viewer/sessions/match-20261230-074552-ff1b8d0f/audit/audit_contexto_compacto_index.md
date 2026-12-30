# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **778**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 746; status={"available":653,"context_matched":746,"controller_shadow_available":738,"controller_shadow_unavailable":8,"forced_or_fallback_execution":243,"identity_unavailable":251,"matched":1156,"stale":85,"strategy_available":746,"target_level_available":393,"target_level_stale":260,"target_level_unavailable":93,"temporally_linked":503,"unavailable":93}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":746},"board_bench_shop_and_unit_identity":{"present":746},"board_quality_and_positioning_evidence":{"present":746},"economy_and_progression":{"present":746},"items_inventory_and_target_fit":{"present":746},"lineup_selection_entry_exit_and_deferred_units":{"present":746},"strategic_direction_and_pivot_references":{"present":746},"unit_priorities_and_opportunity_costs":{"present":746}}.
- action_evaluator_decision_metrics: {"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":72,"1":126,"2":80,"3":80,"4":63,"5":134,"6":134,"7":89},"actions_by_round":{"1":24,"10":24,"11":24,"12":24,"13":24,"14":24,"15":24,"16":24,"17":24,"18":24,"19":24,"2":24,"20":24,"21":24,"22":21,"23":21,"24":21,"25":12,"26":18,"27":18,"28":12,"29":12,"3":24,"30":12,"31":12,"32":9,"33":12,"34":12,"35":12,"36":12,"37":9,"38":12,"39":12,"4":24,"40":9,"41":8,"42":8,"5":24,"6":24,"7":24,"8":24,"9":24},"actions_by_source":{"forced_or_fallback":275,"policy":503},"by_player_sequence":{"0:1":{"actions":1,"contexts":1,"match….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.43339960238568587,"composition_identity_matched_count":493,"controller_execution_count":738,"correlated_action_count":503,"correlated_controller_execution_count":495,"correlated_status_counts":{"available":218,"insufficient_evidence":27,"not_evaluated":8,"stale":250},"decision_context_count":746,"execution_rate_over_correlated_actions":0.9840954274353877,"posture_available_count":435,"records_with_identity":746,"schema_version":1,"status_counts":{"available":435,"insufficient_evidence":27,"not_evaluated":8,"stale":276}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":493,"correlated_status_counts":{"available":493},"identity_unavailable_count":0,"record_count":1024,"schema_version":1,"status_counts":{"available":1024}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":72,"1":126,"2":80,"3":80,"4":63,"5":134,"6":134,"7":89},"actions_by_round":{"1":24,"10":24,"11":24,"12":24,"13":24,"14":24,"15":24,"16":24,"17":24,"18":24,"19":24,"2":24,"20":24,"21":24,"22":21,"23":21,"24":21,"25":12,"26":18,"27":18,"28":12,"29":12,"3":24,"30":12,"31":12,"32":9,"33":12,"34":12,"35":12,"36":12,"37":9,"38":12,"39":12,"4":24,"40":9,"41":8,"42":8,"5":24,"6":24,"7":24,"8":24,"9":24},"actions_by_source":{"forced_or_fallback":275,"policy":503},"by_player_sequence":{"….

## Arquivos por jogador

- [Jogador 1](audit_contexto_player_1.md) — 72 decisões; 11 detalhadas; 61 omitidas; ações={"BUY":16,"CRAFT_AND_EQUIP":1,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":23,"PASS":22,"SELL":9}.
- [Jogador 2](audit_contexto_player_2.md) — 126 decisões; 10 detalhadas; 116 omitidas; ações={"BUY":21,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":38,"PASS":45,"SELL":13}.
- [Jogador 3](audit_contexto_player_3.md) — 80 decisões; 11 detalhadas; 69 omitidas; ações={"BUY":21,"MOVE_BENCH":23,"PASS":24,"SELL":12}.
- [Jogador 4](audit_contexto_player_4.md) — 80 decisões; 11 detalhadas; 69 omitidas; ações={"BUY":23,"CRAFT_AND_EQUIP":1,"MOVE_BENCH":21,"PASS":23,"SELL":12}.
- [Jogador 5](audit_contexto_player_5.md) — 63 decisões; 11 detalhadas; 52 omitidas; ações={"BUY":11,"MOVE_BENCH":30,"PASS":19,"SELL":3}.
- [Jogador 6](audit_contexto_player_6.md) — 134 decisões; 10 detalhadas; 124 omitidas; ações={"BUY":21,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":11,"MOVE_BENCH":45,"PASS":39,"SELL":11}.
- [Jogador 7](audit_contexto_player_7.md) — 134 decisões; 10 detalhadas; 124 omitidas; ações={"BUY":22,"CRAFT_AND_EQUIP":4,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":41,"PASS":51,"SELL":14}.
- [Jogador 8](audit_contexto_player_8.md) — 89 decisões; 11 detalhadas; 78 omitidas; ações={"BUY":23,"MOVE_BENCH":24,"PASS":27,"SELL":15}.

## Como interpretar

- Custo direto, juros observados e custo de oportunidade estimado são campos distintos.
- Divergência PPO/Evaluator não prova erro; não pressupõe que a recomendação seria melhor.
- Ausência de dano por unidade não significa dano zero.
- Consulte também audit_contexto_ia.md, audit_action_evaluator_por_decisao.md, audit_economia.md, audit_sessao_integrado.md e audit_trilha_decisao_ppo.md.
