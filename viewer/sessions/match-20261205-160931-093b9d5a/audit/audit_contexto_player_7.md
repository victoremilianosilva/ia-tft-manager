# Contexto de decisões — Jogador 7

- Decisões registradas: **110**.
- Ações: {"BUY":1,"BUY_XP":28,"CRAFT_AND_EQUIP":2,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":2,"MOVE_BOARD":65,"PASS":10}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02407,"min":0.0,"nonzero":372}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,12,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6820136904716492,"distributions[0].entropy_normalized":0.9839377403259277,"distributions[0].selected_probability":0.5744718909263611,"distributions[0].top_choices[0].probability":0.5744718909263611,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Camille | 9c3220ed-ccb4-480d-a9cd-10c1a2669aff | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 540ac131-4503-44fd-8006-4b013e1e70dc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | c2a4318c-af60-41e2-8e14-c3ad967569a0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1e361789-7b1a-4d4a-b531-6ba376fceaf9 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 338c1941-ff99-495d-9b7e-3d1f8f8c80e6 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Camille | 9c3220ed-ccb4-480d-a9cd-10c1a2669aff | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 540ac131-4503-44fd-8006-4b013e1e70dc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | c2a4318c-af60-41e2-8e14-c3ad967569a0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1e361789-7b1a-4d4a-b531-6ba376fceaf9 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 338c1941-ff99-495d-9b7e-3d1f8f8c80e6 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-2 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02481,"min":-0.0557,"nonzero":382}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,13],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2582199573516846,"distributions[0].entropy_normalized":0.9076138734817505,"distributions[0].selected_probability":0.33717840909957886,"distributions[0].top_choices[0].probability":0.33717840909957886,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-2 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02466,"min":0.0,"nonzero":381}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,13,17],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.3217583894729614,"distributions[0].entropy_normalized":0.953447163105011,"distributions[0].selected_probability":0.32519519329071045,"distributions[0].top_choices[0].probability":0.32519519329071045,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### BUY_XP · round 1-3 · step 22 · player_seq 22

- Identidade: engine_match_id=1; decision_sequence=22; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02507,"min":-0.2257,"nonzero":384}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.4080020189285278,"distributions[0].entropy_normalized":0.8748408555984497,"distributions[0].selected_probability":0.3022144138813019,"distributions[0].top_choices[0].probability":0.3022144138813019,"distributions[0].top_choices[1].probabi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02434,"min":-0.2257,"nonzero":372}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,17,27],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6793688535690308,"distributions[0].entropy_normalized":0.9801220893859863,"distributions[0].selected_probability":0.5828098058700562,"distributions[0].top_choices[0].probability":0.5828098058700562,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 24 · player_seq 24

- Identidade: engine_match_id=1; decision_sequence=24; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02417,"min":-0.2257,"nonzero":370}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,27,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6825144290924072,"distributions[0].entropy_normalized":0.9846602082252502,"distributions[0].selected_probability":0.5727840662002563,"distributions[0].top_choices[0].probability":0.5727840662002563,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 30 · player_seq 30

- Identidade: engine_match_id=1; decision_sequence=30; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02478,"min":-0.0557,"nonzero":381}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":53561.0,"mean":10988.3,"min":0.0,"nonzero":3}],["semantic_state.items.trait_ids[0][1]….
- PPO output observado: {"action":[4,0,0,0,0,23],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2740870714187622,"distributions[0].entropy_normalized":0.9190595746040344,"distributions[0].selected_probability":0.3563375771045685,"distributions[0].top_choices[0].probability":0.3563375771045685,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Warwick | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Warwick | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 31 · player_seq 31

- Identidade: engine_match_id=1; decision_sequence=31; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02458,"min":-0.2257,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,23,15],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2769356966018677,"distributions[0].entropy_normalized":0.9211143851280212,"distributions[0].selected_probability":0.38525572419166565,"distributions[0].top_choices[0].probability":0.38525572419166565,"distributions[0].top_choices[1]….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Warwick | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Warwick | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 2-1 · step 37 · player_seq 37

- Identidade: engine_match_id=1; decision_sequence=37; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,true,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,true,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02529,"min":-0.2257,"nonzero":394}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,15,9],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.7339226007461548,"distributions[0].entropy_normalized":0.967720627784729,"distributions[0].selected_probability":0.2489580661058426,"distributions[0].top_choices[0].probability":0.2489580661058426,"distributions[0].top_choices[1].pro….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":15} | não registrado |
| antes | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":9} | não registrado |
| depois | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### BUY_XP · round 2-1 · step 38 · player_seq 38

- Identidade: engine_match_id=1; decision_sequence=38; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 3; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,true,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,true,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02538,"min":0.0,"nonzero":395}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.7459900379180908,"distributions[0].entropy_normalized":0.9744555950164795,"distributions[0].selected_probability":0.2144586443901062,"distributions[0].top_choices[0].probability":0.2144586443901062,"distributions[0].top_choices[1].probabi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=3; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":9} | não registrado |
| antes | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":9} | não registrado |
| depois | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 2-1 · step 39 · player_seq 39

- Identidade: engine_match_id=1; decision_sequence=39; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=8; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,true,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,true,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02545,"min":0.0,"nonzero":396}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,9,18],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.557990550994873,"distributions[0].entropy_normalized":0.9680339097976685,"distributions[0].selected_probability":0.2787199020385742,"distributions[0].top_choices[0].probability":0.2787199020385742,"distributions[0].top_choices[1].pro….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":9} | não registrado |
| antes | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":18} | não registrado |
| depois | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 2-1 · step 40 · player_seq 40

- Identidade: engine_match_id=1; decision_sequence=40; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=8; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,true,false,true,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,true,false,true,false,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,true,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02533,"min":-0.2257,"nonzero":394}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,18,19],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5013492107391357,"distributions[0].entropy_normalized":0.9328407049179077,"distributions[0].selected_probability":0.27531757950782776,"distributions[0].top_choices[0].probability":0.27531757950782776,"distributions[0].top_choices[1]….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":18} | não registrado |
| antes | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":19} | não registrado |
| depois | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….


## Dano e contribuição por unidade observados

Nenhum evento de dano por unidade foi persistido/correlacionado nos logs desta sessão.

## Limitações

- Decisões não detalhadas por limite/prioridade: **98**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
