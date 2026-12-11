# Contexto de decisões — Jogador 4

- Decisões registradas: **58**.
- Ações: {"BUY":18,"BUY_XP":27,"CRAFT_AND_EQUIP":5,"MOVE_BENCH":4,"MOVE_BOARD":1,"SELL":3}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=unavailable; contextual=unavailable; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007674001157283783; combate=0.0; colocação=0.0; retornada=0.007674001157283783.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02464,"min":0.0,"nonzero":367}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"length":….
- PPO output observado: {"action":[3,0,0,27,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.0943447351455688,"distributions[0].entropy_normalized":0.996115505695343,"distributions[0].selected_probability":0.366588830947876,"distributions[0].top_choices[0].probability":0.366588830947876,"distributions[0].top_choices[1].proba….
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
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02445,"min":-0.2257,"nonzero":374}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,1,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.359177589416504,"distributions[0].entropy_normalized":0.9804393649101257,"distributions[0].selected_probability":0.31360796093940735,"distributions[0].top_choices[0].probability":0.31360796093940735,"distributions[0].top_choices[1].probabili….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Camille"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002291889861226082; combate=0.0; colocação=0.0; retornada=0.002291889861226082.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02508,"min":-0.2257,"nonzero":385}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,2,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.5839792490005493,"distributions[0].entropy_normalized":0.9841816425323486,"distributions[0].selected_probability":0.258578360080719,"distributions[0].top_choices[0].probability":0.258578360080719,"distributions[0].top_choices[1].probability"….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Ornn"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=0; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0012739248340949416; combate=0.0; colocação=0.0; retornada=0.0012739248340949416.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0257,"min":-0.2257,"nonzero":394}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"lengt….
- PPO output observado: {"action":[3,0,1,27,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.36592698097229,"distributions[0].entropy_normalized":0.985308051109314,"distributions[0].selected_probability":0.3243233859539032,"distributions[0].top_choices[0].probability":0.3243233859539032,"distributions[0].top_choices[1].proba….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=2; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02693,"min":-0.2094,"nonzero":412}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,2,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.743781328201294,"distributions[0].entropy_normalized":0.9732228517532349,"distributions[0].selected_probability":0.25672417879104614,"distributions[0].top_choices[0].probability":0.25672417879104614,"distributions[0].top_choices[1].probabili….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_Gromp18_AP"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### MOVE_BENCH · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=0; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=stale; contextual=divergence; ações baseline/contextual=0/6. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.011998599395155907; combate=0.0; colocação=0.0; retornada=0.011998599395155907.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02753,"min":-0.2694,"nonzero":423}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[3,0,1,5,0,0],"action_name":"MOVE_BENCH","distributions[0].entropy_nats":1.3561184406280518,"distributions[0].entropy_normalized":0.9782326817512512,"distributions[0].selected_probability":0.35864800214767456,"distributions[0].top_choices[0].probability":0.35864800214767456,"distributions[0].top_choices[1].p….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | bench | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 10 · player_seq 10

- Identidade: engine_match_id=1; decision_sequence=10; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02873,"min":-0.0831,"nonzero":437}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,2,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.7120611667633057,"distributions[0].entropy_normalized":0.9555194973945618,"distributions[0].selected_probability":0.2877250611782074,"distributions[0].top_choices[0].probability":0.2877250611782074,"distributions[0].top_choices[1].probabilit….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Teemo"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | bench | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=@0.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=1; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=stale; contextual=match; ações baseline/contextual=0/1. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0026127020828425884; combate=0.0; colocação=0.0; retornada=0.0026127020828425884.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,false,false,false,false,false,false,false]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.02935,"min":-0.1431,"nonzero":448}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,0,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.5641800165176392,"distributions[0].entropy_normalized":0.9718796610832214,"distributions[0].selected_probability":0.3014945685863495,"distributions[0].top_choices[0].probability":0.3014945685863495,"distributions[0].top_choices[1].probabilit….
- Resultado temporal correlacionado: {"[0].source_payload.reward":0.0,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":100.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold":0,"[0].state….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Akali_AD"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | bench | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | bench | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | bench | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-1 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=4; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 2; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0009232374140992761; combate=0.0; colocação=0.0; retornada=-0.0009232374140992761.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,true,true,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.0352,"min":-0.05817,"nonzero":562}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"leng….
- PPO output observado: {"action":[0,4,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":2.0421314239501953,"distributions[0].entropy_normalized":0.9820576310157776,"distributions[0].selected_probability":0.19103114306926727,"distributions[0].top_choices[0].probability":0.19103114306926727,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.372265100479126,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=["DA_18_Elise"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=2; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | bench | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | bench | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | bench | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | bench | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | bench | DA_18_Elise | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.
- Contexto entregue ao Evaluator: delivered; domínios={"active_composition_and_core_units":"present","board_bench_shop_and_unit_identity":"present","board_quality_and_positioning_evidence":"present","economy_and_progression":"present","items_inventory_and_target_fit":"present","lineup_selection_entry_exit_and_de….

#### BUY · round 2-1 · step 14 · player_seq 14

- Identidade: engine_match_id=1; decision_sequence=14; composition=native-candidate-set:v1:1:3:4:14:native:Devastador:1,0,29,21,25,50@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=2; juros agora=0; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 0; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_PAIR_PROGRESS.
- PPO × Evaluator: baseline=divergence; contextual=divergence; ações baseline/contextual=5/5. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0033637555316090584; combate=0.0; colocação=0.0; retornada=0.0033637555316090584.
- PPO input observado: campos={"action_masks.item_component_first_mask":[[false,false,false,true,false,true,true,false,false,true]],"action_masks.item_component_pair_masks":[[[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,false,false,false,false,false,false],[false,false,false,false,fal…; vetores=[["observation[0]",{"length":1,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.numeric[0]",{"length":7958,"max":1.0,"mean":0.03634,"min":-0.11817,"nonzero":585}],["semantic_state.items.trait_ids[0][0]",{"length":10,"max":0.0,"mean":0.0,"min":0.0,"nonzero":0}],["semantic_state.items.trait_ids[0][1]",{"len….
- PPO output observado: {"action":[0,2,0,0,0,0],"action_name":"BUY","distributions[0].entropy_nats":1.9021064043045044,"distributions[0].entropy_normalized":0.9774892926216125,"distributions[0].selected_probability":0.23163503408432007,"distributions[0].top_choices[0].probability":0.23163503408432007,"distributions[0].top_choices[1].probabil….
- Resultado temporal correlacionado: {"[0].source_payload.reward":-2.372265100479126,"[0].source_payload.state_before.hp":100.0,"[0].source_payload.state_before.placement":null,"[0].source_payload.state_before.round_win_gold":0,"[0].source_payload.state_before.win_streak":0,"[0].source_payload.state_before.wins":0,"[0].state_after.hp":95.0,"[0].state_after.last_item_assignment_reward":0.0,"[0].state_after.placement":null,"[0].state_after.round_win_gold….
- Mudanças de unidade por identidade: adicionadas=["DA_Gromp18_AP"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=0; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | {"column":0,"row":5} | não registrado |
| antes | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | bench | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | bench | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | bench | DA_18_Elise | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| depois | board | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | {"column":0,"row":5} | não registrado |
| depois | board | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | bench | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | bench | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | bench | DA_18_Elise | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
| depois | bench | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **48**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
