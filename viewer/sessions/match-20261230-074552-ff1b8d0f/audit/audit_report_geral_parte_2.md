## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 48 | 37 | 18 | 2 | 0 | 0 | 0 | 0 | 179 | 32.0 |
- Jogador 1 — gasto por ação: BUY: 37g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 1 — gasto por estágio: stage 1: 5g, stage 2: 11g, stage 3: 9g, stage 4: 12g
| Jogador 2 | 86 | 56 | 33 | 1 | 0 | 0 | 0 | 0 | 355 | 34.0 |
- Jogador 2 — gasto por ação: BUY: 56g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 2 — gasto por estágio: stage 1: 5g, stage 2: 16g, stage 3: 0g, stage 4: 13g, stage 5: 7g, stage 6: 12g, stage 7: 3g
| Jogador 3 | 53 | 52 | 28 | 2 | 0 | 0 | 0 | 0 | 188 | 24.0 |
- Jogador 3 — gasto por ação: BUY: 52g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 3 — gasto por estágio: stage 1: 5g, stage 2: 23g, stage 3: 5g, stage 4: 19g, stage 5: 0g
| Jogador 4 | 53 | 54 | 29 | 3 | 0 | 0 | 0 | 0 | 191 | 26.0 |
- Jogador 4 — gasto por ação: BUY: 54g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 5g, stage 2: 17g, stage 3: 14g, stage 4: 18g, stage 5: 0g
| Jogador 5 | 42 | 26 | 5 | 1 | 0 | 0 | 0 | 0 | 143 | 30.0 |
- Jogador 5 — gasto por ação: BUY: 26g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 5 — gasto por estágio: stage 1: 6g, stage 2: 9g, stage 3: 4g, stage 4: 7g
| Jogador 6 | 92 | 62 | 29 | 0 | 0 | 0 | 0 | 0 | 416 | 38.0 |
- Jogador 6 — gasto por ação: BUY: 62g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 6 — gasto por estágio: stage 1: 6g, stage 2: 10g, stage 3: 0g, stage 4: 15g, stage 5: 3g, stage 6: 17g, stage 7: 11g
| Jogador 7 | 92 | 55 | 33 | 3 | 0 | 0 | 0 | 0 | 359 | 34.0 |
- Jogador 7 — gasto por ação: BUY: 55g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 7 — gasto por estágio: stage 1: 4g, stage 2: 19g, stage 3: 2g, stage 4: 18g, stage 5: 3g, stage 6: 9g, stage 7: 0g
| Jogador 8 | 59 | 63 | 38 | 4 | 0 | 0 | 0 | 0 | 223 | 30.0 |
- Jogador 8 — gasto por ação: BUY: 63g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 8 — gasto por estágio: stage 1: 3g, stage 2: 20g, stage 3: 11g, stage 4: 23g, stage 5: 6g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 0 | 0 |
| Jogador 2 | 0 | 5 |
- Jogador 2 · 6-4 · step 109: PASS com 322g, HP 33, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-4 · step 110: PASS com 322g, HP 33, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-4 · step 111: PASS com 322g, HP 33, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-5 · step 113: PASS com 332g, HP 33, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-5 · step 114: PASS com 332g, HP 33, nível 6/8 (UNKNOWN).
| Jogador 3 | 0 | 0 |
| Jogador 4 | 0 | 0 |
| Jogador 5 | 0 | 0 |
| Jogador 6 | 0 | 0 |
| Jogador 7 | 0 | 12 |
- Jogador 7 · 6-2 · step 101: PASS com 275g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-2 · step 102: PASS com 275g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-2 · step 103: PASS com 275g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-3 · step 105: PASS com 287g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-3 · step 106: PASS com 287g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-3 · step 107: PASS com 287g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-4 · step 109: PASS com 299g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-4 · step 110: PASS com 299g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-4 · step 111: PASS com 299g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-5 · step 113: PASS com 310g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 6-5 · step 114: PASS com 310g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 7 · 7-2 · step 129: PASS com 346g, HP 9, nível 7/8 (UNKNOWN).
| Jogador 8 | 0 | 0 |

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 48 | 14 | 9 | 25 | 0.0083 | -0.3201 | 0.0022 | 0.3308 | 0.0060 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0075 (16 ações), CRAFT_AND_EQUIP: Δ 0.0000 (1 ações), EQUIP_FROM_INVENTORY: Δ 0.0333 (1 ações), MOVE_BENCH: Δ 0.0242 (20 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0000 (9 ações)
| Jogador 2 | 86 | 21 | 19 | 46 | 0.0071 | -0.2287 | 0.0018 | 0.3573 | 0.0053 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ -0.0057 (21 ações), CRAFT_AND_EQUIP: Δ 0.0587 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0124 (35 ações), PASS: Δ -0.0137 (8 ações), SELL: Δ 0.0000 (13 ações)
| Jogador 3 | 53 | 16 | 19 | 18 | -0.0010 | -0.1467 | -0.0062 | 0.1410 | 0.0052 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0314 (21 ações), MOVE_BENCH: Δ 0.0162 (19 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0250 (12 ações)
| Jogador 4 | 53 | 11 | 11 | 31 | 0.0049 | -0.0525 | -0.0008 | 0.2318 | 0.0056 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0162 (23 ações), CRAFT_AND_EQUIP: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.0356 (16 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0050 (12 ações)
| Jogador 5 | 42 | 14 | 17 | 11 | -0.0027 | -0.3455 | -0.0198 | 0.3380 | 0.0171 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0164 (11 ações), MOVE_BENCH: Δ 0.0002 (27 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0200 (3 ações)
| Jogador 6 | 92 | 24 | 19 | 49 | 0.0063 | -0.3650 | 0.0059 | 0.4453 | 0.0004 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0029 (21 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ -0.0069 (11 ações), MOVE_BENCH: Δ 0.0174 (41 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0000 (11 ações)
| Jogador 7 | 92 | 23 | 18 | 51 | 0.0033 | -0.1077 | 0.0010 | 0.1102 | 0.0023 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0136 (22 ações), CRAFT_AND_EQUIP: Δ 0.0000 (4 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0081 (37 ações), PASS: Δ 0.0000 (13 ações), SELL: Δ 0.0214 (14 ações)
| Jogador 8 | 59 | 13 | 11 | 35 | -0.0027 | 0.0128 | -0.0072 | 0.2860 | 0.0045 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0077 (23 ações), MOVE_BENCH: Δ 0.0010 (20 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0000 (15 ações)
- Jogador 1 — rounds avaliados: 24; correlação estrutural/combate: -0.015; posicional/combate: 0.243.
- Jogador 1 — combate positive: score estrutural prévio -0.307
  score posicional prévio 0.335
- Jogador 1 — combate negative: score estrutural prévio -0.305
  score posicional prévio 0.303
- Jogador 2 — rounds avaliados: 40; correlação estrutural/combate: -0.186; posicional/combate: -0.034.
- Jogador 2 — combate positive: score estrutural prévio -0.306
  score posicional prévio 0.359
- Jogador 2 — combate negative: score estrutural prévio -0.181
  score posicional prévio 0.367
- Jogador 3 — rounds avaliados: 27; correlação estrutural/combate: 0.263; posicional/combate: 0.020.
- Jogador 3 — combate positive: score estrutural prévio -0.134
  score posicional prévio 0.130
- Jogador 3 — combate negative: score estrutural prévio -0.207
  score posicional prévio 0.131
- Jogador 4 — rounds avaliados: 27; correlação estrutural/combate: -0.539; posicional/combate: -0.154.
- Jogador 4 — combate positive: score estrutural prévio -0.230
  score posicional prévio 0.242
- Jogador 4 — combate negative: score estrutural prévio 0.094
  score posicional prévio 0.255
- Jogador 5 — rounds avaliados: 21; correlação estrutural/combate: -0.028; posicional/combate: -0.360.
- Jogador 5 — combate positive: score estrutural prévio -0.552
  score posicional prévio 0.327
- Jogador 5 — combate negative: score estrutural prévio -0.359
  score posicional prévio 0.379
- Jogador 6 — rounds avaliados: 42; correlação estrutural/combate: -0.232; posicional/combate: 0.580.
- Jogador 6 — combate positive: score estrutural prévio -0.435
  score posicional prévio 0.528
- Jogador 6 — combate negative: score estrutural prévio -0.112
  score posicional prévio 0.339
- Jogador 7 — rounds avaliados: 42; correlação estrutural/combate: 0.165; posicional/combate: -0.200.
- Jogador 7 — combate positive: score estrutural prévio -0.086
  score posicional prévio 0.100
- Jogador 7 — combate negative: score estrutural prévio -0.148
  score posicional prévio 0.136
- Jogador 8 — rounds avaliados: 30; correlação estrutural/combate: -0.239; posicional/combate: -0.041.
- Jogador 8 — combate positive: score estrutural prévio -0.050
  score posicional prévio 0.287
- Jogador 8 — combate negative: score estrutural prévio 0.118
  score posicional prévio 0.297

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 71 | OK (71) | 1 | 0 | 0 | 9 | 1 | 1 |
- Jogador 1 — IDs equipados observados: TFT_Item_Bloodthirster; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 1 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 125 | OK (125) | 7 | 1 | 1 | 0 | 8 | 1 |
- Jogador 2 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_BrambleVest, TFT_Item_GargoyleStoneplate, TFT_Item_JeweledGauntlet, TFT_Item_LastWhisper, TFT_Item_Leviathan; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 3 | 79 | OK (79) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 3 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 3 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 4 | 79 | OK (79) | 0 | 1 | 0 | 12 | 1 | 0 |
- Jogador 4 — IDs equipados observados: TFT_Item_Bloodthirster; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 1 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 62 | OK (62) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 5 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
- Jogador 5 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 6 | 133 | OK (133) | 5 | 4 | 0 | 0 | 9 | 3 |
- Jogador 6 — IDs equipados observados: DA_18_EmblemRapidfire, DA_18_EmblemSpellweaver, TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_Deathblade, TFT_Item_JeweledGauntlet, TFT_Item_RedBuff, TFT_Item_SpectralGauntlet; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 7 | 134 | OK (134) | 5 | 1 | 0 | 6 | 6 | 1 |
- Jogador 7 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_BrambleVest, TFT_Item_GargoyleStoneplate, TFT_Item_Leviathan, TFT_Item_SpectralGauntlet, TFT_Item_StatikkShiv; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 4 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 88 | OK (88) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 8 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 8 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.098 | 0.000 |
| Jogador 1 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.010 | 0.000 |
| Jogador 1 | 1-3 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 3 | 3 | 3 → 3 | -0.037 | 0.000 |
| Jogador 1 | 1-4 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 1 | 11% → 11% | 3 → 6 | 1 | 3 → 4 | -0.228 | 0.000 |
| Jogador 1 | 2-1 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 11% → 14% | 6 → 12 | 0 | 4 → 4 | 0.080 | 0.793 |
| Jogador 1 | 2-2 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 14% → 14% | 12 → 14 | 3 | 4 → 4 | -0.018 | -0.791 |
| Jogador 1 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 14 → 21 | 0 | 4 → 4 | 0.112 | -0.860 |
| Jogador 1 | 2-4 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 14% → 14% | 21 → 25 | 3 | 4 → 4 | 0.002 | 0.000 |
| Jogador 1 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 25 → 33 | 0 | 4 → 5 | -0.116 | -0.860 |
| Jogador 1 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 1 → 2 | 14% → 18% | 33 → 39 | 3 | 5 → 5 | 0.025 | -0.810 |
| Jogador 1 | 2-7 | 3 | 4.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 39 → 46 | 2 | 5 → 5 | 0.024 | 0.000 |
| Jogador 1 | 3-1 | 3 | 0.000 | 6.000 | 0 → 0 | 2 → 2 | 18% → 18% | 46 → 54 | 3 | 5 → 5 | -0.013 | -0.861 |
| Jogador 1 | 3-2 | 3 | -4.000 | 2.000 | 0 → 0 | 2 → 2 | 18% → 18% | 54 → 68 | 0 | 5 → 5 | 0.091 | -0.908 |
| Jogador 1 | 3-3 | 3 | 0.000 | -10.000 | 0 → 0 | 2 → 1 | 18% → 18% | 68 → 86 | 0 | 5 → 5 | 0.000 | -0.958 |
| Jogador 1 | 3-4 | 3 | 4.000 | -10.000 | 0 → 0 | 1 → 1 | 18% → 18% | 86 → 102 | 0 | 5 → 5 | 0.028 | 0.000 |
| Jogador 1 | 3-5 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 0 | 18% → 18% | 102 → 114 | 2 | 5 → 5 | 0.000 | -0.878 |
| Jogador 1 | 3-6 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 114 → 127 | 0 | 5 → 5 | 0.000 | 0.954 |
| Jogador 1 | 3-7 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 127 → 133 | 4 | 5 → 5 | -0.008 | 0.000 |
| Jogador 1 | 4-1 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 133 → 146 | 0 | 5 → 6 | 0.011 | -0.955 |
| Jogador 1 | 4-2 | 3 | 6.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 146 → 152 | 5 | 6 → 6 | -0.004 | -0.875 |
| Jogador 1 | 4-3 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 21% → 21% | 152 → 158 | 5 | 6 → 6 | 0.000 | 0.950 |
| Jogador 1 | 4-4 | 3 | -4.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 158 → 166 | 2 | 6 → 6 | -0.140 | 0.000 |
| Jogador 1 | 4-5 | 3 | 6.000 | -10.000 | 0 → 0 | 0 → 0 | 21% → 21% | 166 → 178 | 0 | 6 → 6 | 0.039 | -0.875 |
| Jogador 1 | 4-6 | 3 | -30.000 | -12.000 | 0 → 0 | 0 → 0 | 21% → 0% | 178 → 179 | 0 | 6 → 6 | 0.043 | -0.875 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 14, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 15 ações e piorou em 13.
- Jogador 1 — estado final: ouro 179, nível 6, vida 1.0, colocação 7.
| Jogador 2 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.234 | 0.000 |
| Jogador 2 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.311 | 0.000 |
| Jogador 2 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.014 | 0.000 |
| Jogador 2 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | -0.180 | 0.000 |
| Jogador 2 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 9 | 3 | 4 → 4 | 0.158 | 0.862 |
| Jogador 2 | 2-2 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 9 → 14 | 2 | 4 → 4 | -0.145 | 0.837 |
| Jogador 2 | 2-3 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 14 → 19 | 3 | 4 → 4 | 0.003 | 0.912 |
| Jogador 2 | 2-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 24 | 2 | 4 → 4 | -0.000 | 0.000 |
| Jogador 2 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 33 | 0 | 4 → 5 | 0.148 | 0.879 |
| Jogador 2 | 2-6 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 33 → 41 | 3 | 5 → 5 | 0.003 | 0.901 |
| Jogador 2 | 2-7 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 41 → 48 | 3 | 5 → 5 | -0.130 | 0.000 |
| Jogador 2 | 3-1 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 48 → 57 | 0 | 5 → 5 | 0.002 | -0.862 |
| Jogador 2 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 57 → 68 | 0 | 5 → 5 | 0.127 | 0.921 |
| Jogador 2 | 3-3 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 68 → 82 | 0 | 5 → 5 | 0.010 | 0.983 |
| Jogador 2 | 3-4 | 3 | 2.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 82 → 94 | 0 | 5 → 5 | 0.003 | 0.000 |
| Jogador 2 | 3-5 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 94 → 108 | 0 | 5 → 5 | -0.128 | 0.937 |
| Jogador 2 | 3-6 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 108 → 123 | 0 | 5 → 5 | 0.016 | 0.937 |
| Jogador 2 | 3-7 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 123 → 137 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 2 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 137 → 150 | 0 | 5 → 6 | 0.000 | 0.978 |
| Jogador 2 | 4-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 150 → 161 | 3 | 6 → 6 | -0.039 | 0.978 |
| Jogador 2 | 4-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 161 → 168 | 3 | 6 → 6 | -0.007 | -0.875 |
| Jogador 2 | 4-4 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 168 → 176 | 2 | 6 → 6 | 0.123 | 0.000 |
| Jogador 2 | 4-5 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 176 → 184 | 3 | 6 → 6 | 0.010 | 0.933 |
| Jogador 2 | 4-6 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 184 → 194 | 2 | 6 → 6 | -0.130 | 0.978 |
| Jogador 2 | 4-7 | 2 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 194 → 207 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 5-1 | 3 | 2.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 207 → 222 | 0 | 6 → 6 | -0.003 | 1.002 |
| Jogador 2 | 5-2 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 222 → 236 | 0 | 6 → 6 | 0.007 | 0.985 |
| Jogador 2 | 5-3 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 236 → 249 | 0 | 6 → 6 | 0.000 | -0.967 |
| Jogador 2 | 5-4 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 249 → 255 | 4 | 6 → 6 | 0.196 | 0.000 |
| Jogador 2 | 5-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 255 → 269 | 0 | 6 → 6 | 0.037 | -0.967 |
| Jogador 2 | 5-6 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 269 → 277 | 3 | 6 → 6 | -0.077 | 0.728 |
| Jogador 2 | 5-7 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 277 → 290 | 0 | 6 → 6 | 0.100 | 0.000 |
| Jogador 2 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 290 → 302 | 0 | 6 → 6 | 0.027 | 0.768 |
| Jogador 2 | 6-2 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 302 → 309 | 3 | 6 → 6 | 0.000 | -0.738 |
| Jogador 2 | 6-3 | 4 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 309 → 322 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 6-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 322 → 332 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 6-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 332 → 343 | 0 | 6 → 7 | -0.029 | -0.983 |
| Jogador 2 | 6-6 | 4 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 25% | 343 → 351 | 3 | 7 → 7 | -0.075 | 0.739 |
| Jogador 2 | 6-7 | 4 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 25% → 25% | 351 → 358 | 3 | 7 → 7 | 0.058 | 0.000 |
| Jogador 2 | 7-1 | 3 | -34.000 | -8.000 | 0 → 0 | 0 → 0 | 25% → 0% | 358 → 355 | 3 | 7 → 7 | -0.153 | -1.000 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 21; mudanças de composição: 0; posicionamento melhorou em 25 ações e piorou em 24.
- Jogador 2 — estado final: ouro 355, nível 7, vida 16.0, colocação 3.
| Jogador 3 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 3 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.018 | 0.000 |
| Jogador 3 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.004 | 0.000 |
| Jogador 3 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | -0.145 | 0.000 |
| Jogador 3 | 2-1 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 7 | 4 | 4 → 4 | -0.025 | -0.860 |
| Jogador 3 | 2-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 7 → 10 | 3 | 4 → 4 | 0.137 | 0.862 |
| Jogador 3 | 2-3 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 12 | 5 | 4 → 4 | -0.020 | 0.821 |
| Jogador 3 | 2-4 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 15 | 3 | 4 → 4 | 0.014 | 0.000 |
| Jogador 3 | 2-5 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 15 → 18 | 3 | 4 → 5 | -0.026 | -0.810 |
| Jogador 3 | 2-6 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 18 → 23 | 2 | 5 → 5 | -0.015 | -0.845 |
| Jogador 3 | 2-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 1 | 18% → 18% | 23 → 28 | 3 | 5 → 5 | -0.027 | 0.000 |
| Jogador 3 | 3-1 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 28 → 33 | 3 | 5 → 5 | 0.014 | 0.937 |
| Jogador 3 | 3-2 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 33 → 43 | 0 | 5 → 5 | -0.004 | 0.967 |
| Jogador 3 | 3-3 | 3 | 2.000 | -6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 43 → 54 | 0 | 5 → 5 | -0.003 | -0.846 |
| Jogador 3 | 3-4 | 3 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 54 → 62 | 2 | 5 → 5 | 0.005 | 0.000 |
| Jogador 3 | 3-5 | 3 | -2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 62 → 75 | 0 | 5 → 5 | -0.023 | 0.937 |
| Jogador 3 | 3-6 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 75 → 89 | 0 | 5 → 5 | 0.020 | -0.894 |
| Jogador 3 | 3-7 | 3 | 0.000 | -10.000 | 0 → 0 | 1 → 1 | 18% → 18% | 89 → 104 | 0 | 5 → 5 | 0.020 | 0.000 |
| Jogador 3 | 4-1 | 3 | 0.000 | -12.000 | 0 → 0 | 1 → 1 | 18% → 18% | 104 → 121 | 0 | 5 → 6 | -0.011 | -0.921 |
| Jogador 3 | 4-2 | 3 | 6.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 21% | 121 → 128 | 4 | 6 → 6 | -0.020 | 0.961 |
| Jogador 3 | 4-3 | 3 | 0.000 | 14.000 | 0 → 0 | 1 → 1 | 21% → 21% | 128 → 133 | 7 | 6 → 6 | 0.000 | 0.987 |
| Jogador 3 | 4-4 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 21% → 21% | 133 → 139 | 5 | 6 → 6 | -0.040 | 0.000 |
| Jogador 3 | 4-5 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 139 → 146 | 3 | 6 → 6 | 0.001 | -0.905 |
| Jogador 3 | 4-6 | 3 | -2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 146 → 159 | 0 | 6 → 6 | 0.024 | -0.921 |
| Jogador 3 | 4-7 | 2 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 159 → 172 | 0 | 6 → 6 | 0.030 | 0.000 |
| Jogador 3 | 5-1 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 172 → 185 | 0 | 6 → 6 | -0.017 | -0.950 |
| Jogador 3 | 5-2 | 3 | -24.000 | -32.000 | 0 → 0 | 1 → 0 | 21% → 0% | 185 → 188 | 0 | 6 → 6 | 0.036 | -0.933 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 20, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 20 ações e piorou em 23.
- Jogador 3 — estado final: ouro 188, nível 6, vida 11.0, colocação 6.
| Jogador 4 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.124 | 0.000 |
| Jogador 4 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.041 | 0.000 |
| Jogador 4 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | -0.153 | 0.000 |
| Jogador 4 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | 0.005 | 0.000 |
| Jogador 4 | 2-1 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 10 | 1 | 4 → 4 | 0.156 | -0.754 |
| Jogador 4 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 11 | 5 | 4 → 4 | -0.040 | -0.824 |
| Jogador 4 | 2-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 11 → 16 | 2 | 4 → 4 | -0.120 | 0.837 |
| Jogador 4 | 2-4 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 16 → 19 | 3 | 4 → 4 | -0.050 | 0.000 |
| Jogador 4 | 2-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 28 | 0 | 4 → 5 | 0.035 | 0.862 |
| Jogador 4 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 28 → 34 | 3 | 5 → 5 | 0.092 | 0.862 |
| Jogador 4 | 2-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 34 → 40 | 3 | 5 → 5 | 0.118 | 0.000 |
| Jogador 4 | 3-1 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 40 → 43 | 5 | 5 → 5 | 0.000 | -0.878 |
| Jogador 4 | 3-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 43 → 50 | 3 | 5 → 5 | 0.000 | 0.954 |
| Jogador 4 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 50 → 60 | 2 | 5 → 5 | 0.000 | -0.925 |
| Jogador 4 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 60 → 70 | 2 | 5 → 5 | 0.000 | 0.000 |
| Jogador 4 | 3-5 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 70 → 85 | 0 | 5 → 5 | 0.000 | 0.937 |
| Jogador 4 | 3-6 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 85 → 97 | 0 | 5 → 5 | 0.000 | -0.925 |
| Jogador 4 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 97 → 107 | 2 | 5 → 5 | 0.000 | 0.000 |
| Jogador 4 | 4-1 | 3 | 0.000 | -10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 107 → 123 | 0 | 5 → 6 | 0.005 | -0.875 |
| Jogador 4 | 4-2 | 3 | 4.000 | 6.000 | 0 → 0 | 0 → 1 | 18% → 21% | 123 → 129 | 5 | 6 → 6 | 0.024 | -0.905 |
| Jogador 4 | 4-3 | 3 | 0.000 | 12.000 | 0 → 0 | 1 → 1 | 21% → 21% | 129 → 134 | 6 | 6 → 6 | 0.000 | -0.892 |
| Jogador 4 | 4-4 | 3 | 2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 134 → 141 | 4 | 6 → 6 | -0.074 | 0.000 |
| Jogador 4 | 4-5 | 3 | 6.000 | 0.000 | 0 → 1 | 1 → 1 | 21% → 21% | 141 → 149 | 3 | 6 → 6 | -0.163 | 0.961 |
| Jogador 4 | 4-6 | 3 | -2.000 | 0.000 | 1 → 0 | 1 → 1 | 21% → 21% | 149 → 160 | 0 | 6 → 6 | 0.058 | 0.000 |
| Jogador 4 | 4-7 | 2 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 21% → 21% | 160 → 175 | 0 | 6 → 6 | 0.030 | 0.000 |
| Jogador 4 | 5-1 | 3 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 175 → 188 | 0 | 6 → 6 | 0.127 | -0.967 |
| Jogador 4 | 5-2 | 3 | -26.000 | -30.000 | 0 → 0 | 1 → 0 | 21% → 0% | 188 → 191 | 0 | 6 → 6 | -0.124 | -0.933 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 20, IMMEDIATE_UPGRADE: 1, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 17 ações e piorou em 15.
- Jogador 4 — estado final: ouro 191, nível 6, vida 10.0, colocação 5.
| Jogador 5 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.100 | 0.000 |
| Jogador 5 | 1-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.012 | 0.000 |
| Jogador 5 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | -0.030 | 0.000 |
| Jogador 5 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 2 | 3 → 4 | -0.145 | 0.000 |
| Jogador 5 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 7 | 3 | 4 → 4 | -0.002 | -0.810 |
| Jogador 5 | 2-2 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 7 → 10 | 3 | 4 → 4 | 0.005 | -0.791 |
| Jogador 5 | 2-3 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 17 | 0 | 4 → 4 | -0.005 | -0.774 |
| Jogador 5 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 24 | 0 | 4 → 4 | 0.002 | 0.000 |
| Jogador 5 | 2-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 32 | 0 | 4 → 5 | 0.167 | -0.827 |
| Jogador 5 | 2-6 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 1 | 14% → 18% | 32 → 40 | 2 | 5 → 5 | 0.011 | -0.810 |
| Jogador 5 | 2-7 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 40 → 49 | 1 | 5 → 5 | -0.172 | 0.000 |
| Jogador 5 | 3-1 | 3 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 49 → 59 | 2 | 5 → 5 | 0.001 | -0.878 |
| Jogador 5 | 3-2 | 3 | -2.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 59 → 70 | 2 | 5 → 5 | -0.025 | -0.894 |
| Jogador 5 | 3-3 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 70 → 81 | 0 | 5 → 5 | 0.005 | 0.905 |
| Jogador 5 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 81 → 91 | 0 | 5 → 5 | -0.001 | 0.000 |
| Jogador 5 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 91 → 101 | 0 | 5 → 5 | 0.089 | -0.942 |
| Jogador 5 | 3-6 | 3 | -2.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 101 → 113 | 0 | 5 → 5 | -0.005 | -0.894 |
| Jogador 5 | 3-7 | 3 | 2.000 | -6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 113 → 126 | 0 | 5 → 5 | -0.129 | 0.000 |
| Jogador 5 | 4-1 | 3 | -2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 126 → 139 | 0 | 5 → 6 | 0.205 | -0.921 |
| Jogador 5 | 4-2 | 3 | 10.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 21% | 139 → 146 | 4 | 6 → 6 | 0.049 | -0.921 |
| Jogador 5 | 4-3 | 3 | -30.000 | -8.000 | 0 → 0 | 1 → 0 | 21% → 0% | 146 → 143 | 3 | 6 → 6 | -0.133 | -0.933 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 10, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 20 ações e piorou em 18.
- Jogador 5 — estado final: ouro 143, nível 6, vida 7.0, colocação 8.
| Jogador 6 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.138 | 0.000 |
| Jogador 6 | 1-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.013 | 0.000 |
| Jogador 6 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | -0.014 | 0.000 |
| Jogador 6 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 2 | 3 → 4 | 0.231 | 0.000 |
| Jogador 6 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 8 | 3 | 4 → 4 | -0.066 | 0.912 |
| Jogador 6 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 8 → 12 | 3 | 4 → 4 | -0.036 | 0.871 |
| Jogador 6 | 2-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 18 | 2 | 4 → 4 | 0.100 | 0.854 |
| Jogador 6 | 2-4 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 18 → 25 | 0 | 4 → 4 | -0.195 | 0.000 |
| Jogador 6 | 2-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 25 → 34 | 0 | 4 → 5 | 0.139 | 0.912 |
| Jogador 6 | 2-6 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 34 → 43 | 2 | 5 → 5 | -0.016 | 0.837 |
| Jogador 6 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 43 → 54 | 0 | 5 → 5 | -0.047 | 0.000 |
| Jogador 6 | 3-1 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 54 → 68 | 0 | 5 → 5 | -0.161 | 0.922 |
| Jogador 6 | 3-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 68 → 82 | 0 | 5 → 5 | 0.208 | 0.937 |
| Jogador 6 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 82 → 96 | 0 | 5 → 5 | -0.039 | 1.017 |
| Jogador 6 | 3-4 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 96 → 109 | 0 | 5 → 5 | -0.169 | 0.000 |
| Jogador 6 | 3-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 109 → 123 | 0 | 5 → 5 | 0.199 | 1.000 |
| Jogador 6 | 3-6 | 3 | -2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 123 → 139 | 0 | 5 → 5 | -0.199 | 0.954 |
| Jogador 6 | 3-7 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 139 → 154 | 0 | 5 → 5 | 0.169 | 0.000 |
| Jogador 6 | 4-1 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 154 → 170 | 0 | 5 → 6 | 0.008 | 1.011 |
| Jogador 6 | 4-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 170 → 181 | 3 | 6 → 6 | 0.163 | 0.933 |
| Jogador 6 | 4-3 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 181 → 191 | 4 | 6 → 6 | -0.034 | 0.933 |
| Jogador 6 | 4-4 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 191 → 201 | 3 | 6 → 6 | 0.005 | 0.000 |
| Jogador 6 | 4-5 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 201 → 213 | 2 | 6 → 6 | 0.029 | 0.961 |
| Jogador 6 | 4-6 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 213 → 224 | 3 | 6 → 6 | 0.000 | 0.987 |
| Jogador 6 | 4-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 224 → 237 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 5-1 | 3 | -2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 237 → 253 | 0 | 6 → 6 | -0.007 | 1.018 |
| Jogador 6 | 5-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 253 → 267 | 0 | 6 → 6 | 0.007 | 1.041 |
| Jogador 6 | 5-3 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 267 → 283 | 0 | 6 → 6 | 0.000 | 1.018 |
| Jogador 6 | 5-4 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 283 → 299 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 5-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 299 → 316 | 0 | 6 → 6 | 0.000 | 1.018 |
| Jogador 6 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 316 → 326 | 0 | 6 → 6 | -0.022 | -0.687 |
| Jogador 6 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 326 → 336 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 6-1 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 336 → 344 | 3 | 6 → 6 | 0.001 | -0.725 |
| Jogador 6 | 6-2 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 344 → 355 | 3 | 6 → 6 | -0.007 | 0.000 |
| Jogador 6 | 6-3 | 4 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 355 → 370 | 0 | 6 → 6 | 0.000 | -0.725 |
| Jogador 6 | 6-4 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 370 → 378 | 3 | 6 → 6 | 0.003 | 0.000 |
| Jogador 6 | 6-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 378 → 392 | 0 | 6 → 7 | 0.000 | 0.000 |
| Jogador 6 | 6-6 | 4 | 10.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 25% | 392 → 398 | 5 | 7 → 7 | 0.014 | -0.700 |
| Jogador 6 | 6-7 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 398 → 406 | 3 | 7 → 7 | 0.000 | 0.000 |
| Jogador 6 | 7-1 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 406 → 414 | 3 | 7 → 7 | 0.000 | 1.078 |
| Jogador 6 | 7-2 | 4 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 25% → 25% | 414 → 420 | 4 | 7 → 7 | -0.106 | -0.725 |
| Jogador 6 | 7-3 | 4 | -40.000 | -20.000 | 0 → 0 | 0 → 0 | 25% → 0% | 420 → 416 | 4 | 7 → 7 | 0.024 | -0.725 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 21; mudanças de composição: 0; posicionamento melhorou em 28 ações e piorou em 24.
- Jogador 6 — estado final: ouro 416, nível 7, vida 16.0, colocação 2.
| Jogador 7 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.038 | 0.000 |
| Jogador 7 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.001 | 0.000 |
| Jogador 7 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.011 | 0.000 |
| Jogador 7 | 1-4 | 3 | -2.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 7 | 1 | 3 → 4 | 0.001 | 0.000 |
| Jogador 7 | 2-1 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 10 | 2 | 4 → 4 | -0.005 | -0.827 |
| Jogador 7 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 13 | 3 | 4 → 4 | 0.022 | -0.810 |
| Jogador 7 | 2-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 17 | 3 | 4 → 4 | 0.008 | -0.807 |
| Jogador 7 | 2-4 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 21 | 3 | 4 → 4 | -0.034 | 0.000 |
| Jogador 7 | 2-5 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 21 → 26 | 2 | 4 → 5 | 0.090 | -0.810 |
| Jogador 7 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 26 → 31 | 3 | 5 → 5 | 0.034 | 0.862 |
| Jogador 7 | 2-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 31 → 35 | 3 | 5 → 5 | -0.015 | 0.000 |
| Jogador 7 | 3-1 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 35 → 43 | 2 | 5 → 5 | -0.148 | 0.921 |
| Jogador 7 | 3-2 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 43 → 52 | 0 | 5 → 5 | 0.087 | -0.878 |
| Jogador 7 | 3-3 | 3 | 4.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 52 → 65 | 0 | 5 → 5 | -0.087 | 0.905 |
| Jogador 7 | 3-4 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 65 → 76 | 0 | 5 → 5 | 0.079 | 0.000 |
| Jogador 7 | 3-5 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 76 → 88 | 0 | 5 → 5 | 0.007 | -0.878 |
| Jogador 7 | 3-6 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 88 → 101 | 0 | 5 → 5 | -0.061 | -0.878 |
| Jogador 7 | 3-7 | 3 | 0.000 | -10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 101 → 117 | 0 | 5 → 5 | 0.040 | 0.000 |
| Jogador 7 | 4-1 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 117 → 129 | 2 | 5 → 6 | 0.014 | 0.933 |
| Jogador 7 | 4-2 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 129 → 135 | 4 | 6 → 6 | -0.007 | -0.875 |
| Jogador 7 | 4-3 | 3 | 0.000 | 14.000 | 0 → 0 | 0 → 1 | 21% → 21% | 135 → 139 | 7 | 6 → 6 | 0.000 | 0.961 |
| Jogador 7 | 4-4 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 2 | 21% → 21% | 139 → 146 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 4-5 | 3 | 2.000 | 2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 146 → 154 | 2 | 6 → 6 | -0.011 | -0.905 |
| Jogador 7 | 4-6 | 3 | -2.000 | -2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 154 → 167 | 0 | 6 → 6 | 0.011 | 0.933 |
| Jogador 7 | 4-7 | 2 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 167 → 177 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 5-1 | 3 | 2.000 | -6.000 | 0 → 0 | 2 → 2 | 21% → 21% | 177 → 191 | 0 | 6 → 6 | 0.013 | 0.985 |
| Jogador 7 | 5-2 | 3 | 2.000 | -6.000 | 0 → 0 | 2 → 2 | 21% → 21% | 191 → 205 | 0 | 6 → 6 | 0.010 | 0.985 |
| Jogador 7 | 5-3 | 3 | 0.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 205 → 217 | 0 | 6 → 6 | 0.000 | -0.933 |
| Jogador 7 | 5-4 | 3 | -2.000 | -4.000 | 0 → 0 | 2 → 1 | 21% → 21% | 217 → 230 | 0 | 6 → 6 | -0.055 | 0.000 |
| Jogador 7 | 5-5 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 21% → 21% | 230 → 245 | 0 | 6 → 6 | 0.000 | 1.018 |
| Jogador 7 | 5-6 | 4 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 245 → 252 | 3 | 6 → 6 | 0.013 | 0.000 |
| Jogador 7 | 5-7 | 3 | 0.000 | -6.000 | 0 → 0 | 1 → 0 | 21% → 21% | 252 → 265 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 265 → 275 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 6-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 275 → 287 | 0 | 6 → 6 | 0.000 | 0.784 |
| Jogador 7 | 6-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 287 → 299 | 0 | 6 → 6 | 0.000 | 0.771 |
| Jogador 7 | 6-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 299 → 310 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 6-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 310 → 322 | 0 | 6 → 7 | -0.011 | 1.045 |
| Jogador 7 | 6-6 | 4 | 6.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 25% | 322 → 327 | 6 | 7 → 7 | 0.038 | 0.000 |
| Jogador 7 | 6-7 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 327 → 335 | 3 | 7 → 7 | 0.108 | 0.000 |
| Jogador 7 | 7-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 335 → 346 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 7 | 7-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 346 → 359 | 0 | 7 → 7 | -0.108 | 0.783 |
| Jogador 7 | 7-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 359 → 360 | 0 | 7 → 7 | 0.108 | 0.781 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 20, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 30 ações e piorou em 20.
- Jogador 7 — estado final: ouro 360, nível 7, vida 9.0, colocação 1.
| Jogador 8 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 8 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.290 | 0.000 |
| Jogador 8 | 1-3 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 5 | 1 | 3 → 3 | 0.273 | 0.000 |
| Jogador 8 | 1-4 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | -0.001 | 0.000 |
| Jogador 8 | 2-1 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 12 | 2 | 4 → 4 | -0.123 | 0.879 |
| Jogador 8 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 17 | 3 | 4 → 4 | 0.100 | 0.837 |
| Jogador 8 | 2-3 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 20 | 3 | 4 → 4 | -0.029 | -0.791 |
| Jogador 8 | 2-4 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 20 → 23 | 3 | 4 → 4 | 0.046 | 0.000 |
| Jogador 8 | 2-5 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 23 → 28 | 3 | 4 → 5 | 0.028 | 0.862 |
| Jogador 8 | 2-6 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 28 → 32 | 3 | 5 → 5 | 0.001 | -0.791 |
| Jogador 8 | 2-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 32 → 36 | 3 | 5 → 5 | -0.142 | 0.000 |
| Jogador 8 | 3-1 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 36 → 41 | 4 | 5 → 5 | 0.014 | 0.937 |
| Jogador 8 | 3-2 | 3 | -2.000 | 10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 41 → 45 | 4 | 5 → 5 | 0.119 | -0.861 |
| Jogador 8 | 3-3 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 1 | 18% → 18% | 45 → 52 | 3 | 5 → 5 | 0.003 | -0.846 |
| Jogador 8 | 3-4 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 52 → 67 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 8 | 3-5 | 3 | 4.000 | -10.000 | 0 → 0 | 1 → 1 | 18% → 18% | 67 → 81 | 0 | 5 → 5 | 0.023 | -0.878 |
| Jogador 8 | 3-6 | 3 | 2.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 81 → 93 | 0 | 5 → 5 | -0.006 | 0.983 |
| Jogador 8 | 3-7 | 3 | 2.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 93 → 106 | 0 | 5 → 5 | -0.003 | 0.000 |
| Jogador 8 | 4-1 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 106 → 120 | 0 | 5 → 6 | 0.017 | 0.978 |
| Jogador 8 | 4-2 | 3 | 8.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 21% | 120 → 125 | 7 | 6 → 6 | 0.063 | 0.933 |
| Jogador 8 | 4-3 | 3 | 0.000 | 12.000 | 0 → 0 | 1 → 1 | 21% → 21% | 125 → 129 | 6 | 6 → 6 | 0.004 | -0.905 |
| Jogador 8 | 4-4 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 21% → 21% | 129 → 134 | 5 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 4-5 | 3 | -2.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 134 → 142 | 2 | 6 → 6 | 0.003 | 0.000 |
| Jogador 8 | 4-6 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 142 → 152 | 3 | 6 → 6 | 0.000 | -0.933 |
| Jogador 8 | 4-7 | 2 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 152 → 165 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 165 → 176 | 3 | 6 → 6 | 0.000 | -0.933 |
| Jogador 8 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 176 → 187 | 3 | 6 → 6 | 0.000 | -0.983 |
| Jogador 8 | 5-3 | 3 | 0.000 | -12.000 | 0 → 0 | 1 → 1 | 21% → 21% | 187 → 204 | 0 | 6 → 6 | 0.000 | 0.985 |
| Jogador 8 | 5-4 | 3 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 204 → 217 | 0 | 6 → 6 | -0.057 | 0.000 |
| Jogador 8 | 5-5 | 3 | -30.000 | -34.000 | 0 → 0 | 1 → 0 | 21% → 0% | 217 → 223 | 0 | 6 → 6 | -0.141 | -0.967 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 22, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 21 ações e piorou em 12.
- Jogador 8 — estado final: ouro 223, nível 6, vida 5.0, colocação 4.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 16 | 9 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 21 | 13 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 21 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| Jogador 4 | 23 | 12 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| Jogador 5 | 11 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 6 | 21 | 11 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 22 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 23 | 15 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **4**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


