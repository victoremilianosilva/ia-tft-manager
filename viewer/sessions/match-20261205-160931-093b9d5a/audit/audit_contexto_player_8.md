# Contexto de decisões — Jogador 8

- Decisões registradas: **86**.
- Ações: {"BUY_XP":17,"CRAFT_AND_EQUIP":3,"MOVE_BENCH":1,"MOVE_BOARD":53,"PASS":12}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02386,"min":0.0,"nonzero":361}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,0,12,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":0.8363152742385864,"distributions[0].entropy_normalized":0.7612469792366028,"distributions[0].selected_probability":0.66826993227005,"distributions[0].top_choices[0].probability":0.66826993227005,"distributions[0].top_choices[1].probab….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 4382679e-4d9a-4ab8-8157-632147a13749 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 2bcd41ad-03ee-4ebb-aeba-b3f0f9582b36 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 1edd2e7f-c999-4a0a-a7b1-e9fcf3af0aa1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | d40a14f6-4b32-4cf9-8eb7-2778414b099a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 68901026-c6b2-4601-a703-cc1dcd7d4dc0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_RekSai | 4382679e-4d9a-4ab8-8157-632147a13749 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 2bcd41ad-03ee-4ebb-aeba-b3f0f9582b36 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 1edd2e7f-c999-4a0a-a7b1-e9fcf3af0aa1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | d40a14f6-4b32-4cf9-8eb7-2778414b099a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 68901026-c6b2-4601-a703-cc1dcd7d4dc0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.024,"min":0.0,"nonzero":369}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":10….
- PPO output observado: {"action":[6,0,0,0,0,0],"action_name":"PASS","distributions[0].entropy_nats":0.6924953460693359,"distributions[0].entropy_normalized":0.9990596175193787,"distributions[0].selected_probability":0.5180507898330688,"distributions[0].top_choices[0].probability":0.5180507898330688,"distributions[0].top_choices[1].probabili….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_RekSai | 4382679e-4d9a-4ab8-8157-632147a13749 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 2bcd41ad-03ee-4ebb-aeba-b3f0f9582b36 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 1edd2e7f-c999-4a0a-a7b1-e9fcf3af0aa1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | d40a14f6-4b32-4cf9-8eb7-2778414b099a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 68901026-c6b2-4601-a703-cc1dcd7d4dc0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_RekSai | 4382679e-4d9a-4ab8-8157-632147a13749 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 2bcd41ad-03ee-4ebb-aeba-b3f0f9582b36 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 1edd2e7f-c999-4a0a-a7b1-e9fcf3af0aa1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | d40a14f6-4b32-4cf9-8eb7-2778414b099a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 68901026-c6b2-4601-a703-cc1dcd7d4dc0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-2 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02474,"min":0.0,"nonzero":381}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,12,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2799127101898193,"distributions[0].entropy_normalized":0.9232618808746338,"distributions[0].selected_probability":0.3207686245441437,"distributions[0].top_choices[0].probability":0.3207686245441437,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-2 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02467,"min":-0.0557,"nonzero":382}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,17],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2763476371765137,"distributions[0].entropy_normalized":0.9206901788711548,"distributions[0].selected_probability":0.3580395579338074,"distributions[0].top_choices[0].probability":0.3580395579338074,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-2 · step 14 · player_seq None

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
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-3 · step 22 · player_seq 22

- Identidade: engine_match_id=1; decision_sequence=22; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02479,"min":-0.2257,"nonzero":383}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,17,15],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5604188442230225,"distributions[0].entropy_normalized":0.9695427417755127,"distributions[0].selected_probability":0.2520885765552521,"distributions[0].top_choices[0].probability":0.2520885765552521,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02468,"min":-0.2257,"nonzero":383}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,15,13],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5506532192230225,"distributions[0].entropy_normalized":0.9634749889373779,"distributions[0].selected_probability":0.2933134138584137,"distributions[0].top_choices[0].probability":0.2933134138584137,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":15} | não registrado |
| antes | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-3 · step 24 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY_XP · round 1-4 · step 30 · player_seq 30

- Identidade: engine_match_id=1; decision_sequence=30; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 3; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02476,"min":0.0,"nonzero":384}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.5270018577575684,"distributions[0].entropy_normalized":0.9487795829772949,"distributions[0].selected_probability":0.29160749912261963,"distributions[0].top_choices[0].probability":0.29160749912261963,"distributions[0].top_choices[1].proba….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=3; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 31 · player_seq 31

- Identidade: engine_match_id=1; decision_sequence=31; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02479,"min":0.0,"nonzero":385}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,13,23],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.300372838973999,"distributions[0].entropy_normalized":0.9380207061767578,"distributions[0].selected_probability":0.3825312852859497,"distributions[0].top_choices[0].probability":0.3825312852859497,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 32 · player_seq 32

- Identidade: engine_match_id=1; decision_sequence=32; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02458,"min":-0.2257,"nonzero":383}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,23,27],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2738384008407593,"distributions[0].entropy_normalized":0.9188801646232605,"distributions[0].selected_probability":0.39281806349754333,"distributions[0].top_choices[0].probability":0.39281806349754333,"distributions[0].top_choices[1]….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-4 · step 33 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-1 · step 37 · player_seq 37

- Identidade: engine_match_id=1; decision_sequence=37; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,true,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,true,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,t…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02531,"min":-0.2257,"nonzero":397}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,27,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.6451530456542969,"distributions[0].entropy_normalized":0.9181773662567139,"distributions[0].selected_probability":0.23804081976413727,"distributions[0].top_choices[0].probability":0.23804081976413727,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_Karma18 | 76695dc4-95ff-4aeb-b7ac-8b9a1fe3b9bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | f17723af-f50c-4679-b557-39f9b6b8d1b6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | a524fad3-c7d3-4fa7-9c62-1803c8e7c865 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | f92b86ad-e2f2-4a04-b87f-8bcfa2788e53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 630d9254-3856-4d88-b981-43a8270b4b3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….


## Dano e contribuição por unidade observados

Nenhum evento de dano por unidade foi persistido/correlacionado nos logs desta sessão.

## Limitações

- Decisões não detalhadas por limite/prioridade: **73**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
