<!-- source: audit_trilha_decisao_ppo.md; part: 1/3 -->
# Trilha ponta a ponta por decisão PPO

- Decisões na trilha: 1210.
- O Evaluator é referência diagnóstica; não é ação-alvo do PPO.
- Resultados posteriores são correlação temporal, não causalidade.
- Composição e nível-alvo são reportados com sua origem/proveniência nativa. O Viewer distingue identidade de composição (proveniência diagnóstica) das features de validade/membership realmente consumidas pelo encoder semântico.
- Estratégia econômica é a escolha explícita da cabeça estratégica do PPO; a policy de ação é condicionada pela estratégia ativa.
- Postura do Economic Controller/Strategic Planner aparece em namespace de shadow separado e nunca é apresentada como escolha do PPO.

## Cobertura por status

- available: 1189
- context_matched: 1210
- controller_shadow_available: 1202
- controller_shadow_unavailable: 8
- identity_unavailable: 8
- matched: 2399
- stale: 13
- strategy_available: 1210
- target_level_available: 1146
- target_level_stale: 43
- target_level_unavailable: 21
- temporally_linked: 1184
- unavailable: 21
- unmatched: 26

## Cobertura de evidências entregues ao PPO

- active_composition_and_core_units: present=1210
- board_bench_shop_and_unit_identity: present=1210
- board_quality_and_positioning_evidence: present=1210
- economy_and_progression: present=1210
- items_inventory_and_target_fit: present=1210
- lineup_selection_entry_exit_and_deferred_units: present=1210
- strategic_direction_and_pivot_references: present=1210
- unit_priorities_and_opportunity_costs: present=1210

## Estratégia econômica escolhida pelo PPO

- Decisões de fronteira: 1205.
- Trocas efetivas de estratégia: 245.
- Estratégias ativas por decisão:
  - EMERGENCY_INVESTMENT: 6
  - PRESERVE_LOSS_STREAK: 514
  - PRESERVE_WIN_STREAK: 622
  - STABILIZE_BOARD: 68
- Jogador 0: PRESERVE_LOSS_STREAK=68, PRESERVE_WIN_STREAK=52, STABILIZE_BOARD=6, decision_boundaries=125, strategy_switches=21
- Jogador 1: PRESERVE_LOSS_STREAK=68, PRESERVE_WIN_STREAK=43, decision_boundaries=111, strategy_switches=38
- Jogador 2: PRESERVE_LOSS_STREAK=81, PRESERVE_WIN_STREAK=17, STABILIZE_BOARD=11, decision_boundaries=108, strategy_switches=35
- Jogador 3: EMERGENCY_INVESTMENT=6, PRESERVE_LOSS_STREAK=62, PRESERVE_WIN_STREAK=66, STABILIZE_BOARD=29, decision_boundaries=163, strategy_switches=28
- Jogador 4: PRESERVE_LOSS_STREAK=50, PRESERVE_WIN_STREAK=93, decision_boundaries=142, strategy_switches=15
- Jogador 5: PRESERVE_LOSS_STREAK=41, PRESERVE_WIN_STREAK=201, decision_boundaries=241, strategy_switches=37
- Jogador 6: PRESERVE_LOSS_STREAK=79, PRESERVE_WIN_STREAK=129, STABILIZE_BOARD=22, decision_boundaries=230, strategy_switches=55
- Jogador 7: PRESERVE_LOSS_STREAK=65, PRESERVE_WIN_STREAK=21, decision_boundaries=85, strategy_switches=16

## Continuidade da memória recorrente GRU

- continued: 1202
- reset: 8
- Reset (engine_or_episode_identity_changed): 8
- Somente metadados compactos são registrados; tensores hidden completos não são persistidos.

## Intenção de unidade observada na ação PPO

- comparison_available: 116
- comparison_unavailable: 1094
- diagnostics_available: 116
- diagnostics_unavailable: 1094
- ppo_action_grounded: 116

