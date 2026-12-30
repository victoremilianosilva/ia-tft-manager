# Contexto de decisões — Jogador 3

- Decisões registradas: **80**.
- Ações: {"BUY":21,"MOVE_BENCH":23,"PASS":24,"SELL":12}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.025681883096694946; combate=0.0; colocação=0.0; retornada=0.025681883096694946.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02446,"min":0.0,"nonzero":366}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.004475773777812719,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.004475773777812719,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 3170d4ae-46bc-4ec2-a3ee-630362107fd2 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 1f20bd44-3914-49a1-90ca-3b9c76872262 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 2cf5ccdc-76f4-4fc8-b12c-7b3b68b1b2c8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 3d895d6c-444a-4174-9fe4-540da192ba48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 8c4ff350-dfc7-4739-9f73-cfef8b750f6d | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Varus | 3170d4ae-46bc-4ec2-a3ee-630362107fd2 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 1f20bd44-3914-49a1-90ca-3b9c76872262 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 2cf5ccdc-76f4-4fc8-b12c-7b3b68b1b2c8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 3d895d6c-444a-4174-9fe4-540da192ba48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 8c4ff350-dfc7-4739-9f73-cfef8b750f6d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02459,"min":0.0,"nonzero":374}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.004475773777812719,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.004475773777812719,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Varus | 3170d4ae-46bc-4ec2-a3ee-630362107fd2 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 1f20bd44-3914-49a1-90ca-3b9c76872262 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 2cf5ccdc-76f4-4fc8-b12c-7b3b68b1b2c8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 3d895d6c-444a-4174-9fe4-540da192ba48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 8c4ff350-dfc7-4739-9f73-cfef8b750f6d | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Varus | 3170d4ae-46bc-4ec2-a3ee-630362107fd2 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 1f20bd44-3914-49a1-90ca-3b9c76872262 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 2cf5ccdc-76f4-4fc8-b12c-7b3b68b1b2c8 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 3d895d6c-444a-4174-9fe4-540da192ba48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 8c4ff350-dfc7-4739-9f73-cfef8b750f6d | 1 | [] | — | não registrado |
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
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Varus | 3170d4ae-46bc-4ec2-a3ee-630362107fd2 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 1f20bd44-3914-49a1-90ca-3b9c76872262 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 2cf5ccdc-76f4-4fc8-b12c-7b3b68b1b2c8 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 3d895d6c-444a-4174-9fe4-540da192ba48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 8c4ff350-dfc7-4739-9f73-cfef8b750f6d | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | shop | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0058278292417526245; combate=0.0; colocação=0.0; retornada=0.0058278292417526245.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02464,"min":0.0,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.004475773777812719,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.004475773777812719,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Ornn"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | shop | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.007957697845995426; combate=0.0; colocação=0.0; retornada=-0.007957697845995426.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02682,"min":0.0,"nonzero":401}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.6587553024291992,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.6925350427627563,"strategy_decision.composition_decision.log_probability":-0.6587553024291992,"strategy_decision.strategy_entropy":1.603590488433838,"strate….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.004475773777812719,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.004475773777812719,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":7,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | bench | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.004475773777812719; combate=0.0; colocação=0.0; retornada=0.004475773777812719.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02682,"min":0.0,"nonzero":401}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.7704077959060669,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.9736465811729431,"strategy_decision.composition_decision.log_probability":-0.7704077959060669,"strategy_decision.strategy_entropy":1.6018911600112915,"strat….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | bench | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0268,"min":0.0,"nonzero":409}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":1….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0014840695075690746,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0014840695075690746,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":10,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":1….
- Mudanças de unidade por identidade: adicionadas=["DA_Murkwolf18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=match; ações baseline/contextual=6/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0002267426170874387; combate=0.0; colocação=0.0; retornada=0.0002267426170874387.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02761,"min":0.0,"nonzero":423}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.8163368701934814,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":1.1870355606079102,"strategy_decision.composition_decision.log_probability":-0.8163368701934814,"strategy_decision.strategy_entropy":1.5971169471740723,"strat….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0014840695075690746,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0014840695075690746,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":10,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":1….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0014840695075690746; combate=0.0; colocação=0.0; retornada=0.0014840695075690746.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02759,"min":0.0,"nonzero":422}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.40029263496398926,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.9569722414016724,"strategy_decision.composition_decision.log_probability":-0.40029263496398926,"strategy_decision.strategy_entropy":1.593422770500183,"stra….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Evidência de combate/dano: source_payload.combat_evidence.unit_damage_summary=[].
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 2; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02869,"min":0.0,"nonzero":428}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.0,"strategy_decision.composition_decision.log_probability":0.0,"strategy_decision.composition_decision.logits":null,"strategy_decision.composition_decision.mask":null,"strategy_decision.composition_decision.probabil….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=["DA_Gromp18_AP"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=2; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=native-candidate-set:v1:1:2:2:5:native:Sabugueiro:6,12,20,59,70,31,14,45@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=2; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.009305008687078953; combate=0.0; colocação=0.0; retornada=-0.009305008687078953.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02947,"min":0.0,"nonzero":443}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"composition_decision.log_probability":-0.002959728240966797,"strategy_decision.action_policy_conditioning":true,"strategy_decision.composition_decision.entropy":0.021268032491207123,"strategy_decision.composition_decision.log_probability":-0.002959728240966797,"strategy_decision.strategy_entropy":1.5916218757629395,….
- Resultado temporal correlacionado: {"[0].source_payload.action_reward":0.0,"[0].source_payload.combat_reward":0.0,"[0].source_payload.placement_reward":0.0,"[0].source_payload.reward":0.0,"[0].source_payload.reward_audit.player_reward.outcome_player_decision_sequence":13,"[0].source_payload.reward_audit.reward_contract_sha256":"dbb5d4e343745ab52e630313462b1cc89f4a5c7f160594095726b825522d03c9","[0].state_after.hp":100.0,"[0].state_after.last_item_assi….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":7} | não registrado |
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":7} | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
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
