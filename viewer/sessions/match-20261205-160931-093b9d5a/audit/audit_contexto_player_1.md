# Contexto de decisões — Jogador 1

- Decisões registradas: **96**.
- Ações: {"BUY":1,"BUY_XP":9,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":2,"MOVE_BOARD":66,"PASS":17}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02383,"min":0.0,"nonzero":362}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,0,12,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":0.4504106342792511,"distributions[0].entropy_normalized":0.4099814295768738,"distributions[0].selected_probability":0.8694040775299072,"distributions[0].top_choices[0].probability":0.8694040775299072,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02396,"min":0.0,"nonzero":370}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,12,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6926717758178711,"distributions[0].entropy_normalized":0.9993141293525696,"distributions[0].selected_probability":0.5154152512550354,"distributions[0].top_choices[0].probability":0.5154152512550354,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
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
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 1-2 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02495,"min":-0.0637,"nonzero":382}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.2392367124557495,"distributions[0].entropy_normalized":0.8939203023910522,"distributions[0].selected_probability":0.35588717460632324,"distributions[0].top_choices[0].probability":0.35588717460632324,"distributions[0].top_choices[1].probabil….
- Mudanças de unidade por identidade: adicionadas=["DA_Cinderling18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | bench | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BENCH · round 1-2 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02541,"min":-0.1237,"nonzero":392}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[3,0,0,15,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.5237758159637451,"distributions[0].entropy_normalized":0.9467751383781433,"distributions[0].selected_probability":0.37266233563423157,"distributions[0].top_choices[0].probability":0.37266233563423157,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | bench | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-2 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0254,"min":-0.2274,"nonzero":392}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[4,0,0,0,15,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.0851777791976929,"distributions[0].entropy_normalized":0.9877713918685913,"distributions[0].selected_probability":0.39481863379478455,"distributions[0].top_choices[0].probability":0.39481863379478455,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":15} | não registrado |
| antes | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-2 · step 15 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":15} | não registrado |
| antes | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-3 · step 22 · player_seq 22

- Identidade: engine_match_id=1; decision_sequence=22; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02571,"min":-0.5574,"nonzero":401}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,15,13],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.9267235994338989,"distributions[0].entropy_normalized":0.6684897541999817,"distributions[0].selected_probability":0.6657667756080627,"distributions[0].top_choices[0].probability":0.6657667756080627,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":15} | não registrado |
| antes | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02574,"min":-0.3074,"nonzero":402}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,13,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.0806927680969238,"distributions[0].entropy_normalized":0.7795550227165222,"distributions[0].selected_probability":0.5520930886268616,"distributions[0].top_choices[0].probability":0.5520930886268616,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-3 · step 24 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY_XP · round 1-4 · step 30 · player_seq 30

- Identidade: engine_match_id=1; decision_sequence=30; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=6; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 6 → 2; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0259,"min":-0.2274,"nonzero":404}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.4065362215042114,"distributions[0].entropy_normalized":0.8739300966262817,"distributions[0].selected_probability":0.408193975687027,"distributions[0].top_choices[0].probability":0.408193975687027,"distributions[0].top_choices[1].probabili….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=6; economic.gold_after=2; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=6; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 31 · player_seq 31

- Identidade: engine_match_id=1; decision_sequence=31; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02594,"min":-0.2274,"nonzero":405}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,13,17],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2292298078536987,"distributions[0].entropy_normalized":0.8867018818855286,"distributions[0].selected_probability":0.40728700160980225,"distributions[0].top_choices[0].probability":0.40728700160980225,"distributions[0].top_choices[1]….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 32 · player_seq 32

- Identidade: engine_match_id=1; decision_sequence=32; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02592,"min":-0.2274,"nonzero":404}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,17],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2575910091400146,"distributions[0].entropy_normalized":0.9071601629257202,"distributions[0].selected_probability":0.39590516686439514,"distributions[0].top_choices[0].probability":0.39590516686439514,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….


## Dano e contribuição por unidade observados

Nenhum evento de dano por unidade foi persistido/correlacionado nos logs desta sessão.

## Limitações

- Decisões não detalhadas por limite/prioridade: **83**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
