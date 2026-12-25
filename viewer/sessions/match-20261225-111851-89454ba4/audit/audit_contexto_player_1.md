# Contexto de decisões — Jogador 1

- Decisões registradas: **154**.
- Ações: {"BUY":8,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":94,"PASS":43}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02473,"min":-0.0637,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_Veigar | 4a842f64-d6fc-4bc6-8312-a6299595aaa8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | a8111a04-3067-4ce6-9a4b-4f5bb205f413 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9e1aa4d4-8834-4a6b-a74c-718e5db14975 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 728705d2-93ae-4ef4-af57-544b46e83fcc | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 7b7f211c-1c4a-4e0b-b818-3f9b0f67829a | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | shop | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02483,"min":-0.0637,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Sentry"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | bench | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02688,"min":-0.50535,"nonzero":405}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.002512216567993164,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.01935928501188755,"strategy_decision.composition_decision.log_probability":-0.002512216567993164,"strategy_decision.strategy_entropy":1.5915998220443726,"….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_Cinderling18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 2718f555-b782-4fea-a68f-31395ad34232 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 679fe281-674a-438b-bdcf-57229a283d44 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | cde2c30a-df2c-4275-86ef-e4a4a13a5be1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=5; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 5 → 4; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.008391148410737514; combate=0.0; colocação=0.0; retornada=0.008391148410737514.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02862,"min":-0.91824,"nonzero":433}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.6659233570098877,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.7000358700752258,"strategy_decision.composition_decision.log_probability":-0.6659233570098877,"strategy_decision.strategy_entropy":1.5709853172302246,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.5121171474456787,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.5121171474456787,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":94.0,"[….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Ornn"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=5; economic.gold_after=4; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=5; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | f712c9f5-96de-4ff5-93b8-5cad16b3cb05 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | c28def4c-cd00-4010-ac6f-0e6c90648294 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9a936ebd-aacd-4366-a1c8-78534d5a253b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-2 · step 24 · player_seq 24

- Identidade: engine_match_id=1; decision_sequence=24; composition=native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1.
- Contexto pré-ação: HP=94.0; nível=4; XP=2; ouro=13; juros agora=1; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 13 → 11; custo=2; Δ ouro=-2; juros antes/depois=1/1; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03135,"min":-0.06239,"nonzero":467}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.27446985244750977,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.5617567300796509,"strategy_decision.composition_decision.log_probability":-0.27446985244750977,"strategy_decision.strategy_entropy":1.55613112449646,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.5121171474456787,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.5121171474456787,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":94.0,"[….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Warwick"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=13; economic.gold_after=11; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=8; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=13; economic.strategic_snapshot_after.gold=11; economic.gold_after_step=11; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | {"column":0,"row":1} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Diana | 3a43ff36-dccd-49a7-92d8-0b01e739ea89 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 7aea963f-f0a4-4fa2-8da0-cc5eb260f665 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | 4fc25524-9d8f-46f0-a145-ba3de2642229 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | e76c0caf-1c3d-493f-9a21-659dd8587fc2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | {"column":0,"row":1} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Diana | 3a43ff36-dccd-49a7-92d8-0b01e739ea89 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 7aea963f-f0a4-4fa2-8da0-cc5eb260f665 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | 4fc25524-9d8f-46f0-a145-ba3de2642229 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | e76c0caf-1c3d-493f-9a21-659dd8587fc2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 2-5 · step 37 · player_seq 37

- Identidade: engine_match_id=1; decision_sequence=37; composition=native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1.
- Contexto pré-ação: HP=94.0; nível=4; XP=8; ouro=34; juros agora=3; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 34 → 34; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010690747760236263; combate=0.0; colocação=0.0; retornada=0.010690747760236263.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03283,"min":-0.20015,"nonzero":488}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.004209280014038086,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.03023155778646469,"strategy_decision.composition_decision.log_probability":-0.004209280014038086,"strategy_decision.strategy_entropy":1.5617198944091797,"….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.4299490451812744,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.4299490451812744,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":47,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":82.0,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=34; economic.gold_after=34; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=26; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=34; economic.strategic_snapshot_after.gold=34; economic.gold_after_step=34; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | — | não registrado |
| antes | shop | DA_18_Shen | f44d5eea-6187-4ea9-ab49-79077393b7de | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 760d5bee-7d64-4f03-abf0-6357c914a1ed | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | dafe41e7-f516-4032-84ea-233ff2ff6ae1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 2892a7ad-b390-4e82-9aa5-6e15828881f4 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | 0c9ac713-08bd-4fa7-a94a-2ab70d7815ff | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f44d5eea-6187-4ea9-ab49-79077393b7de | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 760d5bee-7d64-4f03-abf0-6357c914a1ed | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | dafe41e7-f516-4032-84ea-233ff2ff6ae1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 2892a7ad-b390-4e82-9aa5-6e15828881f4 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | 0c9ac713-08bd-4fa7-a94a-2ab70d7815ff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 2-5 · step 38 · player_seq 38