## Intenção da composição × ação PPO (correlação exata)

- Intenções correlacionadas a uma decisão PPO: 11762.
- Escopo do vínculo: exact_engine_player_round_global_sequence_composition_identity.
- Contagens por intenção e ação PPO:
  - HOLD: BUY=27, BUY_XP=38, CRAFT_AND_EQUIP=59, EQUIP_FROM_INVENTORY=25, MOVE_BENCH=1572, PASS=312
  - KEEP: BUY=78, BUY_XP=4, CRAFT_AND_EQUIP=85, EQUIP_FROM_INVENTORY=6, MOVE_BENCH=1204, PASS=276, SELL=2
  - REPLACE: BUY=44, CRAFT_AND_EQUIP=61, EQUIP_FROM_INVENTORY=9, MOVE_BENCH=1165, PASS=257, SELL=2
  - SEEK: BUY=255, BUY_XP=42, CRAFT_AND_EQUIP=254, EQUIP_FROM_INVENTORY=54, MOVE_BENCH=4841, PASS=1009, SELL=5
  - UPGRADE: BUY=2, CRAFT_AND_EQUIP=3, MOVE_BENCH=58, PASS=13
- Estado da cobertura:
  - composition_not_exactly_matched: 21
  - exact_decision_with_unit_intentions: 1189
