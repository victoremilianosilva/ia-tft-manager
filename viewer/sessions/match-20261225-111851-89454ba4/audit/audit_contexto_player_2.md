# Contexto de decisões — Jogador 2

- Decisões registradas: **113**.
- Ações: {"BUY":8,"CRAFT_AND_EQUIP":5,"MOVE_BENCH":77,"PASS":23}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02436,"min":-0.7677,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_Karma18 | 2f83d3d4-5487-4aa7-8831-52a3e3a9035e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | c244eedf-de92-4fd9-af9a-8dbde57c5d60 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | ee0b29c2-f329-45f2-b0e4-bb3dfc493b14 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | b0ed158b-1a23-4268-8f80-d9634e0ee33b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 292ef825-d326-4dd8-9c42-c47cfc62116f | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010831069201231003; combate=0.0; colocação=0.0; retornada=0.010831069201231003.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02625,"min":-1.08127,"nonzero":397}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-1.0882986783981323,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.0985050201416016,"strategy_decision.composition_decision.log_probability":-1.0882986783981323,"strategy_decision.strategy_entropy":1.568535327911377,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Veigar"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | bench | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02697,"min":-1.08127,"nonzero":409}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.6754984855651855,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.6930267214775085,"strategy_decision.composition_decision.log_probability":-0.6754984855651855,"strategy_decision.strategy_entropy":1.5659581422805786,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | bench | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | bench | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002175266621634364; combate=0.0; colocação=0.0; retornada=0.002175266621634364.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02695,"min":-1.08127,"nonzero":408}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.6754269599914551,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.6930261254310608,"strategy_decision.composition_decision.log_probability":-0.6754269599914551,"strategy_decision.strategy_entropy":1.5630531311035156,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | bench | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02699,"min":-1.23041,"nonzero":409}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.6740272045135498,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.6931410431861877,"strategy_decision.composition_decision.log_probability":-0.6740272045135498,"strategy_decision.strategy_entropy":1.5533651113510132,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Leona"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-2 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02757,"min":-1.23041,"nonzero":419}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.6786034107208252,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.6932330131530762,"strategy_decision.composition_decision.log_probability":-0.6786034107208252,"strategy_decision.strategy_entropy":1.556237816810608,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":18,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 5a1572b3-8b27-4d87-b885-f342b91c0854 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 94ede66e-59bc-4c41-aabf-f64372e20f9a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 31859418-d0b3-4ff0-b880-a727d7e6ec42 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=1/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.036126747727394104; combate=0.0; colocação=0.0; retornada=0.036126747727394104.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02975,"min":-1.23041,"nonzero":445}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.6166360974311829,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.309581995010376,"strategy_decision.composition_decision.log_probability":-0.6166360974311829,"strategy_decision.strategy_entropy":1.544226884841919,"strateg….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":18,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=1/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03008,"min":0.0,"nonzero":443}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-1.1437361240386963,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.2827645540237427,"strategy_decision.composition_decision.log_probability":-1.1437361240386963,"strategy_decision.strategy_entropy":1.561262607574463,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":18,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | bench | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=1/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.036126747727394104; combate=0.0; colocação=0.0; retornada=-0.036126747727394104.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03006,"min":0.0,"nonzero":443}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-1.1435322761535645,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.2822598218917847,"strategy_decision.composition_decision.log_probability":-1.1435322761535645,"strategy_decision.strategy_entropy":1.5658957958221436,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":18,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | bench | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
| depois | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | de00430a-8a57-423c-887c-317d53c2cdd3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 18770ba0-b5a0-4c41-92a5-de4d5e3078b9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 11a1c814-5357-4f19-944f-aa11d6bf8384 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | c5dcd3e9-05bb-4466-8d2c-4c35c928cadf | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 046de242-84d0-4f44-a171-345f16a6e719 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:1:2:3:native:Enfeitiçador:11,20,3,28,41,55,30@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=5; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 5 → 4; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_UPGRADE.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=1/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.011692234314978123; combate=0.0; colocação=0.0; retornada=0.011692234314978123.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03067,"min":-0.99201,"nonzero":456}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-1.6531703472137451,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.8989899158477783,"strategy_decision.composition_decision.log_probability":-1.6531703472137451,"strategy_decision.strategy_entropy":1.5570669174194336,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":18,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Veigar"]; removidas=["DA_18_Veigar","DA_18_Veigar"].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=5; economic.gold_after=4; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=5; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Veigar | fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Veigar | f0d714b2-9165-4d27-97f5-04b552d02548 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 1 | [] | — | não registrado |
| depois | board | DA_18_Leona | e0168c63-e704-4dde-8311-b514c6f4093b | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Veigar | 9d9dd707-484b-47f6-ac7c-aff2e7e6f48d | 2 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 780538e0-4319-45d7-9d96-ace3e3d95c3d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0023ba20-d605-41fb-8002-3b6920635c59 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 43759c90-bd65-4632-8aa4-56ab63ae84fe | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **103**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
