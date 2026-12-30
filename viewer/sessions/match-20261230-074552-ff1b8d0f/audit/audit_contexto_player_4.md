# Contexto de decisões — Jogador 4

- Decisões registradas: **80**.
- Ações: {"BUY":23,"CRAFT_AND_EQUIP":1,"MOVE_BENCH":21,"PASS":23,"SELL":12}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.025681883096694946; combate=0.0; colocação=0.0; retornada=0.025681883096694946.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02464,"min":0.0,"nonzero":367}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.004475773777812719,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.004475773777812719,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02476,"min":0.0,"nonzero":375}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.004475773777812719,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.004475773777812719,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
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
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02592,"min":0.0,"nonzero":388}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.004475773777812719,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.004475773777812719,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Camille"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.007957697845995426; combate=0.0; colocação=0.0; retornada=-0.007957697845995426.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02649,"min":0.0,"nonzero":399}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.8030667304992676,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.075088620185852,"strategy_decision.composition_decision.log_probability":-0.8030667304992676,"strategy_decision.strategy_entropy":1.6063200235366821,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.004475773777812719,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.004475773777812719,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | bench | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.004475773777812719; combate=0.0; colocação=0.0; retornada=0.004475773777812719.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02642,"min":0.0,"nonzero":397}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.947773814201355,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.080024242401123,"strategy_decision.composition_decision.log_probability":-0.947773814201355,"strategy_decision.strategy_entropy":1.6058645248413086,"strategy….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | bench | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02668,"min":0.0,"nonzero":403}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":-0.0002093390212394297,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-0.0002093390212394297,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":10,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp"….
- Mudanças de unidade por identidade: adicionadas=["DA_Gromp18_AP"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.015382981859147549; combate=0.0; colocação=0.0; retornada=-0.015382981859147549.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02722,"min":0.0,"nonzero":416}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.009433269500732422,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0641387552022934,"strategy_decision.composition_decision.log_probability":-0.009433269500732422,"strategy_decision.strategy_entropy":1.6061946153640747,"s….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":-0.0002093390212394297,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":-0.0002093390212394297,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":10,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0002093390212394297; combate=0.0; colocação=0.0; retornada=-0.0002093390212394297.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02709,"min":-0.31123,"nonzero":414}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.004709720611572266,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.035307083278894424,"strategy_decision.composition_decision.log_probability":-0.004709720611572266,"strategy_decision.strategy_entropy":1.6069482564926147,….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 2; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02847,"min":-0.29493,"nonzero":429}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Teemo"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=2; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=native-candidate-set:v1:1:3:1:4:native:Colosso:7,13,15,22,72,40,42@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=2; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02903,"min":-0.29493,"nonzero":441}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"composition_decision.log_probability":-0.004530429840087891,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.031991004943847656,"strategy_decision.composition_decision.log_probability":-0.004530429840087891,"strategy_decision.strategy_entropy":1.607848882675171,"….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **69**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
