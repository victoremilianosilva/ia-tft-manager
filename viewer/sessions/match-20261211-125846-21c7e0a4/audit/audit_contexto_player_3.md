# Contexto de decisões — Jogador 3

- Decisões registradas: **47**.
- Ações: {"BUY":15,"BUY_XP":22,"MOVE_BENCH":3,"MOVE_BOARD":7}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007674001157283783; combate=0.0; colocação=0.0; retornada=0.007674001157283783.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02447,"min":0.0,"nonzero":366}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,0,27,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.0928086042404175,"distributions[0].entropy_normalized":0.9947172403335571,"distributions[0].selected_probability":0.37627387046813965,"distributions[0].top_choices[0].probability":0.37627387046813965,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 3170d4ae-46bc-4ec2-a3ee-630362107fd2 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 1f20bd44-3914-49a1-90ca-3b9c76872262 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 2cf5ccdc-76f4-4fc8-b12c-7b3b68b1b2c8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 3d895d6c-444a-4174-9fe4-540da192ba48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 8c4ff350-dfc7-4739-9f73-cfef8b750f6d | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_Varus | 3170d4ae-46bc-4ec2-a3ee-630362107fd2 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 1f20bd44-3914-49a1-90ca-3b9c76872262 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 2cf5ccdc-76f4-4fc8-b12c-7b3b68b1b2c8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 3d895d6c-444a-4174-9fe4-540da192ba48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 8c4ff350-dfc7-4739-9f73-cfef8b750f6d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02448,"min":-0.2257,"nonzero":374}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.3671607971191406,"distributions[0].entropy_normalized":0.9861980676651001,"distributions[0].selected_probability":0.3357890546321869,"distributions[0].top_choices[0].probability":0.3357890546321869,"distributions[0].top_choices[1].probabilit….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Ornn"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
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
- PPO output observado: {"action":[0,2,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.5882371664047241,"distributions[0].entropy_normalized":0.9868271946907043,"distributions[0].selected_probability":0.25892239809036255,"distributions[0].top_choices[0].probability":0.25892239809036255,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_RekSai"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | bench | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0012739248340949416; combate=0.0; colocação=0.0; retornada=0.0012739248340949416.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02573,"min":-0.2257,"nonzero":395}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[3,0,1,3,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.360689640045166,"distributions[0].entropy_normalized":0.9815300703048706,"distributions[0].selected_probability":0.32777929306030273,"distributions[0].top_choices[0].probability":0.32777929306030273,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | bench | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0026127020828425884; combate=0.0; colocação=0.0; retornada=0.0026127020828425884.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02724,"min":-0.2094,"nonzero":417}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.7555856704711914,"distributions[0].entropy_normalized":0.9798110127449036,"distributions[0].selected_probability":0.24335414171218872,"distributions[0].top_choices[0].probability":0.24335414171218872,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_Murkwolf18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | bench | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=0; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.012148313224315643; combate=0.0; colocação=0.0; retornada=0.012148313224315643.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03069,"min":-0.13893,"nonzero":451}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[3,0,1,5,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.3649632930755615,"distributions[0].entropy_normalized":0.9846128821372986,"distributions[0].selected_probability":0.3425900340080261,"distributions[0].top_choices[0].probability":0.3425900340080261,"distributions[0].top_choices[1].pro….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | bench | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03033,"min":0.0,"nonzero":449}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[0,3,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.7252143621444702,"distributions[0].entropy_normalized":0.9628604650497437,"distributions[0].selected_probability":0.27739250659942627,"distributions[0].top_choices[0].probability":0.27739250659942627,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_Gromp18_AP"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=1; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03088,"min":-0.00853,"nonzero":461}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.564427375793457,"distributions[0].entropy_normalized":0.9720333814620972,"distributions[0].selected_probability":0.3020641505718231,"distributions[0].top_choices[0].probability":0.3020641505718231,"distributions[0].top_choices[1].probability….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Sentry"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=4; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 2; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03555,"min":-0.05337,"nonzero":558}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[0,1,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":2.0459930896759033,"distributions[0].entropy_normalized":0.9839146733283997,"distributions[0].selected_probability":0.18559634685516357,"distributions[0].top_choices[0].probability":0.18559634685516357,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.267624855041504,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":96.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=["DA_Scuttlecrab18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=2; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | bench | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-1 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,29,25,50,1@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=2; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03681,"min":-0.11337,"nonzero":581}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[0,3,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.9157111644744873,"distributions[0].entropy_normalized":0.9844807386398315,"distributions[0].selected_probability":0.2203734815120697,"distributions[0].top_choices[0].probability":0.2203734815120697,"distributions[0].top_choices[1].probabilit….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.267624855041504,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":96.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Sejuani"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | bench | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | bench | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **37**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
