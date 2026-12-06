# Contexto de decisões — Jogador 4

- Decisões registradas: **94**.
- Ações: {"BUY_XP":19,"CRAFT_AND_EQUIP":2,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":1,"MOVE_BOARD":59,"PASS":12}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02389,"min":0.0,"nonzero":361}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,0,12,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":0.6977465152740479,"distributions[0].entropy_normalized":0.6351162195205688,"distributions[0].selected_probability":0.7565281987190247,"distributions[0].top_choices[0].probability":0.7565281987190247,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02402,"min":0.0,"nonzero":369}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,12,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6931196451187134,"distributions[0].entropy_normalized":0.9999602437019348,"distributions[0].selected_probability":0.5037111639976501,"distributions[0].top_choices[0].probability":0.5037111639976501,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-1 · step 3 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### PASS · round 1-2 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02463,"min":-0.0557,"nonzero":380}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[6,0,0,0,0,0],"action_name":"PASS","distributions[0].entropy_nats":1.2701292037963867,"distributions[0].entropy_normalized":0.916204571723938,"distributions[0].selected_probability":0.32805556058883667,"distributions[0].top_choices[0].probability":0.32805556058883667,"distributions[0].top_choices[1].probabil….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### BUY_XP · round 1-3 · step 22 · player_seq 22

- Identidade: engine_match_id=1; decision_sequence=22; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02471,"min":-0.0557,"nonzero":381}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.515196442604065,"distributions[0].entropy_normalized":0.941444456577301,"distributions[0].selected_probability":0.30148059129714966,"distributions[0].top_choices[0].probability":0.30148059129714966,"distributions[0].top_choices[1].probabi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02409,"min":-0.0557,"nonzero":371}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,17],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6838482022285461,"distributions[0].entropy_normalized":0.9865844249725342,"distributions[0].selected_probability":0.5680813193321228,"distributions[0].top_choices[0].probability":0.5680813193321228,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 24 · player_seq 24

- Identidade: engine_match_id=1; decision_sequence=24; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02384,"min":-0.2257,"nonzero":368}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,17,27],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6909860968589783,"distributions[0].entropy_normalized":0.9968822002410889,"distributions[0].selected_probability":0.532859742641449,"distributions[0].top_choices[0].probability":0.532859742641449,"distributions[0].top_choices[1].pro….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-3 · step 25 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-4 · step 30 · player_seq 30

- Identidade: engine_match_id=1; decision_sequence=30; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02487,"min":-0.2257,"nonzero":382}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,27,13],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.256611943244934,"distributions[0].entropy_normalized":0.9064539074897766,"distributions[0].selected_probability":0.3449338972568512,"distributions[0].top_choices[0].probability":0.3449338972568512,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 31 · player_seq 31

- Identidade: engine_match_id=1; decision_sequence=31; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02497,"min":0.0,"nonzero":384}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,13,23],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.3439470529556274,"distributions[0].entropy_normalized":0.9694528579711914,"distributions[0].selected_probability":0.34707239270210266,"distributions[0].top_choices[0].probability":0.34707239270210266,"distributions[0].top_choices[1]….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-4 · step 32 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-1 · step 37 · player_seq 37

- Identidade: engine_match_id=1; decision_sequence=37; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,true,true,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02554,"min":-0.2257,"nonzero":399}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,23,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.6604080200195312,"distributions[0].entropy_normalized":0.9266913533210754,"distributions[0].selected_probability":0.2808576226234436,"distributions[0].top_choices[0].probability":0.2808576226234436,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 2-1 · step 38 · player_seq 38

- Identidade: engine_match_id=1; decision_sequence=38; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,true,true,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02564,"min":-0.0557,"nonzero":401}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":48425.0,"mean":9798.5,"min":0.0,"nonzero":3}],["semantic_state.items.trait_ids[0][1]"….
- PPO output observado: {"action":[4,0,0,0,0,9],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.6649360656738281,"distributions[0].entropy_normalized":0.9292184710502625,"distributions[0].selected_probability":0.28704559803009033,"distributions[0].top_choices[0].probability":0.28704559803009033,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":9} | não registrado |
| depois | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….


## Dano e contribuição por unidade observados

Nenhum evento de dano por unidade foi persistido/correlacionado nos logs desta sessão.

## Limitações

- Decisões não detalhadas por limite/prioridade: **81**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
