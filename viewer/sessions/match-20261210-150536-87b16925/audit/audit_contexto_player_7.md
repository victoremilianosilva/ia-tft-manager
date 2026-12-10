# Contexto de decisões — Jogador 7

- Decisões registradas: **115**.
- Ações: {"BUY":13,"BUY_XP":7,"CRAFT_AND_EQUIP":6,"EQUIP_FROM_INVENTORY":2,"MOVE_BENCH":63,"MOVE_BOARD":23,"PASS":1}.
- Limite de decisões detalhadas: **96**.

## Evidências por decisão

#### MOVE_BOARD · round 2-1 · step 15 · player_seq 15

- Identidade: engine_match_id=1; decision_sequence=15; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=0; ouro=11; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 11 → 11; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.021880092099308968; combate=0.0; colocação=0.0; retornada=0.021880092099308968.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=11; economic.gold_after=11; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=7; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=0; economic.strategic_snapshot_before.gold=11; economic.strategic_snapshot_after.gold=11; economic.gold_after_step=11; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":21} | não registrado |
| antes | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| antes | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | [] | {"column":0,"row":9} | não registrado |
| depois | shop | DA_18_Alistar | de82e676-8d8b-4437-958e-a8398a3cfade | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | bbdcb5fa-c233-4db9-b18c-1bb86ced433f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | 5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef | 1 | [] | — | não registrado |
| depois | shop | DA_Murkwolf18 | 42f4384d-5499-4441-aa3b-d37e50926071 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yorick | 242805ca-f275-4e04-a2f5-81e0b6680dd1 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY_XP · round 2-2 · step 19 · player_seq 19

- Identidade: engine_match_id=1; decision_sequence=19; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=2; ouro=18; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 18 → 14; custo=4; Δ ouro=-4; juros antes/depois=1/1; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=18; economic.gold_after=14; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=12; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=18; economic.strategic_snapshot_after.gold=14; economic.gold_after_step=14; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":9} | não registrado |
| antes | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":9} | não registrado |
| depois | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-2 · step 20 · player_seq 20

- Identidade: engine_match_id=1; decision_sequence=20; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=6; ouro=14; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 14 → 14; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.019716205075383186; combate=0.0; colocação=0.0; retornada=-0.019716205075383186.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=14; economic.gold_after=14; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=12; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=14; economic.strategic_snapshot_after.gold=14; economic.gold_after_step=14; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":9} | não registrado |
| antes | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":20} | não registrado |
| depois | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-2 · step 21 · player_seq 21

- Identidade: engine_match_id=1; decision_sequence=21; composition=—@—.
- Contexto pré-ação: HP=100.0; nível=4; XP=6; ouro=14; juros agora=1; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 14 → 14; custo=0; Δ ouro=0; juros antes/depois=1/1; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.01654006540775299; combate=0.0; colocação=0.0; retornada=0.01654006540775299.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=14; economic.gold_after=14; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=12; economic.interest_if_resolved_before=1; economic.interest_if_resolved_after=1; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=14; economic.strategic_snapshot_after.gold=14; economic.gold_after_step=14; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":20} | não registrado |
| antes | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| antes | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":13} | não registrado |
| depois | shop | DA_18_Akali_AD | 0d8b39fc-eb5c-4679-b615-50cdfdcf3eee | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 98558a52-389f-46fc-b370-6345603f4103 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 80050756-f952-4311-8412-ecfa6a59fe25 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Hecarim | 0cf5c315-d2f3-4854-a95b-07912b83ea81 | 1 | [] | — | não registrado |
| depois | shop | DA_Cinderling18 | 5db33b7c-1844-4f4f-8317-ac08f66d4c1e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-3 · step 23 · player_seq 23

- Identidade: engine_match_id=1; decision_sequence=23; composition=—@—.
- Contexto pré-ação: HP=94.0; nível=4; XP=8; ouro=20; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 20 → 20; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.004793598782271147; combate=0.0; colocação=0.0; retornada=0.004793598782271147.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=20; economic.gold_after=20; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=14; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=20; economic.strategic_snapshot_after.gold=20; economic.gold_after_step=20; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":13} | não registrado |
| antes | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":10} | não registrado |
| depois | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-3 · step 24 · player_seq 24

