# Contexto de decisões — Jogador 7

- Decisões registradas: **70**.
- Ações: {"BUY":9,"BUY_XP":38,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":5,"MOVE_BOARD":8,"SELL":1}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### BUY · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02593,"min":-0.15523,"nonzero":386}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[0,3,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.3195397853851318,"distributions[0].entropy_normalized":0.9518467783927917,….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Varus"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0071664550341665745; combate=0.0; colocação=0.0; retornada=-0.0071664550341665745.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02684,"min":-0.21523,"nonzero":401}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[3,0,0,5,0,0],"action_name":"MOVE_BENCH","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.5730006694793701,"distributions[0].entropy_normalized":0.9773602485….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.014348101802170277; combate=0.0; colocação=0.0; retornada=0.014348101802170277.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02681,"min":-0.74085,"nonzero":405}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,21,10],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.0897390842437744,"distributions[0].entropy_normalized":0.99192327….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.009274582378566265; combate=0.0; colocação=0.0; retornada=0.009274582378566265.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02823,"min":-0.49085,"nonzero":420}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,5,10],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.2734898328781128,"distributions[0].entropy_normalized":0.918628752….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.0027082061860710382,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 2; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010831069201231003; combate=0.0; colocação=0.0; retornada=0.010831069201231003.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02849,"min":-0.41085,"nonzero":421}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[0,1,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.2252024412155151,"distributions[0].entropy_normalized":0.883796751499176,"….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.0027082061860710382,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Akali_AD"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=2; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | bench | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=5; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 5 → 1; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02959,"min":-0.41085,"nonzero":439}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.27854323387146,"distributions[0].entropy_normalized":0.7944035530090332….
- Resultado temporal correlacionado: {"[0].source_payload.reward":7.952447049319744e-05,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=5; economic.gold_after=1; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=5; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=1; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02986,"min":-0.37185,"nonzero":444}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[0,1,0,0,0,0],"action_name":"BUY","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.0735515356063843,"distributions[0].entropy_normalized":0.9771887063980103,….
- Resultado temporal correlacionado: {"[0].source_payload.reward":7.952447049319744e-05,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Veigar"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-1 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010729560628533363; combate=0.0; colocação=0.0; retornada=0.010729560628533363.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,true,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,true,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03364,"min":-0.51184,"nonzero":513}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[8,7,1,5,0,0],"action_name":"CRAFT_AND_EQUIP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.4415091276168823,"distributions[0].entropy_normalized":0.80452….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.7370495796203613,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gol….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_NightHarvester; alvo={"champion_id":"DA_18_Akali_AD","items_after":["TFT_Item_NightHarvester"],"location":"board","name":"Akali","slot":5,"star":1,"uuid":"66b7d7c5-62d3-49aa-b8f4-b3f936b1f987"}; fit=33.08500001206994; força estimada=0.7136319960242592; reward atribuição=0.007912673628169126.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_NightHarvester"] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007493999786674976; combate=0.0; colocação=0.0; retornada=0.007493999786674976.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,true,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03198,"min":-0.55184,"nonzero":477}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[8,3,5,5,0,0],"action_name":"CRAFT_AND_EQUIP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.4520937204360962,"distributions[0].entropy_normalized":0.81042….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.7370495796203613,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gol….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_SpectralGauntlet; alvo={"champion_id":"DA_18_Akali_AD","items_after":["TFT_Item_NightHarvester","TFT_Item_SpectralGauntlet"],"location":"board","name":"Akali","slot":5,"star":1,"uuid":"66b7d7c5-62d3-49a…; fit=24.833333; força estimada=0.36237184837822667; reward atribuição=0.005494000144685962.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_NightHarvester"] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_NightHarvester","TFT_Item_SpectralGauntlet"] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 15 · player_seq 15

- Identidade: engine_match_id=1; decision_sequence=15; composition=native-candidate-set:v1:1:6:1:2:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=6; ouro=10; juros agora=1; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 10 → 6; custo=4; Δ ouro=-4; juros antes/depois=1/0; Δ juros potencial=-1; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.004611569922417402; combate=0.0; colocação=0.0; retornada=-0.004611569922417402.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03206,"min":-0.55184,"nonzero":474}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.2532011270523071,"distributions[0].entropy_normalized":0.77865761518478….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.3715126514434814,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":1,"[0].source_payload.state_before.win_streak":1,"[0].source_payload.state_before.wins":1,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gol….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=10; economic.gold_after=6; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=5; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=0; economic.potential_interest_delta=-1; economic.interest_income=0; economic.strategic_snapshot_before.gold=10; economic.strategic_snapshot_after.gold=6; economic.gold_after_step=6; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_NightHarvester","TFT_Item_SpectralGauntlet"] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_NightHarvester","TFT_Item_SpectralGauntlet"] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **60**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
