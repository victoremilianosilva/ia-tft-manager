# Contexto de decisões — Jogador 8

- Decisões registradas: **67**.
- Ações: {"BUY":11,"BUY_XP":37,"MOVE_BENCH":3,"MOVE_BOARD":14,"PASS":1,"SELL":1}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007674001157283783; combate=0.0; colocação=0.0; retornada=0.007674001157283783.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02462,"min":0.0,"nonzero":367}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,0,27,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.0904629230499268,"distributions[0].entropy_normalized":0.9925820827484131,"distributions[0].selected_probability":0.38705921173095703,"distributions[0].top_choices[0].probability":0.38705921173095703,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 4382679e-4d9a-4ab8-8157-632147a13749 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 2bcd41ad-03ee-4ebb-aeba-b3f0f9582b36 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 1edd2e7f-c999-4a0a-a7b1-e9fcf3af0aa1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | d40a14f6-4b32-4cf9-8eb7-2778414b099a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 68901026-c6b2-4601-a703-cc1dcd7d4dc0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_RekSai | 4382679e-4d9a-4ab8-8157-632147a13749 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 2bcd41ad-03ee-4ebb-aeba-b3f0f9582b36 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 1edd2e7f-c999-4a0a-a7b1-e9fcf3af0aa1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | d40a14f6-4b32-4cf9-8eb7-2778414b099a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 68901026-c6b2-4601-a703-cc1dcd7d4dc0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02447,"min":-0.2257,"nonzero":374}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,1,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.3674911260604858,"distributions[0].entropy_normalized":0.9864363074302673,"distributions[0].selected_probability":0.32298973202705383,"distributions[0].top_choices[0].probability":0.32298973202705383,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Leona"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02511,"min":-0.2257,"nonzero":386}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,2,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.5854580402374268,"distributions[0].entropy_normalized":0.9851004481315613,"distributions[0].selected_probability":0.25691303610801697,"distributions[0].top_choices[0].probability":0.25691303610801697,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Kobuko"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0012739248340949416; combate=0.0; colocação=0.0; retornada=0.0012739248340949416.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02574,"min":-0.2257,"nonzero":395}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[3,0,1,3,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.3586878776550293,"distributions[0].entropy_normalized":0.9800861477851868,"distributions[0].selected_probability":0.3381103277206421,"distributions[0].top_choices[0].probability":0.3381103277206421,"distributions[0].top_choices[1].pro….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02721,"min":-0.2094,"nonzero":414}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.7604224681854248,"distributions[0].entropy_normalized":0.9825104475021362,"distributions[0].selected_probability":0.22494550049304962,"distributions[0].top_choices[0].probability":0.22494550049304962,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.00573400454595685,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_go….
- Mudanças de unidade por identidade: adicionadas=["DA_Karma18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0278,"min":-0.2694,"nonzero":426}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[0,3,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.5773239135742188,"distributions[0].entropy_normalized":0.9800464510917664,"distributions[0].selected_probability":0.2591037154197693,"distributions[0].top_choices[0].probability":0.2591037154197693,"distributions[0].top_choices[1].probabilit….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.00573400454595685,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_go….
- Mudanças de unidade por identidade: adicionadas=["DA_Cinderling18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.002934626769274473; combate=0.0; colocação=0.0; retornada=-0.002934626769274473.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02953,"min":-0.27539,"nonzero":451}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,22,14],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.756813645362854,"distributions[0].entropy_normalized":0.980496346950531,"distributions[0].selected_probability":0.21145568788051605,"distributions[0].top_choices[0].probability":0.21145568788051605,"distributions[0].top_choices[1].p….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | bench | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | board | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0007582035032100976; combate=0.0; colocação=0.0; retornada=0.0007582035032100976.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02955,"min":-0.27539,"nonzero":452}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,27,14],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.7562212944030762,"distributions[0].entropy_normalized":0.9801657795906067,"distributions[0].selected_probability":0.21738305687904358,"distributions[0].top_choices[0].probability":0.21738305687904358,"distributions[0].top_choices[1]….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | bench | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=7; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.011834644712507725; combate=0.0; colocação=0.0; retornada=-0.011834644712507725.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03212,"min":-0.3731,"nonzero":518}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,27,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":2.024799108505249,"distributions[0].entropy_normalized":0.973722517490387,"distributions[0].selected_probability":0.19006747007369995,"distributions[0].top_choices[0].probability":0.19006747007369995,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.585444688796997,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | bench | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
| depois | board | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-1 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=7; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.021797355264425278; combate=0.0; colocação=0.0; retornada=0.021797355264425278.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0321,"min":-0.5331,"nonzero":519}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":25968.0,"mean":4940.3,"min":0.0,"nonzero":2}],["semantic_state.items.trait_ids[0][1]",….
- PPO output observado: {"action":[4,0,0,0,0,14],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":2.0324769020080566,"distributions[0].entropy_normalized":0.9774147868156433,"distributions[0].selected_probability":0.17740996181964874,"distributions[0].top_choices[0].probability":0.17740996181964874,"distributions[0].top_choices[1].….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.585444688796997,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | bench | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **57**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