- Identidade: engine_match_id=1; decision_sequence=38; composition=native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1.
- Contexto pré-ação: HP=94.0; nível=4; XP=8; ouro=34; juros agora=3; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 34 → 34; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0031573642045259476; combate=0.0; colocação=0.0; retornada=0.0031573642045259476.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03295,"min":0.0,"nonzero":487}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.0007815361022949219,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0069414349272847176,"strategy_decision.composition_decision.log_probability":-0.0007815361022949219,"strategy_decision.strategy_entropy":1.57881617546081….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.4299490451812744,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.4299490451812744,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":47,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":82.0,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=34; economic.gold_after=34; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=26; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=34; economic.strategic_snapshot_after.gold=34; economic.gold_after_step=34; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f44d5eea-6187-4ea9-ab49-79077393b7de | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 760d5bee-7d64-4f03-abf0-6357c914a1ed | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | dafe41e7-f516-4032-84ea-233ff2ff6ae1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 2892a7ad-b390-4e82-9aa5-6e15828881f4 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | 0c9ac713-08bd-4fa7-a94a-2ab70d7815ff | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | {"column":0,"row":6} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f44d5eea-6187-4ea9-ab49-79077393b7de | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 760d5bee-7d64-4f03-abf0-6357c914a1ed | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | dafe41e7-f516-4032-84ea-233ff2ff6ae1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 2892a7ad-b390-4e82-9aa5-6e15828881f4 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | 0c9ac713-08bd-4fa7-a94a-2ab70d7815ff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 2-5 · step 39 · player_seq 39

- Identidade: engine_match_id=1; decision_sequence=39; composition=native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1.
- Contexto pré-ação: HP=94.0; nível=4; XP=8; ouro=34; juros agora=3; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 34 → 34; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.001888092141598463; combate=0.0; colocação=0.0; retornada=-0.001888092141598463.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03288,"min":0.0,"nonzero":485}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.0169830322265625,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.09083559364080429,"strategy_decision.composition_decision.log_probability":-0.0169830322265625,"strategy_decision.strategy_entropy":1.5764424800872803,"stra….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.4299490451812744,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.4299490451812744,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":47,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":82.0,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=34; economic.gold_after=34; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=26; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=34; economic.strategic_snapshot_after.gold=34; economic.gold_after_step=34; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | {"column":0,"row":6} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f44d5eea-6187-4ea9-ab49-79077393b7de | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 760d5bee-7d64-4f03-abf0-6357c914a1ed | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | dafe41e7-f516-4032-84ea-233ff2ff6ae1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 2892a7ad-b390-4e82-9aa5-6e15828881f4 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | 0c9ac713-08bd-4fa7-a94a-2ab70d7815ff | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | board | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | — | não registrado |
| depois | shop | DA_18_Shen | f44d5eea-6187-4ea9-ab49-79077393b7de | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 760d5bee-7d64-4f03-abf0-6357c914a1ed | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | dafe41e7-f516-4032-84ea-233ff2ff6ae1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 2892a7ad-b390-4e82-9aa5-6e15828881f4 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | 0c9ac713-08bd-4fa7-a94a-2ab70d7815ff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 2-5 · step 40 · player_seq 40

- Identidade: engine_match_id=1; decision_sequence=40; composition=native-candidate-set:v1:1:0:2:4:native:Fera do Rift:2,9,35,18,57,34,15,21@1.
- Contexto pré-ação: HP=94.0; nível=4; XP=8; ouro=34; juros agora=3; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 34 → 34; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0018478456186130643; combate=0.0; colocação=0.0; retornada=-0.0018478456186130643.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03283,"min":0.0,"nonzero":486}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.004201650619506836,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.030186383053660393,"strategy_decision.composition_decision.log_probability":-0.004201650619506836,"strategy_decision.strategy_entropy":1.573471188545227,"….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.4299490451812744,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.4299490451812744,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":47,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":82.0,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=34; economic.gold_after=34; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=26; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=34; economic.strategic_snapshot_after.gold=34; economic.gold_after_step=34; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | board | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | — | não registrado |
| antes | shop | DA_18_Shen | f44d5eea-6187-4ea9-ab49-79077393b7de | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 760d5bee-7d64-4f03-abf0-6357c914a1ed | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | dafe41e7-f516-4032-84ea-233ff2ff6ae1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 2892a7ad-b390-4e82-9aa5-6e15828881f4 | 1 | [] | — | não registrado |
| antes | shop | DA_Vi18 | 0c9ac713-08bd-4fa7-a94a-2ab70d7815ff | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 6465b229-8025-4e7d-94de-1cd49fa76167 | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | board | DA_18_Warwick | 56a8c7e1-c6a6-47e0-9a00-6416cf6f068f | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Sentry | fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c | 1 | ["TFT_Item_Redemption","TFT_Item_IonicSpark"] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Ornn | ba82e61e-9068-4e02-b710-5419c194d2ff | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_Cinderling18 | ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f44d5eea-6187-4ea9-ab49-79077393b7de | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 760d5bee-7d64-4f03-abf0-6357c914a1ed | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | dafe41e7-f516-4032-84ea-233ff2ff6ae1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 2892a7ad-b390-4e82-9aa5-6e15828881f4 | 1 | [] | — | não registrado |
| depois | shop | DA_Vi18 | 0c9ac713-08bd-4fa7-a94a-2ab70d7815ff | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **145**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
