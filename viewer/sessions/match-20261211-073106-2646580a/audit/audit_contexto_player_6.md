# Contexto de decisões — Jogador 6

- Decisões registradas: **45**.
- Ações: {"MOVE_BOARD":45}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.021430937573313713; combate=0.0; colocação=0.0; retornada=-0.021430937573313713.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02467,"min":-0.6337,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,21,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.3134955167770386,"distributions[0].entropy_normalized":0.9474867582321167,"distributions[0].selected_probability":0.4005073010921478,"distributions[0].top_choices[0].probability":0.4005073010921478,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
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
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":0} | não registrado |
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
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.024574046954512596; combate=0.0; colocação=0.0; retornada=0.024574046954512596.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02451,"min":-0.7937,"nonzero":378}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":62661.0,"mean":10109.3,"min":0.0,"nonzero":2}],["semantic_state.items.trait_ids[0][1]….
- PPO output observado: {"action":[4,0,0,0,0,23],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.3499621152877808,"distributions[0].entropy_normalized":0.9737918376922607,"distributions[0].selected_probability":0.34618887305259705,"distributions[0].top_choices[0].probability":0.34618887305259705,"distributions[0].top_choices[1].….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.007014074828475714; combate=0.0; colocação=0.0; retornada=-0.007014074828475714.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02469,"min":-0.6337,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,23,15],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5469268560409546,"distributions[0].entropy_normalized":0.9611597061157227,"distributions[0].selected_probability":0.31454309821128845,"distributions[0].top_choices[0].probability":0.31454309821128845,"distributions[0].top_choices[1]….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.003375543048605323; combate=0.0; colocação=0.0; retornada=-0.003375543048605323.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02463,"min":-0.6337,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,15,11],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5476038455963135,"distributions[0].entropy_normalized":0.9615803360939026,"distributions[0].selected_probability":0.31564629077911377,"distributions[0].top_choices[0].probability":0.31564629077911377,"distributions[0].top_choices[1]….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":15} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.012525615282356739; combate=0.0; colocação=0.0; retornada=-0.012525615282356739.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02455,"min":-0.6337,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,11,1],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5614707469940186,"distributions[0].entropy_normalized":0.9701963067054749,"distributions[0].selected_probability":0.29376736283302307,"distributions[0].top_choices[0].probability":0.29376736283302307,"distributions[0].top_choices[1].….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | shop | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.009847299195826054; combate=0.0; colocação=0.0; retornada=0.009847299195826054.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02446,"min":-0.7937,"nonzero":378}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,1,8],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5345855951309204,"distributions[0].entropy_normalized":0.9534916281700134,"distributions[0].selected_probability":0.33143290877342224,"distributions[0].top_choices[0].probability":0.33143290877342224,"distributions[0].top_choices[1].p….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | shop | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_Murkwolf18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-1 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=11; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 11; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,true,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,true,false,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,true,fa…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02506,"min":-0.6537,"nonzero":393}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,8,12],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.698775291442871,"distributions[0].entropy_normalized":0.9481045603752136,"distributions[0].selected_probability":0.3100984990596771,"distributions[0].top_choices[0].probability":0.3100984990596771,"distributions[0].top_choices[1].pro….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.471512794494629,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=11; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=7; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=11; economic.gold_after_step=11; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":8} | não registrado |
| antes | shop | DA_Scuttlecrab18 | c8b72b14-11a4-48e6-8135-41efdbc347cb | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 185ee377-0917-4209-905b-9486d5be0193 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 75005e9c-56d1-48d6-815e-573e489e3dd7 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 97d28b21-b7a0-47f5-b9ee-78377ad4c7d8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 646fc826-453b-479f-97d1-8aa2a9d86dc3 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_Scuttlecrab18 | c8b72b14-11a4-48e6-8135-41efdbc347cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 185ee377-0917-4209-905b-9486d5be0193 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 75005e9c-56d1-48d6-815e-573e489e3dd7 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 97d28b21-b7a0-47f5-b9ee-78377ad4c7d8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 646fc826-453b-479f-97d1-8aa2a9d86dc3 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-2 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=@0.
- Contexto pré-ação: HP=95.0; nível=4; XP=2; ouro=17; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 17 → 17; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.007222618442028761; combate=0.0; colocação=0.0; retornada=-0.007222618442028761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,true,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,true,false,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,true,fa…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02537,"min":-0.6537,"nonzero":399}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,12,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.6510611772537231,"distributions[0].entropy_normalized":0.9214747548103333,"distributions[0].selected_probability":0.35526207089424133,"distributions[0].top_choices[0].probability":0.35526207089424133,"distributions[0].top_choices[1].….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.360520362854004,"[0].source_payload.state_before.hp":95.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":91.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=17; economic.gold_after=17; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=11; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=17; economic.strategic_snapshot_after.gold=17; economic.gold_after_step=17; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-2 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=@0.
- Contexto pré-ação: HP=95.0; nível=4; XP=2; ouro=17; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 17 → 17; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.011727690696716309; combate=0.0; colocação=0.0; retornada=0.011727690696716309.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,true,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,true,false,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,true,fa…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02532,"min":-0.8137,"nonzero":400}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,20],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.65547776222229,"distributions[0].entropy_normalized":0.9239397048950195,"distributions[0].selected_probability":0.34903019666671753,"distributions[0].top_choices[0].probability":0.34903019666671753,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.360520362854004,"[0].source_payload.state_before.hp":95.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":91.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold"….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=17; economic.gold_after=17; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=11; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=17; economic.strategic_snapshot_after.gold=17; economic.gold_after_step=17; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":20} | não registrado |
| depois | shop | DA_18_Tristana | 43da0d73-facd-488b-b856-94e9496a97f9 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f1876a44-285c-4a57-8129-205768cd6ee6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 048e9074-b134-49ed-a105-88dca63d1aa3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 555d7565-0e53-4030-ac06-b8d749e88568 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | f82eae62-dfe9-41bc-b346-71bf2c7cca02 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-3 · step 16 · player_seq 16

