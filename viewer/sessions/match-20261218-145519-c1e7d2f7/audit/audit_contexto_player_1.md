# Contexto de decisões — Jogador 1

- Decisões registradas: **99**.
- Ações: {"BUY":16,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":3,"MOVE_BENCH":29,"PASS":33,"SELL":11}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.01809396967291832; combate=0.0; colocação=0.0; retornada=0.01809396967291832.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02458,"min":0.0,"nonzero":368}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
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
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0247,"min":0.0,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":1….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02481,"min":0.0,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_Cinderling18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | bench | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.005277404095977545; combate=0.0; colocação=0.0; retornada=0.005277404095977545.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02552,"min":-0.0437,"nonzero":389}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":-0.0,"composition_decision.log_probability":0.0,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":-0.0,"strategy_decision.composition_decisio….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | bench | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=—; combate=—; colocação=—; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02557,"min":-0.1474,"nonzero":389}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.02538604475557804,"composition_decision.log_probability":-0.003749847412109375,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.02538604….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02604,"min":-0.1474,"nonzero":398}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.000716749404091388,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=["DA_Gromp18_AP"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02664,"min":-0.1474,"nonzero":409}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":1.0920205116271973,"composition_decision.log_probability":-0.9255952835083008,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.09202051162….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-0.000716749404091388,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Xayah"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| depois | bench | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=0; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=—; combate=—; colocação=—; retornada=-0.000716749404091388.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02724,"min":-0.1474,"nonzero":418}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":1.5732111930847168,"composition_decision.log_probability":-1.252896785736084,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.573211193084….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | — | não registrado |
| antes | bench | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 04858dd1-2820-447e-b4f1-ff4bb624c6fa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 699bd379-c986-4107-9c35-eeb8b49cf182 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 8189d616-2d10-437f-86ce-218e11038acc | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 2; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0065788826905190945; combate=0.0; colocação=0.0; retornada=0.0065788826905190945.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02861,"min":-0.3048,"nonzero":435}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Ornn"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=2; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=2; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.016971340402960777; combate=0.0; colocação=0.0; retornada=-0.016971340402960777.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02939,"min":-0.3048,"nonzero":448}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.6767569780349731,"composition_decision.log_probability":-0.3971719741821289,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.67675697803….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
| depois | board | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-4 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=2; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=—; combate=—; colocação=—; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02914,"min":-0.9488,"nonzero":446}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.6506962776184082,"composition_decision.log_probability":-0.3981027603149414,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.65069627761….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=6; economic.gold_after_step=6; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
| depois | board | DA_18_Xayah | cfc9d52e-f119-4fc9-8ced-569ac7071cb6 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_Gromp18_AP | 24247863-54d4-4674-86e9-9a45609a440e | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 57652644-f861-47bc-addd-90760a272b22 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 6770b090-e992-44c8-9223-f5cd6e92f19a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 3a74be8d-bf7c-4449-9f1b-d76521e73e6f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | c448b2c1-7854-4c8c-a51b-eca2791eb639 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 714ff9e9-b401-4609-9304-4fd0767ff49f | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **88**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
