# Contexto de decisões — Jogador 3

- Decisões registradas: **111**.
- Ações: {"BUY":1,"BUY_XP":21,"CRAFT_AND_EQUIP":2,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":2,"MOVE_BOARD":70,"PASS":13}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02385,"min":0.0,"nonzero":368}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,12,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6892130374908447,"distributions[0].entropy_normalized":0.9943242073059082,"distributions[0].selected_probability":0.5443229079246521,"distributions[0].top_choices[0].probability":0.5443229079246521,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Varus | 3170d4ae-46bc-4ec2-a3ee-630362107fd2 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 1f20bd44-3914-49a1-90ca-3b9c76872262 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 2cf5ccdc-76f4-4fc8-b12c-7b3b68b1b2c8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 3d895d6c-444a-4174-9fe4-540da192ba48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 8c4ff350-dfc7-4739-9f73-cfef8b750f6d | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Varus | 3170d4ae-46bc-4ec2-a3ee-630362107fd2 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 1f20bd44-3914-49a1-90ca-3b9c76872262 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 2cf5ccdc-76f4-4fc8-b12c-7b3b68b1b2c8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 3d895d6c-444a-4174-9fe4-540da192ba48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 8c4ff350-dfc7-4739-9f73-cfef8b750f6d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-2 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02478,"min":-0.0557,"nonzero":382}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,17],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.268489122390747,"distributions[0].entropy_normalized":0.9150214791297913,"distributions[0].selected_probability":0.3295161724090576,"distributions[0].top_choices[0].probability":0.3295161724090576,"distributions[0].top_choices[1].pro….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### BUY_XP · round 1-3 · step 22 · player_seq 22

- Identidade: engine_match_id=1; decision_sequence=22; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02516,"min":-0.2257,"nonzero":389}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.5295984745025635,"distributions[0].entropy_normalized":0.9503929615020752,"distributions[0].selected_probability":0.3069477081298828,"distributions[0].top_choices[0].probability":0.3069477081298828,"distributions[0].top_choices[1].probabi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02431,"min":-0.2257,"nonzero":375}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,17,27],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6911729574203491,"distributions[0].entropy_normalized":0.997151792049408,"distributions[0].selected_probability":0.5314078330993652,"distributions[0].top_choices[0].probability":0.5314078330993652,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 24 · player_seq 24

- Identidade: engine_match_id=1; decision_sequence=24; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02413,"min":-0.2257,"nonzero":373}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,27,13],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.684722363948822,"distributions[0].entropy_normalized":0.9878455400466919,"distributions[0].selected_probability":0.5648118257522583,"distributions[0].top_choices[0].probability":0.5648118257522583,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 30 · player_seq 30

- Identidade: engine_match_id=1; decision_sequence=30; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02489,"min":0.0,"nonzero":380}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,13,23],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.188423991203308,"distributions[0].entropy_normalized":0.8572667241096497,"distributions[0].selected_probability":0.5134439468383789,"distributions[0].top_choices[0].probability":0.5134439468383789,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 31 · player_seq 31

- Identidade: engine_match_id=1; decision_sequence=31; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02471,"min":-0.2257,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,23,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.123953104019165,"distributions[0].entropy_normalized":0.8107607960700989,"distributions[0].selected_probability":0.5470359325408936,"distributions[0].top_choices[0].probability":0.5470359325408936,"distributions[0].top_choices[1].pro….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### BUY_XP · round 2-1 · step 37 · player_seq 37

- Identidade: engine_match_id=1; decision_sequence=37; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 3; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02553,"min":-0.0557,"nonzero":398}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":53561.0,"mean":10988.3,"min":0.0,"nonzero":3}],["semantic_state.items.trait_ids[0][1]….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.6660960912704468,"distributions[0].entropy_normalized":0.9298658967018127,"distributions[0].selected_probability":0.2387876957654953,"distributions[0].top_choices[0].probability":0.2387876957654953,"distributions[0].top_choices[1].probabi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=3; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 2-1 · step 38 · player_seq 38

- Identidade: engine_match_id=1; decision_sequence=38; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=8; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0256,"min":-0.0557,"nonzero":399}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":53561.0,"mean":10988.3,"min":0.0,"nonzero":3}],["semantic_state.items.trait_ids[0][1]"….
- PPO output observado: {"action":[4,0,0,0,0,20],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.4639430046081543,"distributions[0].entropy_normalized":0.9095988869667053,"distributions[0].selected_probability":0.3021771013736725,"distributions[0].top_choices[0].probability":0.3021771013736725,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":20} | não registrado |
| depois | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 2-1 · step 39 · player_seq 39

- Identidade: engine_match_id=1; decision_sequence=39; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=8; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0254,"min":-0.2257,"nonzero":396}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[4,0,0,0,20,1],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.4466545581817627,"distributions[0].entropy_normalized":0.8988569974899292,"distributions[0].selected_probability":0.2694106996059418,"distributions[0].top_choices[0].probability":0.2694106996059418,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":20} | não registrado |
| antes | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### BUY_XP · round 2-2 · step 42 · player_seq 42

- Identidade: engine_match_id=1; decision_sequence=42; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=5; XP=0; ouro=9; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 9 → 5; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02562,"min":-0.0557,"nonzero":400}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.6336498260498047,"distributions[0].entropy_normalized":0.9117572903633118,"distributions[0].selected_probability":0.28559744358062744,"distributions[0].top_choices[0].probability":0.28559744358062744,"distributions[0].top_choices[1].proba….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=9; economic.gold_after=5; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=9; economic.strategic_snapshot_after.gold=5; economic.gold_after_step=5; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | shop | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | shop | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### BUY_XP · round 2-2 · step 43 · player_seq 43

- Identidade: engine_match_id=1; decision_sequence=43; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=5; XP=4; ouro=5; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 5 → 1; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02569,"min":-0.0557,"nonzero":402}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.6278220415115356,"distributions[0].entropy_normalized":0.9085047841072083,"distributions[0].selected_probability":0.2844339907169342,"distributions[0].top_choices[0].probability":0.2844339907169342,"distributions[0].top_choices[1].probabi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=5; economic.gold_after=1; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=5; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | shop | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | shop | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….


## Dano e contribuição por unidade observados

Nenhum evento de dano por unidade foi persistido/correlacionado nos logs desta sessão.

## Limitações

- Decisões não detalhadas por limite/prioridade: **99**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
