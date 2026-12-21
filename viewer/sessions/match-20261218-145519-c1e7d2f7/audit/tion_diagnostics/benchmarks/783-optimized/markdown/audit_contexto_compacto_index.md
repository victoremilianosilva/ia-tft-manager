# Pacote compacto de contexto para auditoria externa

Derivado em memória dos dados estruturados. Não copia payloads JSON integrais, máscaras completas ou arrays brutos.

- Decisões estruturadas: **536**.
- Jogadores com decisões: **8**.
- Limite de cada arquivo por jogador: 64 KiB.
- Dados ausentes permanecem ausentes; não são convertidos em zero.
- Evaluator é referência independente para diagnóstico, nunca alvo de imitação do PPO.

## Cobertura da trilha

- Trilha PPO→evidência→resultado: 761; status={"available":644,"context_matched":761,"controller_shadow_available":753,"controller_shadow_unavailable":8,"identity_unavailable":235,"matched":1178,"stale":109,"strategy_available":761,"target_level_available":385,"target_level_stale":259,"target_level_unavailable":117,"temporally_linked":488,"unavailable":344,"unmatched":46}.
- Cobertura de domínios: {"active_composition_and_core_units":{"present":761},"board_bench_shop_and_unit_identity":{"present":761},"board_quality_and_positioning_evidence":{"present":761},"economy_and_progression":{"present":761},"items_inventory_and_target_fit":{"present":761},"lineup_selection_entry_exit_and_deferred_units":{"present":761},"strategic_direction_and_pivot_references":{"present":761},"unit_priorities_and_opportunity_costs":{"present":761}}.
- action_evaluator_decision_metrics: {"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":66,"1":87,"2":70,"3":51,"4":42,"5":91,"6":42,"7":87},"actions_by_round":{"1":16,"10":16,"11":16,"12":16,"13":15,"14":15,"15":16,"16":16,"17":16,"18":16,"19":16,"2":16,"20":16,"21":16,"22":12,"23":12,"24":18,"25":12,"26":12,"27":15,"28":10,"29":10,"3":16,"30":10,"31":13,"32":9,"33":14,"34":5,"35":5,"36":5,"37":5,"38":9,"39":9,"4":16,"40":9,"41":8,"5":16,"6":16,"7":16,"8":16,"9":16},"actions_by_source":{"forced_or_fallback":2,"policy":534},"by_player_sequence":{"0:1":{"actions":1,"contexts":1,"matched":1},"0:10":{"a….
- economic_controller_decision_metrics: {"availability_rate_over_correlated_actions":0.4419475655430712,"composition_identity_matched_count":505,"controller_execution_count":753,"correlated_action_count":534,"correlated_controller_execution_count":526,"correlated_status_counts":{"available":236,"insufficient_evidence":36,"not_evaluated":8,"stale":254},"decision_context_count":761,"execution_rate_over_correlated_actions":0.9850187265917603,"posture_available_count":432,"records_with_identity":761,"schema_version":1,"status_counts":{"available":432,"insufficient_evidence":36,"not_evaluated":8,"stale":285}}.
- strategic_planner_decision_metrics: {"ambiguous_action_identity_count":0,"correlated_record_count":505,"correlated_status_counts":{"available":505},"identity_unavailable_count":0,"record_count":1063,"schema_version":1,"status_counts":{"available":1063}}.
- integrated_audit_metrics: {"action_evaluator_decision_metrics":{"action_without_context_reason_counts":{},"coverage":{"actions_by_player":{"0":66,"1":87,"2":70,"3":51,"4":42,"5":91,"6":42,"7":87},"actions_by_round":{"1":16,"10":16,"11":16,"12":16,"13":15,"14":15,"15":16,"16":16,"17":16,"18":16,"19":16,"2":16,"20":16,"21":16,"22":12,"23":12,"24":18,"25":12,"26":12,"27":15,"28":10,"29":10,"3":16,"30":10,"31":13,"32":9,"33":14,"34":5,"35":5,"36":5,"37":5,"38":9,"39":9,"4":16,"40":9,"41":8,"5":16,"6":16,"7":16,"8":16,"9":16},"actions_by_source":{"forced_or_fallback":2,"policy":534},"by_player_sequence":{"0:1":{"actions":1….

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
