# Contexto de decisões — Jogador 3

- Decisões registradas: **102**.
- Ações: {"BUY":21,"BUY_XP":49,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":11,"MOVE_BENCH":5,"SELL":9}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### BUY · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02446,"min":-0.2257,"nonzero":373}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"composition_plan_context.target_level.evidence.available_mask":0,"distributions[0].entropy_nats":1.3295502662658691,"distributions[0].entropy_normalized":0.9590677618980408,"entro….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Ornn"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.015229777432978153; combate=0.0; colocação=0.0; retornada=0.015229777432978153.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02664,"min":-0.2257,"nonzero":399}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[3,0,0,5,0,0],"action_name":"MOVE_BENCH","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.581054449081421,"distributions[0].entropy_normalized":0.98236435651….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010831069201231003; combate=0.0; colocação=0.0; retornada=0.010831069201231003.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02685,"min":0.0,"nonzero":403}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[0,4,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.0688729286193848,"distributions[0].entropy_normalized":0.9729300737380981,….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Ornn"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.004818472545593977; combate=0.0; colocação=0.0; retornada=0.004818472545593977.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02867,"min":0.0,"nonzero":434}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[0,2,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.607607126235962,"distributions[0].entropy_normalized":0.897222638130188,"e….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.0008779685595072806,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Akali_AD"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | bench | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.001285431208088994; combate=0.0; colocação=0.0; retornada=-0.001285431208088994.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03098,"min":0.0,"nonzero":462}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,1,5,0,0],"action_name":"MOVE_BENCH","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.5544599294662476,"distributions[0].entropy_normalized":0.9658402204….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.0008779685595072806,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| antes | bench | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=4; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.006693654228001833; combate=0.0; colocação=0.0; retornada=0.006693654228001833.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03129,"min":0.0,"nonzero":461}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.7111804485321045,"distributions[0].entropy_normalized":0.87937277555465….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.0070266579277813435,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=0; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03157,"min":0.0,"nonzero":465}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,1,5,0,0],"action_name":"MOVE_BENCH","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.3092039823532104,"distributions[0].entropy_normalized":0.9443910717….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.0070266579277813435,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-1 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0008638654835522175; combate=0.0; colocação=0.0; retornada=-0.0008638654835522175.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03368,"min":-0.0699,"nonzero":514}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[8,3,0,23,0,0],"action_name":"CRAFT_AND_EQUIP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.4290651082992554,"distributions[0].entropy_normalized":0.7975….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.7370495796203613,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gol….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_SteraksGage; alvo={"champion_id":"DA_18_Akali_AD","items_after":["TFT_Item_SteraksGage"],"location":"board","name":"Akali","slot":23,"star":1,"uuid":"5f61fad0-e2c4-4bef-add4-0eab1d93b4df"}; fit=24.169999957084656; força estimada=0.4703149695631993; reward atribuição=-0.0008638654768195753.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | ["TFT_Item_SteraksGage"] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 15 · player_seq 15

- Identidade: engine_match_id=1; decision_sequence=15; composition=native-candidate-set:v1:1:2:2:3:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=6; ouro=10; juros agora=1; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 10 → 6; custo=4; Δ ouro=-4; juros antes/depois=1/0; Δ juros potencial=-1; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.009999999776482582; combate=0.0; colocação=0.0; retornada=-0.009999999776482582.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03133,"min":-0.0699,"nonzero":465}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.2444422245025635,"distributions[0].entropy_normalized":0.77321541309356….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.5121171474456787,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":1,"[0].source_payload.state_before.win_streak":1,"[0].source_payload.state_before.wins":1,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gol….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=10; economic.gold_after=6; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=5; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=0; economic.potential_interest_delta=-1; economic.interest_income=0; economic.strategic_snapshot_before.gold=10; economic.strategic_snapshot_after.gold=6; economic.gold_after_step=6; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | ["TFT_Item_SteraksGage","TFT_Item_AdaptiveHelm"] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | ["TFT_Item_SteraksGage","TFT_Item_AdaptiveHelm"] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **93**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