- Identidade: engine_match_id=1; decision_sequence=24; composition=—@—.
- Contexto pré-ação: HP=94.0; nível=4; XP=8; ouro=20; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 20 → 20; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.026942742988467216; combate=0.0; colocação=0.0; retornada=-0.026942742988467216.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=20; economic.gold_after=20; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=14; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=20; economic.strategic_snapshot_after.gold=20; economic.gold_after_step=20; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":10} | não registrado |
| antes | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY_XP · round 2-3 · step 25 · player_seq 25

- Identidade: engine_match_id=1; decision_sequence=25; composition=—@—.
- Contexto pré-ação: HP=94.0; nível=4; XP=8; ouro=20; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 20 → 16; custo=4; Δ ouro=-4; juros antes/depois=2/1; Δ juros potencial=-1; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=20; economic.gold_after=16; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=14; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=1; economic.potential_interest_delta=-1; economic.interest_income=1; economic.strategic_snapshot_before.gold=20; economic.strategic_snapshot_after.gold=16; economic.gold_after_step=16; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| antes | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":22} | não registrado |
| depois | shop | DA_18_Cassiopeia | 3ffefe44-52ff-4118-83fb-ae8237b6caa0 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | dd5b4353-d201-4266-9fbe-72df320eb4f5 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Varus | 3394d5fc-ee48-4a08-8669-05984c804b53 | 1 | [] | — | não registrado |
| depois | shop | DA_18_RekSai | 0547b747-1e37-49ba-a447-67c526a8cd50 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Alistar | 4367c039-e64e-4a3c-a49f-57cb2674a08f | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-4 · step 27 · player_seq 27

- Identidade: engine_match_id=1; decision_sequence=27; composition=—@—.
- Contexto pré-ação: HP=94.0; nível=5; XP=4; ouro=23; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 23 → 23; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.02756372280418873; combate=0.0; colocação=0.0; retornada=0.02756372280418873.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=23; economic.gold_after=23; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=17; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=23; economic.strategic_snapshot_after.gold=23; economic.gold_after_step=23; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":22} | não registrado |
| antes | shop | DA_KogMaw18_AD | 2c7e844d-925a-43bb-8be8-65a71d11f964 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 2acae3f1-fe55-41b3-9880-d7a2eed8edbb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 22c1a0b0-5d27-406a-b3e1-9e0272a18947 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 3280b28e-bd8f-494b-a78d-111744e2178b | 1 | [] | — | não registrado |
| antes | shop | DA_Sentinel18 | fb7c0635-9f86-4c1e-b354-37372f84d656 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":3} | não registrado |
| depois | shop | DA_KogMaw18_AD | 2c7e844d-925a-43bb-8be8-65a71d11f964 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 2acae3f1-fe55-41b3-9880-d7a2eed8edbb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 22c1a0b0-5d27-406a-b3e1-9e0272a18947 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 3280b28e-bd8f-494b-a78d-111744e2178b | 1 | [] | — | não registrado |
| depois | shop | DA_Sentinel18 | fb7c0635-9f86-4c1e-b354-37372f84d656 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-4 · step 28 · player_seq 28

