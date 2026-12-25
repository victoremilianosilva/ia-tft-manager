# Contexto de decisões — Jogador 7

- Decisões registradas: **249**.
- Ações: {"BUY":7,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":177,"PASS":56}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02483,"min":-0.0557,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_Camille | 9c3220ed-ccb4-480d-a9cd-10c1a2669aff | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 540ac131-4503-44fd-8006-4b013e1e70dc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | c2a4318c-af60-41e2-8e14-c3ad967569a0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1e361789-7b1a-4d4a-b531-6ba376fceaf9 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 338c1941-ff99-495d-9b7e-3d1f8f8c80e6 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02634,"min":0.0,"nonzero":392}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":-0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.strategy_entropy":1.6007143259048462,"strategy_decision.strategy_log_probability":-1.4845….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Varus"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | bench | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02695,"min":-0.39314,"nonzero":406}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.6010839939117432,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.6995764970779419,"strategy_decision.composition_decision.log_probability":-0.6010839939117432,"strategy_decision.strategy_entropy":1.594003438949585,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_RekSai"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=5; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 5 → 4; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010831069201231003; combate=0.0; colocação=0.0; retornada=0.010831069201231003.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02966,"min":0.0,"nonzero":437}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-1.4088362455368042,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.7490006685256958,"strategy_decision.composition_decision.log_probability":-1.4088362455368042,"strategy_decision.strategy_entropy":1.6012556552886963,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":18,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Varus"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=5; economic.gold_after=4; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=5; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-2 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=14; juros agora=1; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 14 → 13; custo=1; Δ ouro=-1; juros antes/depois=1/1; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007615941576659679; combate=0.0; colocação=0.0; retornada=0.007615941576659679.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,true,false,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03221,"min":-0.05355,"nonzero":481}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.003263711929321289,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.024715302512049675,"strategy_decision.composition_decision.log_probability":-0.003263711929321289,"strategy_decision.strategy_entropy":1.592952847480774,"….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.4299490451812744,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.4299490451812744,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Akali_AD"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=14; economic.gold_after=13; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=9; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=14; economic.strategic_snapshot_after.gold=13; economic.gold_after_step=13; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff"] | {"column":0,"row":24} | não registrado |
| antes | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff"] | {"column":0,"row":24} | não registrado |
| depois | bench | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-7 · step 48 · player_seq 48

- Identidade: engine_match_id=1; decision_sequence=48; composition=native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=88.0; nível=5; XP=2; ouro=53; juros agora=5; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 53 → 52; custo=1; Δ ouro=-1; juros antes/depois=5/5; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03361,"min":0.0,"nonzero":492}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.0032889842987060547,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0225854329764843,"strategy_decision.composition_decision.log_probability":-0.0032889842987060547,"strategy_decision.strategy_entropy":1.57017982006073,"s….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":52,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":88.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Kobuko"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=53; economic.gold_after=52; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=44; economic.interest_if_resolved_before=5; economic.interest_if_resolved_after=5; economic.potential_interest_delta=0; economic.interest_income=4; economic.strategic_snapshot_before.gold=53; economic.strategic_snapshot_after.gold=52; economic.gold_after_step=52; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff","TFT_Item_Quicksilver"] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | {"column":0,"row":24} | não registrado |
| antes | shop | DA_Murkwolf18 | ac02c0c4-a10d-497d-b6c1-d458ad7ae58c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 584991bb-37b3-4ac1-8e29-14e0d74c5e78 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 536c157d-bb9f-4be0-9847-040530c052fd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Warwick | 1e0a3ead-540d-4169-a1fc-3e79592564a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff","TFT_Item_Quicksilver"] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | {"column":0,"row":24} | não registrado |
| depois | bench | DA_18_Kobuko | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | ac02c0c4-a10d-497d-b6c1-d458ad7ae58c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 584991bb-37b3-4ac1-8e29-14e0d74c5e78 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 536c157d-bb9f-4be0-9847-040530c052fd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Warwick | 1e0a3ead-540d-4169-a1fc-3e79592564a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 4-2 · step 90 · player_seq 90

- Identidade: engine_match_id=1; decision_sequence=90; composition=native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=88.0; nível=6; XP=0; ouro=159; juros agora=5; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 159 → 159; custo=0; Δ ouro=0; juros antes/depois=5/5; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0020000000949949026; combate=0.0; colocação=0.0; retornada=0.0020000000949949026.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03533,"min":0.0,"nonzero":515}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.0011816024780273438,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.010812968015670776,"strategy_decision.composition_decision.log_probability":-0.0011816024780273438,"strategy_decision.strategy_entropy":1.556287527084350….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":105,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":88.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=159; economic.gold_after=159; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=146; economic.interest_if_resolved_before=5; economic.interest_if_resolved_after=5; economic.potential_interest_delta=0; economic.interest_income=5; economic.strategic_snapshot_before.gold=159; economic.strategic_snapshot_after.gold=159; economic.gold_after_step=159; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Kobuko | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | ["TFT_Item_ArchangelsStaff","TFT_Item_RedBuff","TFT_Item_RunaansHurricane"] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":24} | não registrado |
| antes | bench | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff","TFT_Item_Quicksilver"] | — | não registrado |
| antes | shop | DA_18_Veigar | bf0751f0-8094-4441-adb3-e5f8b4158426 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00f38555-1887-4fe2-9930-934055269095 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 0803068a-0141-4e75-ab81-12bb13986025 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | f384fea6-9b6f-4f9c-81ec-a8284d5ba140 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 7920bf77-c0ba-4906-a82d-6c18bc42f4d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Kobuko | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | ["TFT_Item_ArchangelsStaff","TFT_Item_RedBuff","TFT_Item_RunaansHurricane"] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff","TFT_Item_Quicksilver"] | {"column":0,"row":24} | não registrado |
| depois | bench | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | bf0751f0-8094-4441-adb3-e5f8b4158426 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00f38555-1887-4fe2-9930-934055269095 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 0803068a-0141-4e75-ab81-12bb13986025 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | f384fea6-9b6f-4f9c-81ec-a8284d5ba140 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 7920bf77-c0ba-4906-a82d-6c18bc42f4d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 4-2 · step 91 · player_seq 91

