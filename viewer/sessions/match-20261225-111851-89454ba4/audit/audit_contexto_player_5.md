# Contexto de decisões — Jogador 5

- Decisões registradas: **166**.
- Ações: {"BUY":6,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":109,"PASS":43}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02473,"min":-0.0577,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_Akali_AD | a05f4164-724c-4182-bafc-82ef354cea0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | d72c5c0a-c8fe-4782-9be8-99975fb4954c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 186434e2-f277-43a0-8eb2-ad1928a0427b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 7c5fb38a-fb1e-4535-a89c-abdee8af0212 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 6defb0a0-9fa6-433f-821b-793b01eac373 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02467,"min":-0.0577,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_RekSai"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | bench | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02694,"min":0.0,"nonzero":402}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-1.3197717666625977,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.5960421562194824,"strategy_decision.composition_decision.log_probability":-1.3197717666625977,"strategy_decision.strategy_entropy":1.601292610168457,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Veigar"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=5; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 5 → 4; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02888,"min":-0.37144,"nonzero":435}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.5948803424835205,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.6998393535614014,"strategy_decision.composition_decision.log_probability":-0.5948803424835205,"strategy_decision.strategy_entropy":1.587846279144287,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.687049627304077,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.687049627304077,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":96.0,"[0]….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Sentry"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=5; economic.gold_after=4; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=5; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 15 · player_seq 15

- Identidade: engine_match_id=1; decision_sequence=15; composition=native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=4; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.020690562203526497; combate=0.0; colocação=0.0; retornada=-0.020690562203526497.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02941,"min":-0.11492,"nonzero":443}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.7740015983581543,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.110329270362854,"strategy_decision.composition_decision.log_probability":-0.7740015983581543,"strategy_decision.strategy_entropy":1.5765208005905151,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.687049627304077,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.687049627304077,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":96.0,"[0]….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-2 · step 24 · player_seq 24

- Identidade: engine_match_id=1; decision_sequence=24; composition=native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=96.0; nível=4; XP=2; ouro=13; juros agora=1; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 13 → 12; custo=1; Δ ouro=-1; juros antes/depois=1/1; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03071,"min":-0.81299,"nonzero":462}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.004277706146240234,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.030809659510850906,"strategy_decision.composition_decision.log_probability":-0.004277706146240234,"strategy_decision.strategy_entropy":1.5429021120071411,….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.687049627304077,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.687049627304077,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":96.0,"[0]….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Rakan"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=13; economic.gold_after=12; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=8; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=13; economic.strategic_snapshot_after.gold=12; economic.gold_after_step=12; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 96f1450d-00f3-4aa2-a7fb-05db55904eb1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Tristana | 0debca82-3a2a-44ba-af48-83211d5e5243 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 9bb3da58-fe6f-4298-8529-859cceb4857e | 1 | [] | — | não registrado |
| antes | shop | DA_18_MasterYi_AD | 68cd8ae3-399f-461f-89a8-189d7b0a6b59 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 96f1450d-00f3-4aa2-a7fb-05db55904eb1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Tristana | 0debca82-3a2a-44ba-af48-83211d5e5243 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 9bb3da58-fe6f-4298-8529-859cceb4857e | 1 | [] | — | não registrado |
| depois | shop | DA_18_MasterYi_AD | 68cd8ae3-399f-461f-89a8-189d7b0a6b59 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 2-5 · step 39 · player_seq 39

- Identidade: engine_match_id=1; decision_sequence=39; composition=native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=96.0; nível=4; XP=8; ouro=36; juros agora=3; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 36 → 36; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.00271670613437891; combate=0.0; colocação=0.0; retornada=-0.00271670613437891.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03173,"min":-0.43214,"nonzero":480}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.002557516098022461,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.019717322662472725,"strategy_decision.composition_decision.log_probability":-0.002557516098022461,"strategy_decision.strategy_entropy":1.5273221731185913,….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":52,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":96.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=36; economic.gold_after=36; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=28; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=36; economic.strategic_snapshot_after.gold=36; economic.gold_after_step=36; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 486e92ad-4dcf-4c0e-a470-e0b87777d380 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 2e4ab22c-62d7-425c-9528-2e1315655c24 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 361c6f8a-301b-43b0-aace-dec56d04bbf1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | de78e1b7-ed58-42dd-8374-76b578543e94 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 28f66ef1-93d6-4cc8-a0c9-e84e844dee28 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 486e92ad-4dcf-4c0e-a470-e0b87777d380 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 2e4ab22c-62d7-425c-9528-2e1315655c24 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 361c6f8a-301b-43b0-aace-dec56d04bbf1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | de78e1b7-ed58-42dd-8374-76b578543e94 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 28f66ef1-93d6-4cc8-a0c9-e84e844dee28 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 2-6 · step 42 · player_seq 42