- Identidade: engine_match_id=1; decision_sequence=16; composition=@0.
- Contexto pré-ação: HP=91.0; nível=4; XP=4; ouro=24; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 24 → 24; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.001713540288619697; combate=0.0; colocação=0.0; retornada=-0.001713540288619697.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,true,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,true,false,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,true,fa…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02547,"min":-0.6537,"nonzero":397}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,20,9],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5806175470352173,"distributions[0].entropy_normalized":0.882159411907196,"distributions[0].selected_probability":0.4099330008029938,"distributions[0].top_choices[0].probability":0.4099330008029938,"distributions[0].top_choices[1].pro….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=24; economic.gold_after=24; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=17; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=24; economic.strategic_snapshot_after.gold=24; economic.gold_after_step=24; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":20} | não registrado |
| antes | shop | DA_18_Teemo | 2ef60eed-d073-41a6-adec-4466c673b313 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | b1ecd1fa-793c-40ad-a9e3-9d35d5030339 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 0fff7760-179f-4d7c-8267-08d70cb6c1bd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 37192022-05ce-4f51-b5d3-353242887fe1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":9} | não registrado |
| depois | shop | DA_18_Teemo | 2ef60eed-d073-41a6-adec-4466c673b313 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | b1ecd1fa-793c-40ad-a9e3-9d35d5030339 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 0fff7760-179f-4d7c-8267-08d70cb6c1bd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 37192022-05ce-4f51-b5d3-353242887fe1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-3 · step 17 · player_seq 17

- Identidade: engine_match_id=1; decision_sequence=17; composition=@0.
- Contexto pré-ação: HP=91.0; nível=4; XP=4; ouro=24; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 24 → 24; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.004891757853329182; combate=0.0; colocação=0.0; retornada=-0.004891757853329182.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,true,false,false,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,true,true,false,false,false,false,true],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,true,fa…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02547,"min":-0.6537,"nonzero":397}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,9,13],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5237895250320435,"distributions[0].entropy_normalized":0.8504431247711182,"distributions[0].selected_probability":0.45126768946647644,"distributions[0].top_choices[0].probability":0.45126768946647644,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=24; economic.gold_after=24; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=17; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=24; economic.strategic_snapshot_after.gold=24; economic.gold_after_step=24; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":9} | não registrado |
| antes | shop | DA_18_Teemo | 2ef60eed-d073-41a6-adec-4466c673b313 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | b1ecd1fa-793c-40ad-a9e3-9d35d5030339 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 0fff7760-179f-4d7c-8267-08d70cb6c1bd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 37192022-05ce-4f51-b5d3-353242887fe1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Teemo | 2ef60eed-d073-41a6-adec-4466c673b313 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | b1ecd1fa-793c-40ad-a9e3-9d35d5030339 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 0fff7760-179f-4d7c-8267-08d70cb6c1bd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 37192022-05ce-4f51-b5d3-353242887fe1 | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **34**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