- Identidade: engine_match_id=1; decision_sequence=28; composition=—@—.
- Contexto pré-ação: HP=94.0; nível=5; XP=4; ouro=23; juros agora=2; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 23 → 23; custo=0; Δ ouro=0; juros antes/depois=2/2; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.02180568315088749; combate=0.0; colocação=0.0; retornada=-0.02180568315088749.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=23; economic.gold_after=23; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=17; economic.interest_if_resolved_before=2; economic.interest_if_resolved_after=2; economic.potential_interest_delta=0; economic.interest_income=1; economic.strategic_snapshot_before.gold=23; economic.strategic_snapshot_after.gold=23; economic.gold_after_step=23; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":3} | não registrado |
| antes | shop | DA_KogMaw18_AD | 2c7e844d-925a-43bb-8be8-65a71d11f964 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 2acae3f1-fe55-41b3-9880-d7a2eed8edbb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 22c1a0b0-5d27-406a-b3e1-9e0272a18947 | 1 | [] | — | não registrado |
| antes | shop | DA_Scuttlecrab18 | 3280b28e-bd8f-494b-a78d-111744e2178b | 1 | [] | — | não registrado |
| antes | shop | DA_Sentinel18 | fb7c0635-9f86-4c1e-b354-37372f84d656 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":14} | não registrado |
| depois | shop | DA_KogMaw18_AD | 2c7e844d-925a-43bb-8be8-65a71d11f964 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 2acae3f1-fe55-41b3-9880-d7a2eed8edbb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 22c1a0b0-5d27-406a-b3e1-9e0272a18947 | 1 | [] | — | não registrado |
| depois | shop | DA_Scuttlecrab18 | 3280b28e-bd8f-494b-a78d-111744e2178b | 1 | [] | — | não registrado |
| depois | shop | DA_Sentinel18 | fb7c0635-9f86-4c1e-b354-37372f84d656 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-5 · step 30 · player_seq 30

- Identidade: engine_match_id=1; decision_sequence=30; composition=—@—.
- Contexto pré-ação: HP=94.0; nível=5; XP=6; ouro=30; juros agora=3; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 30 → 30; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.006126255262643099; combate=0.0; colocação=0.0; retornada=-0.006126255262643099.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=30; economic.gold_after=30; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=23; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=30; economic.strategic_snapshot_after.gold=30; economic.gold_after_step=30; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":14} | não registrado |
| antes | shop | DA_CrimsonRaptor18 | 599caeca-96ef-4308-b6cd-f65b005879e2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rengar | 1d709136-338f-4fef-90fc-b2aa1b83d879 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | bd48de5d-f06b-401c-83a0-2ca5ba1043a4 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 67afd567-2757-4206-bb7e-0e5af22093b3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | caf48a0a-39fe-4cd0-ac66-ff8dac91ed3e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":26} | não registrado |
| depois | shop | DA_CrimsonRaptor18 | 599caeca-96ef-4308-b6cd-f65b005879e2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rengar | 1d709136-338f-4fef-90fc-b2aa1b83d879 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | bd48de5d-f06b-401c-83a0-2ca5ba1043a4 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 67afd567-2757-4206-bb7e-0e5af22093b3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | caf48a0a-39fe-4cd0-ac66-ff8dac91ed3e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-5 · step 31 · player_seq 31

- Identidade: engine_match_id=1; decision_sequence=31; composition=—@—.
- Contexto pré-ação: HP=94.0; nível=5; XP=6; ouro=30; juros agora=3; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 30 → 30; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.002073629992082715; combate=0.0; colocação=0.0; retornada=0.002073629992082715.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=30; economic.gold_after=30; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=23; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=30; economic.strategic_snapshot_after.gold=30; economic.gold_after_step=30; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":26} | não registrado |
| antes | shop | DA_CrimsonRaptor18 | 599caeca-96ef-4308-b6cd-f65b005879e2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rengar | 1d709136-338f-4fef-90fc-b2aa1b83d879 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | bd48de5d-f06b-401c-83a0-2ca5ba1043a4 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 67afd567-2757-4206-bb7e-0e5af22093b3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | caf48a0a-39fe-4cd0-ac66-ff8dac91ed3e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":25} | não registrado |
| depois | shop | DA_CrimsonRaptor18 | 599caeca-96ef-4308-b6cd-f65b005879e2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rengar | 1d709136-338f-4fef-90fc-b2aa1b83d879 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | bd48de5d-f06b-401c-83a0-2ca5ba1043a4 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 67afd567-2757-4206-bb7e-0e5af22093b3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | caf48a0a-39fe-4cd0-ac66-ff8dac91ed3e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-5 · step 32 · player_seq 32