- Identidade: engine_match_id=1; decision_sequence=42; composition=native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=96.0; nível=5; XP=0; ouro=46; juros agora=4; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 46 → 46; custo=0; Δ ouro=0; juros antes/depois=4/4; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-7.969529178808443e-06; combate=0.0; colocação=0.0; retornada=-7.969529178808443e-06.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03194,"min":-0.27985,"nonzero":484}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.0009047985076904297,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.00753889000043273,"strategy_decision.composition_decision.log_probability":-0.0009047985076904297,"strategy_decision.strategy_entropy":1.5365655422210693….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":52,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":96.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=46; economic.gold_after=46; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=37; economic.interest_if_resolved_before=4; economic.interest_if_resolved_after=4; economic.potential_interest_delta=0; economic.interest_income=3; economic.strategic_snapshot_before.gold=46; economic.strategic_snapshot_after.gold=46; economic.gold_after_step=46; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | ae570779-3ae8-49b3-acdb-607fc512fcea | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 135065df-1ebc-413d-86f1-4df28bd3ee41 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 53312511-4e10-4904-82c0-8a8e69c039cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | fa0e266f-ef5b-48c5-b9a3-511450e97169 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | b6a21130-c9dc-45ad-8ddb-9223b0ec8751 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | ae570779-3ae8-49b3-acdb-607fc512fcea | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 135065df-1ebc-413d-86f1-4df28bd3ee41 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 53312511-4e10-4904-82c0-8a8e69c039cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | fa0e266f-ef5b-48c5-b9a3-511450e97169 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | b6a21130-c9dc-45ad-8ddb-9223b0ec8751 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 2-6 · step 43 · player_seq 43

- Identidade: engine_match_id=1; decision_sequence=43; composition=native-candidate-set:v1:1:4:2:4:native:Espinhos Negros:11,8,27,64,25,47@1.
- Contexto pré-ação: HP=96.0; nível=5; XP=0; ouro=46; juros agora=4; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 46 → 46; custo=0; Δ ouro=0; juros antes/depois=4/4; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.013746380805969238; combate=0.0; colocação=0.0; retornada=-0.013746380805969238.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03194,"min":-0.071,"nonzero":483}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"composition_decision.log_probability":-0.00016832351684570312,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0016861374024301767,"strategy_decision.composition_decision.log_probability":-0.00016832351684570312,"strategy_decision.strategy_entropy":1.550911784172….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":52,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":96.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=46; economic.gold_after=46; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=37; economic.interest_if_resolved_before=4; economic.interest_if_resolved_after=4; economic.potential_interest_delta=0; economic.interest_income=3; economic.strategic_snapshot_before.gold=46; economic.strategic_snapshot_after.gold=46; economic.gold_after_step=46; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | ae570779-3ae8-49b3-acdb-607fc512fcea | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 135065df-1ebc-413d-86f1-4df28bd3ee41 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 53312511-4e10-4904-82c0-8a8e69c039cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | fa0e266f-ef5b-48c5-b9a3-511450e97169 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | b6a21130-c9dc-45ad-8ddb-9223b0ec8751 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | — | não registrado |
| depois | shop | DA_18_Elise | ae570779-3ae8-49b3-acdb-607fc512fcea | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 135065df-1ebc-413d-86f1-4df28bd3ee41 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 53312511-4e10-4904-82c0-8a8e69c039cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | fa0e266f-ef5b-48c5-b9a3-511450e97169 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | b6a21130-c9dc-45ad-8ddb-9223b0ec8751 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 2-6 · step 45 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=96.0; nível=5; XP=0; ouro=46; juros agora=4; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 46 → 46; custo=0; Δ ouro=0; juros antes/depois=4/4; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.000345829437719658; combate=0.0; colocação=0.0; retornada=0.000345829437719658.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=46; economic.gold_after=46; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=37; economic.interest_if_resolved_before=4; economic.interest_if_resolved_after=4; economic.potential_interest_delta=0; economic.interest_income=3; economic.strategic_snapshot_before.gold=46; economic.strategic_snapshot_after.gold=46; economic.gold_after_step=46; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | — | não registrado |
| antes | shop | DA_18_Elise | ae570779-3ae8-49b3-acdb-607fc512fcea | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 135065df-1ebc-413d-86f1-4df28bd3ee41 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 53312511-4e10-4904-82c0-8a8e69c039cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | fa0e266f-ef5b-48c5-b9a3-511450e97169 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | b6a21130-c9dc-45ad-8ddb-9223b0ec8751 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | ["TFT_Item_SteraksGage","TFT_Item_LastWhisper"] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Elise | ae570779-3ae8-49b3-acdb-607fc512fcea | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 135065df-1ebc-413d-86f1-4df28bd3ee41 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 53312511-4e10-4904-82c0-8a8e69c039cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | fa0e266f-ef5b-48c5-b9a3-511450e97169 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | b6a21130-c9dc-45ad-8ddb-9223b0ec8751 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.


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

- Decisões não detalhadas por limite/prioridade: **156**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
