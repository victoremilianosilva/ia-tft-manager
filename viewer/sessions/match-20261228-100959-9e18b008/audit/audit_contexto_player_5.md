# Contexto de decisões — Jogador 5

- Decisões registradas: **63**.
- Ações: {"BUY":12,"MOVE_BENCH":29,"PASS":18,"SELL":4}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.023252759128808975; combate=0.0; colocação=0.0; retornada=0.023252759128808975.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02457,"min":0.0,"nonzero":368}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0010485479142516851,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0010485479142516851,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":10….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | a05f4164-724c-4182-bafc-82ef354cea0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | d72c5c0a-c8fe-4782-9be8-99975fb4954c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 186434e2-f277-43a0-8eb2-ad1928a0427b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 7c5fb38a-fb1e-4535-a89c-abdee8af0212 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 6defb0a0-9fa6-433f-821b-793b01eac373 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Akali_AD | a05f4164-724c-4182-bafc-82ef354cea0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | d72c5c0a-c8fe-4782-9be8-99975fb4954c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 186434e2-f277-43a0-8eb2-ad1928a0427b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 7c5fb38a-fb1e-4535-a89c-abdee8af0212 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 6defb0a0-9fa6-433f-821b-793b01eac373 | 1 | [] | — | não registrado |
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
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0010485479142516851,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0010485479142516851,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":10….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Akali_AD | a05f4164-724c-4182-bafc-82ef354cea0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | d72c5c0a-c8fe-4782-9be8-99975fb4954c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 186434e2-f277-43a0-8eb2-ad1928a0427b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 7c5fb38a-fb1e-4535-a89c-abdee8af0212 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 6defb0a0-9fa6-433f-821b-793b01eac373 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Akali_AD | a05f4164-724c-4182-bafc-82ef354cea0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | d72c5c0a-c8fe-4782-9be8-99975fb4954c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 186434e2-f277-43a0-8eb2-ad1928a0427b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 7c5fb38a-fb1e-4535-a89c-abdee8af0212 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 6defb0a0-9fa6-433f-821b-793b01eac373 | 1 | [] | — | não registrado |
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
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Akali_AD | a05f4164-724c-4182-bafc-82ef354cea0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | d72c5c0a-c8fe-4782-9be8-99975fb4954c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 186434e2-f277-43a0-8eb2-ad1928a0427b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 7c5fb38a-fb1e-4535-a89c-abdee8af0212 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 6defb0a0-9fa6-433f-821b-793b01eac373 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02466,"min":0.0,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0010485479142516851,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0010485479142516851,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":10….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Elise"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | bench | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.00010927611583610997; combate=0.0; colocação=0.0; retornada=0.00010927611583610997.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02528,"min":-0.0377,"nonzero":387}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0010485479142516851,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0010485479142516851,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":10….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | bench | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | bench | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0010485479142516851; combate=0.0; colocação=0.0; retornada=0.0010485479142516851.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0253,"min":0.0,"nonzero":385}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":1….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | bench | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02745,"min":0.0,"nonzero":407}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0005286530940793455,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0005286530940793455,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":10,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":1….
- Mudanças de unidade por identidade: adicionadas=["DA_Murkwolf18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=0; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.00290195201523602; combate=0.0; colocação=0.0; retornada=-0.00290195201523602.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02826,"min":0.0,"nonzero":420}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.745269775390625,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.2735352516174316,"strategy_decision.composition_decision.log_probability":-0.745269775390625,"strategy_decision.strategy_entropy":1.6055183410644531,"strateg….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0005286530940793455,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0005286530940793455,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":10,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":1….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
| depois | board | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=0; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0005286530940793455; combate=0.0; colocação=0.0; retornada=0.0005286530940793455.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02824,"min":0.0,"nonzero":420}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.7787513732910156,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.283545732498169,"strategy_decision.composition_decision.log_probability":-0.7787513732910156,"strategy_decision.strategy_entropy":1.6082336902618408,"strate….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
| depois | board | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02824,"min":0.0,"nonzero":421}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Kayle"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | board | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=native-candidate-set:v1:1:4:2:8:native:Florescer:13,26,3,56,41,66,36,51@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=1; juros agora=0; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.015336422249674797; combate=0.0; colocação=0.0; retornada=-0.015336422249674797.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.029,"min":0.0,"nonzero":435}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":10….
- PPO output observado: {"composition_decision.log_probability":-0.6978718042373657,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.7888138890266418,"strategy_decision.composition_decision.log_probability":-0.6978718042373657,"strategy_decision.strategy_entropy":1.6061729192733765,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | board | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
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
