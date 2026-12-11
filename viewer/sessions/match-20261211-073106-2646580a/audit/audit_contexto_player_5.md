# Contexto de decisões — Jogador 5

- Decisões registradas: **41**.
- Ações: {"MOVE_BOARD":41}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 1-2 · step 2 · player_seq 2

- Identidade: engine_match_id=1; decision_sequence=2; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.019875317811965942; combate=0.0; colocação=0.0; retornada=0.019875317811965942.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02449,"min":-0.2277,"nonzero":373}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,21,0],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.3556594848632812,"distributions[0].entropy_normalized":0.9779015779495239,"distributions[0].selected_probability":0.33625099062919617,"distributions[0].top_choices[0].probability":0.33625099062919617,"distributions[0].top_choices[1].….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.01698414236307144; combate=0.0; colocação=0.0; retornada=-0.01698414236307144.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02468,"min":-0.0577,"nonzero":377}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":39109.0,"mean":9231.2,"min":0.0,"nonzero":3}],["semantic_state.items.trait_ids[0][1]"….
- PPO output observado: {"action":[4,0,0,0,0,23],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.360845923423767,"distributions[0].entropy_normalized":0.9816428422927856,"distributions[0].selected_probability":0.3230993449687958,"distributions[0].top_choices[0].probability":0.3230993449687958,"distributions[0].top_choices[1].pro….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_RekSai | 02c39b42-90d5-4e01-9380-460b6c1cb993 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 557e214e-d24f-4768-8f45-365cce6846b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | df7d3860-9b2e-45ed-b564-281d95e64e82 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | cd0ce7f1-5e14-4819-b275-2fab0e63d320 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 9c678a7f-3209-4d1b-addd-385f7d4b89fa | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0034358473494648933; combate=0.0; colocação=0.0; retornada=0.0034358473494648933.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02468,"min":-0.2277,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,23,15],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5762224197387695,"distributions[0].entropy_normalized":0.9793620109558105,"distributions[0].selected_probability":0.2688264548778534,"distributions[0].top_choices[0].probability":0.2688264548778534,"distributions[0].top_choices[1].p….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-3 · step 6 · player_seq 6

- Identidade: engine_match_id=1; decision_sequence=6; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.014848373830318451; combate=0.0; colocação=0.0; retornada=0.014848373830318451.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0247,"min":-0.2277,"nonzero":376}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[4,0,0,0,15,1],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5807607173919678,"distributions[0].entropy_normalized":0.9821818470954895,"distributions[0].selected_probability":0.2602555453777313,"distributions[0].top_choices[0].probability":0.2602555453777313,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":15} | não registrado |
| antes | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | shop | DA_18_Yunara | 7098795b-11bf-4b73-837a-87f5d8aece4c | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 05bab539-ccde-4173-a658-22c50c34f59b | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 4a7ac9c5-c110-4566-80e5-25d9e6033799 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 3002832d-1e66-428b-a25e-007c716764a3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 9c93476e-a7be-457d-8543-8802507a8d3f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-9.596646850695834e-05; combate=0.0; colocação=0.0; retornada=-9.596646850695834e-05.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02494,"min":-0.0577,"nonzero":379}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,1,11],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.582674503326416,"distributions[0].entropy_normalized":0.9833709597587585,"distributions[0].selected_probability":0.25858741998672485,"distributions[0].top_choices[0].probability":0.25858741998672485,"distributions[0].top_choices[1].p….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 1-4 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0012980162864550948; combate=0.0; colocação=0.0; retornada=0.0012980162864550948.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02492,"min":0.0,"nonzero":378}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,11,2],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.5918229818344116,"distributions[0].entropy_normalized":0.9890552163124084,"distributions[0].selected_probability":0.2309442162513733,"distributions[0].top_choices[0].probability":0.2309442162513733,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_18_Rakan | 634004e3-6a89-4cb3-929d-39ef6d3bce3c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kayle | 4c71fb0c-00db-4e1e-8563-2ca901248b7f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 1934c7ef-cc22-45b3-bed9-01aea61ffbdb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 9f7fed06-4220-46d5-a6c9-a7cda1f846d6 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-1 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=11; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 11; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0027533494867384434; combate=0.0; colocação=0.0; retornada=-0.0027533494867384434.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,false,true,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,false,true,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02522,"min":-0.0577,"nonzero":395}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,2,8],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.702934980392456,"distributions[0].entropy_normalized":0.9504261016845703,"distributions[0].selected_probability":0.30067604780197144,"distributions[0].top_choices[0].probability":0.30067604780197144,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":2.3413126468658447,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gol….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=11; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=7; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=11; economic.gold_after_step=11; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
| antes | shop | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_18_Xayah | c1362110-700c-4ff7-9347-eaa6d512081b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 4a8986e4-45cf-42bc-866d-01c476dcb55b | 1 | [] | — | não registrado |
| depois | shop | DA_18_LeBlanc | a5c3f6df-50ac-4f3b-aa9c-6476a055aa53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | eecc4b9d-82ef-4c04-ba8d-b299fcec55ed | 1 | [] | — | não registrado |
| depois | shop | DA_18_Cassiopeia | df330dae-9fc1-440f-896d-a733d052e5ba | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-2 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=18; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 18 → 18; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,false,true,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,false,true,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02581,"min":0.0,"nonzero":399}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,8,12],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.740925669670105,"distributions[0].entropy_normalized":0.9716290831565857,"distributions[0].selected_probability":0.2554091513156891,"distributions[0].top_choices[0].probability":0.2554091513156891,"distributions[0].top_choices[1].pro….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=18; economic.gold_after=18; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=12; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=18; economic.strategic_snapshot_after.gold=18; economic.gold_after_step=18; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":8} | não registrado |
| antes | shop | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 96f1450d-00f3-4aa2-a7fb-05db55904eb1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Tristana | 0debca82-3a2a-44ba-af48-83211d5e5243 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 9bb3da58-fe6f-4298-8529-859cceb4857e | 1 | [] | — | não registrado |
| antes | shop | DA_18_MasterYi_AD | 68cd8ae3-399f-461f-89a8-189d7b0a6b59 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 96f1450d-00f3-4aa2-a7fb-05db55904eb1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Tristana | 0debca82-3a2a-44ba-af48-83211d5e5243 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 9bb3da58-fe6f-4298-8529-859cceb4857e | 1 | [] | — | não registrado |
| depois | shop | DA_18_MasterYi_AD | 68cd8ae3-399f-461f-89a8-189d7b0a6b59 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-2 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=18; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 18 → 18; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.015525887720286846; combate=0.0; colocação=0.0; retornada=-0.015525887720286846.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,false,true,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,false,true,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02581,"min":0.0,"nonzero":399}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,12,20],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.731092095375061,"distributions[0].entropy_normalized":0.966140866279602,"distributions[0].selected_probability":0.26706722378730774,"distributions[0].top_choices[0].probability":0.26706722378730774,"distributions[0].top_choices[1].p….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=18; economic.gold_after=18; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=12; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=18; economic.strategic_snapshot_after.gold=18; economic.gold_after_step=18; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 96f1450d-00f3-4aa2-a7fb-05db55904eb1 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Tristana | 0debca82-3a2a-44ba-af48-83211d5e5243 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 9bb3da58-fe6f-4298-8529-859cceb4857e | 1 | [] | — | não registrado |
| antes | shop | DA_18_MasterYi_AD | 68cd8ae3-399f-461f-89a8-189d7b0a6b59 | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":20} | não registrado |
| depois | shop | DA_18_Rakan | 341df1a1-a619-420a-926a-0fe048aa1456 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 96f1450d-00f3-4aa2-a7fb-05db55904eb1 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Tristana | 0debca82-3a2a-44ba-af48-83211d5e5243 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 9bb3da58-fe6f-4298-8529-859cceb4857e | 1 | [] | — | não registrado |
| depois | shop | DA_18_MasterYi_AD | 68cd8ae3-399f-461f-89a8-189d7b0a6b59 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-3 · step 16 · player_seq 16

