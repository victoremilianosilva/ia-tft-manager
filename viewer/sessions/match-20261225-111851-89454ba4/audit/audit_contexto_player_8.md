# Contexto de decisões — Jogador 8

- Decisões registradas: **108**.
- Ações: {"BUY":5,"BUY_XP":9,"CRAFT_AND_EQUIP":5,"MOVE_BENCH":57,"PASS":32}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.027135441079735756; combate=0.0; colocação=0.0; retornada=0.027135441079735756.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02461,"min":0.0,"nonzero":367}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":3,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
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
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | shop | DA_18_RekSai | 4382679e-4d9a-4ab8-8157-632147a13749 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 2bcd41ad-03ee-4ebb-aeba-b3f0f9582b36 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 1edd2e7f-c999-4a0a-a7b1-e9fcf3af0aa1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | d40a14f6-4b32-4cf9-8eb7-2778414b099a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 68901026-c6b2-4601-a703-cc1dcd7d4dc0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02476,"min":-0.0557,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_RekSai | 4382679e-4d9a-4ab8-8157-632147a13749 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 2bcd41ad-03ee-4ebb-aeba-b3f0f9582b36 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 1edd2e7f-c999-4a0a-a7b1-e9fcf3af0aa1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | d40a14f6-4b32-4cf9-8eb7-2778414b099a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 68901026-c6b2-4601-a703-cc1dcd7d4dc0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02464,"min":-0.0557,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Veigar"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | bench | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.03720103204250336; combate=0.0; colocação=0.0; retornada=-0.03720103204250336.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02677,"min":-0.1157,"nonzero":403}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.log_probability":-0.6868634223937988,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.693127453327179,"strategy_decision.composition_decision.log_probability":-0.6868634223937988,"strategy_decision.strategy_entropy":1.5873558521270752,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | bench | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | bench | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.026376528665423393; combate=0.0; colocação=0.0; retornada=0.026376528665423393.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02644,"min":-1.08127,"nonzero":403}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.02015542984008789,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.11492171883583069,"strategy_decision.composition_decision.log_probability":-0.02015542984008789,"strategy_decision.strategy_entropy":1.5789737701416016,"st….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | bench | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02667,"min":-0.48925,"nonzero":405}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.0042819976806640625,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0322851687669754,"strategy_decision.composition_decision.log_probability":-0.0042819976806640625,"strategy_decision.strategy_entropy":1.5869317054748535,….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_Karma18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | fddba3f3-87f3-4c97-a7b2-e5d1ef789709 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 47feb452-27a0-43f6-983f-ea1674f17ab8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 78019889-2624-4adb-917b-619681f23053 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0004065586836077273; combate=0.0; colocação=0.0; retornada=-0.0004065586836077273.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02924,"min":-0.48925,"nonzero":439}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.02411341667175293,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.14208975434303284,"strategy_decision.composition_decision.log_probability":-0.02411341667175293,"strategy_decision.strategy_entropy":1.5784885883331299,"st….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.5299489498138428,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.5299489498138428,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":88.0,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | bench | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.021423637866973877; combate=0.0; colocação=0.0; retornada=-0.021423637866973877.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02929,"min":-0.13402,"nonzero":438}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.0014338493347167969,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.013311075046658516,"strategy_decision.composition_decision.log_probability":-0.0014338493347167969,"strategy_decision.strategy_entropy":1.570964813232421….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.5299489498138428,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.5299489498138428,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":88.0,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | bench | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 11 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007706776261329651; combate=0.0; colocação=0.0; retornada=0.007706776261329651.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | bench | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
| depois | board | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_Karma18 | dfc76a7d-9a2b-4b35-b341-60eefe095b71 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | a349fd40-8d8c-4de8-9ff0-b3263fd120bc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | f449cb2d-2ec7-4bf0-8f3a-80f82e1e7d26 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | a8449841-8124-415a-bb0f-eac35a0bd605 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 74c2d7f0-8d5d-460e-88fc-5407b717144a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 1-4 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=5; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 5 → 4; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02858,"min":-0.87109,"nonzero":435}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.6140739917755127,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.7067586183547974,"strategy_decision.composition_decision.log_probability":-0.6140739917755127,"strategy_decision.strategy_entropy":1.5524250268936157,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.5299489498138428,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.5299489498138428,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":88.0,….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Sentry"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=5; economic.gold_after=4; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=5; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | board | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=native-candidate-set:v1:1:7:2:4:native:Enfeitiçador:11,3,28,20,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=4; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02913,"min":-0.87109,"nonzero":446}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.8460693359375,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.1413763761520386,"strategy_decision.composition_decision.log_probability":-0.8460693359375,"strategy_decision.strategy_entropy":1.5456596612930298,"strategy_de….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.5299489498138428,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.5299489498138428,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":88.0,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 230d2dc1-4fa9-45ab-91f3-4db50a151f6e | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | 64afe66e-d5a9-466c-a4ff-9d32c9f153ce | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Rakan | 0832c739-e0cc-4b9d-9f18-a4dbfa570a02 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_Karma18 | 88a02960-5ebe-4b20-b667-1a8ce2728578 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 64f24363-3325-4538-972e-a6d8260b3787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 65a4f434-f421-47ab-ae23-86ad8971518d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4ea4d9af-5729-414b-a102-b7fc80667118 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 322e9047-623a-4fec-a0f9-d21d2fbcd88a | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **97**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