- Exemplos correlacionados (limitados a 100; correlação não prova causalidade):
  - jogador=1 round=2 seq=3 unidade=11 intenção=KEEP ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010831069201231003.
  - jogador=1 round=2 seq=3 unidade=20 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010831069201231003.
  - jogador=1 round=2 seq=3 unidade=3 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010831069201231003.
  - jogador=1 round=2 seq=3 unidade=28 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010831069201231003.
  - jogador=1 round=2 seq=3 unidade=41 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010831069201231003.
  - jogador=1 round=2 seq=3 unidade=55 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010831069201231003.
  - jogador=1 round=2 seq=3 unidade=30 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010831069201231003.
  - jogador=3 round=2 seq=3 unidade=13 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=3 round=2 seq=3 unidade=15 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=3 round=2 seq=3 unidade=22 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=3 round=2 seq=3 unidade=72 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=3 round=2 seq=3 unidade=40 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=3 round=2 seq=3 unidade=42 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=3 round=2 seq=3 unidade=7 intenção=KEEP ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=6 round=2 seq=3 unidade=10 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=6 round=2 seq=3 unidade=23 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=6 round=2 seq=3 unidade=61 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=6 round=2 seq=3 unidade=67 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=6 round=2 seq=3 unidade=42 intenção=SEEK ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=6 round=2 seq=3 unidade=0 intenção=KEEP ação=BUY relação=purchase_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0058278292417526245.
  - jogador=0 round=2 seq=4 unidade=9 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03495355695486069.
  - jogador=0 round=2 seq=4 unidade=2 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03495355695486069.
  - jogador=0 round=2 seq=4 unidade=35 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03495355695486069.
  - jogador=0 round=2 seq=4 unidade=18 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03495355695486069.
  - jogador=0 round=2 seq=4 unidade=57 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03495355695486069.
  - jogador=0 round=2 seq=4 unidade=34 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03495355695486069.
  - jogador=0 round=2 seq=4 unidade=15 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03495355695486069.
  - jogador=0 round=2 seq=4 unidade=21 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03495355695486069.
  - jogador=0 round=2 seq=4 unidade=6 intenção=REPLACE ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03495355695486069.
  - jogador=1 round=2 seq=4 unidade=11 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=1 round=2 seq=4 unidade=20 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=1 round=2 seq=4 unidade=3 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=1 round=2 seq=4 unidade=28 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=1 round=2 seq=4 unidade=41 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=1 round=2 seq=4 unidade=55 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=1 round=2 seq=4 unidade=30 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=2 round=2 seq=4 unidade=12 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.007957697845995426.
  - jogador=2 round=2 seq=4 unidade=20 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.007957697845995426.
  - jogador=2 round=2 seq=4 unidade=70 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.007957697845995426.
  - jogador=2 round=2 seq=4 unidade=6 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.007957697845995426.
  - jogador=2 round=2 seq=4 unidade=59 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.007957697845995426.
  - jogador=2 round=2 seq=4 unidade=31 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.007957697845995426.
  - jogador=2 round=2 seq=4 unidade=14 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.007957697845995426.
  - jogador=2 round=2 seq=4 unidade=45 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.007957697845995426.
  - jogador=2 round=2 seq=4 unidade=0 intenção=REPLACE ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.007957697845995426.
  - jogador=3 round=2 seq=4 unidade=13 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.0025833987165242434.
  - jogador=3 round=2 seq=4 unidade=15 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.0025833987165242434.
  - jogador=3 round=2 seq=4 unidade=22 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.0025833987165242434.
  - jogador=3 round=2 seq=4 unidade=72 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.0025833987165242434.
  - jogador=3 round=2 seq=4 unidade=40 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.0025833987165242434.
  - jogador=3 round=2 seq=4 unidade=42 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.0025833987165242434.
  - jogador=3 round=2 seq=4 unidade=7 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.0025833987165242434.
  - jogador=4 round=2 seq=4 unidade=11 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=4 round=2 seq=4 unidade=27 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=4 round=2 seq=4 unidade=64 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=4 round=2 seq=4 unidade=47 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=4 round=2 seq=4 unidade=8 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=4 round=2 seq=4 unidade=25 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=4 round=2 seq=4 unidade=13 intenção=REPLACE ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.0.
  - jogador=5 round=2 seq=4 unidade=10 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010202761739492416.
  - jogador=5 round=2 seq=4 unidade=12 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010202761739492416.
  - jogador=5 round=2 seq=4 unidade=35 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010202761739492416.
  - jogador=5 round=2 seq=4 unidade=19 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010202761739492416.
  - jogador=5 round=2 seq=4 unidade=43 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010202761739492416.
  - jogador=5 round=2 seq=4 unidade=2 intenção=REPLACE ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.010202761739492416.
  - jogador=6 round=2 seq=4 unidade=10 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=6 round=2 seq=4 unidade=23 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=6 round=2 seq=4 unidade=61 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=6 round=2 seq=4 unidade=67 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=6 round=2 seq=4 unidade=42 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=6 round=2 seq=4 unidade=0 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=7 round=2 seq=4 unidade=3 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=7 round=2 seq=4 unidade=11 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=7 round=2 seq=4 unidade=28 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=7 round=2 seq=4 unidade=20 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=7 round=2 seq=4 unidade=41 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=7 round=2 seq=4 unidade=55 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=7 round=2 seq=4 unidade=30 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=7 round=2 seq=4 unidade=7 intenção=REPLACE ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=-0.03720103204250336.
  - jogador=0 round=2 seq=5 unidade=2 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.027619043365120888.
  - jogador=0 round=2 seq=5 unidade=9 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.027619043365120888.
  - jogador=0 round=2 seq=5 unidade=35 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.027619043365120888.
  - jogador=0 round=2 seq=5 unidade=18 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.027619043365120888.
  - jogador=0 round=2 seq=5 unidade=57 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.027619043365120888.
  - jogador=0 round=2 seq=5 unidade=34 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.027619043365120888.
  - jogador=0 round=2 seq=5 unidade=15 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.027619043365120888.
  - jogador=0 round=2 seq=5 unidade=21 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.027619043365120888.
  - jogador=0 round=2 seq=5 unidade=6 intenção=REPLACE ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.027619043365120888.
  - jogador=1 round=2 seq=5 unidade=11 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.002175266621634364.
  - jogador=1 round=2 seq=5 unidade=20 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.002175266621634364.
  - jogador=1 round=2 seq=5 unidade=3 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.002175266621634364.
  - jogador=1 round=2 seq=5 unidade=28 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.002175266621634364.
  - jogador=1 round=2 seq=5 unidade=41 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.002175266621634364.
  - jogador=1 round=2 seq=5 unidade=55 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.002175266621634364.
  - jogador=1 round=2 seq=5 unidade=30 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.002175266621634364.
  - jogador=2 round=2 seq=5 unidade=12 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.01201055571436882.
  - jogador=2 round=2 seq=5 unidade=20 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.01201055571436882.
  - jogador=2 round=2 seq=5 unidade=70 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.01201055571436882.
  - jogador=2 round=2 seq=5 unidade=6 intenção=KEEP ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.01201055571436882.
  - jogador=2 round=2 seq=5 unidade=59 intenção=SEEK ação=MOVE_BENCH relação=board_or_bench_action mudança=no_matching_add_or_remove_delta_observed reward_ação=0.01201055571436882.