- Identidade: engine_match_id=1; decision_sequence=16; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=26; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 26 → 26; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.016887400299310684; combate=0.0; colocação=0.0; retornada=0.016887400299310684.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,false,true,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,false,true,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02558,"min":-0.2277,"nonzero":397}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[4,0,0,0,20,9],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.7220004796981812,"distributions[0].entropy_normalized":0.9610667824745178,"distributions[0].selected_probability":0.2764545977115631,"distributions[0].top_choices[0].probability":0.2764545977115631,"distributions[0].top_choices[1].pr….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.471512794494629,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":1,"[0].source_payload.state_before.win_streak":2,"[0].source_payload.state_before.wins":2,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=26; economic.gold_after=26; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=19; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=26; economic.strategic_snapshot_after.gold=26; economic.gold_after_step=26; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":20} | não registrado |
| antes | shop | DA_18_Camille | 0da2c93c-0c62-4fe0-94ff-688f086141e3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | c5f2f75f-c083-4bb0-b3eb-d234e782b1f5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 5627d898-cff3-4664-87d1-40a8f3656ab3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 79aec946-44a4-498c-b903-3b0707189713 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | abde1e81-f452-47ad-9f1e-45efb138f86d | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":9} | não registrado |
| depois | shop | DA_18_Camille | 0da2c93c-0c62-4fe0-94ff-688f086141e3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | c5f2f75f-c083-4bb0-b3eb-d234e782b1f5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 5627d898-cff3-4664-87d1-40a8f3656ab3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 79aec946-44a4-498c-b903-3b0707189713 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | abde1e81-f452-47ad-9f1e-45efb138f86d | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BOARD · round 2-3 · step 17 · player_seq 17

