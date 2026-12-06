# Contexto de decisões — Jogador 6

- Decisões registradas: **75**.
- Ações: {"BUY_XP":9,"MOVE_BENCH":1,"MOVE_BOARD":49,"PASS":16}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02388,"min":0.0,"nonzero":362}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,0,12,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":0.9020569324493408,"distributions[0].entropy_normalized":0.8210875988006592,"distributions[0].selected_probability":0.636553168296814,"distributions[0].top_choices[0].probability":0.636553168296814,"distributions[0].top_choices[1].prob….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | bench | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | dcb5f50b-0924-4611-b50c-9d0d0e06018f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f89dac54-0abb-4bdb-98ed-62148673127c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 9002992e-4dcd-4fec-939c-87393464a41d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 69331243-bb32-4190-a030-aac7455b02dd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5fb26eae-800c-4f7a-8caa-e94d36794159 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Yorick | dcb5f50b-0924-4611-b50c-9d0d0e06018f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | f89dac54-0abb-4bdb-98ed-62148673127c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 9002992e-4dcd-4fec-939c-87393464a41d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 69331243-bb32-4190-a030-aac7455b02dd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5fb26eae-800c-4f7a-8caa-e94d36794159 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-1 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02384,"min":-0.6137,"nonzero":370}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,12,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6858128309249878,"distributions[0].entropy_normalized":0.9894187450408936,"distributions[0].selected_probability":0.560482919216156,"distributions[0].top_choices[0].probability":0.560482919216156,"distributions[0].top_choices[1].prob….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Yorick | dcb5f50b-0924-4611-b50c-9d0d0e06018f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f89dac54-0abb-4bdb-98ed-62148673127c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 9002992e-4dcd-4fec-939c-87393464a41d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 69331243-bb32-4190-a030-aac7455b02dd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5fb26eae-800c-4f7a-8caa-e94d36794159 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Yorick | dcb5f50b-0924-4611-b50c-9d0d0e06018f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | f89dac54-0abb-4bdb-98ed-62148673127c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 9002992e-4dcd-4fec-939c-87393464a41d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 69331243-bb32-4190-a030-aac7455b02dd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5fb26eae-800c-4f7a-8caa-e94d36794159 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-1 · step 3 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Yorick | dcb5f50b-0924-4611-b50c-9d0d0e06018f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | f89dac54-0abb-4bdb-98ed-62148673127c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 9002992e-4dcd-4fec-939c-87393464a41d | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 69331243-bb32-4190-a030-aac7455b02dd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5fb26eae-800c-4f7a-8caa-e94d36794159 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Yorick | dcb5f50b-0924-4611-b50c-9d0d0e06018f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | f89dac54-0abb-4bdb-98ed-62148673127c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 9002992e-4dcd-4fec-939c-87393464a41d | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 69331243-bb32-4190-a030-aac7455b02dd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5fb26eae-800c-4f7a-8caa-e94d36794159 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-2 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02465,"min":-0.7937,"nonzero":383}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,13],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.1772483587265015,"distributions[0].entropy_normalized":0.8492051959037781,"distributions[0].selected_probability":0.44571369886398315,"distributions[0].top_choices[0].probability":0.44571369886398315,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-2 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02459,"min":-0.6337,"nonzero":382}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,13,17],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.1801090240478516,"distributions[0].entropy_normalized":0.8512687087059021,"distributions[0].selected_probability":0.4767177700996399,"distributions[0].top_choices[0].probability":0.4767177700996399,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-2 · step 14 · player_seq None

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
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_Varus | c733a654-69b5-4b02-979e-21ef1dd5d04b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3f36fd3d-e557-4f66-92c9-8800b482a6d2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 908afab9-748c-4057-a2a9-d2686c5d52e0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 425b1e77-5887-40b3-875e-c1f60dc6c513 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY_XP · round 1-3 · step 22 · player_seq 22

- Identidade: engine_match_id=1; decision_sequence=22; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 0; custo=4; Δ ouro=-4; juros antes/depois=0/0; Δ juros potencial=0; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02476,"min":-0.6337,"nonzero":382}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[2,0,0,0,0,0],"action_name":"BUY_XP","distributions[0].entropy_nats":1.4716744422912598,"distributions[0].entropy_normalized":0.9144027233123779,"distributions[0].selected_probability":0.320326566696167,"distributions[0].top_choices[0].probability":0.320326566696167,"distributions[0].top_choices[1].probabili….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=0; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":17} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02402,"min":-0.6537,"nonzero":370}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,17,27],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6696422100067139,"distributions[0].entropy_normalized":0.9660894870758057,"distributions[0].selected_probability":0.6079820990562439,"distributions[0].top_choices[0].probability":0.6079820990562439,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":17} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-3 · step 24 · player_seq 24

- Identidade: engine_match_id=1; decision_sequence=24; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02391,"min":-0.6537,"nonzero":369}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,27,23],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":0.6597093343734741,"distributions[0].entropy_normalized":0.951759397983551,"distributions[0].selected_probability":0.6285758018493652,"distributions[0].top_choices[0].probability":0.6285758018493652,"distributions[0].top_choices[1].pr….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-3 · step 25 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Kobuko | 6a01f661-884f-4c25-9dbe-384a6fe3a5e6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 3cb4d077-df9a-4fd2-9a68-7301aff1b657 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 93433767-32f3-4998-82d1-030f51c58202 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | f29b0444-8dd6-44a6-9a04-824febf737a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-4 · step 30 · player_seq 30

- Identidade: engine_match_id=1; decision_sequence=30; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02496,"min":-0.6537,"nonzero":384}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,23,9],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2225617170333862,"distributions[0].entropy_normalized":0.8818918466567993,"distributions[0].selected_probability":0.49330538511276245,"distributions[0].top_choices[0].probability":0.49330538511276245,"distributions[0].top_choices[1].….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_CrimsonRaptor18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":9} | não registrado |
| depois | shop | DA_CrimsonRaptor18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### MOVE_BOARD · round 1-4 · step 31 · player_seq 31

- Identidade: engine_match_id=1; decision_sequence=31; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02482,"min":-0.6537,"nonzero":384}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,9,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.2082529067993164,"distributions[0].entropy_normalized":0.8715702295303345,"distributions[0].selected_probability":0.487606406211853,"distributions[0].top_choices[0].probability":0.487606406211853,"distributions[0].top_choices[1].proba….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":9} | não registrado |
| antes | shop | DA_CrimsonRaptor18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_CrimsonRaptor18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"not_observable","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"not_observable","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_ent….

#### PASS · round 1-4 · step 32 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=3; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_CrimsonRaptor18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
| depois | board | DA_18_Sentry | 698cc451-66f5-4a58-901b-20de596311c9 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_CrimsonRaptor18 | c19cf6a8-c66e-4670-b0fc-fb83453f22e7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 3ad41699-a484-4178-be10-d8f72dfd1f35 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 72aa8420-8dc2-4e9b-a10a-bd2a36f26656 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fe99bfe-6eaa-4a36-b06e-60005fb92d30 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 66f2e88b-7964-4bbe-a320-941bba893d3d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.


## Dano e contribuição por unidade observados

Nenhum evento de dano por unidade foi persistido/correlacionado nos logs desta sessão.

## Limitações

- Decisões não detalhadas por limite/prioridade: **62**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
