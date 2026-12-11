# Contexto de decisões — Jogador 5

- Decisões registradas: **38**.
- Ações: {"BUY":9,"BUY_XP":1,"MOVE_BENCH":3,"MOVE_BOARD":25}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.028078343719244003; combate=0.0; colocação=0.0; retornada=0.028078343719244003.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02458,"min":0.0,"nonzero":368}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,0,3,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.083890438079834,"distributions[0].entropy_normalized":0.9865995645523071,"distributions[0].selected_probability":0.4110839068889618,"distributions[0].top_choices[0].probability":0.4110839068889618,"distributions[0].top_choices[1].prob….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | a05f4164-724c-4182-bafc-82ef354cea0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | d72c5c0a-c8fe-4782-9be8-99975fb4954c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 186434e2-f277-43a0-8eb2-ad1928a0427b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 7c5fb38a-fb1e-4535-a89c-abdee8af0212 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 6defb0a0-9fa6-433f-821b-793b01eac373 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":3} | não registrado |
| depois | shop | DA_18_Akali_AD | a05f4164-724c-4182-bafc-82ef354cea0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | d72c5c0a-c8fe-4782-9be8-99975fb4954c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 186434e2-f277-43a0-8eb2-ad1928a0427b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 7c5fb38a-fb1e-4535-a89c-abdee8af0212 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 6defb0a0-9fa6-433f-821b-793b01eac373 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02471,"min":-0.0577,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,2,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.3484712839126587,"distributions[0].entropy_normalized":0.9727163910865784,"distributions[0].selected_probability":0.3728800415992737,"distributions[0].top_choices[0].probability":0.3728800415992737,"distributions[0].top_choices[1].probabilit….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Elise"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":3} | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":3} | não registrado |
| depois | bench | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.005234242882579565; combate=0.0; colocação=0.0; retornada=-0.005234242882579565.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02534,"min":-0.1177,"nonzero":388}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[3,0,0,27,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.3685446977615356,"distributions[0].entropy_normalized":0.9871963262557983,"distributions[0].selected_probability":0.3322475850582123,"distributions[0].top_choices[0].probability":0.3322475850582123,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":3} | não registrado |
| antes | bench | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":3} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.012927391566336155; combate=0.0; colocação=0.0; retornada=-0.012927391566336155.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02532,"min":-0.0351,"nonzero":387}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,3,14],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6930142641067505,"distributions[0].entropy_normalized":0.9998082518577576,"distributions[0].selected_probability":0.5081533193588257,"distributions[0].top_choices[0].probability":0.5081533193588257,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":3} | não registrado |
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02599,"min":-0.2051,"nonzero":394}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.3451664447784424,"distributions[0].entropy_normalized":0.9703325033187866,"distributions[0].selected_probability":0.37581220269203186,"distributions[0].top_choices[0].probability":0.37581220269203186,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.0032771057449281216,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Yunara"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=0; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.005571291781961918; combate=0.0; colocação=0.0; retornada=0.005571291781961918.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02808,"min":-0.19533,"nonzero":418}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[3,0,0,27,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.3628294467926025,"distributions[0].entropy_normalized":0.9830736517906189,"distributions[0].selected_probability":0.34445634484291077,"distributions[0].top_choices[0].probability":0.34445634484291077,"distributions[0].top_choices[1].….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.0032771057449281216,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02884,"min":-0.3684,"nonzero":427}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,1,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.322746753692627,"distributions[0].entropy_normalized":0.9541600942611694,"distributions[0].selected_probability":0.4079285264015198,"distributions[0].top_choices[0].probability":0.4079285264015198,"distributions[0].top_choices[1].probability….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Kayle"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=1; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02938,"min":-0.3684,"nonzero":438}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,3,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.5579047203063965,"distributions[0].entropy_normalized":0.9679806232452393,"distributions[0].selected_probability":0.298873633146286,"distributions[0].top_choices[0].probability":0.298873633146286,"distributions[0].top_choices[1].probability"….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Sentry"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=4; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 1; custo=3; Δ ouro=-3; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,false,true,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,false,true,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03291,"min":-0.3294,"nonzero":528}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,4,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":2.0400643348693848,"distributions[0].entropy_normalized":0.9810635447502136,"distributions[0].selected_probability":0.18423977494239807,"distributions[0].top_choices[0].probability":0.18423977494239807,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.367361545562744,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Cassiopeia"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=1; economic.gold_delta=-3; economic.action_cost=3; economic.listed_cost=3; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
| antes | shop | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-1 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=native-candidate-set:v1:1:4:3:9:native:Florescer:26,13,56,41,3,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=1; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,false,true,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,false,true,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03384,"min":-0.3294,"nonzero":551}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,3,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.7482285499572754,"distributions[0].entropy_normalized":0.9757049083709717,"distributions[0].selected_probability":0.22777996957302094,"distributions[0].top_choices[0].probability":0.22777996957302094,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.367361545562744,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=["DA_18_RekSai"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
| depois | bench | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **28**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
