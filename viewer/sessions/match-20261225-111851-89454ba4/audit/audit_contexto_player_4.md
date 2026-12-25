# Contexto de decisões — Jogador 4

- Decisões registradas: **180**.
- Ações: {"BUY":7,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":1,"MOVE_BENCH":120,"PASS":44,"SELL":1}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02479,"min":-0.0557,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02594,"min":0.0,"nonzero":389}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":0.0,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":-0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.strategy_entropy":1.5968952178955078,"strategy_decision.strategy_log_probability":-1.4670….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Yorick"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | bench | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02677,"min":0.0,"nonzero":400}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-1.3044328689575195,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.4092328548431396,"strategy_decision.composition_decision.log_probability":-1.3044328689575195,"strategy_decision.strategy_entropy":1.6045246124267578,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":8,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assig….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Camille"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=5; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 5 → 4; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007615941576659679; combate=0.0; colocação=0.0; retornada=0.007615941576659679.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02941,"min":0.0,"nonzero":437}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.04415464401245117,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.26133719086647034,"strategy_decision.composition_decision.log_probability":-0.04415464401245117,"strategy_decision.strategy_entropy":1.6075477600097656,"st….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":18,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Yorick"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=5; economic.gold_after=4; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=5; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-2 · step 22 · player_seq 22

- Identidade: engine_match_id=1; decision_sequence=22; composition=native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=14; juros agora=1; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 14 → 13; custo=1; Δ ouro=-1; juros antes/depois=1/1; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,true,true,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03308,"min":0.0,"nonzero":511}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.8717895746231079,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.3337489366531372,"strategy_decision.composition_decision.log_probability":-0.8717895746231079,"strategy_decision.strategy_entropy":1.5844058990478516,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.562117099761963,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.562117099761963,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":27,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Leona"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=14; economic.gold_after=13; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=9; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=14; economic.strategic_snapshot_after.gold=13; economic.gold_after_step=13; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_Krug18 | 4e00fb2f-75c1-4580-bd09-cb73c31af01f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 1acf3411-8f1a-4ee8-8a90-50013f260db3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | e989a0cc-848a-4c45-b153-315877aee8f7 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 8a006243-4508-4a6c-97ae-a0ce807cee54 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | — | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | — | não registrado |
| depois | shop | DA_Krug18 | 4e00fb2f-75c1-4580-bd09-cb73c31af01f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 1acf3411-8f1a-4ee8-8a90-50013f260db3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | e989a0cc-848a-4c45-b153-315877aee8f7 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 8a006243-4508-4a6c-97ae-a0ce807cee54 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### SELL · round 2-4 · step 32 · player_seq 32

- Identidade: engine_match_id=1; decision_sequence=32; composition=native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=6; ouro=30; juros agora=3; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 30 → 31; custo=0; Δ ouro=1; juros antes/depois=3/3; Δ juros potencial=0; reason=SALE_SPACE_FREED.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,true,true,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03509,"min":0.0,"nonzero":544}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.586644172668457,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.3812189102172852,"strategy_decision.composition_decision.log_probability":-0.586644172668457,"strategy_decision.strategy_entropy":1.5501315593719482,"strateg….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":37,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=["DA_18_Camille"].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=30; economic.gold_after=31; economic.gold_delta=1; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=22; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=30; economic.strategic_snapshot_after.gold=31; economic.gold_after_step=31; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 8aecef4c-747d-4f03-a858-85fe309988ab | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a229cc5e-9f28-4ff3-b652-eab994251c92 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 27c9bbc9-ca0c-4ce7-bc7a-fcefe868e847 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Diana | 0b62545c-1de0-47d8-bb4c-119f7e1526b3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 86c535a4-a22b-4667-bc0f-46b4843d97cc | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Xayah | 8aecef4c-747d-4f03-a858-85fe309988ab | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a229cc5e-9f28-4ff3-b652-eab994251c92 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 27c9bbc9-ca0c-4ce7-bc7a-fcefe868e847 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Diana | 0b62545c-1de0-47d8-bb4c-119f7e1526b3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 86c535a4-a22b-4667-bc0f-46b4843d97cc | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-4 · step 33 · player_seq 33

- Identidade: engine_match_id=1; decision_sequence=33; composition=native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=6; ouro=31; juros agora=3; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 31 → 30; custo=1; Δ ouro=-1; juros antes/depois=3/3; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,true,true,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03354,"min":0.0,"nonzero":515}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-1.2630854845046997,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.7495753765106201,"strategy_decision.composition_decision.log_probability":-1.2630854845046997,"strategy_decision.strategy_entropy":1.5586655139923096,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":37,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Xayah"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=31; economic.gold_after=30; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=22; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=31; economic.strategic_snapshot_after.gold=30; economic.gold_after_step=30; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Xayah | 8aecef4c-747d-4f03-a858-85fe309988ab | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a229cc5e-9f28-4ff3-b652-eab994251c92 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 27c9bbc9-ca0c-4ce7-bc7a-fcefe868e847 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Diana | 0b62545c-1de0-47d8-bb4c-119f7e1526b3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 86c535a4-a22b-4667-bc0f-46b4843d97cc | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Xayah | 8aecef4c-747d-4f03-a858-85fe309988ab | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a229cc5e-9f28-4ff3-b652-eab994251c92 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 27c9bbc9-ca0c-4ce7-bc7a-fcefe868e847 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Diana | 0b62545c-1de0-47d8-bb4c-119f7e1526b3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 86c535a4-a22b-4667-bc0f-46b4843d97cc | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-6 · step 44 · player_seq 44

