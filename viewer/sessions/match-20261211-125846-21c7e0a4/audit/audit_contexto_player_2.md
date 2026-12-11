# Contexto de decisões — Jogador 2

- Decisões registradas: **79**.
- Ações: {"BUY":15,"BUY_XP":50,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":2,"MOVE_BOARD":11}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.003324416931718588; combate=0.0; colocação=0.0; retornada=-0.003324416931718588.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02449,"min":0.0,"nonzero":367}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,0,3,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.0829976797103882,"distributions[0].entropy_normalized":0.9857869744300842,"distributions[0].selected_probability":0.41324612498283386,"distributions[0].top_choices[0].probability":0.41324612498283386,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 2f83d3d4-5487-4aa7-8831-52a3e3a9035e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | c244eedf-de92-4fd9-af9a-8dbde57c5d60 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | ee0b29c2-f329-45f2-b0e4-bb3dfc493b14 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | b0ed158b-1a23-4268-8f80-d9634e0ee33b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 292ef825-d326-4dd8-9c42-c47cfc62116f | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":3} | não registrado |
| depois | shop | DA_Karma18 | 2f83d3d4-5487-4aa7-8831-52a3e3a9035e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | c244eedf-de92-4fd9-af9a-8dbde57c5d60 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | ee0b29c2-f329-45f2-b0e4-bb3dfc493b14 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | b0ed158b-1a23-4268-8f80-d9634e0ee33b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 292ef825-d326-4dd8-9c42-c47cfc62116f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.008388769812881947; combate=0.0; colocação=0.0; retornada=0.008388769812881947.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0245,"min":-0.7877,"nonzero":380}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[4,0,0,0,3,14],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.3557751178741455,"distributions[0].entropy_normalized":0.9779850244522095,"distributions[0].selected_probability":0.3187706172466278,"distributions[0].top_choices[0].probability":0.3187706172466278,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":3} | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.008739301934838295; combate=0.0; colocação=0.0; retornada=0.008739301934838295.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02457,"min":-0.6277,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,14,25],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.3608098030090332,"distributions[0].entropy_normalized":0.9816167950630188,"distributions[0].selected_probability":0.31099915504455566,"distributions[0].top_choices[0].probability":0.31099915504455566,"distributions[0].top_choices[1]….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02466,"min":-0.6277,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.3655805587768555,"distributions[0].entropy_normalized":0.9850581288337708,"distributions[0].selected_probability":0.29273030161857605,"distributions[0].top_choices[0].probability":0.29273030161857605,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Leona"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| depois | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02599,"min":-0.6277,"nonzero":397}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.7493693828582764,"distributions[0].entropy_normalized":0.9763416051864624,"distributions[0].selected_probability":0.22947712242603302,"distributions[0].top_choices[0].probability":0.22947712242603302,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.001138382125645876,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_g….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Sejuani"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| antes | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| depois | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02663,"min":-0.6877,"nonzero":409}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,1,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.561665654182434,"distributions[0].entropy_normalized":0.9703174233436584,"distributions[0].selected_probability":0.2726404666900635,"distributions[0].top_choices[0].probability":0.2726404666900635,"distributions[0].top_choices[1].probability….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.001138382125645876,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_g….
- Mudanças de unidade por identidade: adicionadas=["DA_Cinderling18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| antes | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| depois | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02859,"min":-0.4514,"nonzero":437}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,3,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.757241129875183,"distributions[0].entropy_normalized":0.9807349443435669,"distributions[0].selected_probability":0.23733821511268616,"distributions[0].top_choices[0].probability":0.23733821511268616,"distributions[0].top_choices[1].probabili….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0019406176870688796,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Yunara"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| antes | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | bench | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| depois | bench | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0026127020828425884; combate=0.0; colocação=0.0; retornada=0.0026127020828425884.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0292,"min":-0.4514,"nonzero":449}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[0,1,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.5787341594696045,"distributions[0].entropy_normalized":0.9809226393699646,"distributions[0].selected_probability":0.27703234553337097,"distributions[0].top_choices[0].probability":0.27703234553337097,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0019406176870688796,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Yorick"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| antes | bench | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | bench | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| depois | bench | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 1; custo=3; Δ ouro=-3; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03525,"min":-0.56082,"nonzero":562}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[0,4,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":2.0463101863861084,"distributions[0].entropy_normalized":0.9840672016143799,"distributions[0].selected_probability":0.1728331595659256,"distributions[0].top_choices[0].probability":0.1728331595659256,"distributions[0].top_choices[1].probabilit….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.513019323348999,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=["DA_Vi18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=1; economic.gold_delta=-3; economic.action_cost=3; economic.listed_cost=3; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| antes | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | bench | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| depois | bench | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-1 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=native-candidate-set:v1:1:1:4:14:native:Florescer:26,13,56,41,3,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=1; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03657,"min":-0.62082,"nonzero":586}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[0,1,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.7580593824386597,"distributions[0].entropy_normalized":0.9811916351318359,"distributions[0].selected_probability":0.22357122600078583,"distributions[0].top_choices[0].probability":0.22357122600078583,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.513019323348999,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Rakan"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| antes | bench | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | bench | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":25} | não registrado |
| depois | bench | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | bench | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **69**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
