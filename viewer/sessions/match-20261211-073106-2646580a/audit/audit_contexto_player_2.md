# Contexto de decisões — Jogador 2

- Decisões registradas: **37**.
- Ações: {"MOVE_BOARD":37}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.021430937573313713; combate=0.0; colocação=0.0; retornada=-0.021430937573313713.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0246,"min":-0.6277,"nonzero":378}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[4,0,0,0,21,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.305407166481018,"distributions[0].entropy_normalized":0.941652238368988,"distributions[0].selected_probability":0.4126100242137909,"distributions[0].top_choices[0].probability":0.4126100242137909,"distributions[0].top_choices[1].prob….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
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
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.024574046954512596; combate=0.0; colocação=0.0; retornada=0.024574046954512596.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02444,"min":-0.7877,"nonzero":380}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":43987.0,"mean":8731.8,"min":0.0,"nonzero":3}],["semantic_state.items.trait_ids[0][1]"….
- PPO output observado: {"action":[4,0,0,0,0,23],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.1892691850662231,"distributions[0].entropy_normalized":0.8578763604164124,"distributions[0].selected_probability":0.5239160656929016,"distributions[0].top_choices[0].probability":0.5239160656929016,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.007014074828475714; combate=0.0; colocação=0.0; retornada=-0.007014074828475714.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02479,"min":-0.6277,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,23,15],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5446827411651611,"distributions[0].entropy_normalized":0.9597653150558472,"distributions[0].selected_probability":0.3186318576335907,"distributions[0].top_choices[0].probability":0.3186318576335907,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.003375543048605323; combate=0.0; colocação=0.0; retornada=-0.003375543048605323.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02472,"min":-0.6277,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,15,11],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5311788320541382,"distributions[0].entropy_normalized":0.951374888420105,"distributions[0].selected_probability":0.332357794046402,"distributions[0].top_choices[0].probability":0.332357794046402,"distributions[0].top_choices[1].prob….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":15} | não registrado |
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

#### MOVE_BOARD · round 1-4 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.009610015898942947; combate=0.0; colocação=0.0; retornada=-0.009610015898942947.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02481,"min":-0.6277,"nonzero":382}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,11,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5497667789459229,"distributions[0].entropy_normalized":0.9629242420196533,"distributions[0].selected_probability":0.31050828099250793,"distributions[0].top_choices[0].probability":0.31050828099250793,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.00295112282037735; combate=0.0; colocação=0.0; retornada=-0.00295112282037735.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02473,"min":-0.7877,"nonzero":383}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,1],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5459606647491455,"distributions[0].entropy_normalized":0.9605593681335449,"distributions[0].selected_probability":0.31279709935188293,"distributions[0].top_choices[0].probability":0.31279709935188293,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-1 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=11; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 11; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010281931608915329; combate=0.0; colocação=0.0; retornada=0.010281931608915329.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02508,"min":-0.8077,"nonzero":398}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,1,8],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.647998571395874,"distributions[0].entropy_normalized":0.9197655320167542,"distributions[0].selected_probability":0.3544269800186157,"distributions[0].top_choices[0].probability":0.3544269800186157,"distributions[0].top_choices[1].prob….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.247375249862671,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":97.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=11; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=7; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=11; economic.gold_after_step=11; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_18_Veigar | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-2 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=@0.
- Contexto pré-ação: HP=97.0; nível=4; XP=2; ouro=17; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 17 → 17; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02518,"min":-0.6477,"nonzero":401}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,8,12],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.6098134517669678,"distributions[0].entropy_normalized":0.8984540104866028,"distributions[0].selected_probability":0.390987753868103,"distributions[0].top_choices[0].probability":0.390987753868103,"distributions[0].top_choices[1].prob….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.247375249862671,"[0].source_payload.state_before.hp":97.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":94.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=17; economic.gold_after=17; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=11; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=17; economic.strategic_snapshot_after.gold=17; economic.gold_after_step=17; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":8} | não registrado |
| antes | shop | DA_18_Xayah | 7ca9b803-76eb-4283-9648-7f98bfd81149 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 56b3bab3-f85f-4065-a392-f191e3b9a8a9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 55332573-18f4-4724-a314-6f978e772207 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 23a7be1c-afbc-4200-98c5-f6752ea11e7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 561fb9a8-e987-4935-b11c-6c6104ced65d | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Xayah | 7ca9b803-76eb-4283-9648-7f98bfd81149 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 56b3bab3-f85f-4065-a392-f191e3b9a8a9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 55332573-18f4-4724-a314-6f978e772207 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 23a7be1c-afbc-4200-98c5-f6752ea11e7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 561fb9a8-e987-4935-b11c-6c6104ced65d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-2 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=@0.
- Contexto pré-ação: HP=97.0; nível=4; XP=2; ouro=17; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 17 → 17; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.004543558228760958; combate=0.0; colocação=0.0; retornada=0.004543558228760958.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02518,"min":-0.6477,"nonzero":401}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,12,20],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5830662250518799,"distributions[0].entropy_normalized":0.883526086807251,"distributions[0].selected_probability":0.4117652177810669,"distributions[0].top_choices[0].probability":0.4117652177810669,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.247375249862671,"[0].source_payload.state_before.hp":97.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":94.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=17; economic.gold_after=17; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=11; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=17; economic.strategic_snapshot_after.gold=17; economic.gold_after_step=17; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Xayah | 7ca9b803-76eb-4283-9648-7f98bfd81149 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 56b3bab3-f85f-4065-a392-f191e3b9a8a9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 55332573-18f4-4724-a314-6f978e772207 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 23a7be1c-afbc-4200-98c5-f6752ea11e7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 561fb9a8-e987-4935-b11c-6c6104ced65d | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":20} | não registrado |
| depois | shop | DA_18_Xayah | 7ca9b803-76eb-4283-9648-7f98bfd81149 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 56b3bab3-f85f-4065-a392-f191e3b9a8a9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 55332573-18f4-4724-a314-6f978e772207 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 23a7be1c-afbc-4200-98c5-f6752ea11e7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 561fb9a8-e987-4935-b11c-6c6104ced65d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-3 · step 16 · player_seq 16

