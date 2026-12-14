# Contexto de decisões — Jogador 6

- Decisões registradas: **40**.
- Ações: {"BUY":2,"BUY_XP":10,"CRAFT_AND_EQUIP":2,"MOVE_BOARD":7,"PASS":1,"REROLL":18}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.004519640933722258; combate=0.0; colocação=0.0; retornada=-0.004519640933722258.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02467,"min":-0.6337,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,21,10],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"composition_plan_context.target_level.evidence.available_mask":0,"distributions[0].entropy_nats":1.3590723276138306,"distributions[0].entropy_normalized":0.98036342859268….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":10} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.012140242382884026; combate=0.0; colocação=0.0; retornada=-0.012140242382884026.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02464,"min":-0.6337,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,10,4],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":0,"composition_plan_context.target_level.evidence.available_mask":0,"distributions[0].entropy_nats":1.3403654098510742,"distributions[0].entropy_normalized":0.966869235038757….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":10} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":4} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### PASS · round 1-2 · step 4 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":4} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":4} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY_XP · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0259,"min":-1.08937,"nonzero":392}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.492051362991333,"distributions[0].entropy_normalized":0.927063643932342….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":4} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":4} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.011232942342758179; combate=0.0; colocação=0.0; retornada=0.011232942342758179.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02614,"min":-1.08553,"nonzero":393}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,4,14],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":0.6824795007705688,"distributions[0].entropy_normalized":0.984609782….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":4} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":14} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.011232942342758179; combate=0.0; colocação=0.0; retornada=-0.011232942342758179.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02626,"min":-0.70553,"nonzero":391}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,14,2],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.341156005859375,"distributions[0].entropy_normalized":0.9674395322….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":14} | não registrado |
| antes | shop | DA_Krug18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_Krug18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=match; contextual=match; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.009610015898942947; combate=0.0; colocação=0.0; retornada=0.009610015898942947.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02633,"min":-1.08553,"nonzero":394}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[4,0,0,0,2,11],"action_name":"MOVE_BOARD","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.350568175315857,"distributions[0].entropy_normalized":0.9742289781….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_Krug18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_Krug18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-1 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 3; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,true,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,true,false,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,true,fa…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02608,"min":-0.92553,"nonzero":403}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.7078626155853271,"distributions[0].entropy_normalized":0.95317625999450….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.579948902130127,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":94.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=3; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_Scuttlecrab18 | c8b72b14-11a4-48e6-8135-41efdbc347cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 185ee377-0917-4209-905b-9486d5be0193 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 75005e9c-56d1-48d6-815e-573e489e3dd7 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 97d28b21-b7a0-47f5-b9ee-78377ad4c7d8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 646fc826-453b-479f-97d1-8aa2a9d86dc3 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_Scuttlecrab18 | c8b72b14-11a4-48e6-8135-41efdbc347cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 185ee377-0917-4209-905b-9486d5be0193 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 75005e9c-56d1-48d6-815e-573e489e3dd7 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 97d28b21-b7a0-47f5-b9ee-78377ad4c7d8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 646fc826-453b-479f-97d1-8aa2a9d86dc3 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### CRAFT_AND_EQUIP · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=8; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.004537669010460377; combate=0.0; colocação=0.0; retornada=0.004537669010460377.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,true,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,true,false,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,true,fa…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02637,"min":-0.92553,"nonzero":406}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[8,0,3,11,0,0],"action_name":"CRAFT_AND_EQUIP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.5456010103225708,"distributions[0].entropy_normalized":0.9603….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.579948902130127,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":94.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_SteraksGage; alvo={"champion_id":"DA_18_Sentry","items_after":["TFT_Item_SteraksGage"],"location":"board","name":"Cascalho","slot":11,"star":1,"uuid":"698cc451-66f5-4a58-901b-20de596311c9"}; fit=20.169999957084656; força estimada=0.4703149695631993; reward atribuição=0.004537669060724717.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_Scuttlecrab18 | c8b72b14-11a4-48e6-8135-41efdbc347cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 185ee377-0917-4209-905b-9486d5be0193 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 75005e9c-56d1-48d6-815e-573e489e3dd7 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 97d28b21-b7a0-47f5-b9ee-78377ad4c7d8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 646fc826-453b-479f-97d1-8aa2a9d86dc3 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_SteraksGage"] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_Scuttlecrab18 | c8b72b14-11a4-48e6-8135-41efdbc347cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 185ee377-0917-4209-905b-9486d5be0193 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 75005e9c-56d1-48d6-815e-573e489e3dd7 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 97d28b21-b7a0-47f5-b9ee-78377ad4c7d8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 646fc826-453b-479f-97d1-8aa2a9d86dc3 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 15 · player_seq 15

- Identidade: engine_match_id=1; decision_sequence=15; composition=native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1.
- Contexto pré-ação: HP=94.0; nível=5; XP=0; ouro=8; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 8 → 4; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=stale; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,true,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.0262,"min":-0.9217,"nonzero":396}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.68032968044281,"distributions[0].entropy_normalized":0.9378098249435425….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.579948902130127,"[0].source_payload.state_before.hp":94.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":88.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=8; economic.gold_after=4; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=8; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_SteraksGage"] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_KhaZix | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_SteraksGage"] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_KhaZix | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY_XP · round 2-2 · step 16 · player_seq 16

- Identidade: engine_match_id=1; decision_sequence=16; composition=native-candidate-set:v1:1:5:2:7:native:Emanador:2,33,24,44,48@1.
- Contexto pré-ação: HP=94.0; nível=5; XP=4; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,true,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7960,"max":1.0,"mean":0.02649,"min":-0.9217,"nonzero":400}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","composition_plan_context.owner_provenance.composition_target_level_evidence.available_mask":2047,"composition_plan_context.target_level.evidence.available_mask":2047,"distributions[0].entropy_nats":1.6560053825378418,"distributions[0].entropy_normalized":0.92423421144485….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.579948902130127,"[0].source_payload.state_before.hp":94.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":88.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=3; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_SteraksGage"] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_KhaZix | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | ["TFT_Item_SteraksGage"] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_KhaZix | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **29**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
