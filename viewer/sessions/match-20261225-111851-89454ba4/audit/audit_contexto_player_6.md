# Contexto de decisões — Jogador 6

- Decisões registradas: **249**.
- Ações: {"BUY":7,"BUY_XP":2,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":183,"PASS":48}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0245,"min":-0.7737,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_Yorick | dcb5f50b-0924-4611-b50c-9d0d0e06018f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f89dac54-0abb-4bdb-98ed-62148673127c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 9002992e-4dcd-4fec-939c-87393464a41d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 69331243-bb32-4190-a030-aac7455b02dd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5fb26eae-800c-4f7a-8caa-e94d36794159 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02451,"min":-0.7937,"nonzero":378}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Varus"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | bench | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02666,"min":-1.21811,"nonzero":405}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-1.0581984519958496,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.1077274084091187,"strategy_decision.composition_decision.log_probability":-1.0581984519958496,"strategy_decision.strategy_entropy":1.564908742904663,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Xayah"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010831069201231003; combate=0.0; colocação=0.0; retornada=0.010831069201231003.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02915,"min":-1.27499,"nonzero":437}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-1.3649426698684692,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.613663673400879,"strategy_decision.composition_decision.log_probability":-1.3649426698684692,"strategy_decision.strategy_entropy":1.5439773797988892,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Xayah"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0015327903674915433; combate=0.0; colocação=0.0; retornada=0.0015327903674915433.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02983,"min":-1.02938,"nonzero":446}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.8477234840393066,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.0740774869918823,"strategy_decision.composition_decision.log_probability":-0.8477234840393066,"strategy_decision.strategy_entropy":1.4917173385620117,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 24 · player_seq 24

- Identidade: engine_match_id=1; decision_sequence=24; composition=native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1.
- Contexto pré-ação: HP=96.0; nível=4; XP=2; ouro=13; juros agora=1; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 13 → 9; custo=4; Δ ouro=-4; juros antes/depois=1/0; Δ juros potencial=-1; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.009999999776482582; combate=0.0; colocação=0.0; retornada=-0.009999999776482582.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0318,"min":-1.18514,"nonzero":475}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.log_probability":-0.49514150619506836,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.7549037933349609,"strategy_decision.composition_decision.log_probability":-0.49514150619506836,"strategy_decision.strategy_entropy":1.4664937257766724,"str….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.4215128421783447,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.4215128421783447,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":91.0,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=13; economic.gold_after=9; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=8; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=0; economic.potential_interest_delta=-1; economic.interest_income=0; economic.strategic_snapshot_before.gold=13; economic.strategic_snapshot_after.gold=9; economic.gold_after_step=9; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_Redemption","TFT_Item_HextechGunblade"] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
| depois | board | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_Redemption","TFT_Item_HextechGunblade"] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 25 · player_seq 25

- Identidade: engine_match_id=1; decision_sequence=25; composition=native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1.
- Contexto pré-ação: HP=96.0; nível=4; XP=6; ouro=9; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 9 → 5; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03189,"min":-1.18514,"nonzero":474}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.4951963424682617,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.7550549507141113,"strategy_decision.composition_decision.log_probability":-0.4951963424682617,"strategy_decision.strategy_entropy":1.4529168605804443,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":-2.4215128421783447,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-2.4215128421783447,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":91.0,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=9; economic.gold_after=5; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=8; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=9; economic.strategic_snapshot_after.gold=5; economic.gold_after_step=5; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_Redemption","TFT_Item_HextechGunblade"] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
| depois | board | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_Redemption","TFT_Item_HextechGunblade"] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-3 · step 27 · player_seq 27

- Identidade: engine_match_id=1; decision_sequence=27; composition=native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1.
- Contexto pré-ação: HP=91.0; nível=5; XP=2; ouro=11; juros agora=1; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 10; custo=1; Δ ouro=-1; juros antes/depois=1/1; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010831069201231003; combate=0.0; colocação=0.0; retornada=0.010831069201231003.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03219,"min":-1.16614,"nonzero":475}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.001995086669921875,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.01588844321668148,"strategy_decision.composition_decision.log_probability":-0.001995086669921875,"strategy_decision.strategy_entropy":1.388649344444275,"s….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.854367733001709,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.854367733001709,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":32,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":91.0,"[0]….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Varus"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=10; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=5; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=10; economic.gold_after_step=10; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_Redemption","TFT_Item_HextechGunblade"] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Teemo | 2ef60eed-d073-41a6-adec-4466c673b313 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | 8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | b1ecd1fa-793c-40ad-a9e3-9d35d5030339 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 0fff7760-179f-4d7c-8267-08d70cb6c1bd | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 37192022-05ce-4f51-b5d3-353242887fe1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_Redemption","TFT_Item_HextechGunblade"] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Varus | b1ecd1fa-793c-40ad-a9e3-9d35d5030339 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | 2ef60eed-d073-41a6-adec-4466c673b313 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | 8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 0fff7760-179f-4d7c-8267-08d70cb6c1bd | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 37192022-05ce-4f51-b5d3-353242887fe1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-4 · step 32 · player_seq 32

- Identidade: engine_match_id=1; decision_sequence=32; composition=native-candidate-set:v1:1:5:2:4:native:Fumegante:10,12,35,19,43@1.
- Contexto pré-ação: HP=91.0; nível=5; XP=4; ouro=17; juros agora=1; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 17 → 16; custo=1; Δ ouro=-1; juros antes/depois=1/1; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03342,"min":-1.53528,"nonzero":498}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-3.361701965332031e-05,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0004431504930835217,"strategy_decision.composition_decision.log_probability":-3.361701965332031e-05,"strategy_decision.strategy_entropy":1.37384676933288….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":37,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":91.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Akali_AD"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=17; economic.gold_after=16; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=11; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=17; economic.strategic_snapshot_after.gold=16; economic.gold_after_step=16; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Varus | b1ecd1fa-793c-40ad-a9e3-9d35d5030339 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_Redemption","TFT_Item_HextechGunblade"] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Hecarim | a1c62c5f-385c-49ba-ac65-9dff28493faf | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 77d51a33-bfc7-4b8b-b460-8a4a45391474 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 18934be2-4988-4f62-9f62-07ba151231f2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 53a17678-f853-4814-97c7-524b66ec199d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 2c497125-ca06-46b1-a3b3-9a59d904705b | 1 | [] | — | não registrado |
| depois | board | DA_18_Varus | b1ecd1fa-793c-40ad-a9e3-9d35d5030339 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_Redemption","TFT_Item_HextechGunblade"] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | bench | DA_18_Akali_AD | 2c497125-ca06-46b1-a3b3-9a59d904705b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | a1c62c5f-385c-49ba-ac65-9dff28493faf | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 77d51a33-bfc7-4b8b-b460-8a4a45391474 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 18934be2-4988-4f62-9f62-07ba151231f2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 53a17678-f853-4814-97c7-524b66ec199d | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **240**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