- Identidade: engine_match_id=1; decision_sequence=91; composition=native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=88.0; nível=6; XP=0; ouro=159; juros agora=5; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 159 → 159; custo=0; Δ ouro=0; juros antes/depois=5/5; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.014249993488192558; combate=0.0; colocação=0.0; retornada=-0.014249993488192558.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03525,"min":0.0,"nonzero":515}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.0011820793151855469,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.010814826935529709,"strategy_decision.composition_decision.log_probability":-0.0011820793151855469,"strategy_decision.strategy_entropy":1.563840270042419….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":105,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":88.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=159; economic.gold_after=159; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=146; economic.interest_if_resolved_before=5; economic.interest_if_resolved_after=5; economic.potential_interest_delta=0; economic.interest_income=5; economic.strategic_snapshot_before.gold=159; economic.strategic_snapshot_after.gold=159; economic.gold_after_step=159; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Kobuko | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | ["TFT_Item_ArchangelsStaff","TFT_Item_RedBuff","TFT_Item_RunaansHurricane"] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff","TFT_Item_Quicksilver"] | {"column":0,"row":24} | não registrado |
| antes | bench | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | bf0751f0-8094-4441-adb3-e5f8b4158426 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00f38555-1887-4fe2-9930-934055269095 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 0803068a-0141-4e75-ab81-12bb13986025 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | f384fea6-9b6f-4f9c-81ec-a8284d5ba140 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 7920bf77-c0ba-4906-a82d-6c18bc42f4d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Kobuko | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | ["TFT_Item_ArchangelsStaff","TFT_Item_RedBuff","TFT_Item_RunaansHurricane"] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff","TFT_Item_Quicksilver"] | {"column":0,"row":24} | não registrado |
| depois | bench | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | bf0751f0-8094-4441-adb3-e5f8b4158426 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00f38555-1887-4fe2-9930-934055269095 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 0803068a-0141-4e75-ab81-12bb13986025 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | f384fea6-9b6f-4f9c-81ec-a8284d5ba140 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 7920bf77-c0ba-4906-a82d-6c18bc42f4d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 4-2 · step 92 · player_seq 92

- Identidade: engine_match_id=1; decision_sequence=92; composition=native-candidate-set:v1:1:6:2:3:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=88.0; nível=6; XP=0; ouro=159; juros agora=5; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 159 → 159; custo=0; Δ ouro=0; juros antes/depois=5/5; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.00022929937404114753; combate=0.0; colocação=0.0; retornada=-0.00022929937404114753.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0351,"min":-0.47854,"nonzero":516}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.log_probability":-0.025153398513793945,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.14379562437534332,"strategy_decision.composition_decision.log_probability":-0.025153398513793945,"strategy_decision.strategy_entropy":1.5605590343475342,"….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":105,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":88.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=159; economic.gold_after=159; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=146; economic.interest_if_resolved_before=5; economic.interest_if_resolved_after=5; economic.potential_interest_delta=0; economic.interest_income=5; economic.strategic_snapshot_before.gold=159; economic.strategic_snapshot_after.gold=159; economic.gold_after_step=159; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Kobuko | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | ["TFT_Item_ArchangelsStaff","TFT_Item_RedBuff","TFT_Item_RunaansHurricane"] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff","TFT_Item_Quicksilver"] | {"column":0,"row":24} | não registrado |
| antes | bench | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | bf0751f0-8094-4441-adb3-e5f8b4158426 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00f38555-1887-4fe2-9930-934055269095 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 0803068a-0141-4e75-ab81-12bb13986025 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | f384fea6-9b6f-4f9c-81ec-a8284d5ba140 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 7920bf77-c0ba-4906-a82d-6c18bc42f4d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Varus | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | ["TFT_Item_ArchangelsStaff","TFT_Item_RedBuff","TFT_Item_RunaansHurricane"] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | ["TFT_Item_RedBuff","TFT_Item_Quicksilver"] | {"column":0,"row":24} | não registrado |
| depois | bench | DA_18_Kobuko | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | bf0751f0-8094-4441-adb3-e5f8b4158426 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00f38555-1887-4fe2-9930-934055269095 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 0803068a-0141-4e75-ab81-12bb13986025 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | f384fea6-9b6f-4f9c-81ec-a8284d5ba140 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 7920bf77-c0ba-4906-a82d-6c18bc42f4d9 | 1 | [] | — | não registrado |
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
