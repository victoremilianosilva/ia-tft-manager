# Contexto de decisões — Jogador 4

- Decisões registradas: **79**.
- Ações: {"BUY":3,"BUY_XP":1,"CRAFT_AND_EQUIP":3,"MOVE_BENCH":5,"MOVE_BOARD":62,"PASS":5}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BENCH · round 1-1 · step 1 · player_seq 1

- Identidade: engine_match_id=1; decision_sequence=1; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=2; XP=0; ouro=0; juros agora=0; board_power=0.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.012106158770620823; combate=0.0; colocação=0.0; retornada=0.012106158770620823.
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
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":24} | não registrado |
| depois | shop | DA_18_Kobuko | 8d4a9a25-61bb-4484-ae8b-a7199fe3f6cb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 1903eae4-bd37-4ed8-bbae-28177e859592 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d7c292b2-f681-40e6-ab22-37092d5cb571 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | a3aac421-a0c2-4afe-a9f7-0d367c67e96e | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | b7c84c88-6e11-482a-82d5-c364407e6838 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.015539771877229214; combate=0.0; colocação=0.0; retornada=0.015539771877229214.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":24} | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.01698414236307144; combate=0.0; colocação=0.0; retornada=-0.01698414236307144.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0034358473494648933; combate=0.0; colocação=0.0; retornada=0.0034358473494648933.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":15} | não registrado |
| depois | shop | DA_18_Yorick | 9e7d1da0-5190-4348-81b4-3a3f2129a8e5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 95829f2e-ad17-448d-a385-fdcf81872dc8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 75da0978-cc05-4bcc-aefd-fb265a4c80c3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1847f72c-476c-4ee7-9a78-7d5d74723e8f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | d4bb9e7b-2bfb-471f-8b71-e419aebe62d9 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.014754509553313255; combate=0.0; colocação=0.0; retornada=0.014754509553313255.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":15} | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":11} | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=9.596646850695834e-05; combate=0.0; colocação=0.0; retornada=9.596646850695834e-05.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":11} | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":1} | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=4; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.001202064799144864; combate=0.0; colocação=0.0; retornada=0.001202064799144864.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=2; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":1} | não registrado |
| antes | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| depois | shop | DA_Karma18 | 57f213f7-34b1-4a4a-8047-afa5e404e5c4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 34439867-85f7-4392-a985-337c6af81a1a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | a19fc47b-fc81-49b2-bc25-d25d58b8deef | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e21ea220-ea66-4430-93a5-5b248b0f2b0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 3224c4b3-14ed-42e7-a497-24e0be0a691c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.002636241028085351; combate=0.0; colocação=0.0; retornada=-0.002636241028085351.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":2} | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":12} | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 1-4 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":12} | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### PASS · round 1-4 · step 13 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=7; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 7; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=7; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=4; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":8} | não registrado |
| antes | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_18_Akali_AD | eddd35aa-7d38-4d71-8984-e4768f06379e | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | b29f76e2-456d-4abf-b9a2-a4a80b577187 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | df71e10d-846b-4b12-8eb4-53633834303f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 4fbb2e46-1524-47c6-85a1-79266fd4da28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | cd27dcd8-0a45-4196-be66-fbe6eb4a0793 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### CRAFT_AND_EQUIP · round 2-1 · step 15 · player_seq 15

- Identidade: engine_match_id=1; decision_sequence=15; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=11; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 11; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0026395628228783607; combate=0.0; colocação=0.0; retornada=0.0026395628228783607.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_AdaptiveHelm; alvo={"champion_id":"DA_18_Rakan","items_after":["TFT_Item_AdaptiveHelm"],"location":"board","name":"Rakan","slot":8,"star":1,"uuid":"9614eae9-6f31-48db-a3be-9b4b2c5034c8"}; fit=18.36; força estimada=0.819879234322844; reward atribuição=0.0026395629060595744.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=11; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=7; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=11; economic.gold_after_step=11; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | [] | {"column":0,"row":8} | não registrado |
| antes | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm"] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### CRAFT_AND_EQUIP · round 2-1 · step 16 · player_seq 16

- Identidade: engine_match_id=1; decision_sequence=16; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=11; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 11; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.00613505719229579; combate=0.0; colocação=0.0; retornada=0.00613505719229579.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=craft_and_equip; selecionado=TFT_Item_Leviathan; alvo={"champion_id":"DA_18_Rakan","items_after":["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"],"location":"board","name":"Rakan","slot":8,"star":1,"uuid":"9614eae9-6f31-48db-a3be-9b4b2…; fit=15.860000002384187; força estimada=0.5934303402594009; reward atribuição=0.0003843732787221792.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=11; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=7; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=11; economic.gold_after_step=11; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm"] | {"column":0,"row":8} | não registrado |
| antes | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":8} | não registrado |
| depois | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 2-1 · step 17 · player_seq 17

