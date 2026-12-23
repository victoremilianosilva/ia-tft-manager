# Contexto de decisões — Jogador 6

- Decisões registradas: **122**.
- Ações: {"BUY":14,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":6,"MOVE_BENCH":48,"PASS":40,"SELL":7}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.005130387376993895; combate=0.0; colocação=0.0; retornada=0.005130387376993895.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02463,"min":0.0,"nonzero":368}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":5,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | dcb5f50b-0924-4611-b50c-9d0d0e06018f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f89dac54-0abb-4bdb-98ed-62148673127c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 9002992e-4dcd-4fec-939c-87393464a41d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 69331243-bb32-4190-a030-aac7455b02dd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5fb26eae-800c-4f7a-8caa-e94d36794159 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02467,"min":-0.6337,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":5,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Yunara"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.003301044926047325; combate=0.0; colocação=0.0; retornada=-0.003301044926047325.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02527,"min":-0.6337,"nonzero":387}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":5,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02522,"min":-0.7911,"nonzero":387}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02719,"min":-0.86677,"nonzero":409}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Caitlyn"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=0; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002930943388491869; combate=0.0; colocação=0.0; retornada=0.002930943388491869.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02796,"min":-0.86677,"nonzero":421}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":1.362349271774292,"composition_decision.log_probability":-1.0854716300964355,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.362349271….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=0; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=match; contextual=divergence; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.028,"min":-0.99191,"nonzero":420}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"composition_decision.entropy":1.3568696975708008,"composition_decision.log_probability":-1.239840030670166,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.356869697….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":11,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02866,"min":-0.99191,"nonzero":428}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":0.0,"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.co….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":11,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_Murkwolf18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=1; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.019072314724326134; combate=0.0; colocação=0.0; retornada=0.019072314724326134.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02946,"min":-0.99191,"nonzero":441}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":0.6977279186248779,"composition_decision.log_probability":-0.6699461936950684,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.69772791….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":11,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:5:2:6:native:Emanador:2,24,33,44,48@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=1; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02961,"min":-0.34051,"nonzero":441}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.entropy":0.6763879060745239,"composition_decision.log_probability":-0.5032587051391602,"composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.67638790….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":-0.007438803091645241,"[0].source_payload.combat_reward":2.7370495796203613,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.7296106815338135,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":14,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=5; economic.gold_after_step=5; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | c8b72b14-11a4-48e6-8135-41efdbc347cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 185ee377-0917-4209-905b-9486d5be0193 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 75005e9c-56d1-48d6-815e-573e489e3dd7 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 97d28b21-b7a0-47f5-b9ee-78377ad4c7d8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 646fc826-453b-479f-97d1-8aa2a9d86dc3 | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **112**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