- Identidade: engine_match_id=1; decision_sequence=16; composition=@0.
- Contexto pré-ação: HP=94.0; nível=4; XP=4; ouro=24; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 24 → 24; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.001713540288619697; combate=0.0; colocação=0.0; retornada=-0.001713540288619697.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02535,"min":-0.6477,"nonzero":398}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,20,9],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.6475508213043213,"distributions[0].entropy_normalized":0.9195156097412109,"distributions[0].selected_probability":0.35405233502388,"distributions[0].top_choices[0].probability":0.35405233502388,"distributions[0].top_choices[1].probab….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=24; economic.gold_after=24; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=17; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=24; economic.strategic_snapshot_after.gold=24; economic.gold_after_step=24; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":20} | não registrado |
| antes | shop | DA_18_Camille | f75a22a6-8a32-4581-8724-bdb7712c21ee | 1 | [] | — | não registrado |
| antes | shop | DA_18_MasterYi_AD | 8c364966-f97c-4f54-b087-ddd182a9f8ea | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 95dad944-37ad-4a7a-ab57-8b92635fb4b2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | adc92aa3-18ee-46c7-b2ab-cad83a0b2ae6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | e9e61ad8-ae9d-4989-8061-94edb3a9bdd5 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":9} | não registrado |
| depois | shop | DA_18_Camille | f75a22a6-8a32-4581-8724-bdb7712c21ee | 1 | [] | — | não registrado |
| depois | shop | DA_18_MasterYi_AD | 8c364966-f97c-4f54-b087-ddd182a9f8ea | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 95dad944-37ad-4a7a-ab57-8b92635fb4b2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | adc92aa3-18ee-46c7-b2ab-cad83a0b2ae6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | e9e61ad8-ae9d-4989-8061-94edb3a9bdd5 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-3 · step 17 · player_seq 17

- Identidade: engine_match_id=1; decision_sequence=17; composition=@0.
- Contexto pré-ação: HP=94.0; nível=4; XP=4; ouro=24; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 24 → 24; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.004891757853329182; combate=0.0; colocação=0.0; retornada=-0.004891757853329182.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02536,"min":-0.6477,"nonzero":398}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,9,13],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.6558350324630737,"distributions[0].entropy_normalized":0.924139142036438,"distributions[0].selected_probability":0.3456234037876129,"distributions[0].top_choices[0].probability":0.3456234037876129,"distributions[0].top_choices[1].pro….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=24; economic.gold_after=24; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=17; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=24; economic.strategic_snapshot_after.gold=24; economic.gold_after_step=24; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":9} | não registrado |
| antes | shop | DA_18_Camille | f75a22a6-8a32-4581-8724-bdb7712c21ee | 1 | [] | — | não registrado |
| antes | shop | DA_18_MasterYi_AD | 8c364966-f97c-4f54-b087-ddd182a9f8ea | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 95dad944-37ad-4a7a-ab57-8b92635fb4b2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | adc92aa3-18ee-46c7-b2ab-cad83a0b2ae6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | e9e61ad8-ae9d-4989-8061-94edb3a9bdd5 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Camille | f75a22a6-8a32-4581-8724-bdb7712c21ee | 1 | [] | — | não registrado |
| depois | shop | DA_18_MasterYi_AD | 8c364966-f97c-4f54-b087-ddd182a9f8ea | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 95dad944-37ad-4a7a-ab57-8b92635fb4b2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | adc92aa3-18ee-46c7-b2ab-cad83a0b2ae6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | e9e61ad8-ae9d-4989-8061-94edb3a9bdd5 | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **26**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