- Identidade: engine_match_id=1; decision_sequence=32; composition=—@—.
- Contexto pré-ação: HP=94.0; nível=5; XP=6; ouro=30; juros agora=3; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 30 → 30; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.007911639288067818; combate=0.0; colocação=0.0; retornada=0.007911639288067818.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=30; economic.gold_after=30; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=23; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=2; economic.strategic_snapshot_before.gold=30; economic.strategic_snapshot_after.gold=30; economic.gold_after_step=30; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":25} | não registrado |
| antes | shop | DA_CrimsonRaptor18 | 599caeca-96ef-4308-b6cd-f65b005879e2 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rengar | 1d709136-338f-4fef-90fc-b2aa1b83d879 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Veigar | bd48de5d-f06b-401c-83a0-2ca5ba1043a4 | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | 67afd567-2757-4206-bb7e-0e5af22093b3 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Xayah | caf48a0a-39fe-4cd0-ac66-ff8dac91ed3e | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":16} | não registrado |
| depois | shop | DA_CrimsonRaptor18 | 599caeca-96ef-4308-b6cd-f65b005879e2 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rengar | 1d709136-338f-4fef-90fc-b2aa1b83d879 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Veigar | bd48de5d-f06b-401c-83a0-2ca5ba1043a4 | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | 67afd567-2757-4206-bb7e-0e5af22093b3 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Xayah | caf48a0a-39fe-4cd0-ac66-ff8dac91ed3e | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-6 · step 34 · player_seq 34

- Identidade: engine_match_id=1; decision_sequence=34; composition=—@—.
- Contexto pré-ação: HP=89.0; nível=5; XP=8; ouro=38; juros agora=3; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 38 → 38; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.015755390748381615; combate=0.0; colocação=0.0; retornada=0.015755390748381615.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=38; economic.gold_after=38; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=30; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=3; economic.strategic_snapshot_before.gold=38; economic.strategic_snapshot_after.gold=38; economic.gold_after_step=38; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":16} | não registrado |
| antes | shop | DA_18_Rakan | a9f7f52e-6619-4669-9b8a-390b99fd73d8 | 1 | [] | — | não registrado |
| antes | shop | DA_KogMaw18_AD | 6c691ca5-c042-46de-8d64-493514f2d793 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | aea66e45-dc49-4efb-ba64-e7961a96e4b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | a146f2d5-4da5-4c0e-bb09-de3177c72417 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 19cba1be-95ae-4cf0-a600-0c5eb8d081b0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":5} | não registrado |
| depois | shop | DA_18_Rakan | a9f7f52e-6619-4669-9b8a-390b99fd73d8 | 1 | [] | — | não registrado |
| depois | shop | DA_KogMaw18_AD | 6c691ca5-c042-46de-8d64-493514f2d793 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | aea66e45-dc49-4efb-ba64-e7961a96e4b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | a146f2d5-4da5-4c0e-bb09-de3177c72417 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 19cba1be-95ae-4cf0-a600-0c5eb8d081b0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-6 · step 35 · player_seq 35

- Identidade: engine_match_id=1; decision_sequence=35; composition=—@—.
- Contexto pré-ação: HP=89.0; nível=5; XP=8; ouro=38; juros agora=3; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 38 → 38; custo=0; Δ ouro=0; juros antes/depois=3/3; Δ juros potencial=0; reason=REPOSITION_NO_SCORE_GAIN.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=-0.02726886048913002; combate=0.0; colocação=0.0; retornada=-0.02726886048913002.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=38; economic.gold_after=38; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=30; economic.interest_if_resolved_before=3; economic.interest_if_resolved_after=3; economic.potential_interest_delta=0; economic.interest_income=3; economic.strategic_snapshot_before.gold=38; economic.strategic_snapshot_after.gold=38; economic.gold_after_step=38; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":5} | não registrado |
| antes | shop | DA_18_Rakan | a9f7f52e-6619-4669-9b8a-390b99fd73d8 | 1 | [] | — | não registrado |
| antes | shop | DA_KogMaw18_AD | 6c691ca5-c042-46de-8d64-493514f2d793 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Teemo | aea66e45-dc49-4efb-ba64-e7961a96e4b7 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Shen | a146f2d5-4da5-4c0e-bb09-de3177c72417 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Kobuko | 19cba1be-95ae-4cf0-a600-0c5eb8d081b0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":27} | não registrado |
| depois | shop | DA_18_Rakan | a9f7f52e-6619-4669-9b8a-390b99fd73d8 | 1 | [] | — | não registrado |
| depois | shop | DA_KogMaw18_AD | 6c691ca5-c042-46de-8d64-493514f2d793 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Teemo | aea66e45-dc49-4efb-ba64-e7961a96e4b7 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Shen | a146f2d5-4da5-4c0e-bb09-de3177c72417 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Kobuko | 19cba1be-95ae-4cf0-a600-0c5eb8d081b0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### MOVE_BOARD · round 2-7 · step 37 · player_seq 37

