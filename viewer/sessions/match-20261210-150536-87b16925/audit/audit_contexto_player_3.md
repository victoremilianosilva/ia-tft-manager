# Contexto de decisões — Jogador 3

- Decisões registradas: **112**.
- Ações: {"BUY":16,"BUY_XP":20,"CRAFT_AND_EQUIP":7,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":60,"MOVE_BOARD":1,"PASS":6}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 1-2 · step 3 · player_seq 3

- Identidade: engine_match_id=1; decision_sequence=3; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 2; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.019875317811965942; combate=0.0; colocação=0.0; retornada=0.019875317811965942.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=2; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=2; economic.gold_after_step=2; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | shop | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 1-2 · step 4 · player_seq 4

- Identidade: engine_match_id=1; decision_sequence=4; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=2; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 2 → 1; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=["DA_18_Ornn"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=2; economic.gold_after=1; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=2; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | shop | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BENCH · round 1-2 · step 5 · player_seq 5

- Identidade: engine_match_id=1; decision_sequence=5; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=0; ouro=1; juros agora=0; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 1; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.005503854248672724; combate=0.0; colocação=0.0; retornada=-0.005503854248672724.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=1; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | shop | DA_18_Yorick | c83ad0c5-f046-4834-8d0e-6dac3e49cdef | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | bdef75b2-081b-43df-9efb-fc0bc5ee2935 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 268b29b3-1068-470f-9fe2-e319d1874787 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | a2b0aea9-c490-401d-ac4e-d2165a3edb8b | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 1-3 · step 7 · player_seq 7

- Identidade: engine_match_id=1; decision_sequence=7; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=3; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0032151273917406797; combate=0.0; colocação=0.0; retornada=-0.0032151273917406797.
- Mudanças de unidade por identidade: adicionadas=["DA_Murkwolf18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 1-3 · step 8 · player_seq 8

- Identidade: engine_match_id=1; decision_sequence=8; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=1; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0032151273917406797; combate=0.0; colocação=0.0; retornada=-0.0032151273917406797.
- Mudanças de unidade por identidade: adicionadas=["DA_Karma18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| depois | bench | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BENCH · round 1-3 · step 9 · player_seq 9

- Identidade: engine_match_id=1; decision_sequence=9; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=2; ouro=0; juros agora=0; board_power=4.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 0 → 0; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0010772329987958074; combate=0.0; colocação=0.0; retornada=-0.0010772329987958074.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=0; economic.gold_after=0; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=1; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=0; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | bench | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | — | não registrado |
| antes | bench | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 5f61fad0-e2c4-4bef-add4-0eab1d93b4df | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 8a384047-bcc4-4d79-8896-30170e9313cd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Akali_AD | 477d3aa4-2130-4a0e-8254-2688ac860569 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BENCH · round 1-4 · step 11 · player_seq 11

- Identidade: engine_match_id=1; decision_sequence=11; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 3; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_NO_POWER_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.005893409717828035; combate=0.0; colocação=0.0; retornada=0.005893409717828035.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=3; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 1-4 · step 12 · player_seq 12

- Identidade: engine_match_id=1; decision_sequence=12; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=3; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 3 → 1; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=["DA_Gromp18_AP"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=3; economic.gold_after=1; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=3; economic.strategic_snapshot_after.gold=1; economic.gold_after_step=1; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 1-4 · step 13 · player_seq 13

- Identidade: engine_match_id=1; decision_sequence=13; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1.
- Contexto pré-ação: HP=100.0; nível=3; XP=4; ouro=1; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 1 → 0; custo=1; Δ ouro=-1; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=["DA_18_Sentry"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=1; economic.gold_after=0; economic.gold_delta=-1; economic.action_cost=1; economic.listed_cost=1; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=1; economic.strategic_snapshot_after.gold=0; economic.gold_after_step=0; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 5ead8548-7453-4fa1-856e-674995576a48 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | d15ca853-2585-49d0-9d7f-339dae104062 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BENCH · round 2-1 · step 17 · player_seq None

- Identidade: engine_match_id=—; decision_sequence=—; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=4; juros agora=0; board_power=8.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 4 → 4; custo=0; Δ ouro=0; juros antes/depois=0/0; Δ juros potencial=0; reason=DEPLOY_BOARD_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.001997069688513875; combate=0.0; colocação=0.0; retornada=-0.001997069688513875.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=4; economic.gold_after=4; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=0; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=4; economic.strategic_snapshot_after.gold=4; economic.gold_after_step=4; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | bench | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | 4274fbd9-759f-48e5-ae6b-c9e3ffed1bd1 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | c70251e8-af44-4466-808f-d49e9e5f57e9 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 584812e9-d314-4de0-97e2-604c5c69466c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 70d8224e-5996-4629-b4f6-761ef5f01525 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | f19f9e7f-f189-47fe-b571-be5065c6eb39 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 2-2 · step 19 · player_seq 19

- Identidade: engine_match_id=1; decision_sequence=19; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=10; juros agora=1; board_power=12.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 10 → 7; custo=3; Δ ouro=-3; juros antes/depois=1/0; Δ juros potencial=-1; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.009999999776482582; combate=0.0; colocação=0.0; retornada=-0.009999999776482582.
- Mudanças de unidade por identidade: adicionadas=["DA_18_Diana"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=10; economic.gold_after=7; economic.gold_delta=-3; economic.action_cost=3; economic.listed_cost=3; economic.gold_before_interest=5; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=0; economic.potential_interest_delta=-1; economic.interest_income=0; economic.strategic_snapshot_before.gold=10; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | bench | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 2-2 · step 20 · player_seq 20

- Identidade: engine_match_id=1; decision_sequence=20; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=7; juros agora=0; board_power=12.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 7 → 5; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=["DA_18_Yunara"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=7; economic.gold_after=5; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=5; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=7; economic.strategic_snapshot_after.gold=5; economic.gold_after_step=5; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | bench | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | bench | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | bench | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 2-2 · step 21 · player_seq 21

- Identidade: engine_match_id=1; decision_sequence=21; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=5; juros agora=0; board_power=12.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 5 → 3; custo=2; Δ ouro=-2; juros antes/depois=0/0; Δ juros potencial=0; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.0032151273917406797; combate=0.0; colocação=0.0; retornada=-0.0032151273917406797.
- Mudanças de unidade por identidade: adicionadas=["DA_Scuttlecrab18"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=5; economic.gold_after=3; economic.gold_delta=-2; economic.action_cost=2; economic.listed_cost=2; economic.gold_before_interest=5; economic.interest_if_resolved_before=0; economic.interest_if_resolved_after=0; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=5; economic.strategic_snapshot_after.gold=3; economic.gold_after_step=3; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | bench | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | bench | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | bench | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | bench | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| depois | bench | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 39cd170c-5fd5-4fa5-9466-e5595299dbe8 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | d4a08a20-c2e2-4448-b5c7-644dc7560c07 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY · round 2-3 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=native-candidate-set:v1:1:2:3:9:native:Devastador:0,21,1,29,25,50@1.
- Contexto pré-ação: HP=100.0; nível=4; XP=4; ouro=10; juros agora=1; board_power=12.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 10 → 7; custo=3; Δ ouro=-3; juros antes/depois=1/0; Δ juros potencial=-1; reason=PURCHASE_NO_IMMEDIATE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.013215127401053905; combate=0.0; colocação=0.0; retornada=-0.013215127401053905.
- Mudanças de unidade por identidade: adicionadas=["DA_18_Rammus"]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=10; economic.gold_after=7; economic.gold_delta=-3; economic.action_cost=3; economic.listed_cost=3; economic.gold_before_interest=4; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=0; economic.potential_interest_delta=-1; economic.interest_income=0; economic.strategic_snapshot_before.gold=10; economic.strategic_snapshot_after.gold=7; economic.gold_after_step=7; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| antes | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| antes | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":23} | não registrado |
| antes | bench | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| antes | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| antes | bench | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| antes | bench | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 29f10cb7-6575-47ca-b583-057992a08253 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sentry | 6ddacda7-dc9f-4801-98c7-76762cb6d255 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rakan | 99511886-d1a7-4910-b099-5072e5385c63 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | 475e5206-4f54-4bbb-9db9-99d1895f0887 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Sejuani | 41db1132-4e1c-48eb-8a9b-1b2c74cb22ce | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 36f58657-5835-4389-95e9-a7d26464c2aa | 1 | [] | {"column":0,"row":0} | não registrado |
| depois | board | DA_Karma18 | fd9018f2-7b88-4993-97ec-9bca7448b017 | 1 | [] | {"column":0,"row":21} | não registrado |
| depois | board | DA_Murkwolf18 | 405de1b8-45c1-4b7f-b044-f12b819507c3 | 1 | [] | {"column":0,"row":22} | não registrado |
| depois | board | DA_Gromp18_AP | ab6084b0-65df-4a70-8591-687b320d98b6 | 1 | [] | {"column":0,"row":23} | não registrado |
| depois | bench | DA_18_Diana | 8a68772c-3f02-4f2e-882b-4fa69fbb6750 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Ornn | 54a7d128-a897-4695-8240-9583c367fe28 | 1 | [] | — | não registrado |
| depois | bench | DA_18_Sentry | 1ae45649-74e3-49be-bdb6-0d9f38e396ab | 1 | [] | — | não registrado |
| depois | bench | DA_18_Yunara | 1ced81e2-6b0b-4414-85f0-a630c56c0fe0 | 1 | [] | — | não registrado |
| depois | bench | DA_Scuttlecrab18 | e5a28bd6-35ef-4cb0-801c-68c64d65b8eb | 1 | [] | — | não registrado |
| depois | bench | DA_18_Rammus | 29f10cb7-6575-47ca-b583-057992a08253 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sentry | 6ddacda7-dc9f-4801-98c7-76762cb6d255 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rakan | 99511886-d1a7-4910-b099-5072e5385c63 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | 475e5206-4f54-4bbb-9db9-99d1895f0887 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Sejuani | 41db1132-4e1c-48eb-8a9b-1b2c74cb22ce | 1 | [] | — | não registrado |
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

- Decisões não detalhadas por limite/prioridade: **98**.
- Unidades refletem somente snapshots antes/depois; reserva no banco não é força ativa.
- Dano é incluído apenas quando existe métrica/evento explícito vinculado à unidade.
- Relação com resultados posteriores é temporal/correlacional, não causalidade isolada.

[Conteúdo final limitado a 64 KiB; consulte os relatórios de origem para a evidência integral.]
