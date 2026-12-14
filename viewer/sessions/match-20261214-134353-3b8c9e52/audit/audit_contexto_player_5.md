# Contexto de decisões — Jogador 5

- Decisões registradas: **60**.
- Ações: {"BUY":12,"BUY_XP":29,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":2,"MOVE_BOARD":6,"SELL":2}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### BUY · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02448,"min":-0.2277,"nonzero":373}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,2,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"composition_plan_context.target_level.evidence.available_mask":0,"distributions[0].entropy_nats":1.278273344039917,"distributions[0].entropy_normalized":0.92207932472229,"entropy"….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Elise"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### SELL · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 2; custo=0; Δ ouro=2; juros antes/depois=0/0; Δ juros potencial=0; reason=SALE_SPACE_FREED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02511,"min":-0.2877,"nonzero":385}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[5,0,0,0,0,0],"action_name":"SELL","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"composition_plan_context.target_level.evidence.available_mask":0,"distributions[0].entropy_nats":1.3447248935699463,"distributions[0].entropy_normalized":0.9700139760971069,"entr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=["DA_18_Elise"].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=2; economic.gold_delta=2; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02387,"min":-0.2277,"nonzero":367}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"composition_plan_context.target_level.evidence.available_mask":0,"distributions[0].entropy_nats":1.203225016593933,"distributions[0].entropy_normalized":0.8679434061050415,"entrop….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_RekSai"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.017743365839123726; combate=0.0; colocação=0.0; retornada=0.017743365839123726.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02666,"min":-0.2256,"nonzero":400}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[3,0,0,5,0,0],"action_name":"MOVE_BENCH","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.6243066787719727,"distributions[0].entropy_normalized":0.9065427780….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0028683508280664682,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02709,"min":0.0,"nonzero":407}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.1964811086654663,"distributions[0].entropy_normalized":0.8630786538124084,….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0028683508280664682,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Yunara"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02819,"min":-0.02652,"nonzero":424}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.2576947212219238,"distributions[0].entropy_normalized":0.78144967555999….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=0; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.001975100487470627; combate=0.0; colocação=0.0; retornada=0.001975100487470627.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02845,"min":-0.01135,"nonzero":428}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,21,10],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":0.6926397681236267,"distributions[0].entropy_normalized":0.99926793….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-1 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007208349648863077; combate=0.0; colocação=0.0; retornada=0.007208349648863077.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,false,true,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,false,true,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0298,"min":-0.06907,"nonzero":470}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[8,7,0,5,0,0],"action_name":"CRAFT_AND_EQUIP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.4199692010879517,"distributions[0].entropy_normalized":0.79249….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.612117052078247,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_InfinityEdge; alvo={"champion_id":"DA_18_RekSai","items_after":["TFT_Item_InfinityEdge"],"location":"board","name":"Rek'Sai","slot":5,"star":1,"uuid":"02c39b42-90d5-4e01-9380-460b6c1cb993"}; fit=11.794999983906745; força estimada=0.5983866348927247; reward atribuição=0.007208349714905484.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
| antes | shop | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_InfinityEdge"] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
| depois | shop | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.008209952153265476; combate=0.0; colocação=0.0; retornada=0.008209952153265476.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,false,true,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02915,"min":-0.06907,"nonzero":443}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[8,6,3,5,0,0],"action_name":"CRAFT_AND_EQUIP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.4198224544525146,"distributions[0].entropy_normalized":0.79241….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.612117052078247,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_Leviathan; alvo={"champion_id":"DA_18_RekSai","items_after":["TFT_Item_InfinityEdge","TFT_Item_Leviathan"],"location":"board","name":"Rek'Sai","slot":5,"star":1,"uuid":"02c39b42-90d5-4e01-9380-46…; fit=16.605000001192092; força estimada=0.5934303402594009; reward atribuição=0.00717610829939211.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_InfinityEdge"] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
| antes | shop | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_InfinityEdge","TFT_Item_Leviathan"] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
| depois | shop | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 15 · player_seq 15

- Identidade: engine_match_id=1; decision_sequence=15; composition=native-candidate-set:v1:1:4:2:5:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=6; ouro=10; juros agora=1; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 10 → 6; custo=4; Δ ouro=-4; juros antes/depois=1/0; Δ juros potencial=-1; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.009999999776482582; combate=0.0; colocação=0.0; retornada=-0.009999999776482582.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02893,"min":-0.10907,"nonzero":433}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.2298264503479004,"distributions[0].entropy_normalized":0.76413410902023….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.562117099761963,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":1,"[0].source_payload.state_before.win_streak":1,"[0].source_payload.state_before.wins":1,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=10; economic.gold_after=6; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=5; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=0; economic.potential_interest_delta=-1; economic.interest_income=0; economic.strategic_snapshot_before.gold=10; economic.strategic_snapshot_after.gold=6; economic.gold_after_step=6; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_InfinityEdge","TFT_Item_Leviathan"] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 96f1450d-00f3-4aa2-a7fb-05db55904eb1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Tristana | 0debca82-3a2a-44ba-af48-83211d5e5243 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 9bb3da58-fe6f-4298-8529-859cceb4857e | 1 | [] | — | não registrado |
| antes | shop | DA_18_MasterYi_AD | 68cd8ae3-399f-461f-89a8-189d7b0a6b59 | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_InfinityEdge","TFT_Item_Leviathan"] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 96f1450d-00f3-4aa2-a7fb-05db55904eb1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Tristana | 0debca82-3a2a-44ba-af48-83211d5e5243 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 9bb3da58-fe6f-4298-8529-859cceb4857e | 1 | [] | — | não registrado |
| depois | shop | DA_18_MasterYi_AD | 68cd8ae3-399f-461f-89a8-189d7b0a6b59 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….


## Dano e contribuição por unidade observados

- Round 1-1 · combat_sequence=0 · eventos de dano=0 · truncado=False.
- Round 1-2 · combat_sequence=0 · eventos de dano=0 · truncado=False.
- Round 1-3 · combat_sequence=0 · eventos de dano=0 · truncado=False.
- Round 1-4 · combat_sequence=0 · eventos de dano=0 · truncado=False.
- Round 2-1 · combat_sequence=4 · eventos de dano=0 · truncado=False.
- Round 2-2 · combat_sequence=8 · eventos de dano=0 · truncado=False.
- Round 2-3 · combat_sequence=12 · eventos de dano=0 · truncado=False.
- Round 2-4 · combat_sequence=12 · eventos de dano=0 · truncado=False.

Dano é atribuído por UUID persistente da unidade; eventos truncados são sinalizados e não devem ser tratados como totais completos.

## Limitações

- Decisões não detalhadas por limite/prioridade: **50**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