- Identidade: engine_match_id=1; decision_sequence=44; composition=native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=96.0; nível=5; XP=0; ouro=47; juros agora=4; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 47 → 46; custo=1; Δ ouro=-1; juros antes/depois=4/4; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.010831069201231003; combate=0.0; colocação=0.0; retornada=0.010831069201231003.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03398,"min":0.0,"nonzero":496}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.02657294273376465,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.17162467539310455,"strategy_decision.composition_decision.log_probability":-0.02657294273376465,"strategy_decision.strategy_entropy":1.5817660093307495,"st….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.5870494842529297,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.5870494842529297,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":47,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":96.0,"[….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Rakan"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=47; economic.gold_after=46; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=39; economic.interest_if_resolved_before=4; economic.interest_if_resolved_after=4; economic.potential_interest_delta=0; economic.interest_income=3; economic.strategic_snapshot_before.gold=47; economic.strategic_snapshot_after.gold=46; economic.gold_after_step=46; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | ["TFT_Item_Redemption","TFT_Item_RunaansHurricane"] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Xayah | 8aecef4c-747d-4f03-a858-85fe309988ab | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | {"column":0,"row":24} | não registrado |
| antes | shop | DA_18_Veigar | f84bb43d-db12-46dd-a15c-28ef8fdb7fa2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 4709c817-7def-40f8-9dae-baa913e0fc07 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | f71a7192-663d-46a0-93ef-b900c59c3bde | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 814d07bd-0296-44af-9626-26a8a224d86f | 1 | [] | — | não registrado |
| antes | shop | DA_CrimsonRaptor18 | b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | ["TFT_Item_Redemption","TFT_Item_RunaansHurricane"] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Xayah | 8aecef4c-747d-4f03-a858-85fe309988ab | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | {"column":0,"row":24} | não registrado |
| depois | bench | DA_18_Rakan | 814d07bd-0296-44af-9626-26a8a224d86f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | f84bb43d-db12-46dd-a15c-28ef8fdb7fa2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 4709c817-7def-40f8-9dae-baa913e0fc07 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | f71a7192-663d-46a0-93ef-b900c59c3bde | 1 | [] | — | não registrado |
| depois | shop | DA_CrimsonRaptor18 | b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 2-6 · step 45 · player_seq 45

- Identidade: engine_match_id=1; decision_sequence=45; composition=native-candidate-set:v1:1:3:2:3:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=96.0; nível=5; XP=0; ouro=46; juros agora=4; board_power=10.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 46 → 46; custo=0; Δ ouro=0; juros antes/depois=4/4; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=6/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.000250611687079072; combate=0.0; colocação=0.0; retornada=0.000250611687079072.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.03476,"min":0.0,"nonzero":508}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.17454832792282104,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.5441095232963562,"strategy_decision.composition_decision.log_probability":-0.17454832792282104,"strategy_decision.strategy_entropy":1.5918245315551758,"str….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":2.5870494842529297,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":2.5870494842529297,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":47,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":96.0,"[….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=46; economic.gold_after=46; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=39; economic.interest_if_resolved_before=4; economic.interest_if_resolved_after=4; economic.potential_interest_delta=0; economic.interest_income=3; economic.strategic_snapshot_before.gold=46; economic.strategic_snapshot_after.gold=46; economic.gold_after_step=46; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | ["TFT_Item_Redemption","TFT_Item_RunaansHurricane"] | {"column":0,"row":6} | não registrado |
| antes | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | board | DA_18_Xayah | 8aecef4c-747d-4f03-a858-85fe309988ab | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | {"column":0,"row":24} | não registrado |
| antes | bench | DA_18_Rakan | 814d07bd-0296-44af-9626-26a8a224d86f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | f84bb43d-db12-46dd-a15c-28ef8fdb7fa2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 4709c817-7def-40f8-9dae-baa913e0fc07 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | f71a7192-663d-46a0-93ef-b900c59c3bde | 1 | [] | — | não registrado |
| antes | shop | DA_CrimsonRaptor18 | b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 814d07bd-0296-44af-9626-26a8a224d86f | 1 | [] | {"column":0,"row":6} | não registrado |
| depois | board | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | board | DA_18_Xayah | 8aecef4c-747d-4f03-a858-85fe309988ab | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | {"column":0,"row":24} | não registrado |
| depois | bench | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | ["TFT_Item_Redemption","TFT_Item_RunaansHurricane"] | — | não registrado |
| depois | shop | DA_18_Veigar | f84bb43d-db12-46dd-a15c-28ef8fdb7fa2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 4709c817-7def-40f8-9dae-baa913e0fc07 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | f71a7192-663d-46a0-93ef-b900c59c3bde | 1 | [] | — | não registrado |
| depois | shop | DA_CrimsonRaptor18 | b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **171**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
