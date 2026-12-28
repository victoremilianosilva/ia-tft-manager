# Contexto de decisões — Jogador 7

- Decisões registradas: **63**.
- Ações: {"BUY":15,"MOVE_BENCH":23,"PASS":18,"SELL":7}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.00916248094290495; combate=0.0; colocação=0.0; retornada=0.00916248094290495.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02468,"min":0.0,"nonzero":370}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0035138402599841356,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0035138402599841356,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":10….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 9c3220ed-ccb4-480d-a9cd-10c1a2669aff | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 540ac131-4503-44fd-8006-4b013e1e70dc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | c2a4318c-af60-41e2-8e14-c3ad967569a0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1e361789-7b1a-4d4a-b531-6ba376fceaf9 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 338c1941-ff99-495d-9b7e-3d1f8f8c80e6 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | shop | DA_18_Camille | 9c3220ed-ccb4-480d-a9cd-10c1a2669aff | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 540ac131-4503-44fd-8006-4b013e1e70dc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | c2a4318c-af60-41e2-8e14-c3ad967569a0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1e361789-7b1a-4d4a-b531-6ba376fceaf9 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 338c1941-ff99-495d-9b7e-3d1f8f8c80e6 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02466,"min":-0.2257,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0035138402599841356,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0035138402599841356,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":10….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | shop | DA_18_Camille | 9c3220ed-ccb4-480d-a9cd-10c1a2669aff | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 540ac131-4503-44fd-8006-4b013e1e70dc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | c2a4318c-af60-41e2-8e14-c3ad967569a0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1e361789-7b1a-4d4a-b531-6ba376fceaf9 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 338c1941-ff99-495d-9b7e-3d1f8f8c80e6 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | shop | DA_18_Camille | 9c3220ed-ccb4-480d-a9cd-10c1a2669aff | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 540ac131-4503-44fd-8006-4b013e1e70dc | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | c2a4318c-af60-41e2-8e14-c3ad967569a0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1e361789-7b1a-4d4a-b531-6ba376fceaf9 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 338c1941-ff99-495d-9b7e-3d1f8f8c80e6 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-1 · step 3 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | shop | DA_18_Camille | 9c3220ed-ccb4-480d-a9cd-10c1a2669aff | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 540ac131-4503-44fd-8006-4b013e1e70dc | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | c2a4318c-af60-41e2-8e14-c3ad967569a0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1e361789-7b1a-4d4a-b531-6ba376fceaf9 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 338c1941-ff99-495d-9b7e-3d1f8f8c80e6 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02597,"min":-0.15523,"nonzero":388}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0035138402599841356,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0035138402599841356,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":10….
- Mudanças de unidade por identidade: adicionadas=["DA_18_RekSai"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | shop | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0025833987165242434; combate=0.0; colocação=0.0; retornada=-0.0025833987165242434.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02669,"min":-0.15523,"nonzero":402}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.7373111844062805,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.8857317566871643,"strategy_decision.composition_decision.log_probability":-0.7373111844062805,"strategy_decision.strategy_entropy":1.605818510055542,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0035138402599841356,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0035138402599841356,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":10….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0035138402599841356; combate=0.0; colocação=0.0; retornada=0.0035138402599841356.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02663,"min":-0.2317,"nonzero":400}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"composition_decision.log_probability":-0.7668811082839966,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.9651644825935364,"strategy_decision.composition_decision.log_probability":-0.7668811082839966,"strategy_decision.strategy_entropy":1.6047022342681885,"strat….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 00a1ebb3-acfd-44df-9190-4f51a47d48c7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | a529e9b4-89c2-47e0-b821-7269b112f8ef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 47ec6577-cbf2-4275-b185-c19256223441 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 4e206e09-40e3-4699-81cb-8aaf01109dea | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02744,"min":-0.13693,"nonzero":409}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0009403880685567856,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0009403880685567856,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":10,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":1….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Elise"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | shop | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=5.808613423141651e-05; combate=0.0; colocação=0.0; retornada=5.808613423141651e-05.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02823,"min":-0.19693,"nonzero":424}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.2034778594970703,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.6229795813560486,"strategy_decision.composition_decision.log_probability":-0.2034778594970703,"strategy_decision.strategy_entropy":1.6012593507766724,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0009403880685567856,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0009403880685567856,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":10,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":1….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0009403880685567856; combate=0.0; colocação=0.0; retornada=0.0009403880685567856.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02823,"min":-0.13263,"nonzero":422}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.3121076226234436,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.792868971824646,"strategy_decision.composition_decision.log_probability":-0.3121076226234436,"strategy_decision.strategy_entropy":1.6006711721420288,"strate….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 96fb1ff5-06a8-439b-af2b-8700d7be8524 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 7159421f-b5ea-4d10-9cc5-59186d62983d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 3192c964-70ab-4ea0-a69a-4e7fecb58903 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 734c75dd-d0f3-4b9f-abe8-a228e23557a2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 3; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02802,"min":-0.11433,"nonzero":423}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Veigar"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=3; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=native-candidate-set:v1:1:6:1:4:native:Inferno:0,10,23,61,67,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0011759456247091293; combate=0.0; colocação=0.0; retornada=0.0011759456247091293.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02872,"min":-0.17433,"nonzero":439}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.4035082459449768,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.0834566354751587,"strategy_decision.composition_decision.log_probability":-0.4035082459449768,"strategy_decision.strategy_entropy":1.6010470390319824,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | {"column":0,"row":26} | não registrado |
| antes | bench | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_RekSai | b21d3fc8-71ce-4669-b0ba-931c6e11cb69 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_18_Veigar | d4c65b41-a22a-4d60-8a70-547d539e4903 | 1 | [] | {"column":0,"row":26} | não registrado |
| depois | bench | DA_18_Elise | 42edb83f-b613-45e2-95e2-d603ddf9d104 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | a179e7d4-31e2-4a74-9905-0daede16517e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | bb7ed7a4-035a-4798-a9b2-44893057ab84 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 29aac672-b25c-44e5-af34-82fd8b0744f6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | f13ddeb7-2025-4413-9c31-be5e4f907fff | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **52**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