- Vínculos usam identidade exata; ausência de delta identificável não significa compra ignorada ou decisão errada.
- Intenções do Planner/Evaluator permanecem evidência shadow separada; não são alvo nem entrada da policy.

## Controller shadow (referência separada)

- Decisões com diagnóstico do Controller/Planner: 1202.
- Os payloads completos permanecem no campo controller_shadow de cada decisão; não são entradas de policy.

## Composição e nível-alvo entregues à policy

- composition_available: 1189
- composition_membership_delivered_to_policy: 953
- composition_unavailable: 21
- composition_validity_delivered_to_policy: 1189
- target_level_available: 1146
- target_level_delivered_to_policy: 1146
- target_level_stale: 43
- target_level_unavailable: 21
- Status do target-level por motivo:
  - available:five_cost_carry_level_8_under_resource_or_horizon_pressure: 2
  - available:five_cost_carry_level_9_with_healthy_horizon: 1
  - available:four_cost_carry_level_8_target: 3
  - available:lower_cost_carry_composition_requirement: 33
  - available:target_level_raised_after_material_evidence_improvement: 2
  - available:target_level_reduced_after_material_feasibility_pressure: 4
  - available:target_level_retained_with_current_evidence: 1101
  - stale:missing_or_invalid_main_carry_cost_evidence: 43
  - unavailable:target_level_not_selected: 21
- Revisão de nível-alvo (target_level_raised_after_material_evidence_improvement): 33
- Revisão de nível-alvo (target_level_reduced_after_material_feasibility_pressure): 71
- Transição de plano (composition_plan_changes): 36
- Transição de plano (continuity_gap): 55
- Transição de plano (target_level_changes_between_decisions): 20
- Jogador 0: composition_observations=123, composition_plan_changes=9, continuity_gaps=14, target_level_changes_between_decisions=9, target_level_observations=123
- Jogador 1: composition_observations=109, composition_plan_changes=21, continuity_gaps=1, target_level_observations=109
- Jogador 2: composition_observations=106, continuity_gaps=7, target_level_observations=106
- Jogador 3: composition_observations=161, composition_plan_changes=1, continuity_gaps=6, target_level_changes_between_decisions=2, target_level_observations=118, target_level_revisions=30
- Jogador 4: composition_observations=140, composition_plan_changes=1, continuity_gaps=9, target_level_changes_between_decisions=6, target_level_observations=140, target_level_revisions=74
- Jogador 5: composition_observations=239, composition_plan_changes=1, continuity_gaps=2, target_level_changes_between_decisions=1, target_level_observations=239
- Jogador 6: composition_observations=228, composition_plan_changes=3, continuity_gaps=6, target_level_changes_between_decisions=2, target_level_observations=228
- Jogador 7: composition_observations=83, continuity_gaps=10, target_level_observations=83