- Identidade: engine_match_id=1; decision_sequence=17; composition=@0.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=26; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 26 → 26; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0028322231955826283; combate=0.0; colocação=0.0; retornada=-0.0028322231955826283.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[true,false,false,true,false,false,true,true,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,true,false,false,true,true,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[true,false,false,false,false,f…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02568,"min":0.0,"nonzero":398}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[4,0,0,0,9,13],"action_name":"MOVE_BOARD","distributions[0].entropy_nats":1.743073582649231,"distributions[0].entropy_normalized":0.9728278517723083,"distributions[0].selected_probability":0.24542291462421417,"distributions[0].top_choices[0].probability":0.24542291462421417,"distributions[0].top_choices[1].p….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.471512794494629,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":1,"[0].source_payload.state_before.win_streak":2,"[0].source_payload.state_before.wins":2,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=26; economic.gold_after=26; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=19; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=26; economic.strategic_snapshot_after.gold=26; economic.gold_after_step=26; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":9} | não registrado |
| antes | shop | DA_18_Camille | 0da2c93c-0c62-4fe0-94ff-688f086141e3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | c5f2f75f-c083-4bb0-b3eb-d234e782b1f5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 5627d898-cff3-4664-87d1-40a8f3656ab3 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 79aec946-44a4-498c-b903-3b0707189713 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | abde1e81-f452-47ad-9f1e-45efb138f86d | 1 | [] | — | não registrado |
| depois | board | DA_18_Yorick | f9c418e0-f8aa-4492-8b97-8855ce3af370 | 1 | [] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Camille | 0da2c93c-0c62-4fe0-94ff-688f086141e3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | c5f2f75f-c083-4bb0-b3eb-d234e782b1f5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 5627d898-cff3-4664-87d1-40a8f3656ab3 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 79aec946-44a4-498c-b903-3b0707189713 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | abde1e81-f452-47ad-9f1e-45efb138f86d | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **30**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
