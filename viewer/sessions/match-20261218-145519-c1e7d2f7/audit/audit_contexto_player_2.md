# Contexto de decisões — Jogador 2

- Decisões registradas: **128**.
- Ações: {"BUY":14,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":4,"MOVE_BENCH":54,"PASS":42,"SELL":7}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0012451701331883669; combate=0.0; colocação=0.0; retornada=-0.0012451701331883669.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02449,"min":0.0,"nonzero":367}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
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
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_Karma18 | 2f83d3d4-5487-4aa7-8831-52a3e3a9035e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | c244eedf-de92-4fd9-af9a-8dbde57c5d60 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | ee0b29c2-f329-45f2-b0e4-bb3dfc493b14 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | b0ed158b-1a23-4268-8f80-d9634e0ee33b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 292ef825-d326-4dd8-9c42-c47cfc62116f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02443,"min":-0.6077,"nonzero":375}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_Karma18 | 2f83d3d4-5487-4aa7-8831-52a3e3a9035e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | c244eedf-de92-4fd9-af9a-8dbde57c5d60 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | ee0b29c2-f329-45f2-b0e4-bb3dfc493b14 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | b0ed158b-1a23-4268-8f80-d9634e0ee33b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 292ef825-d326-4dd8-9c42-c47cfc62116f | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_Karma18 | 2f83d3d4-5487-4aa7-8831-52a3e3a9035e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | c244eedf-de92-4fd9-af9a-8dbde57c5d60 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | ee0b29c2-f329-45f2-b0e4-bb3dfc493b14 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | b0ed158b-1a23-4268-8f80-d9634e0ee33b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 292ef825-d326-4dd8-9c42-c47cfc62116f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02612,"min":-0.92127,"nonzero":394}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.006997344084084034,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_g….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Leona"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.019295666366815567; combate=0.0; colocação=0.0; retornada=0.019295666366815567.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02691,"min":-0.92127,"nonzero":407}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":1.1103098392486572,"composition_decision.log_probability":-1.0484930276870728,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.11030983….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.006997344084084034,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_g….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | bench | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=—; combate=—; colocação=—; retornada=0.006997344084084034.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02709,"min":-0.0416,"nonzero":405}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":1.1172932386398315,"composition_decision.log_probability":-1.0493091344833374,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.11729323….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | bench | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02763,"min":-0.21287,"nonzero":413}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0003694284532684833,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Sejuani"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0026121039409190416; combate=0.0; colocação=0.0; retornada=0.0026121039409190416.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02843,"min":-0.27287,"nonzero":428}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":1.583055853843689,"composition_decision.log_probability":-1.004535436630249,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.5830558538….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0003694284532684833,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=—; combate=—; colocação=—; retornada=0.0003694284532684833.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02846,"min":-0.20867,"nonzero":426}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":1.3781611919403076,"composition_decision.log_probability":-0.570958137512207,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.378161191….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 2; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=1/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02972,"min":-0.09255,"nonzero":442}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Yunara"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=2; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=2; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=1/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.016888165846467018; combate=0.0; colocação=0.0; retornada=-0.016888165846467018.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0305,"min":-0.09255,"nonzero":456}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.06188923865556717,"composition_decision.log_probability":-0.009528636932373047,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.06188….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-4 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=native-candidate-set:v1:1:1:1:4:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=2; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=1/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=—; combate=—; colocação=—; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03036,"min":-0.58115,"nonzero":455}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":0.028482381254434586,"composition_decision.log_probability":-0.0036172866821289062,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.028….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=6; economic.gold_after_step=6; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | e2e6d682-b207-4a6c-858b-9a3c5c11a38d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 6556f264-6237-4af2-ab1b-52bf9a6246c1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | 18082e05-51e8-4142-b541-c3d7d781b878 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2ffdabd7-c3ce-44f6-ba26-de66bd2c7216 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | 3eefd13b-5716-4917-a616-c3589f115098 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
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

- Decisões não detalhadas por limite/prioridade: **117**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