- Identidade: engine_match_id=1; decision_sequence=17; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=11; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 9; custo=2; Δ ouro=-2; juros antes/depois=1/0; Δ juros potencial=-1; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.009999999776482582; combate=0.0; colocação=0.0; retornada=-0.009999999776482582.
- Mudanças de unidade por identidade: adicionadas=["DA_Gromp18_AP"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=9; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=7; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=0; economic.potential_interest_delta=-1; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=9; economic.gold_after_step=9; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":8} | não registrado |
| antes | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":8} | não registrado |
| depois | bench | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 838eb81f-88a4-41a2-b2e5-7d6784d86773 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 0e9aa759-0538-4168-a523-02a5f8e09e0a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | b166276e-305e-4945-8398-7c8b4b86ca9e | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | 9819422b-1f51-47b5-89b7-9d6e906ddff2 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BENCH · round 2-2 · step 19 · player_seq 19

- Identidade: engine_match_id=1; decision_sequence=19; composition=—@—.
- Contexto pré-ação: HP=96.0; nível=4; XP=2; ouro=14; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 14 → 14; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0035727915819734335; combate=0.0; colocação=0.0; retornada=-0.0035727915819734335.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=14; economic.gold_after=14; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=9; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=14; economic.strategic_snapshot_after.gold=14; economic.gold_after_step=14; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":8} | não registrado |
| antes | bench | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | — | não registrado |
| antes | shop | DA_Krug18 | 4e00fb2f-75c1-4580-bd09-cb73c31af01f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 1acf3411-8f1a-4ee8-8a90-50013f260db3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | e989a0cc-848a-4c45-b153-315877aee8f7 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 8a006243-4508-4a6c-97ae-a0ce807cee54 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":8} | não registrado |
| depois | board | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_Krug18 | 4e00fb2f-75c1-4580-bd09-cb73c31af01f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 1acf3411-8f1a-4ee8-8a90-50013f260db3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | e989a0cc-848a-4c45-b153-315877aee8f7 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 8a006243-4508-4a6c-97ae-a0ce807cee54 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-2 · step 20 · player_seq 20

- Identidade: engine_match_id=1; decision_sequence=20; composition=—@—.
- Contexto pré-ação: HP=96.0; nível=4; XP=2; ouro=14; juros agora=1; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 14 → 14; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0020543185528367758; combate=0.0; colocação=0.0; retornada=-0.0020543185528367758.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=14; economic.gold_after=14; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=9; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=14; economic.strategic_snapshot_after.gold=14; economic.gold_after_step=14; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":8} | não registrado |
| antes | board | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_Krug18 | 4e00fb2f-75c1-4580-bd09-cb73c31af01f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 1acf3411-8f1a-4ee8-8a90-50013f260db3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | e989a0cc-848a-4c45-b153-315877aee8f7 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 8a006243-4508-4a6c-97ae-a0ce807cee54 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_Krug18 | 4e00fb2f-75c1-4580-bd09-cb73c31af01f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 1acf3411-8f1a-4ee8-8a90-50013f260db3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | e989a0cc-848a-4c45-b153-315877aee8f7 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 8a006243-4508-4a6c-97ae-a0ce807cee54 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### PASS · round 2-2 · step 21 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=96.0; nível=4; XP=2; ouro=14; juros agora=1; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 14 → 14; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=PASS_NO_SPEND.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=14; economic.gold_after=14; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=9; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=14; economic.strategic_snapshot_after.gold=14; economic.gold_after_step=14; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":0} | não registrado |
| antes | board | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_Krug18 | 4e00fb2f-75c1-4580-bd09-cb73c31af01f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 1acf3411-8f1a-4ee8-8a90-50013f260db3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Elise | e989a0cc-848a-4c45-b153-315877aee8f7 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 8a006243-4508-4a6c-97ae-a0ce807cee54 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_Krug18 | 4e00fb2f-75c1-4580-bd09-cb73c31af01f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 1acf3411-8f1a-4ee8-8a90-50013f260db3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Elise | e989a0cc-848a-4c45-b153-315877aee8f7 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 8a006243-4508-4a6c-97ae-a0ce807cee54 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 1c3f698b-ddeb-4552-af2c-2d8260874474 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 2-3 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=—@—.
- Contexto pré-ação: HP=96.0; nível=4; XP=4; ouro=21; juros agora=2; board_power=6.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 21 → 19; custo=2; Δ ouro=-2; juros antes/depois=2/1; Δ juros potencial=-1; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.009999999776482582; combate=0.0; colocação=0.0; retornada=-0.009999999776482582.
- Mudanças de unidade por identidade: adicionadas=["DA_18_LeBlanc"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=21; economic.gold_after=19; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=15; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=1; economic.potential_interest_delta=-1; economic.interest_income=1; economic.strategic_snapshot_before.gold=21; economic.strategic_snapshot_after.gold=19; economic.gold_after_step=19; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":0} | não registrado |
| antes | board | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Akali_AD | ef8c607c-ca68-44e4-ba2e-ae23d10a1e81 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | 89740fc1-ac0c-4a0b-9e85-1832d5c3acc4 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 095246b2-70a1-44ff-9f62-3752ad86693a | 1 | [] | — | não registrado |
| antes | shop | DA_18_LeBlanc | 9db562a0-c8a9-4291-8623-b7b6afbf2606 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | e98ea24f-414b-4ccd-a19a-d98965ccc21c | 1 | [] | — | não registrado |
| depois | board | DA_18_Rakan | 9614eae9-6f31-48db-a3be-9b4b2c5034c8 | 1 | ["TFT_Item_AdaptiveHelm","TFT_Item_Leviathan"] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Gromp18_AP | c05579e6-aa73-434f-8a91-c58d68a81ced | 1 | [] | {"column":0,"row":27} | não registrado |
| depois | bench | DA_18_LeBlanc | 9db562a0-c8a9-4291-8623-b7b6afbf2606 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | ef8c607c-ca68-44e4-ba2e-ae23d10a1e81 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | 89740fc1-ac0c-4a0b-9e85-1832d5c3acc4 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 095246b2-70a1-44ff-9f62-3752ad86693a | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | e98ea24f-414b-4ccd-a19a-d98965ccc21c | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.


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

- Decisões não detalhadas por limite/prioridade: **62**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
