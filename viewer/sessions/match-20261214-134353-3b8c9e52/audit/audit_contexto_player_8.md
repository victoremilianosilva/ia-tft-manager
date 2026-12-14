# Contexto de decisões — Jogador 8

- Decisões registradas: **43**.
- Ações: {"BUY":2,"BUY_XP":24,"CRAFT_AND_EQUIP":4,"MOVE_BENCH":1,"MOVE_BOARD":12}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### BUY · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02445,"min":-0.2257,"nonzero":373}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"composition_plan_context.target_level.evidence.available_mask":0,"distributions[0].entropy_nats":1.3377684354782104,"distributions[0].entropy_normalized":0.9649959206581116,"entro….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Veigar"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0071664550341665745; combate=0.0; colocação=0.0; retornada=-0.0071664550341665745.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02658,"min":-0.2857,"nonzero":400}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[3,0,0,5,0,0],"action_name":"MOVE_BENCH","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.564590334892273,"distributions[0].entropy_normalized":0.97213459014….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0014938311651349068; combate=0.0; colocação=0.0; retornada=0.0014938311651349068.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02653,"min":-0.83697,"nonzero":404}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,5,4],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.0597059726715088,"distributions[0].entropy_normalized":0.9645859003….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":4} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.011911362409591675; combate=0.0; colocação=0.0; retornada=0.011911362409591675.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02716,"min":-0.83697,"nonzero":414}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,4,14],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.3315527439117432,"distributions[0].entropy_normalized":0.960512280….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":4} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010412925854325294; combate=0.0; colocação=0.0; retornada=0.010412925854325294.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02752,"min":-0.35925,"nonzero":415}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,21,4],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.3386242389678955,"distributions[0].entropy_normalized":0.965613245….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":4} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=6; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 6 → 2; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0269,"min":-0.28697,"nonzero":411}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.4576022624969482,"distributions[0].entropy_normalized":0.90565919876098….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=6; economic.gold_after=2; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=6; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":4} | não registrado |
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":4} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0012990030227229; combate=0.0; colocação=0.0; retornada=0.0012990030227229.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02715,"min":-0.26313,"nonzero":414}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,4,10],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.3086860179901123,"distributions[0].entropy_normalized":0.944017410….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":4} | não registrado |
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-1 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=6; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 6 → 6; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007345436606556177; combate=0.0; colocação=0.0; retornada=0.007345436606556177.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02846,"min":-0.18313,"nonzero":441}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[8,0,5,14,0,0],"action_name":"CRAFT_AND_EQUIP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.517822265625,"distributions[0].entropy_normalized":0.84711271….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.579948902130127,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":94.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_Bloodthirster; alvo={"champion_id":"DA_18_Veigar","items_after":["TFT_Item_Bloodthirster"],"location":"board","name":"Veigar","slot":14,"star":1,"uuid":"64afe66e-d5a9-466c-a4ff-9d32c9f153ce"}; fit=8.640000022202731; força estimada=0.6197449281546372; reward atribuição=0.007345436510364186.
- Campos de custo/oportunidade: economic.gold_before=6; economic.gold_after=6; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=6; economic.strategic_snapshot_after.gold=6; economic.gold_after_step=6; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | ["TFT_Item_Bloodthirster"] | {"column":0,"row":14} | não registrado |
| depois | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=6; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 6 → 6; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.003156940219923854; combate=0.0; colocação=0.0; retornada=0.003156940219923854.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02797,"min":-0.18313,"nonzero":424}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[8,3,9,14,0,0],"action_name":"CRAFT_AND_EQUIP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.482872486114502,"distributions[0].entropy_normalized":0.82760….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.579948902130127,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":94.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_Redemption; alvo={"champion_id":"DA_18_Veigar","items_after":["TFT_Item_Bloodthirster","TFT_Item_Redemption"],"location":"board","name":"Veigar","slot":14,"star":1,"uuid":"64afe66e-d5a9-466c-a4ff-…; fit=17.743333; força estimada=0.39252905904099133; reward atribuição=0.0031569402324421684.
- Campos de custo/oportunidade: economic.gold_before=6; economic.gold_after=6; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=6; economic.strategic_snapshot_after.gold=6; economic.gold_after_step=6; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | ["TFT_Item_Bloodthirster"] | {"column":0,"row":14} | não registrado |
| antes | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | ["TFT_Item_Bloodthirster","TFT_Item_Redemption"] | {"column":0,"row":14} | não registrado |
| depois | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 15 · player_seq 15

- Identidade: engine_match_id=1; decision_sequence=15; composition=native-candidate-set:v1:1:7:2:3:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=94.0; nível=4; XP=6; ouro=11; juros agora=1; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 7; custo=4; Δ ouro=-4; juros antes/depois=1/0; Δ juros potencial=-1; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.009999999776482582; combate=0.0; colocação=0.0; retornada=-0.009999999776482582.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02758,"min":-0.18313,"nonzero":416}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.273840308189392,"distributions[0].entropy_normalized":0.791481494903564….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.4215128421783447,"[0].source_payload.state_before.hp":94.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":89.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=7; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=6; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=0; economic.potential_interest_delta=-1; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | ["TFT_Item_Bloodthirster","TFT_Item_Redemption"] | {"column":0,"row":14} | não registrado |
| antes | shop | DA_18_Sentry | 3c6ac558-6b59-4a97-814e-bff0ff895232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Warwick | a3df8a2b-03f3-406d-88a0-1df3c7efa789 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | fa7ba406-b2bf-4dbb-8c80-7b56d69bb9b8 | 1 | [] | — | não registrado |
| antes | shop | DA_Krug18 | 4b4cc4ba-04a0-4e04-88f2-e6913a342285 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | ebe77c97-f249-4265-ae03-bc8115a4795f | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | ["TFT_Item_Bloodthirster","TFT_Item_Redemption"] | {"column":0,"row":14} | não registrado |
| depois | shop | DA_18_Sentry | 3c6ac558-6b59-4a97-814e-bff0ff895232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Warwick | a3df8a2b-03f3-406d-88a0-1df3c7efa789 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | fa7ba406-b2bf-4dbb-8c80-7b56d69bb9b8 | 1 | [] | — | não registrado |
| depois | shop | DA_Krug18 | 4b4cc4ba-04a0-4e04-88f2-e6913a342285 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | ebe77c97-f249-4265-ae03-bc8115a4795f | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **33**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