- Identidade: engine_match_id=1; decision_sequence=37; composition=—@—.
- Contexto pré-ação: HP=89.0; nível=5; XP=10; ouro=47; juros agora=4; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 47 → 47; custo=0; Δ ouro=0; juros antes/depois=4/4; Δ juros potencial=0; reason=REPOSITION_IMPROVED.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0041582705453038216; combate=0.0; colocação=0.0; retornada=0.0041582705453038216.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=47; economic.gold_after=47; economic.gold_delta=0; economic.action_cost=0; economic.listed_cost=0; economic.gold_before_interest=39; economic.interest_if_resolved_before=4; economic.interest_if_resolved_after=4; economic.potential_interest_delta=0; economic.interest_income=3; economic.strategic_snapshot_before.gold=47; economic.strategic_snapshot_after.gold=47; economic.gold_after_step=47; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":27} | não registrado |
| antes | shop | DA_Murkwolf18 | ac02c0c4-a10d-497d-b6c1-d458ad7ae58c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 584991bb-37b3-4ac1-8e29-14e0d74c5e78 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 536c157d-bb9f-4be0-9847-040530c052fd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Warwick | 1e0a3ead-540d-4169-a1fc-3e79592564a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_Murkwolf18 | ac02c0c4-a10d-497d-b6c1-d458ad7ae58c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 584991bb-37b3-4ac1-8e29-14e0d74c5e78 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 536c157d-bb9f-4be0-9847-040530c052fd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Warwick | 1e0a3ead-540d-4169-a1fc-3e79592564a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY_XP · round 2-7 · step 38 · player_seq 38

- Identidade: engine_match_id=1; decision_sequence=38; composition=—@—.
- Contexto pré-ação: HP=89.0; nível=5; XP=10; ouro=47; juros agora=4; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 47 → 43; custo=4; Δ ouro=-4; juros antes/depois=4/4; Δ juros potencial=0; reason=XP_NO_LEVEL_UP.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=47; economic.gold_after=43; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=39; economic.interest_if_resolved_before=4; economic.interest_if_resolved_after=4; economic.potential_interest_delta=0; economic.interest_income=3; economic.strategic_snapshot_before.gold=47; economic.strategic_snapshot_after.gold=43; economic.gold_after_step=43; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_Murkwolf18 | ac02c0c4-a10d-497d-b6c1-d458ad7ae58c | 1 | [] | — | não registrado |
| antes | shop | DA_18_Leona | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | — | não registrado |
| antes | shop | DA_18_Rammus | 584991bb-37b3-4ac1-8e29-14e0d74c5e78 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Ornn | 536c157d-bb9f-4be0-9847-040530c052fd | 1 | [] | — | não registrado |
| antes | shop | DA_18_Warwick | 1e0a3ead-540d-4169-a1fc-3e79592564a0 | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff"] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_Murkwolf18 | ac02c0c4-a10d-497d-b6c1-d458ad7ae58c | 1 | [] | — | não registrado |
| depois | shop | DA_18_Leona | 27d39010-0eed-4f1d-9d04-2f542a31415f | 1 | [] | — | não registrado |
| depois | shop | DA_18_Rammus | 584991bb-37b3-4ac1-8e29-14e0d74c5e78 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Ornn | 536c157d-bb9f-4be0-9847-040530c052fd | 1 | [] | — | não registrado |
| depois | shop | DA_18_Warwick | 1e0a3ead-540d-4169-a1fc-3e79592564a0 | 1 | [] | — | não registrado |
- Dano por unidade: não encontrado/correlacionado nesta decisão; attack_damage de catálogo não é dano efetivamente causado.

