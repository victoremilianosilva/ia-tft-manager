# Contexto de decisões — Jogador 7

- Decisões registradas: **51**.
- Ações: {"BUY_XP":4,"CRAFT_AND_EQUIP":3,"MOVE_BOARD":44}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.019875317811965942; combate=0.0; colocação=0.0; retornada=0.019875317811965942.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0245,"min":-0.2257,"nonzero":373}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[4,0,0,0,21,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.3199971914291382,"distributions[0].entropy_normalized":0.9521766901016235,"distributions[0].selected_probability":0.39025381207466125,"distributions[0].top_choices[0].probability":0.39025381207466125,"distributions[0].top_choices[1].….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.01698414236307144; combate=0.0; colocação=0.0; retornada=-0.01698414236307144.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02469,"min":-0.0557,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":53561.0,"mean":10988.3,"min":0.0,"nonzero":3}],["semantic_state.items.trait_ids[0][1]….
- PPO output observado: {"action":[4,0,0,0,0,23],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.3359625339508057,"distributions[0].entropy_normalized":0.9636932611465454,"distributions[0].selected_probability":0.3661191165447235,"distributions[0].top_choices[0].probability":0.3661191165447235,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0034358473494648933; combate=0.0; colocação=0.0; retornada=0.0034358473494648933.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02494,"min":-0.2257,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,23,15],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5538170337677002,"distributions[0].entropy_normalized":0.9654408097267151,"distributions[0].selected_probability":0.302156001329422,"distributions[0].top_choices[0].probability":0.302156001329422,"distributions[0].top_choices[1].pro….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.014754509553313255; combate=0.0; colocação=0.0; retornada=0.014754509553313255.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02496,"min":-0.2257,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,15,11],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5131880044937134,"distributions[0].entropy_normalized":0.9401965737342834,"distributions[0].selected_probability":0.35268035531044006,"distributions[0].top_choices[0].probability":0.35268035531044006,"distributions[0].top_choices[1]….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":15} | não registrado |
| antes | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0012980162864550948; combate=0.0; colocação=0.0; retornada=0.0012980162864550948.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02495,"min":0.0,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,11,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5603001117706299,"distributions[0].entropy_normalized":0.9694689512252808,"distributions[0].selected_probability":0.2957213521003723,"distributions[0].top_choices[0].probability":0.2957213521003723,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.001202064799144864; combate=0.0; colocação=0.0; retornada=-0.001202064799144864.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02498,"min":-0.0557,"nonzero":380}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,1],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5640709400177002,"distributions[0].entropy_normalized":0.9718118906021118,"distributions[0].selected_probability":0.28908902406692505,"distributions[0].top_choices[0].probability":0.28908902406692505,"distributions[0].top_choices[1].p….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-1 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=11; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 11; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=unavailable; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0008612947422079742; combate=0.0; colocação=0.0; retornada=0.0008612947422079742.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,true,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,true,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02555,"min":-0.0557,"nonzero":395}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[8,7,5,1,0,0],"action_name":"CRAFT_AND_EQUIP","distributions[0].entropy_nats":1.7691057920455933,"distributions[0].entropy_normalized":0.9873567223548889,"distributions[0].selected_probability":0.19708853960037231,"distributions[0].top_choices[0].probability":0.19708853960037231,"distributions[0].top_choices….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.3413126468658447,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gol….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_Quicksilver; alvo={"champion_id":"DA_18_Akali_AD","items_after":["TFT_Item_Quicksilver"],"location":"board","name":"Akali","slot":1,"star":1,"uuid":"66b7d7c5-62d3-49aa-b8f4-b3f936b1f987"}; fit=13.752999999094754; força estimada=0.6405415995511723; reward atribuição=0.0008612947185127913.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=11; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=7; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=11; economic.gold_after_step=11; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver"] | {"column":0,"row":1} | não registrado |
| depois | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-2 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=18; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 18 → 18; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.00149838300421834; combate=0.0; colocação=0.0; retornada=-0.00149838300421834.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,true,false,true,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,true,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,true,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02538,"min":-0.0557,"nonzero":390}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,1,12],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.7613656520843506,"distributions[0].entropy_normalized":0.9830368757247925,"distributions[0].selected_probability":0.21363763511180878,"distributions[0].top_choices[0].probability":0.21363763511180878,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=18; economic.gold_after=18; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=12; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=18; economic.strategic_snapshot_after.gold=18; economic.gold_after_step=18; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver"] | {"column":0,"row":1} | não registrado |
| antes | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver"] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-2 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=18; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 18 → 18; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,true,false,true,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,true,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,true,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02533,"min":0.0,"nonzero":389}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,12,8],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.7523969411849976,"distributions[0].entropy_normalized":0.9780313372612,"distributions[0].selected_probability":0.23407931625843048,"distributions[0].top_choices[0].probability":0.23407931625843048,"distributions[0].top_choices[1].pro….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=18; economic.gold_after=18; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=12; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=18; economic.strategic_snapshot_after.gold=18; economic.gold_after_step=18; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver"] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver"] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-3 · step 16 · player_seq 16

- Identidade: engine_match_id=1; decision_sequence=16; composition=@0.
- Contexto pré-ação: HP=95.0; nível=4; XP=4; ouro=24; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 24 → 24; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=unavailable; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0043597654439508915; combate=0.0; colocação=0.0; retornada=0.0043597654439508915.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,true,false,true,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,true,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,true,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02516,"min":0.0,"nonzero":389}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[8,3,1,8,0,0],"action_name":"CRAFT_AND_EQUIP","distributions[0].entropy_nats":1.775743007659912,"distributions[0].entropy_normalized":0.9910610318183899,"distributions[0].selected_probability":0.20193222165107727,"distributions[0].top_choices[0].probability":0.20193222165107727,"distributions[0].top_choices[….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.3413126468658447,"[0].source_payload.state_before.hp":95.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":1,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_RedBuff; alvo={"champion_id":"DA_18_Akali_AD","items_after":["TFT_Item_Quicksilver","TFT_Item_RedBuff"],"location":"board","name":"Akali","slot":8,"star":1,"uuid":"66b7d7c5-62d3-49aa-b8f4-b3f93…; fit=21.004666993562697; força estimada=0.4179276375143185; reward atribuição=-0.0013909188765467686.
- Campos de custo/oportunidade: economic.gold_before=24; economic.gold_after=24; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=18; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=24; economic.strategic_snapshot_after.gold=24; economic.gold_after_step=24; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver"] | {"column":0,"row":8} | não registrado |
| antes | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-3 · step 17 · player_seq 17

- Identidade: engine_match_id=1; decision_sequence=17; composition=@0.
- Contexto pré-ação: HP=95.0; nível=4; XP=4; ouro=24; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 24 → 20; custo=4; Δ ouro=-4; juros antes/depois=2/2; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02514,"min":0.0,"nonzero":386}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.5988860130310059,"distributions[0].entropy_normalized":0.9934437274932861,"distributions[0].selected_probability":0.2325119525194168,"distributions[0].top_choices[0].probability":0.2325119525194168,"distributions[0].top_choices[1].probabi….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.3413126468658447,"[0].source_payload.state_before.hp":95.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":1,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=24; economic.gold_after=20; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=18; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=24; economic.strategic_snapshot_after.gold=20; economic.gold_after_step=20; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":8} | não registrado |
| antes | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **40**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
