# Contexto de decisões — Jogador 2

- Decisões registradas: **40**.
- Ações: {"BUY":2,"BUY_XP":5,"MOVE_BENCH":2,"MOVE_BOARD":9,"PASS":1,"REROLL":21}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.005437225103378296; combate=0.0; colocação=0.0; retornada=-0.005437225103378296.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02625,"min":-0.70127,"nonzero":393}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,21,14],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.3570231199264526,"distributions[0].entropy_normalized":0.97888523….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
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

#### MOVE_BOARD · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.011232942342758179; combate=0.0; colocação=0.0; retornada=-0.011232942342758179.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02643,"min":-0.70127,"nonzero":396}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,14,4],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.3463449478149414,"distributions[0].entropy_normalized":0.971182584….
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
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":4} | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-2 · step 4 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":4} | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":4} | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY_XP · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02623,"min":-1.08127,"nonzero":395}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.5333552360534668,"distributions[0].entropy_normalized":0.95272713899612….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":4} | não registrado |
| antes | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":4} | não registrado |
| depois | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.009610015898942947; combate=0.0; colocação=0.0; retornada=0.009610015898942947.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02646,"min":-1.07743,"nonzero":396}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,4,11],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":0.6599143147468567,"distributions[0].entropy_normalized":0.952055096….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":4} | não registrado |
| antes | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002560095163062215; combate=0.0; colocação=0.0; retornada=0.002560095163062215.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02639,"min":-0.91743,"nonzero":394}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,11,10],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.3336567878723145,"distributions[0].entropy_normalized":0.96202999….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.012140242382884026; combate=0.0; colocação=0.0; retornada=-0.012140242382884026.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02662,"min":-0.91743,"nonzero":396}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,10,2],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.3061796426773071,"distributions[0].entropy_normalized":0.942209422….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-1 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 3; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02713,"min":-1.07743,"nonzero":417}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.6873661279678345,"distributions[0].entropy_normalized":0.94173693656921….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.471512794494629,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=3; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=8; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007222618442028761; combate=0.0; colocação=0.0; retornada=0.007222618442028761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02741,"min":-1.07743,"nonzero":420}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,2,12],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.5796382427215576,"distributions[0].entropy_normalized":0.981484413….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.471512794494629,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 15 · player_seq 15

- Identidade: engine_match_id=1; decision_sequence=15; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=95.0; nível=5; XP=0; ouro=8; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 8 → 4; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02688,"min":-0.9136,"nonzero":414}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.7660205364227295,"distributions[0].entropy_normalized":0.98563480377197….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.579948902130127,"[0].source_payload.state_before.hp":95.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":89.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=8; economic.gold_after=4; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=8; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Xayah | 7ca9b803-76eb-4283-9648-7f98bfd81149 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 56b3bab3-f85f-4065-a392-f191e3b9a8a9 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 55332573-18f4-4724-a314-6f978e772207 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 23a7be1c-afbc-4200-98c5-f6752ea11e7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 561fb9a8-e987-4935-b11c-6c6104ced65d | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Xayah | 7ca9b803-76eb-4283-9648-7f98bfd81149 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 56b3bab3-f85f-4065-a392-f191e3b9a8a9 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 55332573-18f4-4724-a314-6f978e772207 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 23a7be1c-afbc-4200-98c5-f6752ea11e7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 561fb9a8-e987-4935-b11c-6c6104ced65d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 16 · player_seq 16

- Identidade: engine_match_id=1; decision_sequence=16; composition=native-candidate-set:v1:1:1:1:2:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=95.0; nível=5; XP=4; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02717,"min":-0.9136,"nonzero":418}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.7665845155715942,"distributions[0].entropy_normalized":0.98594957590103….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.579948902130127,"[0].source_payload.state_before.hp":95.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":89.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Xayah | 7ca9b803-76eb-4283-9648-7f98bfd81149 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 56b3bab3-f85f-4065-a392-f191e3b9a8a9 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 55332573-18f4-4724-a314-6f978e772207 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 23a7be1c-afbc-4200-98c5-f6752ea11e7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 561fb9a8-e987-4935-b11c-6c6104ced65d | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Xayah | 7ca9b803-76eb-4283-9648-7f98bfd81149 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 56b3bab3-f85f-4065-a392-f191e3b9a8a9 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 55332573-18f4-4724-a314-6f978e772207 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 23a7be1c-afbc-4200-98c5-f6752ea11e7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 561fb9a8-e987-4935-b11c-6c6104ced65d | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **29**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