#### BUY_XP · round 3-1 · step 41 · player_seq 41

- Identidade: engine_match_id=1; decision_sequence=41; composition=—@—.
- Contexto pré-ação: HP=89.0; nível=5; XP=16; ouro=52; juros agora=5; board_power=2.0.
- Estratégia: UNKNOWN; motivo=—; direção/foco=—/—.
- Economia realizada: ouro 52 → 48; custo=4; Δ ouro=-4; juros antes/depois=5/4; Δ juros potencial=-1; reason=XP_LEVEL_UP.
- PPO × Evaluator: baseline=—; contextual=—; ações baseline/contextual=—/—. Recomendação é diagnóstico independente, não alvo do PPO.
- Rewards: ação=0.0; combate=0.0; colocação=0.0; retornada=0.0.
- Mudanças de unidade por identidade: adicionadas=[]; removidas=[].
- Itens: operação=—; selecionado=—; alvo=—; fit=—; força estimada=—; reward atribuição=—.
- Campos de custo/oportunidade: economic.gold_before=52; economic.gold_after=48; economic.gold_delta=-4; economic.action_cost=4; economic.listed_cost=4; economic.gold_before_interest=43; economic.interest_if_resolved_before=5; economic.interest_if_resolved_after=4; economic.potential_interest_delta=-1; economic.interest_income=4; economic.strategic_snapshot_before.gold=52; economic.strategic_snapshot_after.gold=48; economic.gold_after_step=48; economic.cost_source=native_action_transition.

| Estado | Local | Unidade | UUID | ★ | Itens | Posição | Dano/contribuição explícita |
|---|---|---|---|---:|---|---|---|
| antes | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff","TFT_Item_ArchangelsStaff"] | {"column":0,"row":23} | não registrado |
| antes | shop | DA_18_Ornn | c114a849-aa3b-4b7f-bc26-b5b699914f0b | 1 | [] | — | não registrado |
| antes | shop | DA_18_Camille | 033a84d9-70f6-46a8-a6eb-a2f03be70400 | 1 | [] | — | não registrado |
| antes | shop | DA_18_Caitlyn | ad1693cd-1ab5-43a9-8164-25929b8bd68e | 1 | [] | — | não registrado |
| antes | shop | DA_Karma18 | dbe9f465-e302-46d0-9bd4-93969fde6ecb | 1 | [] | — | não registrado |
| antes | shop | DA_18_Yunara | 5d00c8ab-55fb-42ec-b8ec-75011c7722fc | 1 | [] | — | não registrado |
| depois | board | DA_18_Akali_AD | 66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 | 1 | ["TFT_Item_Quicksilver","TFT_Item_RedBuff","TFT_Item_ArchangelsStaff"] | {"column":0,"row":23} | não registrado |
| depois | shop | DA_18_Ornn | c114a849-aa3b-4b7f-bc26-b5b699914f0b | 1 | [] | — | não registrado |
| depois | shop | DA_18_Camille | 033a84d9-70f6-46a8-a6eb-a2f03be70400 | 1 | [] | — | não registrado |
| depois | shop | DA_18_Caitlyn | ad1693cd-1ab5-43a9-8164-25929b8bd68e | 1 | [] | — | não registrado |
| depois | shop | DA_Karma18 | dbe9f465-e302-46d0-9bd4-93969fde6ecb | 1 | [] | — | não registrado |
| depois | shop | DA_18_Yunara | 5d00c8ab-55fb-42ec-b8ec-75011c7722fc | 1 | [] | — | não registrado |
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
