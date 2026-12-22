<!-- source: audit_report_geral.md; part: 1/2 -->
# Auditoria da partida TFT

- Arquivos lidos: **9**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3651**
- Achados: **496**
- CRITICAL: 0 | HIGH: 256 | MEDIUM: 5 | LOW: 235

### Reconciliação dos avisos de posicionamento

- Avisos nos logs completos: **379**
- Avisos dentro do trecho de ações ativas auditado: **235**
- Avisos fora do limite de ações ativas: **144**

Os achados TEXT_POSITION_WARNING consideram o trecho ativo delimitado pelas ações registradas no SQLite. Avisos posteriores continuam contabilizados como evidência textual, mas não são tratados como decisões da política.

### Geometria e proteção de posicionamento

| Jogador | Snapshots | Orientação validada | Orientação inconclusiva | Revisões estruturais | Proteção de carry | Ameaçados | Sem ameaça no mapa | Ameaça inconclusiva |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 98 | 98 | 0 | 0 | 0 | 0 | 0 | 474 |
| Jogador 2 | 128 | 128 | 0 | 0 | 0 | 0 | 0 | 668 |
| Jogador 3 | 102 | 102 | 0 | 0 | 0 | 0 | 0 | 497 |
| Jogador 4 | 76 | 76 | 0 | 0 | 0 | 0 | 0 | 343 |
| Jogador 5 | 62 | 62 | 0 | 0 | 0 | 0 | 0 | 258 |
| Jogador 6 | 130 | 130 | 0 | 0 | 0 | 0 | 0 | 673 |
| Jogador 7 | 62 | 62 | 0 | 0 | 0 | 0 | 0 | 258 |
| Jogador 8 | 127 | 127 | 0 | 0 | 0 | 0 | 0 | 661 |

As revisões de carry usam apenas vizinhança local de unidades aliadas. Sem alcance e ameaças inimigas no snapshot, a conclusão tática permanece inconclusiva.

## Metadados da sessão

- Match ID: c1e7d2f7-5dc6-40dc-9d58-542160b61762
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: 577976d22ec12633b564279b9cf74e3b9198663adef65f85d41509ad8979a005
- Policy: TFTPolicy | Action dims: [9, 5, 9, 28, 28, 28]
- Observation carrier: ['agent', 1] (dimensão 1; papel: neutral_scalar_carrier)
- Carrier no Engine: [8, 1] | Carrier esperado pelo checkpoint: 1 (validação: matched)
- Semantic state: tft.ppo.semantic-native-state.v9 v9 | numeric ['agent', 7960] | champion_ids ['agent', 42] | trait_ids ['agent', 42, 10]
- Semantic item blocks: {'components': ['agent', 10], 'inventory': ['agent', 9, 17], 'recipes': ['agent', 100, 17], 'inventory_target_fit': ['agent', 9, 37], 'recipe_target_fit': ['agent', 100, 37], 'anvil_state': ['agent', 3], 'anvil_options': ['agent', 9, 11]}
- Entrada do semantic encoder: 3559 | Dimensões verificadas: True | Origem da validação: checkpoint_training_run_manifest
- Sidecars estruturados descobertos: 0

- Decisões analisadas enquanto os jogadores estavam vivos: **2859**
- Entradas posteriores à eliminação ignoradas: **792**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 184 | 6 | 0 | 0 | 23 | 0 | 0 | sim | 0 |
| Jogador 6 | 376 | 7 | 0 | 0 | 18 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 7 | 139 | 6 | 0 | 0 | 15 | 0 | 0 | sim | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings ativos/total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 66 | 16 | 11 | 0 | 0 | 4 | 25 | 0.0001 | 0 | 27/43 |
- Jogador 1 — ações por estratégia: None::BUY: 16, None::ITEM: 10, None::MOVE_BENCH: 25, None::PASS: 4, None::SELL: 11
- Jogador 1 — recompensas por ação: BUY: média -0.0013 (n=16), ITEM: média 0.0000 (n=10), MOVE_BENCH: média 0.0012 (n=25), PASS: média 0.0000 (n=4), SELL: média 0.0000 (n=11)
| Jogador 2 | 87 | 14 | 7 | 0 | 0 | 6 | 49 | -0.0007 | 0 | 46/46 |
- Jogador 2 — ações por estratégia: None::BUY: 14, None::ITEM: 11, None::MOVE_BENCH: 49, None::PASS: 6, None::SELL: 7
- Jogador 2 — recompensas por ação: BUY: média 0.0000 (n=14), ITEM: média 0.0009 (n=11), MOVE_BENCH: média -0.0008 (n=49), PASS: média -0.0050 (n=6), SELL: média 0.0000 (n=7)
| Jogador 3 | 70 | 24 | 17 | 0 | 0 | 1 | 17 | 0.0003 | 0 | 28/44 |
- Jogador 3 — ações por estratégia: None::BUY: 24, None::ITEM: 11, None::MOVE_BENCH: 17, None::PASS: 1, None::SELL: 17
- Jogador 3 — recompensas por ação: BUY: média 0.0000 (n=24), ITEM: média -0.0009 (n=11), MOVE_BENCH: média 0.0018 (n=17), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=17)
| Jogador 4 | 51 | 23 | 14 | 0 | 0 | 3 | 11 | -0.0000 | 0 | 7/37 |
- Jogador 4 — ações por estratégia: None::BUY: 23, None::MOVE_BENCH: 11, None::PASS: 3, None::SELL: 14
- Jogador 4 — recompensas por ação: BUY: média -0.0009 (n=23), MOVE_BENCH: média 0.0018 (n=11), PASS: média 0.0000 (n=3), SELL: média 0.0000 (n=14)
| Jogador 5 | 42 | 12 | 4 | 0 | 0 | 1 | 25 | 0.0000 | 0 | 25/65 |
- Jogador 5 — ações por estratégia: None::BUY: 12, None::MOVE_BENCH: 25, None::PASS: 1, None::SELL: 4
- Jogador 5 — recompensas por ação: BUY: média 0.0000 (n=12), MOVE_BENCH: média 0.0000 (n=25), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=4)
| Jogador 6 | 91 | 18 | 11 | 0 | 0 | 2 | 44 | 0.0007 | 0 | 43/45 |
- Jogador 6 — ações por estratégia: None::BUY: 18, None::ITEM: 12, None::MOVE_BENCH: 44, None::OTHER: 4, None::PASS: 2, None::SELL: 11
- Jogador 6 — recompensas por ação: BUY: média 0.0000 (n=18), ITEM: média 0.0000 (n=12), MOVE_BENCH: média 0.0021 (n=44), OTHER: média -0.0075 (n=4), PASS: média 0.0000 (n=2), SELL: média 0.0000 (n=11)
| Jogador 7 | 42 | 15 | 7 | 0 | 0 | 1 | 19 | 0.0012 | 0 | 28/68 |
- Jogador 7 — ações por estratégia: None::BUY: 15, None::MOVE_BENCH: 19, None::PASS: 1, None::SELL: 7
- Jogador 7 — recompensas por ação: BUY: média -0.0020 (n=15), MOVE_BENCH: média 0.0042 (n=19), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=7)
| Jogador 8 | 87 | 27 | 15 | 0 | 0 | 5 | 29 | 0.0002 | 0 | 31/31 |
- Jogador 8 — ações por estratégia: None::BUY: 27, None::ITEM: 10, None::MOVE_BENCH: 29, None::OTHER: 1, None::PASS: 5, None::SELL: 15
- Jogador 8 — recompensas por ação: BUY: média -0.0007 (n=27), ITEM: média 0.0030 (n=10), MOVE_BENCH: média 0.0017 (n=29), OTHER: média -0.0100 (n=1), PASS: média -0.0060 (n=5), SELL: média 0.0000 (n=15)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | ? | 14:55:43 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0200 |  |
| Jogador 1 | ? | 14:55:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 14:55:51 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 14:55:53 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-2 | 14:56:00 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 14:56:03 | COMPROU: Xayah (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 14:56:09 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-3 | 14:56:12 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 1 | 1-4 | 14:56:19 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 14:56:22 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Xayah (i:2.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 14:56:29 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 2-1 | 14:56:32 | MOVE Bench -> Board: Xayah (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 14:56:39 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 14:56:42 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 14 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 2-3 | 14:56:49 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 18 | 1 | — | — | -0.0200 |  |
| Jogador 1 | 2-3 | 14:56:52 | MOVE Bench -> Board: Xayah (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 14:56:58 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 25 | 1 | — | — | -0.0100 |  |
| Jogador 1 | 2-4 | 14:57:01 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 14:57:08 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 30 | 2 | — | — | 0.0100 |  |
| Jogador 1 | 2-5 | 14:57:11 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Rubrivirim (i:2.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 14:57:18 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 37 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 14:57:21 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Kog'Maw (i:6.0) | None | — | 37 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 14:57:28 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 43 | 3 | — | — | -0.0100 |  |
| Jogador 1 | 2-7 | 14:57:32 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Ornn (i:2.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 14:57:38 | VENDEU: Xayah (i:2.0) | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 14:57:41 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 55 | 4 | — | — | 0.0100 |  |
| Jogador 1 | 3-2 | 14:57:48 | VENDEU: Rubrivirim (i:2.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 14:57:51 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Ornn (i:2.0) | None | — | 69 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-3 | 14:57:57 | VENDEU: Ornn (i:2.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 14:58:00 | VENDEU: Kog'Maw (i:6.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 14:58:07 | VENDEU: Master Yi (i:6.0) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 14:58:10 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Caitlyn (i:4.0) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 14:58:17 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 14:58:20 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Caitlyn (i:4.0) | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 14:58:27 | VENDEU: Caitlyn (i:4.0) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 14:58:30 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Mamãe Bicuda (i:6.0) (tabuleiro slot 7) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 14:58:36 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 14:58:39 | MOVE Bench -> Board: Rammus (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 137 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-1 | 14:58:46 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 14:58:49 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Rammus (i:6.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 14:58:56 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 157 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 14:58:59 | MOVE Bench -> Board: Rammus (i:6.0) <-> Master Yi (i:6.0) | None | — | 157 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 14:59:06 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 14:59:09 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Kog'Maw (i:6.0) | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 14:59:14 | VENDEU: Teemo (i:4.0) | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 14:59:17 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Rammus (i:6.0) | None | — | 178 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 4-5 | 14:59:23 | VENDEU: Rengar (i:6.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 14:59:26 | MOVE Bench -> Board: Rammus (i:6.0) <-> Master Yi (i:6.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 14:59:28 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Kog'Maw (i:6.0) | None | — | 193 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 4-6 | 14:59:34 | VENDEU: Kog'Maw (i:6.0) | None | — | 208 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 14:59:37 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Master Yi (i:6.0) | None | — | 208 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 14:59:42 | COMPROU: Sett (Custo 4 \| i:8.0) | None | — | 215 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 14:59:45 | MOVE Bench -> Board: Sett (i:8.0) <-> Master Yi (i:6.0) | None | — | 215 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 14:59:51 | VENDEU: Master Yi (i:6.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 14:59:54 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Sett (i:8.0) (tabuleiro slot 7) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 14:59:56 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_RecurveBow -> Sett (i:8.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 15:00:01 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Sett (i:8.0) | None | — | 243 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 15:00:05 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 15:00:10 | VENDEU: Krugue (i:6.0) | None | — | 257 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 15:00:12 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NeedlesslyLargeRod -> Mamãe Bicuda (i:6.0) | None | — | 257 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 15:00:18 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Mamãe Bicuda (i:6.0) | None | — | 270 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 15:00:21 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Ornn (i:2.0) | None | — | 270 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 15:00:26 | PASSOU TURNO | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 15:00:36 | PASSOU TURNO | None | — | 298 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 15:00:45 | EQUIP_FROM_INVENTORY: TFT_Item_TitansResolve -> Ornn (i:2.0) (tabuleiro slot 22) | None | — | 311 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 15:00:47 | PASSOU TURNO | None | — | 311 | 5 | — | — | 0.0000 |  |
| Jogador 2 | ? | 14:55:43 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 14:55:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 14:55:51 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 14:55:53 | MOVE Bench -> Board: Leona (i:2.0) <-> Veigar (i:2.0) | None | — | 1 | 0 | — | — | 0.0200 |  |
| Jogador 2 | 1-2 | 14:56:00 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 14:56:03 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 14:56:09 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 14:56:12 | MOVE Bench -> Board: Yunara (i:4.0) <-> Sejuani (i:4.0) | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 2 | 1-4 | 14:56:19 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 14:56:22 | MOVE Bench -> Board: Vi (i:6.0) <-> Yunara (i:4.0) | None | — | 3 | 0 | — | — | 0.0200 |  |
| Jogador 2 | 2-1 | 14:56:29 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 14:56:32 | MOVE Bench -> Board: Yunara (i:4.0) <-> Vi (i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 2-2 | 14:56:39 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 14:56:42 | MOVE Bench -> Board: Vi (i:6.0) <-> Sejuani (i:4.0) | None | — | 11 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 2-3 | 14:56:49 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 14:56:52 | MOVE Bench -> Board: Kayle (i:4.0) <-> Yunara (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 14:56:58 | MOVE Bench -> Board: Yunara (i:4.0) <-> Leona (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 14:57:01 | MOVE Bench -> Board: Leona (i:2.0) <-> Kayle (i:4.0) | None | — | 24 | 1 | — | — | 0.0100 |  |
| Jogador 2 | 2-5 | 14:57:08 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 14:57:11 | MOVE Bench -> Board: Kayle (i:4.0) <-> Vazio | None | — | 30 | 2 | — | — | -0.0100 |  |
| Jogador 2 | 2-6 | 14:57:18 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 14:57:21 | MOVE Bench -> Board: Leona (i:2.0) <-> Kayle (i:4.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 14:57:28 | MOVE Bench -> Board: Kayle (i:4.0) <-> Sejuani (i:4.0) | None | — | 52 | 4 | — | — | -0.0100 |  |
| Jogador 2 | 2-7 | 14:57:32 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 14:57:38 | MOVE Bench -> Board: Leona (i:2.0) <-> Kayle (i:4.0) | None | — | 62 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-1 | 14:57:41 | MOVE Bench -> Board: Kayle (i:4.0) <-> Vi (i:6.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 14:57:48 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 73 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-2 | 14:57:51 | MOVE Bench -> Board: Leona (i:2.0) <-> Sejuani (i:4.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 14:57:57 | VENDEU: Shen (i:4.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 14:58:00 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vi (i:6.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 14:58:07 | VENDEU: Vi (i:6.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 14:58:10 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Sejuani (i:4.0) | None | — | 99 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-5 | 14:58:17 | VENDEU: Sejuani (i:4.0) | None | — | 111 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 14:58:20 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Kog'Maw (i:6.0) | None | — | 111 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-6 | 14:58:27 | VENDEU: Kog'Maw (i:6.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 14:58:30 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Master Yi (i:6.0) | None | — | 125 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-7 | 14:58:36 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 14:58:39 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Master Yi (i:6.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 14:58:46 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Leona (i:2.0) | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 14:58:49 | MOVE Bench -> Board: Leona (i:2.0) <-> Hecarim (i:6.0) | None | — | 144 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-2 | 14:58:56 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 14:58:59 | MOVE Bench -> Board: Tristana (i:6.0) <-> Leona (i:2.0) | None | — | 153 | 5 | — | — | -0.0200 |  |
| Jogador 2 | 4-3 | 14:59:06 | MOVE Bench -> Board: Leona (i:2.0) <-> Master Yi (i:6.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 14:59:09 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Tristana (i:6.0) | None | — | 165 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-4 | 14:59:14 | MOVE Bench -> Board: Tristana (i:6.0) <-> Leona (i:2.0) | None | — | 176 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-4 | 14:59:17 | MOVE Bench -> Board: Leona (i:2.0) <-> Master Yi (i:6.0) | None | — | 176 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-5 | 14:59:23 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Kayle (i:4.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 14:59:26 | MOVE Bench -> Board: Kayle (i:4.0) <-> Leona (i:2.0) | None | — | 186 | 5 | — | — | -0.0200 |  |
| Jogador 2 | 4-5 | 14:59:28 | PASSOU TURNO | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 14:59:34 | MOVE Bench -> Board: Leona (i:2.0) <-> Tristana (i:6.0) | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 14:59:37 | MOVE Bench -> Board: Tristana (i:6.0) <-> Kayle (i:4.0) | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 14:59:42 | MOVE Bench -> Board: Kayle (i:4.0) <-> Leona (i:2.0) | None | — | 207 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-7 | 14:59:45 | MOVE Bench -> Board: Leona (i:2.0) <-> Tristana (i:6.0) | None | — | 207 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 5-1 | 14:59:51 | VENDEU: Tristana (i:6.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 14:59:54 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_ChainVest -> Leona (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 14:59:56 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Leona (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 15:00:01 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 15:00:05 | MOVE Bench -> Board: Diana (i:6.0) <-> Leona (i:2.0) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 15:00:10 | VENDEU: Leona (i:2.0) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 15:00:12 | EQUIP_FROM_INVENTORY: TFT_Item_BrambleVest -> Diana (i:6.0) (tabuleiro slot 7) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 15:00:18 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Diana (i:6.0) (tabuleiro slot 7) | None | — | 250 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 15:00:21 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Diana (i:6.0) | None | — | 250 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 15:00:26 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 258 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 15:00:29 | MOVE Bench -> Board: Azir (i:6.0) <-> Diana (i:6.0) | None | — | 258 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 5-5 | 15:00:31 | MOVE Bench -> Board: Diana (i:6.0) <-> Kayle (i:4.0) | None | — | 258 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 15:00:36 | VENDEU: Kayle (i:4.0) | None | — | 270 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 15:00:40 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_RecurveBow -> Azir (i:6.0) | None | — | 270 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 5-7 | 15:00:45 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Azir (i:6.0) (tabuleiro slot 7) | None | — | 280 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 5-7 | 15:00:47 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Azir (i:6.0) | None | — | 280 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 15:00:51 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Hecarim (i:6.0) | None | — | 280 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 15:00:55 | PASSOU TURNO | None | — | 292 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-2 | 15:01:03 | PASSOU TURNO | None | — | 304 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 6-3 | 15:01:11 | PASSOU TURNO | None | — | 316 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 6-4 | 15:01:18 | PASSOU TURNO | None | — | 327 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 6-5 | 15:01:27 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 337 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-5 | 15:01:30 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Azir (i:6.0) | None | — | 337 | 5 | — | — | -0.0200 |  |
| Jogador 2 | 6-5 | 15:01:32 | MOVE Bench -> Board: Azir (i:6.0) <-> Diana (i:6.0) | None | — | 337 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 6-6 | 15:01:36 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 348 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-6 | 15:01:39 | MOVE Bench -> Board: Krugue (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 348 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 6-6 | 15:01:41 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Azir (i:6.0) | None | — | 348 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-7 | 15:01:46 | EQUIP_FROM_INVENTORY: TFT_Item_Quicksilver -> Krugue (i:6.0) (tabuleiro slot 7) | None | — | 361 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-7 | 15:01:48 | MOVE Bench -> Board: Azir (i:6.0) <-> Krugue (i:6.0) | None | — | 361 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-7 | 15:01:50 | MOVE Bench -> Board: Krugue (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 361 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 7-1 | 15:01:55 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Azir (i:6.0) | None | — | 375 | 5 | — | — | -0.0200 |  |
| Jogador 2 | 7-1 | 15:01:57 | MOVE Bench -> Board: Azir (i:6.0) <-> Diana (i:6.0) | None | — | 375 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 7-1 | 15:01:58 | MOVE Bench -> Board: Diana (i:6.0) <-> Mamãe Bicuda (i:6.0) | None | — | 375 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 7-1 | 15:02:00 | MOVE Bench -> Board: Mamãe Bicuda (i:6.0) <-> Krugue (i:6.0) | None | — | 375 | 5 | — | — | 0.0000 |  |
| Jogador 3 | ? | 14:55:43 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 3 | ? | 14:55:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 14:55:51 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-1 | 14:55:53 | MOVE Bench -> Board: Ornn (i:2.0) <-> Akali (i:2.0) | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 1-2 | 14:56:00 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 14:56:03 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Ornn (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 14:56:09 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 14:56:12 | MOVE Bench -> Board: Grompe (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 1-4 | 14:56:19 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 14:56:22 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 14:56:29 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 14:56:32 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Grompe (i:4.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 2-2 | 14:56:39 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-2 | 14:56:42 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 14:56:49 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-3 | 14:56:52 | MOVE Bench -> Board: Rammus (i:6.0) <-> Aronguejo (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 14:56:58 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 14:57:01 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 14:57:08 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 14:57:11 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rammus (i:6.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 14:57:18 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 20 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 2-6 | 14:57:21 | MOVE Bench -> Board: Rammus (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 14:57:28 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 14:57:32 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Aronguejo (i:4.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 14:57:38 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Rammus (i:6.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 14:57:41 | MOVE Bench -> Board: Rammus (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 14:57:48 | VENDEU: Grompe (i:4.0) | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 14:57:51 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Aronguejo (i:4.0) | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 14:57:57 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 14:58:00 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Rammus (i:6.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 14:58:07 | VENDEU: Alistar (i:4.0) | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 14:58:10 | VENDEU: Sejuani (i:4.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 14:58:17 | VENDEU: Caitlyn (i:4.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 14:58:20 | VENDEU: Yunara (i:4.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 14:58:27 | VENDEU: Vi (i:6.0) | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 14:58:30 | VENDEU: Rammus (i:6.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 14:58:36 | VENDEU: Rengar (i:6.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 14:58:39 | VENDEU: Tristana (i:6.0) | None | — | 117 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 14:58:46 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 14:58:49 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 14:58:56 | COMPROU: Sett (Custo 4 \| i:8.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 14:58:59 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 14:59:06 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 14:59:09 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 14:59:14 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 14:59:17 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_BFSword -> Cassiopeia (i:6.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 14:59:23 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 14:59:26 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Cassiopeia (i:6.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 14:59:28 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Cassiopeia (i:6.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 14:59:34 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 158 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 14:59:37 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_SparringGloves -> Hecarim (i:6.0) | None | — | 158 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 14:59:42 | VENDEU: LeBlanc (i:4.0) | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 14:59:45 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Hecarim (i:6.0) | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 14:59:51 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 14:59:54 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_SparringGloves -> Hecarim (i:6.0) | None | — | 179 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 5-1 | 14:59:56 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_TearOfTheGoddess -> Rengar (i:6.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 15:00:01 | VENDEU: Warwick (i:4.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 15:00:05 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 15:00:10 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 15:00:12 | MOVE Bench -> Board: Rengar (i:6.0) <-> Hecarim (i:6.0) | None | — | 205 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-4 | 15:00:18 | VENDEU: Warwick (i:4.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-4 | 15:00:21 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Diana (i:6.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 15:00:26 | VENDEU: Tristana (i:6.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 15:00:29 | VENDEU: Kog'Maw (i:6.0) | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 15:00:31 | VENDEU: Vi (i:6.0) | None | — | 238 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 15:00:36 | VENDEU: Cassiopeia (i:6.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 15:00:40 | EQUIP_FROM_INVENTORY: TFT_Item_GuardianAngel -> Diana (i:6.0) (banco slot 7) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 15:00:45 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Diana (i:6.0) (banco slot 7) | None | — | 262 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 15:00:47 | EQUIP_FROM_INVENTORY: TFT_Item_Leviathan -> Diana (i:6.0) (banco slot 7) | None | — | 262 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 15:00:51 | EQUIP_FROM_INVENTORY: TFT_Item_GuinsoosRageblade -> Rengar (i:6.0) (tabuleiro slot 7) | None | — | 262 | 5 | — | — | 0.0000 |  |
| Jogador 4 | ? | 14:55:43 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 4 | ? | 14:55:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 14:55:51 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 14:55:53 | MOVE Bench -> Board: Camille (i:2.0) <-> Rakan (i:2.0) | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 1-2 | 14:56:00 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 14:56:03 | MOVE Bench -> Board: Grompe (i:4.0) <-> Camille (i:2.0) | None | — | 1 | 0 | — | — | -0.0200 |  |
| Jogador 4 | 1-3 | 14:56:09 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 14:56:12 | MOVE Bench -> Board: Teemo (i:4.0) <-> Grompe (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 14:56:19 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 14:56:22 | MOVE Bench -> Board: Leona (i:2.0) <-> Teemo (i:4.0) | None | — | 5 | 0 | — | — | 0.0200 |  |
| Jogador 4 | 2-1 | 14:56:29 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 2-1 | 14:56:32 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 14:56:39 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 2-2 | 14:56:42 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Leona (i:2.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 2-3 | 14:56:49 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 14:56:52 | MOVE Bench -> Board: Leona (i:2.0) <-> Grompe (i:4.0) | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 14:56:58 | MOVE Bench -> Board: Grompe (i:4.0) <-> LeBlanc (i:4.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 14:57:01 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Leona (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 14:57:08 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 14:57:11 | MOVE Bench -> Board: Leona (i:2.0) <-> Grompe (i:4.0) | None | — | 25 | 2 | — | — | 0.0100 |  |
| Jogador 4 | 2-6 | 14:57:18 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 14:57:21 | COMPROU: Akali (Custo 1 \| i:2.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 14:57:28 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 36 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 14:57:32 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 34 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 14:57:38 | PASSOU TURNO | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 14:57:48 | PASSOU TURNO | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 14:57:57 | VENDEU: Akali (i:2.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 14:58:00 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 14:58:07 | VENDEU: Teemo (i:4.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 14:58:10 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 71 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 14:58:17 | VENDEU: Shen (i:4.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 14:58:20 | VENDEU: Elise (i:4.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 14:58:27 | VENDEU: Grompe (i:4.0) | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 14:58:30 | VENDEU: Yunara (i:4.0) | None | — | 100 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 14:58:36 | VENDEU: Alistar (i:4.0) | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 14:58:39 | VENDEU: Master Yi (i:6.0) | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 14:58:46 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 14:58:49 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 14:58:56 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 128 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 14:58:59 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 14:59:06 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 14:59:09 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 14:59:14 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 14:59:17 | VENDEU: Teemo (i:4.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 14:59:23 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 150 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 14:59:26 | VENDEU: Warwick (i:4.0) | None | — | 152 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 14:59:28 | VENDEU: Hecarim (i:6.0) | None | — | 155 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 14:59:34 | VENDEU: Kog'Maw (i:6.0) | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 14:59:37 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Leona (i:2.0) | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 14:59:42 | VENDEU: Leona (i:2.0) | None | — | 181 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 14:59:45 | VENDEU: Diana (i:6.0) | None | — | 184 | 5 | — | — | 0.0000 |  |
| Jogador 5 | ? | 14:55:43 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0200 |  |
| Jogador 5 | ? | 14:55:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 14:55:51 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 14:55:53 | MOVE Bench -> Board: Elise (i:4.0) <-> Yorick (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 14:56:00 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 14:56:03 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Elise (i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 14:56:09 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 14:56:12 | MOVE Bench -> Board: Kayle (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 1 | 0 | — | — | -0.0200 |  |
| Jogador 5 | 1-4 | 14:56:19 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 14:56:22 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 14:56:29 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 14:56:32 | MOVE Bench -> Board: Tristana (i:6.0) <-> Kayle (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 14:56:39 | MOVE Bench -> Board: Kayle (i:4.0) <-> Cassiopeia (i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 14:56:42 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Tristana (i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 14:56:49 | MOVE Bench -> Board: Tristana (i:6.0) <-> Kayle (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 14:56:52 | MOVE Bench -> Board: Kayle (i:4.0) <-> Cassiopeia (i:6.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 14:56:58 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Elise (i:4.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 14:57:01 | MOVE Bench -> Board: Elise (i:4.0) <-> Kayle (i:4.0) | None | — | 24 | 1 | — | — | 0.0100 |  |
| Jogador 5 | 2-5 | 14:57:08 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 30 | 2 | — | — | 0.0100 |  |
| Jogador 5 | 2-5 | 14:57:11 | MOVE Bench -> Board: Kayle (i:4.0) <-> Tristana (i:6.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 14:57:18 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 5 | 2-6 | 14:57:21 | MOVE Bench -> Board: Tristana (i:6.0) <-> Elise (i:4.0) | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 5 | 2-7 | 14:57:28 | MOVE Bench -> Board: Elise (i:4.0) <-> Kayle (i:4.0) | None | — | 49 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 14:57:32 | MOVE Bench -> Board: Kayle (i:4.0) <-> Tristana (i:6.0) | None | — | 49 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 14:57:38 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 59 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 14:57:41 | MOVE Bench -> Board: Shen (i:4.0) <-> Kayle (i:4.0) | None | — | 59 | 4 | — | — | 0.0100 |  |
| Jogador 5 | 3-2 | 14:57:48 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 14:57:51 | MOVE Bench -> Board: Kayle (i:4.0) <-> Elise (i:4.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 14:57:57 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 14:58:00 | MOVE Bench -> Board: Elise (i:4.0) <-> Shen (i:4.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 14:58:07 | VENDEU: Cascalho (i:2.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 14:58:10 | MOVE Bench -> Board: Shen (i:4.0) <-> Kayle (i:4.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 14:58:17 | VENDEU: Kayle (i:4.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 14:58:20 | MOVE Bench -> Board: Tristana (i:6.0) <-> Elise (i:4.0) | None | — | 109 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-6 | 14:58:27 | VENDEU: Grompe (i:4.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 14:58:30 | MOVE Bench -> Board: Elise (i:4.0) <-> Shen (i:4.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 14:58:36 | VENDEU: Shen (i:4.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 14:58:39 | MOVE Bench -> Board: Rammus (i:6.0) <-> Tristana (i:6.0) | None | — | 134 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-1 | 14:58:46 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 14:58:49 | MOVE Bench -> Board: Tristana (i:6.0) <-> Elise (i:4.0) | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 14:58:56 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 14:58:59 | MOVE Bench -> Board: Azir (i:6.0) <-> Rammus (i:6.0) | None | — | 148 | 5 | — | — | -0.0200 |  |
| Jogador 6 | ? | 14:55:43 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | -0.0100 |  |
| Jogador 6 | ? | 14:55:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 14:55:51 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 14:55:53 | MOVE Bench -> Board: Yunara (i:4.0) <-> Cascalho (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 14:56:00 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 14:56:03 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Yunara (i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 14:56:09 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 14:56:12 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Caitlyn (i:4.0) | None | — | 1 | 0 | — | — | 0.0200 |  |
| Jogador 6 | 1-4 | 14:56:19 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 14:56:22 | MOVE Bench -> Board: Rammus (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 14:56:29 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 14:56:32 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rammus (i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 14:56:39 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 14:56:42 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 10 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 2-3 | 14:56:49 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 18 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 2-3 | 14:56:52 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rammus (i:6.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 14:56:58 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 25 | 1 | — | — | 0.0200 |  |
| Jogador 6 | 2-4 | 14:57:01 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 25 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 2-5 | 14:57:08 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 14:57:11 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 32 | 2 | — | — | -0.0100 |  |
| Jogador 6 | 2-6 | 14:57:18 | MOVE Bench -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 43 | 3 | — | — | 0.0100 |  |
| Jogador 6 | 2-6 | 14:57:21 | MOVE Bench -> Board: Kayle (i:4.0) <-> Caitlyn (i:4.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 14:57:28 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Rammus (i:6.0) | None | — | 54 | 4 | — | — | -0.0100 |  |
| Jogador 6 | 2-7 | 14:57:32 | MOVE Bench -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 54 | 4 | — | — | 0.0100 |  |
| Jogador 6 | 3-1 | 14:57:38 | MOVE Bench -> Board: Kayle (i:4.0) <-> Caitlyn (i:4.0) | None | — | 68 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 14:57:41 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Yunara (i:4.0) | None | — | 68 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 14:57:48 | MOVE Bench -> Board: Yunara (i:4.0) <-> Kayle (i:4.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 14:57:51 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 14:57:57 | MOVE Bench -> Board: Rammus (i:6.0) <-> Yunara (i:4.0) | None | — | 96 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-3 | 14:58:00 | MOVE Bench -> Board: Yunara (i:4.0) <-> Kayle (i:4.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 14:58:07 | MOVE Bench -> Board: Kayle (i:4.0) <-> Rammus (i:6.0) | None | — | 109 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-4 | 14:58:10 | MOVE Bench -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 109 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-5 | 14:58:17 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 14:58:20 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kayle (i:4.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 14:58:27 | VENDEU: Grompe (i:4.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 14:58:30 | MOVE Bench -> Board: Kayle (i:4.0) <-> Yunara (i:4.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 14:58:36 | VENDEU: Yunara (i:4.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 14:58:39 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Caitlyn (i:4.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 14:58:46 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 167 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 14:58:49 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Caitlyn (i:4.0) | None | — | 167 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 4-2 | 14:58:56 | COMPROU: Amumu (Custo 4 \| i:8.0) | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 14:58:59 | MOVE Bench -> Board: Amumu (i:8.0) <-> Master Yi (i:6.0) | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 14:59:06 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 184 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 14:59:09 | MOVE Bench -> Board: Rengar (i:6.0) <-> Amumu (i:8.0) | None | — | 184 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 14:59:14 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 14:59:17 | MOVE Bench -> Board: Amumu (i:8.0) <-> Caitlyn (i:4.0) | None | — | 192 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-5 | 14:59:23 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Rengar (i:6.0) | None | — | 203 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-5 | 14:59:26 | MOVE Bench -> Board: Rengar (i:6.0) <-> Amumu (i:8.0) | None | — | 203 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 14:59:28 | PASSOU TURNO | None | — | 203 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 14:59:34 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 215 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 14:59:37 | MOVE Bench -> Board: Amumu (i:8.0) <-> Caitlyn (i:4.0) | None | — | 215 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 4-7 | 14:59:42 | VENDEU: Caitlyn (i:4.0) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 14:59:45 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Amumu (i:8.0) (tabuleiro slot 7) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 14:59:51 | VENDEU: Master Yi (i:6.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 14:59:54 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 238 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 14:59:56 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Amumu (i:8.0) | None | — | 238 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 15:00:01 | VENDEU: Amumu (i:8.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 15:00:05 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Hecarim (i:6.0) (tabuleiro slot 7) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 15:00:10 | COMPROU: Zyra (Custo 4 \| i:8.0) | None | — | 259 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 15:00:12 | MOVE Bench -> Board: Zyra (i:8.0) <-> Hecarim (i:6.0) | None | — | 259 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 15:00:18 | VENDEU: Hecarim (i:6.0) | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 15:00:21 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Zyra (i:8.0) (tabuleiro slot 7) | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 15:00:26 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Zyra (i:8.0) | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 15:00:29 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_BFSword -> Zyra (i:8.0) | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 15:00:31 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NeedlesslyLargeRod -> Tristana (i:6.0) | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 15:00:36 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 292 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 15:00:40 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Zyra (i:8.0) | None | — | 292 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 15:00:45 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Master Yi (i:6.0) (tabuleiro slot 7) | None | — | 303 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 15:00:47 | MOVE Bench -> Board: Zyra (i:8.0) <-> Rengar (i:6.0) | None | — | 303 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-7 | 15:00:51 | MOVE Bench -> Board: Rengar (i:6.0) <-> Master Yi (i:6.0) | None | — | 303 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 15:00:55 | VENDEU: Master Yi (i:6.0) | None | — | 317 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 15:00:57 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Rengar (i:6.0) (tabuleiro slot 7) | None | — | 317 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-1 | 15:01:00 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NeedlesslyLargeRod -> Rengar (i:6.0) | None | — | 317 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 15:01:03 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Rengar (i:6.0) | None | — | 328 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 15:01:05 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_TearOfTheGoddess -> Tristana (i:6.0) | None | — | 328 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 15:01:07 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 325 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 15:01:11 | VENDEU: Kog'Maw (i:6.0) | None | — | 339 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 15:01:13 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 336 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 15:01:14 | MOVE Bench -> Board: Krugue (i:6.0) <-> Rengar (i:6.0) | None | — | 336 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 15:01:18 | VENDEU: Rengar (i:6.0) | None | — | 350 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 15:01:21 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Krugue (i:6.0) (tabuleiro slot 7) | None | — | 350 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-4 | 15:01:23 | EQUIP_FROM_INVENTORY: TFT_Item_Morellonomicon -> Krugue (i:6.0) (tabuleiro slot 7) | None | — | 350 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 15:01:27 | EQUIP_FROM_INVENTORY: TFT_Item_JeweledGauntlet -> Krugue (i:6.0) (tabuleiro slot 7) | None | — | 361 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 15:01:30 | COMPROU: Gnar (Custo 5 \| i:10.0) | None | — | 356 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 15:01:32 | MOVE Bench -> Board: Gnar (i:10.0) <-> Krugue (i:6.0) | None | — | 356 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-6 | 15:01:36 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 365 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-6 | 15:01:39 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Gnar (i:10.0) | None | — | 365 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-6 | 15:01:41 | MOVE Bench -> Board: Gnar (i:10.0) <-> Krugue (i:6.0) | None | — | 365 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-7 | 15:01:46 | EQUIP_FROM_INVENTORY: DA_18_EmblemRapidfire -> Lobo Trevoguari (i:4.0) (tabuleiro slot 7) | None | — | 376 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-7 | 15:01:48 | MOVE Bench -> Board: Krugue (i:6.0) <-> Lobo Trevoguari (i:4.0) | None | — | 376 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-7 | 15:01:50 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Gnar (i:10.0) | None | — | 376 | 5 | — | — | 0.0000 |  |
| Jogador 7 | ? | 14:55:43 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 7 | ? | 14:55:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 14:55:51 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 14:55:53 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Akali (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 14:56:00 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 14:56:03 | MOVE Bench -> Board: Elise (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 14:56:09 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 14:56:12 | MOVE Bench -> Board: Veigar (i:2.0) <-> Elise (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 14:56:19 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 14:56:22 | MOVE Bench -> Board: Alistar (i:4.0) <-> Veigar (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 14:56:29 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 2-1 | 14:56:32 | MOVE Bench -> Board: Veigar (i:2.0) <-> Alistar (i:4.0) | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-2 | 14:56:39 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 14:56:42 | MOVE Bench -> Board: Alistar (i:4.0) <-> Elise (i:4.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 14:56:49 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 14:56:52 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Veigar (i:2.0) | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 14:56:58 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 19 | 1 | — | — | -0.0100 |  |
| Jogador 7 | 2-4 | 14:57:01 | MOVE Bench -> Board: Veigar (i:2.0) <-> Alistar (i:4.0) | None | — | 19 | 1 | — | — | 0.0100 |  |
| Jogador 7 | 2-5 | 14:57:08 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 14:57:11 | MOVE Bench -> Board: Alistar (i:4.0) <-> Vazio | None | — | 23 | 1 | — | — | 0.0100 |  |
| Jogador 7 | 2-6 | 14:57:18 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 28 | 2 | — | — | -0.0100 |  |
| Jogador 7 | 2-6 | 14:57:21 | MOVE Bench -> Board: Rammus (i:6.0) <-> Alistar (i:4.0) | None | — | 28 | 2 | — | — | 0.0100 |  |
| Jogador 7 | 2-7 | 14:57:28 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 14:57:32 | MOVE Bench -> Board: Alistar (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 14:57:38 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Rammus (i:6.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 14:57:41 | MOVE Bench -> Board: Rammus (i:6.0) <-> Alistar (i:4.0) | None | — | 43 | 3 | — | — | 0.0100 |  |
| Jogador 7 | 3-2 | 14:57:48 | VENDEU: Elise (i:4.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 14:57:51 | MOVE Bench -> Board: Alistar (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 14:57:57 | VENDEU: Sejuani (i:4.0) | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 14:58:00 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Rammus (i:6.0) | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 14:58:07 | VENDEU: Caitlyn (i:4.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 14:58:10 | MOVE Bench -> Board: Rammus (i:6.0) <-> Alistar (i:4.0) | None | — | 80 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-5 | 14:58:17 | VENDEU: Alistar (i:4.0) | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 14:58:20 | VENDEU: Hecarim (i:6.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 14:58:27 | VENDEU: Cassiopeia (i:6.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 14:58:30 | VENDEU: Kog'Maw (i:6.0) | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 14:58:36 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 14:58:39 | MOVE Bench -> Board: Alistar (i:4.0) <-> Rammus (i:6.0) | None | — | 122 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-1 | 14:58:46 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 14:58:49 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 14:58:56 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 14:58:59 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Alistar (i:4.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 8 | ? | 14:55:43 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 8 | ? | 14:55:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 14:55:51 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-1 | 14:55:53 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 1 | 0 | — | — | -0.0300 |  |
| Jogador 8 | 1-2 | 14:56:00 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 14:56:03 | MOVE Bench -> Board: Yorick (i:2.0) <-> Veigar (i:2.0) | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 8 | 1-3 | 14:56:09 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 14:56:12 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 14:56:19 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 14:56:22 | MOVE Bench -> Board: Teemo (i:4.0) <-> Leona (i:2.0) | None | — | 6 | 0 | — | — | -0.0200 |  |
| Jogador 8 | 2-1 | 14:56:29 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 2-1 | 14:56:32 | MOVE Bench -> Board: Leona (i:2.0) <-> Teemo (i:4.0) | None | — | 9 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 2-2 | 14:56:39 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 14:56:42 | MOVE Bench -> Board: Teemo (i:4.0) <-> Yorick (i:2.0) | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 14:56:49 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 17 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 2-3 | 14:56:52 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Leona (i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 14:56:58 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 14:57:01 | MOVE Bench -> Board: Leona (i:2.0) <-> Teemo (i:4.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 14:57:08 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 14:57:11 | MOVE Bench -> Board: Teemo (i:4.0) <-> Vazio | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 14:57:18 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 29 | 2 | — | — | -0.0100 |  |
| Jogador 8 | 2-6 | 14:57:21 | MOVE Bench -> Board: Vi (i:6.0) <-> Teemo (i:4.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 14:57:28 | COMPROU: Lillia (Custo 4 \| i:8.0) | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 14:57:32 | MOVE Bench -> Board: Teemo (i:4.0) <-> Kha'Zix (i:6.0) | None | — | 32 | 2 | — | — | -0.0100 |  |
| Jogador 8 | 3-1 | 14:57:38 | COMPROU: Rubrivira (Custo 4 \| i:8.0) | None | — | 37 | 3 | — | — | -0.0100 |  |
| Jogador 8 | 3-1 | 14:57:41 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Vi (i:6.0) | None | — | 37 | 3 | — | — | 0.0100 |  |
| Jogador 8 | 3-2 | 14:57:48 | VENDEU: Yorick (i:2.0) | None | — | 48 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 14:57:51 | MOVE Bench -> Board: Vi (i:6.0) <-> Teemo (i:4.0) | None | — | 48 | 3 | — | — | 0.0100 |  |
| Jogador 8 | 3-3 | 14:57:57 | VENDEU: Teemo (i:4.0) | None | — | 61 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 14:58:00 | VENDEU: Cassiopeia (i:6.0) | None | — | 64 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 14:58:07 | VENDEU: Krugue (i:6.0) | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 14:58:10 | MOVE Bench -> Board: Rubrivira (i:8.0) <-> Vi (i:6.0) | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 14:58:17 | VENDEU: Rammus (i:6.0) | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 14:58:20 | MOVE Bench -> Board: Vi (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 93 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 3-6 | 14:58:27 | VENDEU: Diana (i:6.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 14:58:30 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Rubrivira (i:8.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 14:58:36 | VENDEU: Lillia (i:8.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 14:58:39 | MOVE Bench -> Board: Rubrivira (i:8.0) <-> Vi (i:6.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 14:58:46 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 14:58:49 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_BFSword -> Kha'Zix (i:6.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 14:58:56 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 14:58:59 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 14:59:06 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 14:59:09 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NeedlesslyLargeRod -> Sivir (i:8.0) | None | — | 154 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 4-4 | 14:59:14 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 14:59:17 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NeedlesslyLargeRod -> LeBlanc (i:4.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 14:59:23 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 14:59:26 | VENDEU: LeBlanc (i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 14:59:28 | EQUIP_FROM_INVENTORY: TFT_Item_Morellonomicon -> Cassiopeia (i:6.0) (banco slot 4) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 14:59:34 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 14:59:37 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 182 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 4-7 | 14:59:42 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 189 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 14:59:45 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Rubrivira (i:8.0) | None | — | 189 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 14:59:51 | VENDEU: Vi (i:6.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 14:59:54 | MOVE Bench -> Board: Rubrivira (i:8.0) <-> Hecarim (i:6.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 14:59:56 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 204 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 5-2 | 15:00:01 | VENDEU: Tristana (i:6.0) | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 15:00:05 | VENDEU: Diana (i:6.0) | None | — | 222 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 15:00:10 | VENDEU: Fiddlesticks (i:6.0) | None | — | 237 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 15:00:12 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Rubrivira (i:8.0) | None | — | 237 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-4 | 15:00:18 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-4 | 15:00:21 | MOVE Bench -> Board: Rubrivira (i:8.0) <-> Hecarim (i:6.0) | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 15:00:26 | VENDEU: Hecarim (i:6.0) | None | — | 264 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 15:00:29 | VENDEU: Cassiopeia (i:6.0) | None | — | 267 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 15:00:31 | EQUIP_FROM_INVENTORY: TFT_Item_Morellonomicon -> Sivir (i:8.0) (tabuleiro slot 24) | None | — | 267 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 5-6 | 15:00:36 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Sivir (i:8.0) | None | — | 278 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 5-6 | 15:00:40 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Kha'Zix (i:6.0) | None | — | 278 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-7 | 15:00:45 | EQUIP_FROM_INVENTORY: DA_18_EmblemHunter -> Kha'Zix (i:6.0) (tabuleiro slot 7) | None | — | 289 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 5-7 | 15:00:47 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_RecurveBow -> Veigar (i:2.0) | None | — | 289 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-7 | 15:00:51 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Veigar (i:2.0) | None | — | 289 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-1 | 15:00:55 | PASSOU TURNO | None | — | 300 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 6-2 | 15:01:03 | PASSOU TURNO | None | — | 310 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-3 | 15:01:11 | PASSOU TURNO | None | — | 321 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 6-4 | 15:01:18 | PASSOU TURNO | None | — | 332 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 6-5 | 15:01:27 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 340 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 6-5 | 15:01:30 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 338 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-5 | 15:01:32 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 336 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-6 | 15:01:36 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 344 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-6 | 15:01:39 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 341 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-6 | 15:01:41 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 339 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-7 | 15:01:46 | EQUIP_FROM_INVENTORY: TFT_Item_BrambleVest -> Lobo Trevoguari (i:4.0) (banco slot 4) | None | — | 350 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-7 | 15:01:48 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 350 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 6-7 | 15:01:50 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Rubrivira (i:8.0) | None | — | 350 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 7-1 | 15:01:55 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 358 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 7-1 | 15:01:57 | MOVE Bench -> Board: Rubrivira (i:8.0) <-> Cassiopeia (i:6.0) | None | — | 358 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 7-1 | 15:01:58 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 358 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 7-1 | 15:02:00 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Rubrivira (i:8.0) | None | — | 358 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings ativos/totais |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 33 | 33 | 165 | 33 | 27 | 66 | 0 | 27/43 |
| Jogador 2 | 41 | 41 | 205 | 41 | 32 | 87 | 0 | 46/46 |
| Jogador 3 | 33 | 33 | 165 | 33 | 24 | 70 | 0 | 28/44 |
| Jogador 4 | 26 | 26 | 130 | 26 | 22 | 51 | 0 | 7/37 |
| Jogador 5 | 21 | 21 | 105 | 21 | 17 | 42 | 0 | 25/65 |
| Jogador 6 | 40 | 40 | 200 | 40 | 34 | 91 | 0 | 43/45 |
| Jogador 7 | 21 | 21 | 105 | 21 | 17 | 42 | 0 | 28/68 |
| Jogador 8 | 41 | 41 | 205 | 41 | 31 | 87 | 0 | 31/31 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 99 | 66 | 66 | 0 | 89 | 33 | 66 | 66 | 99 | 16/17 |
| Jogador 2 | 128 | 87 | 87 | 0 | 117 | 41 | 87 | 87 | 128 | 14/7 |
| Jogador 3 | 103 | 70 | 70 | 0 | 92 | 33 | 70 | 70 | 103 | 24/25 |
| Jogador 4 | 77 | 51 | 51 | 0 | 77 | 26 | 51 | 51 | 77 | 23/24 |
| Jogador 5 | 63 | 42 | 42 | 0 | 63 | 21 | 42 | 42 | 63 | 12/13 |
| Jogador 6 | 131 | 91 | 91 | 0 | 115 | 40 | 91 | 91 | 131 | 18/19 |
| Jogador 7 | 63 | 42 | 42 | 0 | 63 | 21 | 42 | 42 | 63 | 15/16 |
| Jogador 8 | 128 | 87 | 87 | 0 | 117 | 41 | 87 | 87 | 128 | 27/28 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.01809396967291832 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 3 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb / -— |
| Jogador 1 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005277404095977545 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 6 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +24247863-54d4-4674-86e9-9a45609a440e / -— |
| Jogador 1 | 1-3 | 8 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +cfc9d52e-f119-4fc9-8ced-569ac7071cb6 / -— |
| Jogador 1 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +6465b229-8025-4e7d-94de-1cd49fa76167 / -— |
| Jogador 1 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.016971340402960777 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 12 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 2-1 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033876574598252773 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0004246277385391295 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +3a43ff36-dccd-49a7-92d8-0b01e739ea89 / -— |
| Jogador 1 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0004246277385391295 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 18 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 2-3 | 19 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 14 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0015631208661943674 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 14 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01235043816268444 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 21 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 2-4 | 22 | BUY | UNKNOWN | 89.0 | 4 | 21 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.016408726572990417 | 0.0 | 0.0 | +d01cae02-d8ba-491e-841f-bf3120953933 / -— |
| Jogador 1 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 18 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0004246277385391295 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 24 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012768370099365711 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 25 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011385687394067645 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 27 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 2-6 | 28 | BUY | UNKNOWN | 83.0 | 5 | 33 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +2fd4f2d8-6e40-439a-a96d-3e49e05779ad / -— |
| Jogador 1 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 30 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0009624315425753593 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 30 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 2-7 | 31 | BUY | UNKNOWN | 77.0 | 5 | 39 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +07130d94-c79f-4052-b3e9-7f867421f01b / -— |
| Jogador 1 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 37 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00041511180461384356 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 33 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 3-1 | 34 | BUY | UNKNOWN | 77.0 | 5 | 46 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006408726796507835 | 0.0 | 0.0 | +7c218f01-e884-46da-8a1a-2d2db27a5ff1 / -— |
| Jogador 1 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 43 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00013935359311290085 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 36 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 3-2 | 37 | SELL | UNKNOWN | 67.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -cfc9d52e-f119-4fc9-8ced-569ac7071cb6 |
| Jogador 1 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 67.0 | 5 | 55 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.013312862254679203 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 39 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 3-3 | 40 | SELL | UNKNOWN | 57.0 | 5 | 68 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb |
| Jogador 1 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 57.0 | 5 | 69 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0091453418135643 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 42 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 3-4 | 43 | SELL | UNKNOWN | 48.0 | 5 | 82 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -ba82e61e-9068-4e02-b710-5419c194d2ff |
| Jogador 1 | 3-4 | 44 | SELL | UNKNOWN | 48.0 | 5 | 83 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -d01cae02-d8ba-491e-841f-bf3120953933 |
| Jogador 1 | 3-4 | 45 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 3-5 | 46 | SELL | UNKNOWN | 48.0 | 5 | 99 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7c218f01-e884-46da-8a1a-2d2db27a5ff1 |
| Jogador 1 | 3-5 | 47 | CRAFT_AND_EQUIP | UNKNOWN | 48.0 | 5 | 102 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0026786555536091328 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 48 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 3-6 | 49 | BUY | UNKNOWN | 38.0 | 5 | 115 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4518ad1d-87e7-4110-830a-96183c533201 / -— |
| Jogador 1 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 38.0 | 5 | 112 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0021735175978392363 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 51 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 3-7 | 52 | SELL | UNKNOWN | 28.0 | 5 | 125 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -07130d94-c79f-4052-b3e9-7f867421f01b |
| Jogador 1 | 3-7 | 53 | EQUIP_FROM_INVENTORY | UNKNOWN | 28.0 | 5 | 127 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0026786555536091328 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 54 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 4-1 | 55 | BUY | UNKNOWN | 28.0 | 5 | 140 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8ff9f97f-9d27-44d5-ae97-a6d618c568a1 / -— |
| Jogador 1 | 4-1 | 56 | MOVE_BENCH | UNKNOWN | 28.0 | 5 | 137 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.013306701555848122 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 57 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 4-2 | 58 | BUY | UNKNOWN | 17.0 | 6 | 150 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +5af104f2-7959-4ca5-91a9-7d44494532ea / -— |
| Jogador 1 | 4-2 | 59 | MOVE_BENCH | UNKNOWN | 17.0 | 6 | 147 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 1.1708150395861594e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 4-3 | 61 | BUY | UNKNOWN | 4.0 | 6 | 160 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6388773b-0e99-40a9-8d68-895dcf16fce6 / -— |
| Jogador 1 | 4-3 | 62 | MOVE_BENCH | UNKNOWN | 4.0 | 6 | 157 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -5.829488713970932e-08 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 63 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 4-4 | 64 | BUY | UNKNOWN | 4.0 | 6 | 168 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a7893c5d-2faa-4292-9240-f3cc5813151e / -— |
| Jogador 1 | 4-4 | 65 | MOVE_BENCH | UNKNOWN | 4.0 | 6 | 166 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004804376047104597 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 66 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 4-5 | 67 | SELL | UNKNOWN | 4.0 | 6 | 176 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a7893c5d-2faa-4292-9240-f3cc5813151e |
| Jogador 1 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 4.0 | 6 | 178 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00951949693262577 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 69 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 4-6 | 70 | SELL | UNKNOWN | 4.0 | 6 | 190 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6388773b-0e99-40a9-8d68-895dcf16fce6 |
| Jogador 1 | 4-6 | 71 | MOVE_BENCH | UNKNOWN | 4.0 | 6 | 193 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -5.829488713970932e-08 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 72 | MOVE_BENCH | UNKNOWN | 4.0 | 6 | 193 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015519553795456886 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 73 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 4-7 | 74 | SELL | UNKNOWN | 4.0 | 6 | 205 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -2fd4f2d8-6e40-439a-a96d-3e49e05779ad |
| Jogador 1 | 4-7 | 75 | CRAFT_AND_EQUIP | UNKNOWN | 4.0 | 6 | 208 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.00245321961119771 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 76 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 5-1 | 77 | BUY | UNKNOWN | 4.0 | 6 | 219 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +590d07db-5e90-4705-a7ae-96f84fd06382 / -— |
| Jogador 1 | 5-1 | 78 | MOVE_BENCH | UNKNOWN | 4.0 | 6 | 215 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0002644314372446388 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 79 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 5-2 | 80 | SELL | UNKNOWN | 4.0 | 6 | 227 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -5af104f2-7959-4ca5-91a9-7d44494532ea |
| Jogador 1 | 5-2 | 81 | EQUIP_FROM_INVENTORY | UNKNOWN | 4.0 | 6 | 230 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.002470974810421467 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 82 | CRAFT_AND_EQUIP | UNKNOWN | 4.0 | 6 | 230 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0035279516596347094 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 83 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 5-3 | 84 | CRAFT_AND_EQUIP | UNKNOWN | 4.0 | 6 | 243 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0015294067561626434 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 85 | BUY | UNKNOWN | 4.0 | 6 | 243 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +98b600a1-736b-437d-a69e-8a7f7235d9c3 / -— |
| Jogador 1 | 5-3 | 86 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 5-4 | 87 | SELL | UNKNOWN | 4.0 | 6 | 254 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -98b600a1-736b-437d-a69e-8a7f7235d9c3 |
| Jogador 1 | 5-4 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 4.0 | 6 | 257 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0004810309037566185 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 89 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 5-5 | 90 | CRAFT_AND_EQUIP | UNKNOWN | 4.0 | 6 | 270 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.003078990615904331 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 91 | CRAFT_AND_EQUIP | UNKNOWN | 4.0 | 6 | 270 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0019146604463458061 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 92 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 5-6 | 93 | PASS | UNKNOWN | 4.0 | 6 | 284 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 96 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 5-7 | 97 | PASS | UNKNOWN | 4.0 | 6 | 298 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-7 | 99 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 1 | 6-1 | 100 | EQUIP_FROM_INVENTORY | UNKNOWN | 4.0 | 6 | 311 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.0006395515520125628 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-1 | 101 | PASS | UNKNOWN | 4.0 | 6 | 311 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-1 | 103 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -24247863-54d4-4674-86e9-9a45609a440e,3a43ff36-dccd-49a7-92d8-0b01e739ea89,4518ad1d-87e7-4110-830a-96183c533201,590d07db-5e90-4705-a7ae-96f84fd06382,6465b229-8025-4e7d-94de-1cd49fa76167,8ff9f97f-9d27-44d5-ae97-a6d618c568a1 |
| Jogador 2 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.0012451701331883669 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 3 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +e0168c63-e704-4dde-8311-b514c6f4093b / -— |
| Jogador 2 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019295666366815567 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +de00430a-8a57-423c-887c-317d53c2cdd3 / -— |
| Jogador 2 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0026121039409190416 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 / -— |
| Jogador 2 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.016888165846467018 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 12 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3eefd13b-5716-4917-a616-c3589f115098 / -— |
| Jogador 2 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01785220205783844 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +561fb9a8-e987-4935-b11c-6c6104ced65d / -— |
| Jogador 2 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01411709189414978 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 18 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 2-3 | 19 | BUY | UNKNOWN | 100.0 | 4 | 14 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8c364966-f97c-4f54-b087-ddd182a9f8ea / -— |
| Jogador 2 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005808830261230469 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 21 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 2-4 | 22 | BUY | UNKNOWN | 100.0 | 4 | 19 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d1840f93-35b0-4e88-b58e-eea7267beedc / -— |
| Jogador 2 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.003941284958273172 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 24 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004208583850413561 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010058693587779999 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 27 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 2-6 | 28 | BUY | UNKNOWN | 100.0 | 5 | 33 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +97fc5647-5995-4f21-aa03-13454546919a / -— |
| Jogador 2 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 30 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008090401068329811 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 30 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 2-7 | 31 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 41 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012060891604050994 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 41 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004078392405062914 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 33 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 3-1 | 34 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 52 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.013295742683112621 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 52 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00028189810109324753 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 36 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 3-2 | 37 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 62 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.013979637064039707 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 62 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -3.8088299334049225e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 39 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 3-3 | 40 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 73 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00742639135569334 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 73 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002798499772325158 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 42 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 3-4 | 43 | SELL | UNKNOWN | 81.0 | 5 | 84 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -561fb9a8-e987-4935-b11c-6c6104ced65d |
| Jogador 2 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 86 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00019336903642397374 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 45 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 3-5 | 46 | SELL | UNKNOWN | 81.0 | 5 | 96 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3eefd13b-5716-4917-a616-c3589f115098 |
| Jogador 2 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 99 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0060137053951621056 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 48 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 3-6 | 49 | SELL | UNKNOWN | 71.0 | 5 | 109 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -de00430a-8a57-423c-887c-317d53c2cdd3 |
| Jogador 2 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 71.0 | 5 | 111 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012204239144921303 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 51 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 3-7 | 52 | SELL | UNKNOWN | 71.0 | 5 | 122 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -97fc5647-5995-4f21-aa03-13454546919a |
| Jogador 2 | 3-7 | 53 | CRAFT_AND_EQUIP | UNKNOWN | 71.0 | 5 | 125 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.005564537830650806 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 54 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 4-1 | 55 | BUY | UNKNOWN | 71.0 | 5 | 135 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +59304448-26ee-4e38-a52e-014e22ece127 / -— |
| Jogador 2 | 4-1 | 56 | MOVE_BENCH | UNKNOWN | 71.0 | 5 | 132 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -2.348860289203003e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 57 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 4-2 | 58 | MOVE_BENCH | UNKNOWN | 71.0 | 6 | 144 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0035051179584115744 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 59 | MOVE_BENCH | UNKNOWN | 71.0 | 6 | 144 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00546346977353096 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 4-3 | 61 | BUY | UNKNOWN | 71.0 | 6 | 156 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +104aaac3-252c-4c1b-9ad8-fc10a35c6cda / -— |
| Jogador 2 | 4-3 | 62 | MOVE_BENCH | UNKNOWN | 71.0 | 6 | 153 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.015524955466389656 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 63 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 4-4 | 64 | MOVE_BENCH | UNKNOWN | 71.0 | 6 | 165 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00438595749437809 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 65 | MOVE_BENCH | UNKNOWN | 71.0 | 6 | 165 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008758123964071274 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 66 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 4-5 | 67 | MOVE_BENCH | UNKNOWN | 71.0 | 6 | 176 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007283544633537531 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 71.0 | 6 | 176 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005233419593423605 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 69 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 4-6 | 70 | MOVE_BENCH | UNKNOWN | 59.0 | 6 | 186 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0013705207966268063 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 71 | MOVE_BENCH | UNKNOWN | 59.0 | 6 | 186 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.015404779464006424 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 72 | PASS | UNKNOWN | 59.0 | 6 | 186 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 73 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 4-7 | 74 | MOVE_BENCH | UNKNOWN | 59.0 | 6 | 197 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00236279284581542 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 75 | MOVE_BENCH | UNKNOWN | 59.0 | 6 | 197 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0038083179388195276 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 76 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 5-1 | 77 | MOVE_BENCH | UNKNOWN | 59.0 | 6 | 207 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005900534335523844 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 78 | MOVE_BENCH | UNKNOWN | 59.0 | 6 | 207 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007619472686201334 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 79 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 5-2 | 80 | SELL | UNKNOWN | 45.0 | 6 | 217 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -104aaac3-252c-4c1b-9ad8-fc10a35c6cda |
| Jogador 2 | 5-2 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 45.0 | 6 | 220 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.00468828808516264 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 82 | CRAFT_AND_EQUIP | UNKNOWN | 45.0 | 6 | 220 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.004206714686006308 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 83 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 5-3 | 84 | BUY | UNKNOWN | 45.0 | 6 | 230 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +af98a89b-ee97-45ce-972a-3f41e280b6b2 / -— |
| Jogador 2 | 5-3 | 85 | MOVE_BENCH | UNKNOWN | 45.0 | 6 | 227 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00046102635678835213 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 86 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 5-4 | 87 | SELL | UNKNOWN | 29.0 | 6 | 238 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -e0168c63-e704-4dde-8311-b514c6f4093b |
| Jogador 2 | 5-4 | 88 | EQUIP_FROM_INVENTORY | UNKNOWN | 29.0 | 6 | 239 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0013117119669914246 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 89 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 5-5 | 90 | EQUIP_FROM_INVENTORY | UNKNOWN | 29.0 | 6 | 250 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0008091371273621917 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 91 | CRAFT_AND_EQUIP | UNKNOWN | 29.0 | 6 | 250 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0015294067561626434 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 92 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 5-6 | 93 | BUY | UNKNOWN | 29.0 | 6 | 261 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +7f9f3188-2482-4518-9fd2-34f0ea1527a9 / -— |
| Jogador 2 | 5-6 | 94 | MOVE_BENCH | UNKNOWN | 29.0 | 6 | 258 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00704268179833889 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 95 | MOVE_BENCH | UNKNOWN | 29.0 | 6 | 258 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0023872102610766888 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 96 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 5-7 | 97 | SELL | UNKNOWN | 29.0 | 6 | 268 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -d1840f93-35b0-4e88-b58e-eea7267beedc |
| Jogador 2 | 5-7 | 98 | CRAFT_AND_EQUIP | UNKNOWN | 29.0 | 6 | 270 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.005781898275017738 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-7 | 99 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 6-1 | 100 | EQUIP_FROM_INVENTORY | UNKNOWN | 29.0 | 6 | 280 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.014770403504371643 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 101 | CRAFT_AND_EQUIP | UNKNOWN | 29.0 | 6 | 280 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0009256241610273719 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 102 | CRAFT_AND_EQUIP | UNKNOWN | 29.0 | 6 | 280 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0030369169544428587 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 103 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 6-2 | 104 | PASS | UNKNOWN | 29.0 | 6 | 292 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 107 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 6-3 | 108 | PASS | UNKNOWN | 29.0 | 6 | 304 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.00622300012037158 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-3 | 111 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 6-4 | 112 | PASS | UNKNOWN | 29.0 | 6 | 316 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006189183797687292 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-4 | 115 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 6-5 | 116 | PASS | UNKNOWN | 29.0 | 6 | 327 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006189183797687292 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-5 | 119 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 6-6 | 120 | BUY | UNKNOWN | 29.0 | 7 | 340 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +d47034a1-8b51-4b82-b1b4-5f2aee8f959a / -— |
| Jogador 2 | 6-6 | 121 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 337 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.016119515523314476 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-6 | 122 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 337 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006000000052154064 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-6 | 123 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 6-7 | 124 | BUY | UNKNOWN | 29.0 | 7 | 351 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +5184a53b-fca3-448c-b5ab-7daa37b0c259 / -— |
| Jogador 2 | 6-7 | 125 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 348 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01611451245844364 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-7 | 126 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 348 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00038298885920085013 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-7 | 127 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 7-1 | 128 | EQUIP_FROM_INVENTORY | UNKNOWN | 29.0 | 7 | 361 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.00032142666168510914 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 7-1 | 129 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 361 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 6.515310957411202e-08 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 7-1 | 130 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 361 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00039698072941973805 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 7-1 | 131 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 2 | 7-2 | 132 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 375 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.016689805313944817 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 7-2 | 133 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 375 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006000000052154064 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 7-2 | 134 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 375 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.022689804434776306 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 7-2 | 135 | MOVE_BENCH | UNKNOWN | 29.0 | 7 | 375 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00039698072941973805 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 7-2 | 136 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.025681883096694946 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 3 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007957697845995426 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +405de1b8-45c1-4b7f-b044-f12b819507c3 / -— |
| Jogador 3 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0002267426170874387 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ab6084b0-65df-4a70-8591-687b320d98b6 / -— |
| Jogador 3 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009305008687078953 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 12 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c70251e8-af44-4466-808f-d49e9e5f57e9 / -— |
| Jogador 3 | 2-1 | 14 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +70d8224e-5996-4629-b4f6-761ef5f01525 / -— |
| Jogador 3 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 2-2 | 16 | BUY | UNKNOWN | 94.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +8a68772c-3f02-4f2e-882b-4fa69fbb6750 / -— |
| Jogador 3 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 4 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010768619365990162 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 18 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 2-3 | 19 | BUY | UNKNOWN | 94.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +29f10cb7-6575-47ca-b583-057992a08253 / -— |
| Jogador 3 | 2-3 | 20 | BUY | UNKNOWN | 94.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +475e5206-4f54-4bbb-9db9-99d1895f0887 / -— |
| Jogador 3 | 2-3 | 21 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 2-4 | 22 | BUY | UNKNOWN | 94.0 | 4 | 12 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +4c8a9a18-68d8-4672-a96d-bb09816257dc / -— |
| Jogador 3 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 9 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0001736423437250778 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 24 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 2-5 | 25 | BUY | UNKNOWN | 94.0 | 4 | 15 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +cdb48eea-209d-4833-9a68-79df61990332 / -— |
| Jogador 3 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 12 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00025563425151631236 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 27 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 2-6 | 28 | BUY | UNKNOWN | 88.0 | 5 | 18 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +d97b6383-1870-48d1-a9b8-6a8ce153c9ce / -— |
| Jogador 3 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 16 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004285647068172693 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 30 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 2-7 | 31 | BUY | UNKNOWN | 83.0 | 5 | 23 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005003880709409714 | 0.0 | 0.0 | +79786887-d318-4836-b2f0-c0f03e86cbe5 / -— |
| Jogador 3 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 20 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014559468254446983 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 33 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 3-1 | 34 | BUY | UNKNOWN | 83.0 | 5 | 28 | 2 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c3f8419e-a450-4247-bb65-8de8dba1c8ee / -— |
| Jogador 3 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 25 | 2 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001778741949237883 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 36 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 3-2 | 37 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 33 | 3 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002270574914291501 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 33 | 3 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.000448313367087394 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 39 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 3-3 | 40 | SELL | UNKNOWN | 83.0 | 5 | 43 | 4 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -ab6084b0-65df-4a70-8591-687b320d98b6 |
| Jogador 3 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 45 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0007091204170137644 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 42 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 3-4 | 43 | BUY | UNKNOWN | 83.0 | 5 | 56 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +fe8191d8-bc21-499a-aff7-31c3ca9b2e64 / -— |
| Jogador 3 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 54 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002270574914291501 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 45 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 3-5 | 46 | SELL | UNKNOWN | 83.0 | 5 | 65 | 5 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -fe8191d8-bc21-499a-aff7-31c3ca9b2e64 |
| Jogador 3 | 3-5 | 47 | SELL | UNKNOWN | 83.0 | 5 | 67 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -70d8224e-5996-4629-b4f6-761ef5f01525 |
| Jogador 3 | 3-5 | 48 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 3-6 | 49 | SELL | UNKNOWN | 83.0 | 5 | 81 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -475e5206-4f54-4bbb-9db9-99d1895f0887 |
| Jogador 3 | 3-6 | 50 | SELL | UNKNOWN | 83.0 | 5 | 83 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -d97b6383-1870-48d1-a9b8-6a8ce153c9ce |
| Jogador 3 | 3-6 | 51 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 3-7 | 52 | SELL | UNKNOWN | 73.0 | 5 | 95 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c3f8419e-a450-4247-bb65-8de8dba1c8ee |
| Jogador 3 | 3-7 | 53 | SELL | UNKNOWN | 73.0 | 5 | 98 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -29f10cb7-6575-47ca-b583-057992a08253 |
| Jogador 3 | 3-7 | 54 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 4-1 | 55 | SELL | UNKNOWN | 73.0 | 5 | 111 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4c8a9a18-68d8-4672-a96d-bb09816257dc |
| Jogador 3 | 4-1 | 56 | SELL | UNKNOWN | 73.0 | 5 | 114 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -cdb48eea-209d-4833-9a68-79df61990332 |
| Jogador 3 | 4-1 | 57 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 4-2 | 58 | BUY | UNKNOWN | 62.0 | 6 | 128 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0534477f-2ff8-47a7-b71b-1a1d5430589e / -— |
| Jogador 3 | 4-2 | 59 | BUY | UNKNOWN | 62.0 | 6 | 125 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +974a1c04-fd6f-4b0c-9c56-6507bb8bbfa0 / -— |
| Jogador 3 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 4-3 | 61 | BUY | UNKNOWN | 62.0 | 6 | 134 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +395ae945-c8a2-4d80-98a4-5eb6887b8f78 / -— |
| Jogador 3 | 4-3 | 62 | BUY | UNKNOWN | 62.0 | 6 | 130 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3f488391-7117-4e28-b6cc-7416722351d4 / -— |
| Jogador 3 | 4-3 | 63 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 4-4 | 64 | BUY | UNKNOWN | 62.0 | 6 | 139 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f4173576-aa2e-4a93-94ec-ecd49d90d2b7 / -— |
| Jogador 3 | 4-4 | 65 | BUY | UNKNOWN | 62.0 | 6 | 136 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +bb2e33e3-fe6f-4344-b113-aeba7ace7a2d / -— |
| Jogador 3 | 4-4 | 66 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 4-5 | 67 | BUY | UNKNOWN | 62.0 | 6 | 145 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +d53646ff-bb49-4f82-b761-faa4657f01cc / -— |
| Jogador 3 | 4-5 | 68 | CRAFT_AND_EQUIP | UNKNOWN | 62.0 | 6 | 142 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -6.148082320578396e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 69 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 4-6 | 70 | BUY | UNKNOWN | 62.0 | 6 | 154 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +31ea6d79-501d-4f2a-821d-7058334be82f / -— |
| Jogador 3 | 4-6 | 71 | CRAFT_AND_EQUIP | UNKNOWN | 62.0 | 6 | 151 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0007062928634695709 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 72 | CRAFT_AND_EQUIP | UNKNOWN | 62.0 | 6 | 151 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.003403622889891267 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 73 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 4-7 | 74 | BUY | UNKNOWN | 50.0 | 6 | 161 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +c65dacb1-5745-49d1-b7d4-e45d8e24aa84 / -— |
| Jogador 3 | 4-7 | 75 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 158 | 5 | 24.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.002708155196160078 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 76 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 5-1 | 77 | SELL | UNKNOWN | 50.0 | 6 | 168 | 5 | 24.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -bb2e33e3-fe6f-4344-b113-aeba7ace7a2d |
| Jogador 3 | 5-1 | 78 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 170 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.001190862967632711 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 79 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 5-2 | 80 | BUY | UNKNOWN | 34.0 | 6 | 181 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +5416d773-cb2c-442a-8ee9-0d46d22c2087 / -— |
| Jogador 3 | 5-2 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 34.0 | 6 | 179 | 5 | 24.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.005772862583398819 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 82 | CRAFT_AND_EQUIP | UNKNOWN | 34.0 | 6 | 179 | 5 | 24.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0038386883679777384 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 83 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 5-3 | 84 | SELL | UNKNOWN | 19.0 | 6 | 190 | 5 | 24.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0010000000474974513 | 0.0 | 0.0 | +— / -974a1c04-fd6f-4b0c-9c56-6507bb8bbfa0 |
| Jogador 3 | 5-3 | 85 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 192 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014152312651276588 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 86 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 5-4 | 87 | SELL | UNKNOWN | 19.0 | 6 | 203 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -405de1b8-45c1-4b7f-b044-f12b819507c3 |
| Jogador 3 | 5-4 | 88 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 205 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006000000052154064 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-4 | 89 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 5-5 | 90 | SELL | UNKNOWN | 19.0 | 6 | 216 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -5416d773-cb2c-442a-8ee9-0d46d22c2087 |
| Jogador 3 | 5-5 | 91 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 218 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0007694367086514831 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 92 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 5-6 | 93 | SELL | UNKNOWN | 4.0 | 6 | 229 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -0534477f-2ff8-47a7-b71b-1a1d5430589e |
| Jogador 3 | 5-6 | 94 | SELL | UNKNOWN | 4.0 | 6 | 232 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -d53646ff-bb49-4f82-b761-faa4657f01cc |
| Jogador 3 | 5-6 | 95 | SELL | UNKNOWN | 4.0 | 6 | 235 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c65dacb1-5745-49d1-b7d4-e45d8e24aa84 |
| Jogador 3 | 5-6 | 96 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 5-7 | 97 | SELL | UNKNOWN | 4.0 | 6 | 249 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f4173576-aa2e-4a93-94ec-ecd49d90d2b7 |
| Jogador 3 | 5-7 | 98 | EQUIP_FROM_INVENTORY | UNKNOWN | 4.0 | 6 | 252 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.00034652184695005417 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 99 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 3 | 6-1 | 100 | EQUIP_FROM_INVENTORY | UNKNOWN | 4.0 | 6 | 262 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0004887281684204936 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 101 | EQUIP_FROM_INVENTORY | UNKNOWN | 4.0 | 6 | 262 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.003654347499832511 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 102 | EQUIP_FROM_INVENTORY | UNKNOWN | 4.0 | 6 | 262 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.00482055451720953 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 103 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -31ea6d79-501d-4f2a-821d-7058334be82f,36f58657-5835-4389-95e9-a7d26464c2aa,395ae945-c8a2-4d80-98a4-5eb6887b8f78,3f488391-7117-4e28-b6cc-7416722351d4,54a7d128-a897-4695-8240-9583c367fe28,79786887-d318-4836-b2f0-c0f03e86cbe5,8a68772c-3f02-4f2e-882b-4fa69fbb6750,c70251e8-af44-4466-808f-d49e9e5f57e9 |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.025681883096694946 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 3 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +95829f2e-ad17-448d-a385-fdcf81872dc8 / -— |
| Jogador 4 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007957697845995426 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a19fc47b-fc81-49b2-bc25-d25d58b8deef / -— |
| Jogador 4 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015382981859147549 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +df71e10d-846b-4b12-8eb4-53633834303f / -— |
| Jogador 4 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 12 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +838eb81f-88a4-41a2-b2e5-7d6784d86773 / -— |
| Jogador 4 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015743037685751915 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 2-2 | 16 | BUY | UNKNOWN | 96.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +4e00fb2f-75c1-4580-bd09-cb73c31af01f / -— |
| Jogador 4 | 2-2 | 17 | BUY | UNKNOWN | 96.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +e989a0cc-848a-4c45-b153-315877aee8f7 / -— |
| Jogador 4 | 2-2 | 18 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 2-3 | 19 | BUY | UNKNOWN | 91.0 | 4 | 11 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +9db562a0-c8a9-4291-8623-b7b6afbf2606 / -— |
| Jogador 4 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012174761854112148 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 21 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 2-4 | 22 | BUY | UNKNOWN | 91.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +0b62545c-1de0-47d8-bb4c-119f7e1526b3 / -— |
| Jogador 4 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 13 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0037010572850704193 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 24 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0037010572850704193 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 27 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 2-6 | 28 | BUY | UNKNOWN | 91.0 | 5 | 28 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a / -— |
| Jogador 4 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 25 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012174761854112148 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 30 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 2-7 | 31 | BUY | UNKNOWN | 91.0 | 5 | 34 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +5e247068-fe03-467e-9e7d-ab85ade7fdae / -— |
| Jogador 4 | 2-7 | 32 | BUY | UNKNOWN | 91.0 | 5 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +764470bb-9820-4e49-98f9-5a5f0ce5ca8f / -— |
| Jogador 4 | 2-7 | 33 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 3-1 | 34 | BUY | UNKNOWN | 91.0 | 5 | 39 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +31aa0a5f-4d66-48c2-b6d4-b76ac220c752 / -— |
| Jogador 4 | 3-1 | 35 | BUY | UNKNOWN | 91.0 | 5 | 36 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +6bbf1aa9-e129-45c6-8668-699425d97c5d / -— |
| Jogador 4 | 3-1 | 36 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 3-2 | 37 | PASS | UNKNOWN | 81.0 | 5 | 42 | 4 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 39 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 3-3 | 40 | PASS | UNKNOWN | 81.0 | 5 | 52 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 42 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 3-4 | 43 | SELL | UNKNOWN | 71.0 | 5 | 62 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -764470bb-9820-4e49-98f9-5a5f0ce5ca8f |
| Jogador 4 | 3-4 | 44 | BUY | UNKNOWN | 71.0 | 5 | 63 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +7fd03119-ac82-49e1-b3bb-3a0caa31011f / -— |
| Jogador 4 | 3-4 | 45 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 3-5 | 46 | SELL | UNKNOWN | 71.0 | 5 | 71 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -df71e10d-846b-4b12-8eb4-53633834303f |
| Jogador 4 | 3-5 | 47 | BUY | UNKNOWN | 71.0 | 5 | 73 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +40f2a32f-1ace-4700-8a79-e6b5d3212036 / -— |
| Jogador 4 | 3-5 | 48 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 3-6 | 49 | SELL | UNKNOWN | 71.0 | 5 | 82 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -40f2a32f-1ace-4700-8a79-e6b5d3212036 |
| Jogador 4 | 3-6 | 50 | SELL | UNKNOWN | 71.0 | 5 | 84 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -e989a0cc-848a-4c45-b153-315877aee8f7 |
| Jogador 4 | 3-6 | 51 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 3-7 | 52 | SELL | UNKNOWN | 61.0 | 5 | 96 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a19fc47b-fc81-49b2-bc25-d25d58b8deef |
| Jogador 4 | 3-7 | 53 | SELL | UNKNOWN | 61.0 | 5 | 98 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7fd03119-ac82-49e1-b3bb-3a0caa31011f |
| Jogador 4 | 3-7 | 54 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 4-1 | 55 | SELL | UNKNOWN | 61.0 | 5 | 110 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6bbf1aa9-e129-45c6-8668-699425d97c5d |
| Jogador 4 | 4-1 | 56 | SELL | UNKNOWN | 61.0 | 5 | 112 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -5e247068-fe03-467e-9e7d-ab85ade7fdae |
| Jogador 4 | 4-1 | 57 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 4-2 | 58 | BUY | UNKNOWN | 61.0 | 6 | 126 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +4363594b-375b-45d4-9b1a-0c1ab96367a1 / -— |
| Jogador 4 | 4-2 | 59 | BUY | UNKNOWN | 61.0 | 6 | 124 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +090f2ba6-5514-49ba-a80d-a0711cd06245 / -— |
| Jogador 4 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 4-3 | 61 | BUY | UNKNOWN | 49.0 | 6 | 131 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +26462e09-ab6e-4b87-85a8-6bda974b0c45 / -— |
| Jogador 4 | 4-3 | 62 | BUY | UNKNOWN | 49.0 | 6 | 128 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7bcf9a7f-a7c9-44a7-9d12-e1ba998b23ed / -— |
| Jogador 4 | 4-3 | 63 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 4-4 | 64 | BUY | UNKNOWN | 37.0 | 6 | 136 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +b837d2e1-b93f-4cc2-b9b8-7c3e3582f4e9 / -— |
| Jogador 4 | 4-4 | 65 | BUY | UNKNOWN | 37.0 | 6 | 134 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +ea88d306-ae6b-4dbe-b559-3371ba39613a / -— |
| Jogador 4 | 4-4 | 66 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 4-5 | 67 | BUY | UNKNOWN | 37.0 | 6 | 143 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +d1f19609-8b5f-489d-a2cf-d015fe7ed27e / -— |
| Jogador 4 | 4-5 | 68 | SELL | UNKNOWN | 37.0 | 6 | 140 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -b837d2e1-b93f-4cc2-b9b8-7c3e3582f4e9 |
| Jogador 4 | 4-5 | 69 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 4-6 | 70 | BUY | UNKNOWN | 25.0 | 6 | 153 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +8aa832ec-4c09-43bd-ae21-baf7268e468d / -— |
| Jogador 4 | 4-6 | 71 | SELL | UNKNOWN | 25.0 | 6 | 150 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -ea88d306-ae6b-4dbe-b559-3371ba39613a |
| Jogador 4 | 4-6 | 72 | SELL | UNKNOWN | 25.0 | 6 | 152 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7bcf9a7f-a7c9-44a7-9d12-e1ba998b23ed |
| Jogador 4 | 4-6 | 73 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 4-7 | 74 | SELL | UNKNOWN | 13.0 | 6 | 166 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8aa832ec-4c09-43bd-ae21-baf7268e468d |
| Jogador 4 | 4-7 | 75 | MOVE_BENCH | UNKNOWN | 13.0 | 6 | 169 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015299632214009762 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 76 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 4 | 5-1 | 77 | SELL | UNKNOWN | 13.0 | 6 | 180 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -838eb81f-88a4-41a2-b2e5-7d6784d86773 |
| Jogador 4 | 5-1 | 78 | SELL | UNKNOWN | 13.0 | 6 | 181 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0b62545c-1de0-47d8-bb4c-119f7e1526b3 |
| Jogador 4 | 5-1 | 79 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -090f2ba6-5514-49ba-a80d-a0711cd06245,26462e09-ab6e-4b87-85a8-6bda974b0c45,31aa0a5f-4d66-48c2-b6d4-b76ac220c752,4363594b-375b-45d4-9b1a-0c1ab96367a1,4e00fb2f-75c1-4580-bd09-cb73c31af01f,95829f2e-ad17-448d-a385-fdcf81872dc8,9614eae9-6f31-48db-a3be-9b4b2c5034c8,9db562a0-c8a9-4291-8623-b7b6afbf2606,b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a,d1f19609-8b5f-489d-a2cf-d015fe7ed27e |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.023252759128808975 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 3 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +df7d3860-9b2e-45ed-b564-281d95e64e82 / -— |
| Jogador 5 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00010927611583610997 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4a7ac9c5-c110-4566-80e5-25d9e6033799 / -— |
| Jogador 5 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00290195201523602 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4c71fb0c-00db-4e1e-8563-2ca901248b7f / -— |
| Jogador 5 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015336422249674797 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 12 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +df330dae-9fc1-440f-896d-a733d052e5ba / -— |
| Jogador 5 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.000986928353086114 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 15 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 2-2 | 16 | BUY | UNKNOWN | 94.0 | 4 | 7 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0debca82-3a2a-44ba-af48-83211d5e5243 / -— |
| Jogador 5 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 4 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00023510314349550754 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 18 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 2-3 | 19 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 10 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00023510314349550754 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 10 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 21 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 2-4 | 22 | MOVE_BENCH | UNKNOWN | 84.0 | 4 | 17 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00023510314349550754 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 84.0 | 4 | 17 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00023510314349550754 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 24 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 84.0 | 4 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0007463658112101257 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 84.0 | 4 | 24 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014835124835371971 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 27 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 2-6 | 28 | BUY | UNKNOWN | 78.0 | 5 | 32 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008454401977360249 | 0.0 | 0.0 | +ae570779-3ae8-49b3-acdb-607fc512fcea / -— |
| Jogador 5 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 78.0 | 5 | 30 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002768934646155685 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 30 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 2-7 | 31 | BUY | UNKNOWN | 72.0 | 5 | 40 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +c5593e47-f48a-4362-b230-dfa3d7d36ec9 / -— |
| Jogador 5 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 39 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012675539590418339 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 33 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 3-1 | 34 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 49 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013490268029272556 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 49 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00023951538605615497 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 36 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 3-2 | 37 | BUY | UNKNOWN | 62.0 | 5 | 61 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +35a674f6-a230-480b-a93f-f7ec76d78658 / -— |
| Jogador 5 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 62.0 | 5 | 59 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014698021113872528 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 39 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 3-3 | 40 | BUY | UNKNOWN | 52.0 | 5 | 72 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a12781fd-4d61-4c7e-b439-a6e62bd48dfe / -— |
| Jogador 5 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 52.0 | 5 | 69 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.002627854933962226 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 42 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 3-4 | 43 | BUY | UNKNOWN | 43.0 | 5 | 82 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3a11170d-1b8e-4316-ad59-9a7e60071f12 / -— |
| Jogador 5 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 80 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 45 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 3-5 | 46 | SELL | UNKNOWN | 43.0 | 5 | 93 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c5593e47-f48a-4362-b230-dfa3d7d36ec9 |
| Jogador 5 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 94 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002627854933962226 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 48 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 3-6 | 49 | SELL | UNKNOWN | 34.0 | 5 | 107 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4c71fb0c-00db-4e1e-8563-2ca901248b7f |
| Jogador 5 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 34.0 | 5 | 109 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.014463597908616066 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 51 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 3-7 | 52 | SELL | UNKNOWN | 34.0 | 5 | 120 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3a11170d-1b8e-4316-ad59-9a7e60071f12 |
| Jogador 5 | 3-7 | 53 | MOVE_BENCH | UNKNOWN | 34.0 | 5 | 122 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 54 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 4-1 | 55 | SELL | UNKNOWN | 34.0 | 5 | 132 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -35a674f6-a230-480b-a93f-f7ec76d78658 |
| Jogador 5 | 4-1 | 56 | MOVE_BENCH | UNKNOWN | 34.0 | 5 | 134 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01527330931276083 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 57 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 4-2 | 58 | BUY | UNKNOWN | 23.0 | 6 | 144 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d9fdb961-a3e3-4e39-9970-e46ffd59fc3b / -— |
| Jogador 5 | 4-2 | 59 | MOVE_BENCH | UNKNOWN | 23.0 | 6 | 140 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.002449444029480219 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 5 | 4-3 | 61 | BUY | UNKNOWN | 10.0 | 6 | 151 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +72c247af-bdc3-410c-98dd-dd72b56f2818 / -— |
| Jogador 5 | 4-3 | 62 | MOVE_BENCH | UNKNOWN | 10.0 | 6 | 148 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01507021114230156 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 63 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -0debca82-3a2a-44ba-af48-83211d5e5243,4a7ac9c5-c110-4566-80e5-25d9e6033799,72c247af-bdc3-410c-98dd-dd72b56f2818,a12781fd-4d61-4c7e-b439-a6e62bd48dfe,ae570779-3ae8-49b3-acdb-607fc512fcea,d9fdb961-a3e3-4e39-9970-e46ffd59fc3b,df330dae-9fc1-440f-896d-a733d052e5ba,df7d3860-9b2e-45ed-b564-281d95e64e82,f9c418e0-f8aa-4492-8b97-8855ce3af370 |
| Jogador 6 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.006626097485423088 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 3 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 / -— |
| Jogador 6 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00013693237269762903 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f29b0444-8dd6-44a6-9a04-824febf737a0 / -— |
| Jogador 6 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +c19cf6a8-c66e-4670-b0fc-fb83453f22e7 / -— |
| Jogador 6 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019072314724326134 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 12 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +75005e9c-56d1-48d6-815e-573e489e3dd7 / -— |
| Jogador 6 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006832475773990154 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +43da0d73-facd-488b-b856-94e9496a97f9 / -— |
| Jogador 6 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000860844214912504 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 18 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 2-3 | 19 | BUY | UNKNOWN | 100.0 | 4 | 12 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 / -— |
| Jogador 6 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 10 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007863485254347324 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 21 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 2-4 | 22 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.014695852994918823 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0010677498066797853 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 24 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 2-5 | 25 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 25 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015195087529718876 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 25 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00645276065915823 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 27 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 2-6 | 28 | BUY | UNKNOWN | 100.0 | 5 | 34 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +53bbd605-d60b-4555-b5e8-29f1cfbb83b4 / -— |
| Jogador 6 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 32 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012219410389661789 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 30 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 2-7 | 31 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 43 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012104135006666183 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 43 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 33 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 3-1 | 34 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 54 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010530976578593254 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00899212434887886 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 36 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 3-2 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 68 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 68 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 39 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 3-3 | 40 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 82 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 82 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004992123693227768 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 42 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 3-4 | 43 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 96 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0125309769064188 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 96 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 45 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 3-5 | 46 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 109 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008530976250767708 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 109 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00716401869431138 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 48 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 3-6 | 49 | SELL | UNKNOWN | 100.0 | 5 | 123 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c19cf6a8-c66e-4670-b0fc-fb83453f22e7 |
| Jogador 6 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 125 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 51 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 3-7 | 52 | SELL | UNKNOWN | 100.0 | 5 | 139 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 |
| Jogador 6 | 3-7 | 53 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 141 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 54 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 4-1 | 55 | SELL | UNKNOWN | 100.0 | 5 | 154 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 |
| Jogador 6 | 4-1 | 56 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 5 | 156 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0027062930166721344 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 57 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 4-2 | 58 | BUY | UNKNOWN | 100.0 | 6 | 170 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7fd8b302-97aa-4373-94f4-adfcad477ed2 / -— |
| Jogador 6 | 4-2 | 59 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 167 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.016406549140810966 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 4-3 | 61 | BUY | UNKNOWN | 100.0 | 6 | 181 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +03e5f6e4-e80d-49c1-b5bb-e5b158d96f51 / -— |
| Jogador 6 | 4-3 | 62 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 177 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002223644405603409 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 63 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 4-4 | 64 | BUY | UNKNOWN | 89.0 | 6 | 187 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +e4764e13-e26d-4358-980a-c7c625e26726 / -— |
| Jogador 6 | 4-4 | 65 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 184 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00021499660215340555 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 66 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 4-5 | 67 | BUY | UNKNOWN | 89.0 | 6 | 194 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +45da6d00-829e-4e2e-a1a5-318498fd007b / -— |
| Jogador 6 | 4-5 | 68 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 192 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.009515147656202316 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 69 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 4-6 | 70 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 203 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.009707889519631863 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 71 | MOVE_BENCH | UNKNOWN | 89.0 | 6 | 203 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00020478718215599656 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 72 | PASS | UNKNOWN | 89.0 | 6 | 203 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 73 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 4-7 | 74 | SELL | UNKNOWN | 77.0 | 6 | 213 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -45da6d00-829e-4e2e-a1a5-318498fd007b |
| Jogador 6 | 4-7 | 75 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 215 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015907559543848038 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 76 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 5-1 | 77 | SELL | UNKNOWN | 77.0 | 6 | 225 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -f29b0444-8dd6-44a6-9a04-824febf737a0 |
| Jogador 6 | 5-1 | 78 | EQUIP_FROM_INVENTORY | UNKNOWN | 77.0 | 6 | 227 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.002470974810421467 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 79 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 5-2 | 80 | SELL | UNKNOWN | 77.0 | 6 | 238 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -7fd8b302-97aa-4373-94f4-adfcad477ed2 |
| Jogador 6 | 5-2 | 81 | BUY | UNKNOWN | 77.0 | 6 | 241 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +0a6546e5-8a3b-461e-ad5d-3dbd49f21e2c / -— |
| Jogador 6 | 5-2 | 82 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 238 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017319454345852137 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 83 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 5-3 | 84 | SELL | UNKNOWN | 62.0 | 6 | 248 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -03e5f6e4-e80d-49c1-b5bb-e5b158d96f51 |
| Jogador 6 | 5-3 | 85 | EQUIP_FROM_INVENTORY | UNKNOWN | 62.0 | 6 | 252 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.002470974810421467 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 86 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 5-4 | 87 | BUY | UNKNOWN | 47.0 | 6 | 263 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6c338d19-b3d3-49a7-b61e-4732249ee457 / -— |
| Jogador 6 | 5-4 | 88 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 259 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00026927131693810225 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 89 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 5-5 | 90 | SELL | UNKNOWN | 47.0 | 6 | 270 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0a6546e5-8a3b-461e-ad5d-3dbd49f21e2c |
| Jogador 6 | 5-5 | 91 | EQUIP_FROM_INVENTORY | UNKNOWN | 47.0 | 6 | 273 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.002470974810421467 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 92 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 5-6 | 93 | CRAFT_AND_EQUIP | UNKNOWN | 47.0 | 6 | 284 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0008091371273621917 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 94 | CRAFT_AND_EQUIP | UNKNOWN | 47.0 | 6 | 284 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.004689707420766354 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 95 | CRAFT_AND_EQUIP | UNKNOWN | 47.0 | 6 | 284 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0004810309037566185 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 96 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 5-7 | 97 | BUY | UNKNOWN | 32.0 | 6 | 295 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +2b89bd83-8449-4c63-9da2-62a46c68bdf5 / -— |
| Jogador 6 | 5-7 | 98 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 292 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00026927131693810225 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 99 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 6-1 | 100 | EQUIP_FROM_INVENTORY | UNKNOWN | 32.0 | 6 | 303 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.004483742639422417 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 101 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 303 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006276000756770372 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 102 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 303 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 103 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 6-2 | 104 | SELL | UNKNOWN | 32.0 | 6 | 314 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -2b89bd83-8449-4c63-9da2-62a46c68bdf5 |
| Jogador 6 | 6-2 | 105 | EQUIP_FROM_INVENTORY | UNKNOWN | 32.0 | 6 | 317 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.007087882608175278 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 106 | CRAFT_AND_EQUIP | UNKNOWN | 32.0 | 6 | 317 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.002058475511148572 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 107 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 6-3 | 108 | CRAFT_AND_EQUIP | UNKNOWN | 32.0 | 6 | 328 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0019985574763268232 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 109 | CRAFT_AND_EQUIP | UNKNOWN | 32.0 | 6 | 328 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.004531719721853733 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 110 | BUY | UNKNOWN | 32.0 | 6 | 328 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8538e488-6f36-433a-b261-73626f24bb07 / -— |
| Jogador 6 | 6-3 | 111 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 6-4 | 112 | SELL | UNKNOWN | 32.0 | 6 | 336 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -8538e488-6f36-433a-b261-73626f24bb07 |
| Jogador 6 | 6-4 | 113 | BUY | UNKNOWN | 32.0 | 6 | 339 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +5098782d-1ec1-4a5b-a435-f3c84ab1be0d / -— |
| Jogador 6 | 6-4 | 114 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 336 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -4.6451887669718417e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 115 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 6-5 | 116 | SELL | UNKNOWN | 32.0 | 6 | 347 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -e4764e13-e26d-4358-980a-c7c625e26726 |
| Jogador 6 | 6-5 | 117 | EQUIP_FROM_INVENTORY | UNKNOWN | 32.0 | 6 | 350 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.007087882608175278 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 118 | EQUIP_FROM_INVENTORY | UNKNOWN | 32.0 | 6 | 350 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.002058475511148572 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 119 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 6-6 | 120 | EQUIP_FROM_INVENTORY | UNKNOWN | 15.0 | 7 | 361 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.0019985574763268232 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 121 | BUY | UNKNOWN | 15.0 | 7 | 361 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +87902519-e44a-4d4c-9956-ac5aedc9b0c6 / -— |
| Jogador 6 | 6-6 | 122 | MOVE_BENCH | UNKNOWN | 15.0 | 7 | 356 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0005499324761331081 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 123 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 6-7 | 124 | BUY | UNKNOWN | 15.0 | 7 | 367 | 5 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +bfff6629-3ccc-4136-82a4-319a2fc5350e / -— |
| Jogador 6 | 6-7 | 125 | MOVE_BENCH | UNKNOWN | 15.0 | 7 | 365 | 5 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.001726209418848157 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 126 | MOVE_BENCH | UNKNOWN | 15.0 | 7 | 365 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006551424972712994 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 127 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 6 | 7-1 | 128 | EQUIP_FROM_INVENTORY | UNKNOWN | 15.0 | 7 | 376 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.007267523556947708 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 129 | MOVE_BENCH | UNKNOWN | 15.0 | 7 | 376 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001217550365254283 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 130 | MOVE_BENCH | UNKNOWN | 15.0 | 7 | 376 | 5 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009346194565296173 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 131 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -43da0d73-facd-488b-b856-94e9496a97f9,5098782d-1ec1-4a5b-a435-f3c84ab1be0d,53bbd605-d60b-4555-b5e8-29f1cfbb83b4,698cc451-66f5-4a58-901b-20de596311c9,6c338d19-b3d3-49a7-b61e-4732249ee457,75005e9c-56d1-48d6-815e-573e489e3dd7,87902519-e44a-4d4c-9956-ac5aedc9b0c6,bfff6629-3ccc-4136-82a4-319a2fc5350e |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.00916248094290495 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 3 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b21d3fc8-71ce-4669-b0ba-931c6e11cb69 / -— |
| Jogador 7 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0025833987165242434 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +42edb83f-b613-45e2-95e2-d603ddf9d104 / -— |
| Jogador 7 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 5.808613423141651e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +d4c65b41-a22a-4d60-8a70-547d539e4903 / -— |
| Jogador 7 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011759456247091293 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 12 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 7 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +de82e676-8d8b-4437-958e-a8398a3cfade / -— |
| Jogador 7 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0047717951238155365 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 2-2 | 16 | BUY | UNKNOWN | 94.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +0cf5c315-d2f3-4854-a95b-07912b83ea81 / -— |
| Jogador 7 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00879499688744545 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 18 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 2-3 | 19 | BUY | UNKNOWN | 88.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +3ffefe44-52ff-4118-83fb-ae8237b6caa0 / -— |
| Jogador 7 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 21 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 2-4 | 22 | BUY | UNKNOWN | 83.0 | 4 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +fb7c0635-9f86-4c1e-b354-37372f84d656 / -— |
| Jogador 7 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 83.0 | 4 | 14 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.003452996024861932 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 24 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 2-5 | 25 | BUY | UNKNOWN | 83.0 | 4 | 21 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +599caeca-96ef-4308-b6cd-f65b005879e2 / -— |
| Jogador 7 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 83.0 | 4 | 19 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.012275861576199532 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 27 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 2-6 | 28 | BUY | UNKNOWN | 77.0 | 5 | 26 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6c691ca5-c042-46de-8d64-493514f2d793 / -— |
| Jogador 7 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 23 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008211713284254074 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 30 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 2-7 | 31 | BUY | UNKNOWN | 77.0 | 5 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +584991bb-37b3-4ac1-8e29-14e0d74c5e78 / -— |
| Jogador 7 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 28 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006234246306121349 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 33 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 3-1 | 34 | BUY | UNKNOWN | 77.0 | 5 | 35 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ad1693cd-1ab5-43a9-8164-25929b8bd68e / -— |
| Jogador 7 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 33 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000245752657065168 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 36 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 3-2 | 37 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 43 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 1.5387447547254851e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 43 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0062442137859761715 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 39 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 3-3 | 40 | SELL | UNKNOWN | 66.0 | 5 | 52 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -42edb83f-b613-45e2-95e2-d603ddf9d104 |
| Jogador 7 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 66.0 | 5 | 54 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000245752657065168 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 42 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 3-4 | 43 | SELL | UNKNOWN | 56.0 | 5 | 65 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -599caeca-96ef-4308-b6cd-f65b005879e2 |
| Jogador 7 | 3-4 | 44 | MOVE_BENCH | UNKNOWN | 56.0 | 5 | 67 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 1.5387447547254851e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 45 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 3-5 | 46 | SELL | UNKNOWN | 56.0 | 5 | 78 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ad1693cd-1ab5-43a9-8164-25929b8bd68e |
| Jogador 7 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 56.0 | 5 | 80 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0062442137859761715 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 48 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 3-6 | 49 | SELL | UNKNOWN | 45.0 | 5 | 91 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -de82e676-8d8b-4437-958e-a8398a3cfade |
| Jogador 7 | 3-6 | 50 | SELL | UNKNOWN | 45.0 | 5 | 93 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0cf5c315-d2f3-4854-a95b-07912b83ea81 |
| Jogador 7 | 3-6 | 51 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 3-7 | 52 | SELL | UNKNOWN | 35.0 | 5 | 107 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3ffefe44-52ff-4118-83fb-ae8237b6caa0 |
| Jogador 7 | 3-7 | 53 | SELL | UNKNOWN | 35.0 | 5 | 110 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6c691ca5-c042-46de-8d64-493514f2d793 |
| Jogador 7 | 3-7 | 54 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 4-1 | 55 | BUY | UNKNOWN | 35.0 | 5 | 124 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +97d52b06-365b-44ad-b4f9-63e0f9503c8a / -— |
| Jogador 7 | 4-1 | 56 | MOVE_BENCH | UNKNOWN | 35.0 | 5 | 122 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005745818372815847 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 57 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 4-2 | 58 | BUY | UNKNOWN | 23.0 | 6 | 134 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +0803068a-0141-4e75-ab81-12bb13986025 / -— |
| Jogador 7 | 4-2 | 59 | BUY | UNKNOWN | 23.0 | 6 | 132 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7920bf77-c0ba-4906-a82d-6c18bc42f4d9 / -— |
| Jogador 7 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 7 | 4-3 | 61 | BUY | UNKNOWN | 12.0 | 6 | 143 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +80c51b33-0a85-4f21-a797-9551aa10760f / -— |
| Jogador 7 | 4-3 | 62 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 139 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 63 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -0803068a-0141-4e75-ab81-12bb13986025,584991bb-37b3-4ac1-8e29-14e0d74c5e78,66b7d7c5-62d3-49aa-b8f4-b3f936b1f987,7920bf77-c0ba-4906-a82d-6c18bc42f4d9,80c51b33-0a85-4f21-a797-9551aa10760f,97d52b06-365b-44ad-b4f9-63e0f9503c8a,b21d3fc8-71ce-4669-b0ba-931c6e11cb69,d4c65b41-a22a-4d60-8a70-547d539e4903,fb7c0635-9f86-4c1e-b354-37372f84d656 |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.025681883096694946 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 3 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +64afe66e-d5a9-466c-a4ff-9d32c9f153ce / -— |
| Jogador 8 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.026841219514608383 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a349fd40-8d8c-4de8-9ff0-b3263fd120bc / -— |
| Jogador 8 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.015570320188999176 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +64f24363-3325-4538-972e-a6d8260b3787 / -— |
| Jogador 8 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -5.621658419840969e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 12 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +a524fad3-c7d3-4fa7-9c62-1803c8e7c865 / -— |
| Jogador 8 | 2-1 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.021103236824274063 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +4b4cc4ba-04a0-4e04-88f2-e6913a342285 / -— |
| Jogador 8 | 2-2 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014619294553995132 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 18 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 2-3 | 19 | BUY | UNKNOWN | 100.0 | 4 | 17 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +b280845c-ba0a-4ef6-95ae-eae11f4882a1 / -— |
| Jogador 8 | 2-3 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0026148930191993713 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 21 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 2-4 | 22 | BUY | UNKNOWN | 95.0 | 4 | 20 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +7915a339-3bda-4275-80ae-9941370ea609 / -— |
| Jogador 8 | 2-4 | 23 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017415062757208943 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 24 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 2-5 | 25 | BUY | UNKNOWN | 95.0 | 4 | 23 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +2e656a3d-eed0-40bb-a831-443d972d6588 / -— |
| Jogador 8 | 2-5 | 26 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 20 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004797293338924646 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 27 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 2-6 | 28 | BUY | UNKNOWN | 95.0 | 5 | 28 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +6a3fff4b-0ae4-4f8f-b64e-c55868db57b2 / -— |
| Jogador 8 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 25 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0016916124150156975 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 30 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 2-7 | 31 | BUY | UNKNOWN | 90.0 | 5 | 32 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +57903c42-49ca-43e1-8f86-42429c189fb5 / -— |
| Jogador 8 | 2-7 | 32 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 29 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0027167790103703737 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 33 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 3-1 | 34 | BUY | UNKNOWN | 90.0 | 5 | 36 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4d995451-2e5c-43c2-93f0-22e074e35ab2 / -— |
| Jogador 8 | 3-1 | 35 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 32 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01485607773065567 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 36 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 3-2 | 37 | BUY | UNKNOWN | 90.0 | 5 | 41 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +4ac49c80-f0c3-47ae-a031-96928d244e13 / -— |
| Jogador 8 | 3-2 | 38 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 37 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006000000052154064 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 39 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 3-3 | 40 | SELL | UNKNOWN | 90.0 | 5 | 47 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a349fd40-8d8c-4de8-9ff0-b3263fd120bc |
| Jogador 8 | 3-3 | 41 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 48 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01485607773065567 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 42 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 3-4 | 43 | SELL | UNKNOWN | 90.0 | 5 | 59 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a524fad3-c7d3-4fa7-9c62-1803c8e7c865 |
| Jogador 8 | 3-4 | 44 | SELL | UNKNOWN | 90.0 | 5 | 61 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -b280845c-ba0a-4ef6-95ae-eae11f4882a1 |
| Jogador 8 | 3-4 | 45 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 3-5 | 46 | SELL | UNKNOWN | 90.0 | 5 | 75 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4b4cc4ba-04a0-4e04-88f2-e6913a342285 |
| Jogador 8 | 3-5 | 47 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 78 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00024380098329856992 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 48 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 3-6 | 49 | SELL | UNKNOWN | 90.0 | 5 | 90 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -2e656a3d-eed0-40bb-a831-443d972d6588 |
| Jogador 8 | 3-6 | 50 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 93 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006000000052154064 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 51 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 3-7 | 52 | SELL | UNKNOWN | 90.0 | 5 | 106 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6a3fff4b-0ae4-4f8f-b64e-c55868db57b2 |
| Jogador 8 | 3-7 | 53 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 109 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00024380098329856992 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 54 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 4-1 | 55 | SELL | UNKNOWN | 90.0 | 5 | 121 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4d995451-2e5c-43c2-93f0-22e074e35ab2 |
| Jogador 8 | 4-1 | 56 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 125 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.000253752019489184 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 57 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 4-2 | 58 | BUY | UNKNOWN | 90.0 | 6 | 139 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +08a36d54-bb5c-48a6-afb1-e0f9943bf069 / -— |
| Jogador 8 | 4-2 | 59 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 6 | 135 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.00245321961119771 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 60 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 4-3 | 61 | BUY | UNKNOWN | 90.0 | 6 | 149 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1fa69553-5270-4459-986b-600f748711b7 / -— |
| Jogador 8 | 4-3 | 62 | BUY | UNKNOWN | 90.0 | 6 | 146 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8455b875-27e0-4172-9311-5cbb3e2242b9 / -— |
| Jogador 8 | 4-3 | 63 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 4-4 | 64 | BUY | UNKNOWN | 90.0 | 6 | 157 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +b755a0c5-f515-4f95-8f58-1e05f40ad302 / -— |
| Jogador 8 | 4-4 | 65 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 6 | 154 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.006293540820479393 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 66 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 4-5 | 67 | BUY | UNKNOWN | 90.0 | 6 | 167 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +c49cf468-6fa4-4d94-bc3a-9dc8f7111626 / -— |
| Jogador 8 | 4-5 | 68 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 6 | 165 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0014622298767790198 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 69 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 4-6 | 70 | BUY | UNKNOWN | 78.0 | 6 | 175 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +42aa4dc8-e388-40dd-a210-4c59e358afcd / -— |
| Jogador 8 | 4-6 | 71 | SELL | UNKNOWN | 78.0 | 6 | 172 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c49cf468-6fa4-4d94-bc3a-9dc8f7111626 |
| Jogador 8 | 4-6 | 72 | EQUIP_FROM_INVENTORY | UNKNOWN | 78.0 | 6 | 174 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.0014622298767790198 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 73 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 4-7 | 74 | BUY | UNKNOWN | 78.0 | 6 | 185 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +84e865bc-366e-45cd-85e4-fa7314688368 / -— |
| Jogador 8 | 4-7 | 75 | MOVE_BENCH | UNKNOWN | 78.0 | 6 | 182 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0059988293796777725 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 76 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 5-1 | 77 | BUY | UNKNOWN | 78.0 | 6 | 192 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +24b29fe6-466c-42d5-9f92-5d6114f0f98f / -— |
| Jogador 8 | 5-1 | 78 | MOVE_BENCH | UNKNOWN | 78.0 | 6 | 189 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002658949524629861 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 79 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 5-2 | 80 | SELL | UNKNOWN | 78.0 | 6 | 201 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -57903c42-49ca-43e1-8f86-42429c189fb5 |
| Jogador 8 | 5-2 | 81 | MOVE_BENCH | UNKNOWN | 78.0 | 6 | 204 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0002671116671990603 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 82 | MOVE_BENCH | UNKNOWN | 78.0 | 6 | 204 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005998783279210329 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 83 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 5-3 | 84 | SELL | UNKNOWN | 78.0 | 6 | 216 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8455b875-27e0-4172-9311-5cbb3e2242b9 |
| Jogador 8 | 5-3 | 85 | SELL | UNKNOWN | 78.0 | 6 | 219 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -1fa69553-5270-4459-986b-600f748711b7 |
| Jogador 8 | 5-3 | 86 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 5-4 | 87 | SELL | UNKNOWN | 78.0 | 6 | 234 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -b755a0c5-f515-4f95-8f58-1e05f40ad302 |
| Jogador 8 | 5-4 | 88 | MOVE_BENCH | UNKNOWN | 78.0 | 6 | 237 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002658949524629861 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 89 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 5-5 | 90 | SELL | UNKNOWN | 78.0 | 6 | 248 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -24b29fe6-466c-42d5-9f92-5d6114f0f98f |
| Jogador 8 | 5-5 | 91 | MOVE_BENCH | UNKNOWN | 78.0 | 6 | 251 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0002671116671990603 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 92 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 5-6 | 93 | SELL | UNKNOWN | 64.0 | 6 | 261 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -84e865bc-366e-45cd-85e4-fa7314688368 |
| Jogador 8 | 5-6 | 94 | SELL | UNKNOWN | 64.0 | 6 | 264 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -42aa4dc8-e388-40dd-a210-4c59e358afcd |
| Jogador 8 | 5-6 | 95 | EQUIP_FROM_INVENTORY | UNKNOWN | 64.0 | 6 | 267 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.006587456911802292 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 96 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 5-7 | 97 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 278 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.008075252175331116 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-7 | 98 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 278 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0004378358134999871 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-7 | 99 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 6-1 | 100 | EQUIP_FROM_INVENTORY | UNKNOWN | 50.0 | 6 | 289 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.007087882608175278 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 101 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 289 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.002980695338919759 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 102 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 6 | 289 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0019114402821287513 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 103 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 6-2 | 104 | PASS | UNKNOWN | 50.0 | 6 | 300 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.005928180646151304 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-2 | 107 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 6-3 | 108 | PASS | UNKNOWN | 34.0 | 6 | 310 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-3 | 111 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 6-4 | 112 | PASS | UNKNOWN | 18.0 | 6 | 321 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006626368034631014 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-4 | 115 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 6-5 | 116 | PASS | UNKNOWN | 18.0 | 6 | 332 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006626368034631014 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-5 | 119 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 6-6 | 120 | BUY | UNKNOWN | 18.0 | 7 | 343 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.008559197187423706 | 0.0 | 0.0 | +54b8f150-85a6-4fad-9a4f-3b04897733cf / -— |
| Jogador 8 | 6-6 | 121 | BUY | UNKNOWN | 18.0 | 7 | 340 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +249d7b90-0660-4e4f-885a-7791c1cac21a / -— |
| Jogador 8 | 6-6 | 122 | BUY | UNKNOWN | 18.0 | 7 | 338 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b0f8dc80-dd2b-4dde-87a9-b855a1c13da5 / -— |
| Jogador 8 | 6-6 | 123 | MOVE_BENCH | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 6-7 | 124 | BUY | UNKNOWN | 3.0 | 7 | 347 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +40263a7a-96e9-4752-b149-8235892508e0 / -— |
| Jogador 8 | 6-7 | 125 | BUY | UNKNOWN | 3.0 | 7 | 344 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +335c4988-791a-4579-a473-f387b986806c / -— |
| Jogador 8 | 6-7 | 126 | BUY | UNKNOWN | 3.0 | 7 | 341 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +94e47e85-54f4-4546-af6a-3700e3c325a8 / -— |
| Jogador 8 | 6-7 | 127 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 7-1 | 128 | EQUIP_FROM_INVENTORY | UNKNOWN | 3.0 | 7 | 350 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.0007401072070933878 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 7-1 | 129 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 350 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015878673642873764 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 7-1 | 130 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 350 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009706962155178189 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 7-1 | 131 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -— |
| Jogador 8 | 7-2 | 132 | BUY | UNKNOWN | 3.0 | 7 | 361 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +7fd34ef6-a124-4d23-a166-9f7ad919c826 / -— |
| Jogador 8 | 7-2 | 133 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 358 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.016879919916391373 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 7-2 | 134 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 358 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0029378992039710283 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 7-2 | 135 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 358 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0008515223162248731 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 7-2 | 136 | PASS | UNKNOWN | — | — | — | — | — | —/— |  | — | — | — | — | — | +— / -0832c739-e0cc-4b9d-9f18-a4dbfa570a02,08a36d54-bb5c-48a6-afb1-e0f9943bf069,249d7b90-0660-4e4f-885a-7791c1cac21a,335c4988-791a-4579-a473-f387b986806c,40263a7a-96e9-4752-b149-8235892508e0,4ac49c80-f0c3-47ae-a031-96928d244e13,54b8f150-85a6-4fad-9a4f-3b04897733cf,64afe66e-d5a9-466c-a4ff-9d32c9f153ce,64f24363-3325-4538-972e-a6d8260b3787,7915a339-3bda-4275-80ae-9941370ea609,7fd34ef6-a124-4d23-a166-9f7ad919c826,94e47e85-54f4-4546-af6a-3700e3c325a8,b0f8dc80-dd2b-4dde-87a9-b855a1c13da5 |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 66 | 40 | 25 | 2 | 0 | 0 | 0 | 0 | 311 | 32.0 |
- Jogador 1 — gasto por ação: BUY: 40g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 1 — gasto por estágio: stage 1: 5g, stage 2: 11g, stage 3: 6g, stage 4: 11g, stage 5: 7g, stage 6: 0g
| Jogador 2 | 87 | 36 | 16 | 0 | 0 | 0 | 0 | 0 | 375 | 36.0 |
- Jogador 2 — gasto por ação: BUY: 36g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 2 — gasto por estágio: stage 1: 5g, stage 2: 13g, stage 3: 0g, stage 4: 6g, stage 5: 6g, stage 6: 6g, stage 7: 0g
| Jogador 3 | 70 | 61 | 42 | 2 | 0 | 0 | 0 | 0 | 262 | 26.0 |
- Jogador 3 — gasto por ação: BUY: 61g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 3 — gasto por estágio: stage 1: 5g, stage 2: 23g, stage 3: 5g, stage 4: 26g, stage 5: 2g, stage 6: 0g
| Jogador 4 | 51 | 53 | 30 | 2 | 0 | 0 | 0 | 0 | 184 | 24.0 |
- Jogador 4 — gasto por ação: BUY: 53g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 5g, stage 2: 18g, stage 3: 9g, stage 4: 21g, stage 5: 0g
| Jogador 5 | 42 | 29 | 7 | 1 | 0 | 0 | 0 | 0 | 148 | 32.0 |
- Jogador 5 — gasto por ação: BUY: 29g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 5 — gasto por estágio: stage 1: 6g, stage 2: 9g, stage 3: 7g, stage 4: 7g
| Jogador 6 | 91 | 51 | 29 | 0 | 0 | 0 | 0 | 0 | 376 | 36.0 |
- Jogador 6 — gasto por ação: BUY: 51g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 6 — gasto por estágio: stage 1: 6g, stage 2: 10g, stage 3: 0g, stage 4: 12g, stage 5: 10g, stage 6: 13g, stage 7: 0g
| Jogador 7 | 42 | 35 | 17 | 3 | 0 | 0 | 0 | 0 | 139 | 22.0 |
- Jogador 7 — gasto por ação: BUY: 35g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 7 — gasto por estágio: stage 1: 4g, stage 2: 19g, stage 3: 2g, stage 4: 10g
| Jogador 8 | 87 | 73 | 42 | 4 | 0 | 0 | 0 | 0 | 358 | 32.0 |
- Jogador 8 — gasto por ação: BUY: 73g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 8 — gasto por estágio: stage 1: 3g, stage 2: 20g, stage 3: 8g, stage 4: 21g, stage 5: 3g, stage 6: 15g, stage 7: 3g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 0 | 3 |
- Jogador 1 · 5-6 · step 93: PASS com 284g, HP 4, nível 6/8 (UNKNOWN).
- Jogador 1 · 5-7 · step 97: PASS com 298g, HP 4, nível 6/8 (UNKNOWN).
- Jogador 1 · 6-1 · step 101: PASS com 311g, HP 4, nível 6/8 (UNKNOWN).
| Jogador 2 | 0 | 4 |
- Jogador 2 · 6-2 · step 104: PASS com 292g, HP 29, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-3 · step 108: PASS com 304g, HP 29, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-4 · step 112: PASS com 316g, HP 29, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-5 · step 116: PASS com 327g, HP 29, nível 6/8 (UNKNOWN).
| Jogador 3 | 0 | 0 |
| Jogador 4 | 0 | 0 |
| Jogador 5 | 0 | 0 |
| Jogador 6 | 0 | 0 |
| Jogador 7 | 0 | 0 |
| Jogador 8 | 0 | 3 |
- Jogador 8 · 6-3 · step 108: PASS com 310g, HP 34, nível 6/8 (UNKNOWN).
- Jogador 8 · 6-4 · step 112: PASS com 321g, HP 18, nível 6/8 (UNKNOWN).
- Jogador 8 · 6-5 · step 116: PASS com 332g, HP 18, nível 6/8 (UNKNOWN).

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 66 | 16 | 11 | 39 | 0.0048 | -0.2618 | 0.0001 | 0.3423 | 0.0047 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0075 (16 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (3 ações), MOVE_BENCH: Δ 0.0176 (25 ações), PASS: Δ 0.0000 (4 ações), SELL: Δ 0.0000 (11 ações)
| Jogador 2 | 87 | 27 | 26 | 34 | 0.0058 | -0.3394 | -0.0004 | 0.3853 | 0.0061 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ -0.0086 (14 ações), CRAFT_AND_EQUIP: Δ 0.0040 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.1027 (4 ações), MOVE_BENCH: Δ 0.0025 (49 ações), PASS: Δ 0.0000 (6 ações), SELL: Δ 0.0086 (7 ações)
| Jogador 3 | 70 | 17 | 19 | 34 | 0.0030 | -0.1254 | -0.0014 | 0.1369 | 0.0044 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0250 (24 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (4 ações), MOVE_BENCH: Δ 0.0230 (17 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0247 (17 ações)
| Jogador 4 | 51 | 6 | 9 | 36 | -0.0004 | -0.0002 | -0.0062 | 0.2513 | 0.0058 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0104 (23 ações), MOVE_BENCH: Δ 0.0198 (11 ações), PASS: Δ 0.0000 (3 ações), SELL: Δ 0.0000 (14 ações)
| Jogador 5 | 42 | 9 | 18 | 15 | 0.0000 | -0.1357 | -0.0156 | 0.2723 | 0.0156 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0100 (12 ações), MOVE_BENCH: Δ 0.0048 (25 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0000 (4 ações)
| Jogador 6 | 91 | 27 | 19 | 45 | 0.0091 | -0.3057 | 0.0085 | 0.4807 | 0.0006 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0033 (18 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0027 (9 ações), MOVE_BENCH: Δ 0.0196 (44 ações), PASS: Δ 0.0000 (2 ações), SELL: Δ 0.0000 (11 ações)
| Jogador 7 | 42 | 12 | 9 | 21 | 0.0046 | -0.0043 | -0.0014 | 0.1920 | 0.0061 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0120 (15 ações), MOVE_BENCH: Δ 0.0197 (19 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0000 (7 ações)
| Jogador 8 | 87 | 15 | 17 | 55 | 0.0002 | 0.0972 | -0.0036 | 0.2527 | 0.0037 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0067 (27 ações), CRAFT_AND_EQUIP: Δ 0.0003 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0015 (4 ações), MOVE_BENCH: Δ 0.0064 (29 ações), PASS: Δ 0.0000 (5 ações), SELL: Δ 0.0000 (15 ações)
- Jogador 1 — rounds avaliados: 33; correlação estrutural/combate: 0.390; posicional/combate: 0.182.
- Jogador 1 — combate positive: score estrutural prévio -0.116
  score posicional prévio 0.350
- Jogador 1 — combate negative: score estrutural prévio -0.358
  score posicional prévio 0.320
- Jogador 2 — rounds avaliados: 41; correlação estrutural/combate: 0.308; posicional/combate: -0.139.
- Jogador 2 — combate positive: score estrutural prévio -0.272
  score posicional prévio 0.387
- Jogador 2 — combate negative: score estrutural prévio -0.506
  score posicional prévio 0.441
- Jogador 3 — rounds avaliados: 33; correlação estrutural/combate: 0.081; posicional/combate: 0.086.
- Jogador 3 — combate positive: score estrutural prévio -0.125
  score posicional prévio 0.133
- Jogador 3 — combate negative: score estrutural prévio -0.153
  score posicional prévio 0.123
- Jogador 4 — rounds avaliados: 26; correlação estrutural/combate: -0.399; posicional/combate: -0.159.
- Jogador 4 — combate positive: score estrutural prévio -0.124
  score posicional prévio 0.252
- Jogador 4 — combate negative: score estrutural prévio 0.103
  score posicional prévio 0.271
- Jogador 5 — rounds avaliados: 21; correlação estrutural/combate: -0.124; posicional/combate: -0.261.
- Jogador 5 — combate positive: score estrutural prévio -0.192
  score posicional prévio 0.205
- Jogador 5 — combate negative: score estrutural prévio -0.136
  score posicional prévio 0.300
- Jogador 6 — rounds avaliados: 40; correlação estrutural/combate: -0.444; posicional/combate: 0.247.
- Jogador 6 — combate positive: score estrutural prévio -0.540
  score posicional prévio 0.520
- Jogador 6 — combate negative: score estrutural prévio -0.068
  score posicional prévio 0.468
- Jogador 7 — rounds avaliados: 21; correlação estrutural/combate: -0.109; posicional/combate: -0.139.
- Jogador 7 — combate positive: score estrutural prévio 0.123
  score posicional prévio 0.258
- Jogador 7 — combate negative: score estrutural prévio 0.042
  score posicional prévio 0.222
- Jogador 8 — rounds avaliados: 41; correlação estrutural/combate: -0.160; posicional/combate: -0.193.
- Jogador 8 — combate positive: score estrutural prévio 0.052
  score posicional prévio 0.245
- Jogador 8 — combate negative: score estrutural prévio 0.179
  score posicional prévio 0.280

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 98 | OK (98) | 8 | 0 | 0 | 0 | 8 | 1 |
- Jogador 1 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_JeweledGauntlet, TFT_Item_Leviathan, TFT_Item_Morellonomicon, TFT_Item_TitansResolve; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 128 | OK (128) | 8 | 1 | 0 | 0 | 9 | 2 |
- Jogador 2 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_BrambleVest, TFT_Item_GargoyleStoneplate, TFT_Item_JeweledGauntlet, TFT_Item_LastWhisper, TFT_Item_Leviathan, TFT_Item_Quicksilver; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 3 | 102 | OK (102) | 5 | 3 | 0 | 0 | 8 | 3 |
- Jogador 3 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_BlueBuff, TFT_Item_GargoyleStoneplate, TFT_Item_GuardianAngel, TFT_Item_GuinsoosRageblade, TFT_Item_Leviathan, TFT_Item_PowerGauntlet, TFT_Item_UnstableConcoction; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 76 | OK (76) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 4 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 4 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 5 | 62 | OK (62) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 5 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
- Jogador 5 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 6 | 130 | OK (130) | 9 | 0 | 0 | 0 | 9 | 3 |
- Jogador 6 — IDs equipados observados: DA_18_EmblemRapidfire, DA_18_EmblemSpellweaver, TFT_Item_Bloodthirster, TFT_Item_BlueBuff, TFT_Item_Deathblade, TFT_Item_GargoyleStoneplate, TFT_Item_JeweledGauntlet, TFT_Item_Morellonomicon; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 7 | 62 | OK (62) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 7 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 7 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 8 | 127 | OK (127) | 8 | 1 | 0 | 0 | 9 | 1 |
- Jogador 8 — IDs equipados observados: DA_18_EmblemHunter, TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_BrambleVest, TFT_Item_HextechGunblade, TFT_Item_LastWhisper, TFT_Item_Morellonomicon, TFT_Item_Quicksilver, TFT_Item_SpectralGauntlet; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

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
| Jogador 1 | 2-6 | 3 | 10.000 | -4.000 | 0 → 0 | 1 → 2 | 14% → 18% | 33 → 39 | 3 | 5 → 5 | 0.049 | -0.810 |
| Jogador 1 | 2-7 | 3 | -4.000 | 8.000 | 0 → 0 | 2 → 2 | 18% → 18% | 39 → 46 | 2 | 5 → 5 | -0.024 | 0.000 |
| Jogador 1 | 3-1 | 3 | 4.000 | 2.000 | 0 → 0 | 2 → 2 | 18% → 18% | 46 → 54 | 3 | 5 → 5 | 0.011 | -0.861 |
| Jogador 1 | 3-2 | 3 | 0.000 | -2.000 | 0 → 0 | 2 → 2 | 18% → 18% | 54 → 68 | 0 | 5 → 5 | 0.115 | -0.878 |
| Jogador 1 | 3-3 | 3 | 2.000 | -4.000 | 0 → 0 | 2 → 2 | 18% → 18% | 68 → 82 | 0 | 5 → 5 | -0.113 | -0.862 |
| Jogador 1 | 3-4 | 3 | 0.000 | -8.000 | 0 → 0 | 2 → 0 | 18% → 18% | 82 → 99 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 1 | 3-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 99 → 115 | 0 | 5 → 5 | 0.000 | -0.878 |
| Jogador 1 | 3-6 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 115 → 125 | 3 | 5 → 5 | 0.004 | -0.894 |
| Jogador 1 | 3-7 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 125 → 140 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 1 | 4-1 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 140 → 150 | 3 | 5 → 6 | 0.137 | -0.892 |
| Jogador 1 | 4-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 150 → 160 | 3 | 6 → 6 | 0.008 | -0.950 |
| Jogador 1 | 4-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 160 → 168 | 3 | 6 → 6 | 0.010 | 0.978 |
| Jogador 1 | 4-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 168 → 176 | 2 | 6 → 6 | 0.021 | 0.000 |
| Jogador 1 | 4-5 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 176 → 190 | 0 | 6 → 6 | -0.134 | 0.995 |
| Jogador 1 | 4-6 | 4 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 190 → 205 | 0 | 6 → 6 | 0.101 | 0.733 |
| Jogador 1 | 4-7 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 205 → 219 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 5-1 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 219 → 227 | 4 | 6 → 6 | -0.006 | 0.962 |
| Jogador 1 | 5-2 | 4 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 227 → 243 | 0 | 6 → 6 | 0.000 | 0.764 |
| Jogador 1 | 5-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 243 → 254 | 3 | 6 → 6 | 0.000 | 1.041 |
| Jogador 1 | 5-4 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 254 → 270 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 270 → 284 | 0 | 6 → 6 | 0.000 | 0.995 |
| Jogador 1 | 5-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 284 → 298 | 0 | 6 → 6 | 0.000 | 1.553 |
| Jogador 1 | 5-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 298 → 311 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 6-1 | 3 | -32.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 0% | 311 → 311 | 0 | 6 → 6 | -0.116 | -0.933 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 14, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 19 ações e piorou em 14.
- Jogador 1 — estado final: ouro 311, nível 6, vida 4.0, colocação 5.
| Jogador 2 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.234 | 0.000 |
| Jogador 2 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.311 | 0.000 |
| Jogador 2 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.014 | 0.000 |
| Jogador 2 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | -0.180 | 0.000 |
| Jogador 2 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 9 | 3 | 4 → 4 | 0.158 | 0.862 |
| Jogador 2 | 2-2 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 9 → 14 | 2 | 4 → 4 | -0.145 | 0.837 |
| Jogador 2 | 2-3 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 14 → 19 | 3 | 4 → 4 | 0.003 | 0.912 |
| Jogador 2 | 2-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 24 | 2 | 4 → 4 | -0.000 | 0.000 |
| Jogador 2 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 33 | 0 | 4 → 5 | 0.148 | 0.879 |
| Jogador 2 | 2-6 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 33 → 41 | 3 | 5 → 5 | -0.036 | 0.821 |
| Jogador 2 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 41 → 52 | 0 | 5 → 5 | 0.037 | 0.000 |
| Jogador 2 | 3-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 52 → 62 | 0 | 5 → 5 | -0.129 | -0.846 |
| Jogador 2 | 3-2 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 62 → 73 | 0 | 5 → 5 | 0.061 | -0.878 |
| Jogador 2 | 3-3 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 73 → 84 | 0 | 5 → 5 | 0.005 | 0.937 |
| Jogador 2 | 3-4 | 3 | -2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 84 → 96 | 0 | 5 → 5 | 0.005 | 0.000 |
| Jogador 2 | 3-5 | 3 | 2.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 96 → 109 | 0 | 5 → 5 | -0.198 | -0.928 |
| Jogador 2 | 3-6 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 109 → 122 | 0 | 5 → 5 | 0.193 | 0.937 |
| Jogador 2 | 3-7 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 122 → 135 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 2 | 4-1 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 135 → 144 | 3 | 5 → 6 | 0.008 | 0.933 |
| Jogador 2 | 4-2 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 21% | 144 → 156 | 0 | 6 → 6 | 0.023 | 1.021 |
| Jogador 2 | 4-3 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 156 → 165 | 3 | 6 → 6 | -0.122 | 0.950 |
| Jogador 2 | 4-4 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 165 → 176 | 0 | 6 → 6 | 0.130 | 0.000 |
| Jogador 2 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 176 → 186 | 0 | 6 → 6 | -0.040 | -0.938 |
| Jogador 2 | 4-6 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 186 → 197 | 0 | 6 → 6 | -0.076 | 0.746 |
| Jogador 2 | 4-7 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 197 → 207 | 0 | 6 → 6 | 0.032 | 0.000 |
| Jogador 2 | 5-1 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 207 → 217 | 0 | 6 → 6 | 0.090 | -0.911 |
| Jogador 2 | 5-2 | 4 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 217 → 230 | 0 | 6 → 6 | 0.007 | 0.000 |
| Jogador 2 | 5-3 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 230 → 238 | 3 | 6 → 6 | 0.015 | -0.983 |
| Jogador 2 | 5-4 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 238 → 250 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 250 → 261 | 0 | 6 → 6 | 0.000 | 1.002 |
| Jogador 2 | 5-6 | 4 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 261 → 268 | 3 | 6 → 6 | -0.063 | 0.000 |
| Jogador 2 | 5-7 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 268 → 280 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 280 → 292 | 0 | 6 → 6 | 0.103 | 0.796 |
| Jogador 2 | 6-2 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 292 → 304 | 0 | 6 → 6 | 0.000 | 1.561 |
| Jogador 2 | 6-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 304 → 316 | 0 | 6 → 6 | 0.000 | 1.561 |
| Jogador 2 | 6-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 316 → 327 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 6-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 327 → 340 | 0 | 6 → 7 | 0.008 | 1.593 |
| Jogador 2 | 6-6 | 4 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 25% | 340 → 351 | 3 | 7 → 7 | -0.106 | 0.751 |
| Jogador 2 | 6-7 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 351 → 361 | 3 | 7 → 7 | 0.102 | 0.000 |
| Jogador 2 | 7-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 361 → 375 | 0 | 7 → 7 | 0.001 | 0.808 |
| Jogador 2 | 7-2 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 375 → 376 | 0 | 7 → 7 | 0.004 | 0.604 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 14; mudanças de composição: 0; posicionamento melhorou em 33 ações e piorou em 30.
- Jogador 2 — estado final: ouro 376, nível 7, vida 29.0, colocação 1.
| Jogador 3 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 3 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.018 | 0.000 |
| Jogador 3 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.004 | 0.000 |
| Jogador 3 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | -0.145 | 0.000 |
| Jogador 3 | 2-1 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 7 | 4 | 4 → 4 | -0.025 | -0.860 |
| Jogador 3 | 2-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 7 → 10 | 3 | 4 → 4 | 0.137 | 0.862 |
| Jogador 3 | 2-3 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 12 | 5 | 4 → 4 | -0.020 | 0.821 |
| Jogador 3 | 2-4 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 15 | 3 | 4 → 4 | 0.014 | 0.000 |
| Jogador 3 | 2-5 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 15 → 18 | 3 | 4 → 5 | -0.026 | -0.810 |
| Jogador 3 | 2-6 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 18 → 23 | 2 | 5 → 5 | -0.042 | -0.774 |
| Jogador 3 | 2-7 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 1 | 18% → 18% | 23 → 28 | 3 | 5 → 5 | 0.027 | 0.000 |
| Jogador 3 | 3-1 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 28 → 33 | 3 | 5 → 5 | -0.004 | 0.921 |
| Jogador 3 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 33 → 43 | 0 | 5 → 5 | 0.004 | 0.937 |
| Jogador 3 | 3-3 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 43 → 56 | 0 | 5 → 5 | -0.030 | 0.905 |
| Jogador 3 | 3-4 | 3 | -2.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 56 → 65 | 2 | 5 → 5 | -0.009 | 0.000 |
| Jogador 3 | 3-5 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 65 → 81 | 0 | 5 → 5 | 0.000 | 0.950 |
| Jogador 3 | 3-6 | 3 | 0.000 | -8.000 | 0 → 0 | 1 → 1 | 18% → 18% | 81 → 95 | 0 | 5 → 5 | 0.040 | -0.878 |
| Jogador 3 | 3-7 | 3 | 0.000 | -12.000 | 0 → 0 | 1 → 1 | 18% → 18% | 95 → 111 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 3 | 4-1 | 3 | 0.000 | -12.000 | 0 → 0 | 1 → 1 | 18% → 18% | 111 → 128 | 0 | 5 → 6 | 0.009 | -0.875 |
| Jogador 3 | 4-2 | 3 | 6.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 21% | 128 → 134 | 5 | 6 → 6 | -0.020 | 0.961 |
| Jogador 3 | 4-3 | 3 | 0.000 | 14.000 | 0 → 0 | 1 → 1 | 21% → 21% | 134 → 139 | 7 | 6 → 6 | 0.000 | 0.933 |
| Jogador 3 | 4-4 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 21% → 21% | 139 → 145 | 5 | 6 → 6 | -0.040 | 0.000 |
| Jogador 3 | 4-5 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 145 → 154 | 3 | 6 → 6 | -0.020 | 0.961 |
| Jogador 3 | 4-6 | 4 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 154 → 161 | 3 | 6 → 6 | 0.000 | -0.704 |
| Jogador 3 | 4-7 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 161 → 168 | 3 | 6 → 6 | 0.020 | 0.000 |
| Jogador 3 | 5-1 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 168 → 181 | 0 | 6 → 6 | 0.020 | -0.967 |
| Jogador 3 | 5-2 | 4 | 0.000 | 4.000 | 0 → 0 | 1 → 2 | 21% → 21% | 181 → 190 | 2 | 6 → 6 | 0.000 | -0.700 |
| Jogador 3 | 5-3 | 3 | 2.000 | -6.000 | 0 → 0 | 2 → 1 | 21% → 21% | 190 → 203 | 0 | 6 → 6 | 0.021 | 0.000 |
| Jogador 3 | 5-4 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 203 → 216 | 0 | 6 → 6 | 0.001 | 0.000 |
| Jogador 3 | 5-5 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 216 → 229 | 0 | 6 → 6 | 0.017 | -0.950 |
| Jogador 3 | 5-6 | 4 | 0.000 | -18.000 | 0 → 0 | 1 → 1 | 21% → 21% | 229 → 249 | 0 | 6 → 6 | 0.030 | 0.721 |
| Jogador 3 | 5-7 | 3 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 249 → 262 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 6-1 | 4 | -26.000 | -14.000 | 0 → 0 | 1 → 0 | 21% → 0% | 262 → 262 | 0 | 6 → 6 | -0.041 | -0.750 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 22, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 20 ações e piorou em 25.
- Jogador 3 — estado final: ouro 262, nível 6, vida 4.0, colocação 4.
| Jogador 4 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.124 | 0.000 |
| Jogador 4 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.041 | 0.000 |
| Jogador 4 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | -0.153 | 0.000 |
| Jogador 4 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 6 | 2 | 3 → 4 | 0.005 | 0.000 |
| Jogador 4 | 2-1 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 6 → 10 | 1 | 4 → 4 | 0.156 | -0.754 |
| Jogador 4 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 11 | 5 | 4 → 4 | -0.040 | -0.824 |
| Jogador 4 | 2-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 11 → 16 | 2 | 4 → 4 | -0.120 | 0.837 |
| Jogador 4 | 2-4 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 16 → 19 | 3 | 4 → 4 | -0.050 | 0.000 |
| Jogador 4 | 2-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 28 | 0 | 4 → 5 | 0.035 | 0.862 |
| Jogador 4 | 2-6 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 28 → 34 | 3 | 5 → 5 | 0.210 | 0.862 |
| Jogador 4 | 2-7 | 3 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 34 → 39 | 4 | 5 → 5 | 0.000 | 0.000 |
| Jogador 4 | 3-1 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 39 → 42 | 5 | 5 → 5 | 0.000 | -0.861 |
| Jogador 4 | 3-2 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 42 → 52 | 0 | 5 → 5 | 0.000 | 1.406 |
| Jogador 4 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 52 → 62 | 0 | 5 → 5 | 0.000 | -1.316 |
| Jogador 4 | 3-4 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 62 → 71 | 2 | 5 → 5 | 0.000 | 0.000 |
| Jogador 4 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 71 → 82 | 2 | 5 → 5 | 0.000 | 0.937 |
| Jogador 4 | 3-6 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 82 → 96 | 0 | 5 → 5 | 0.000 | -0.894 |
| Jogador 4 | 3-7 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 96 → 110 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 4 | 4-1 | 3 | 0.000 | -10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 110 → 126 | 0 | 5 → 6 | 0.005 | 0.978 |
| Jogador 4 | 4-2 | 3 | 4.000 | 6.000 | 0 → 0 | 0 → 1 | 18% → 21% | 126 → 131 | 5 | 6 → 6 | 0.024 | -0.905 |
| Jogador 4 | 4-3 | 3 | 0.000 | 12.000 | 0 → 0 | 1 → 1 | 21% → 21% | 131 → 136 | 6 | 6 → 6 | 0.000 | -0.921 |
| Jogador 4 | 4-4 | 3 | 0.000 | 8.000 | 0 → 0 | 1 → 1 | 21% → 21% | 136 → 143 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 4-5 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 2 | 21% → 21% | 143 → 153 | 3 | 6 → 6 | 0.000 | -0.905 |
| Jogador 4 | 4-6 | 4 | 0.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 153 → 166 | 3 | 6 → 6 | 0.000 | -0.691 |
| Jogador 4 | 4-7 | 3 | 4.000 | -10.000 | 0 → 0 | 2 → 2 | 21% → 21% | 166 → 180 | 0 | 6 → 6 | 0.021 | 0.000 |
| Jogador 4 | 5-1 | 3 | -24.000 | -32.000 | 0 → 0 | 2 → 0 | 21% → 0% | 180 → 184 | 0 | 6 → 6 | -0.177 | -0.967 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 21, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 13 ações e piorou em 12.
- Jogador 4 — estado final: ouro 184, nível 6, vida 13.0, colocação 6.
| Jogador 5 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.100 | 0.000 |
| Jogador 5 | 1-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.012 | 0.000 |
| Jogador 5 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | -0.030 | 0.000 |
| Jogador 5 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 2 | 3 → 4 | -0.145 | 0.000 |
| Jogador 5 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 7 | 3 | 4 → 4 | -0.002 | -0.810 |
| Jogador 5 | 2-2 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 7 → 10 | 3 | 4 → 4 | 0.005 | -0.791 |
| Jogador 5 | 2-3 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 17 | 0 | 4 → 4 | -0.005 | -0.774 |
| Jogador 5 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 24 | 0 | 4 → 4 | 0.002 | 0.000 |
| Jogador 5 | 2-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 32 | 0 | 4 → 5 | 0.167 | -0.827 |
| Jogador 5 | 2-6 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 1 | 14% → 18% | 32 → 40 | 2 | 5 → 5 | 0.006 | -0.793 |
| Jogador 5 | 2-7 | 3 | 2.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 40 → 49 | 1 | 5 → 5 | -0.167 | 0.000 |
| Jogador 5 | 3-1 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 49 → 61 | 0 | 5 → 5 | 0.054 | -0.861 |
| Jogador 5 | 3-2 | 3 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 61 → 72 | 2 | 5 → 5 | 0.132 | -0.878 |
| Jogador 5 | 3-3 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 72 → 82 | 3 | 5 → 5 | -0.019 | -0.846 |
| Jogador 5 | 3-4 | 3 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 82 → 93 | 2 | 5 → 5 | -0.001 | 0.000 |
| Jogador 5 | 3-5 | 3 | 0.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 93 → 107 | 0 | 5 → 5 | 0.020 | -0.846 |
| Jogador 5 | 3-6 | 3 | 2.000 | -6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 107 → 120 | 0 | 5 → 5 | -0.127 | 0.954 |
| Jogador 5 | 3-7 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 120 → 132 | 0 | 5 → 5 | -0.001 | 0.000 |
| Jogador 5 | 4-1 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 132 → 144 | 0 | 5 → 6 | 0.134 | -0.892 |
| Jogador 5 | 4-2 | 3 | 10.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 21% | 144 → 151 | 4 | 6 → 6 | -0.003 | -0.967 |
| Jogador 5 | 4-3 | 3 | -32.000 | -8.000 | 0 → 0 | 1 → 0 | 21% → 0% | 151 → 148 | 3 | 6 → 6 | -0.134 | -0.875 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 11, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 15 ações e piorou em 20.
- Jogador 5 — estado final: ouro 148, nível 6, vida 10.0, colocação 8.
| Jogador 6 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.138 | 0.000 |
| Jogador 6 | 1-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.013 | 0.000 |
| Jogador 6 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | -0.014 | 0.000 |
| Jogador 6 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 2 | 3 → 4 | 0.231 | 0.000 |
| Jogador 6 | 2-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 8 | 3 | 4 → 4 | -0.066 | 0.912 |
| Jogador 6 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 8 → 12 | 3 | 4 → 4 | -0.036 | 0.871 |
| Jogador 6 | 2-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 18 | 2 | 4 → 4 | 0.100 | 0.854 |
| Jogador 6 | 2-4 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 18 → 25 | 0 | 4 → 4 | -0.195 | 0.000 |
| Jogador 6 | 2-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 25 → 34 | 0 | 4 → 5 | 0.139 | 0.912 |
| Jogador 6 | 2-6 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 34 → 43 | 2 | 5 → 5 | -0.223 | 0.837 |
| Jogador 6 | 2-7 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 43 → 54 | 0 | 5 → 5 | 0.199 | 0.000 |
| Jogador 6 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 54 → 68 | 0 | 5 → 5 | -0.031 | 0.905 |
| Jogador 6 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 68 → 82 | 0 | 5 → 5 | 0.000 | 0.983 |
| Jogador 6 | 3-3 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 82 → 96 | 0 | 5 → 5 | -0.169 | 0.922 |
| Jogador 6 | 3-4 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 96 → 109 | 0 | 5 → 5 | 0.208 | 0.000 |
| Jogador 6 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 109 → 123 | 0 | 5 → 5 | -0.045 | 0.905 |
| Jogador 6 | 3-6 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 123 → 139 | 0 | 5 → 5 | 0.008 | 0.937 |
| Jogador 6 | 3-7 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 139 → 154 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 6 | 4-1 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 154 → 170 | 0 | 5 → 6 | 0.008 | 0.950 |
| Jogador 6 | 4-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 170 → 181 | 3 | 6 → 6 | 0.163 | 0.950 |
| Jogador 6 | 4-3 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 181 → 187 | 4 | 6 → 6 | -0.034 | -0.892 |
| Jogador 6 | 4-4 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 187 → 194 | 3 | 6 → 6 | 0.005 | 0.000 |
| Jogador 6 | 4-5 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 194 → 203 | 2 | 6 → 6 | 0.065 | 0.978 |
| Jogador 6 | 4-6 | 4 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 203 → 213 | 0 | 6 → 6 | -0.099 | -0.704 |
| Jogador 6 | 4-7 | 3 | 4.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 213 → 225 | 0 | 6 → 6 | 0.131 | 0.000 |
| Jogador 6 | 5-1 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 225 → 238 | 0 | 6 → 6 | 0.000 | 1.024 |
| Jogador 6 | 5-2 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 238 → 248 | 3 | 6 → 6 | -0.003 | -0.725 |
| Jogador 6 | 5-3 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 248 → 263 | 0 | 6 → 6 | 0.000 | -0.950 |
| Jogador 6 | 5-4 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 263 → 270 | 4 | 6 → 6 | 0.013 | 0.000 |
| Jogador 6 | 5-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 270 → 284 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 284 → 295 | 0 | 6 → 6 | 0.000 | -0.738 |
| Jogador 6 | 5-7 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 295 → 303 | 3 | 6 → 6 | -0.012 | 0.000 |
| Jogador 6 | 6-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 303 → 314 | 0 | 6 → 6 | 0.009 | 0.000 |
| Jogador 6 | 6-2 | 4 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 314 → 328 | 0 | 6 → 6 | 0.002 | 0.000 |
| Jogador 6 | 6-3 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 328 → 336 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 6-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 336 → 347 | 3 | 6 → 6 | -0.008 | 0.000 |
| Jogador 6 | 6-5 | 4 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 347 → 361 | 0 | 6 → 7 | 0.000 | -0.750 |
| Jogador 6 | 6-6 | 4 | 10.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 25% | 361 → 367 | 5 | 7 → 7 | 0.006 | 0.000 |
| Jogador 6 | 6-7 | 4 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 367 → 376 | 2 | 7 → 7 | -0.010 | 0.000 |
| Jogador 6 | 7-1 | 4 | -40.000 | -6.000 | 0 → 0 | 0 → 0 | 25% → 0% | 376 → 376 | 0 | 7 → 7 | -0.118 | -0.750 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 18; mudanças de composição: 0; posicionamento melhorou em 31 ações e piorou em 27.
- Jogador 6 — estado final: ouro 376, nível 7, vida 15.0, colocação 3.
| Jogador 7 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.038 | 0.000 |
| Jogador 7 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.001 | 0.000 |
| Jogador 7 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 2 | 3 → 3 | 0.011 | 0.000 |
| Jogador 7 | 1-4 | 3 | -2.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 7 | 1 | 3 → 4 | 0.001 | 0.000 |
| Jogador 7 | 2-1 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 10 | 2 | 4 → 4 | -0.005 | -0.827 |
| Jogador 7 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 13 | 3 | 4 → 4 | 0.022 | -0.810 |
| Jogador 7 | 2-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 17 | 3 | 4 → 4 | 0.008 | -0.807 |
| Jogador 7 | 2-4 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 21 | 3 | 4 → 4 | -0.034 | 0.000 |
| Jogador 7 | 2-5 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 21 → 26 | 2 | 4 → 5 | 0.090 | -0.810 |
| Jogador 7 | 2-6 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 26 → 31 | 3 | 5 → 5 | 0.081 | 0.846 |
| Jogador 7 | 2-7 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 31 → 35 | 3 | 5 → 5 | 0.002 | 0.000 |
| Jogador 7 | 3-1 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 35 → 43 | 2 | 5 → 5 | -0.015 | 0.921 |
| Jogador 7 | 3-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 43 → 52 | 0 | 5 → 5 | 0.015 | -0.925 |
| Jogador 7 | 3-3 | 3 | -2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 52 → 65 | 0 | 5 → 5 | -0.015 | -0.861 |
| Jogador 7 | 3-4 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 65 → 78 | 0 | 5 → 5 | 0.013 | 0.000 |
| Jogador 7 | 3-5 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 78 → 91 | 0 | 5 → 5 | 0.002 | -0.892 |
| Jogador 7 | 3-6 | 3 | 0.000 | -10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 91 → 107 | 0 | 5 → 5 | 0.000 | -0.878 |
| Jogador 7 | 3-7 | 3 | 0.000 | -12.000 | 0 → 0 | 0 → 0 | 18% → 18% | 107 → 124 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 7 | 4-1 | 3 | -2.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 124 → 134 | 2 | 5 → 6 | 0.003 | -0.921 |
| Jogador 7 | 4-2 | 3 | 6.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 21% | 134 → 143 | 4 | 6 → 6 | 0.029 | -0.892 |
| Jogador 7 | 4-3 | 3 | -22.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 0% | 143 → 139 | 4 | 6 → 6 | -0.167 | -0.921 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 15; mudanças de composição: 0; posicionamento melhorou em 20 ações e piorou em 10.
- Jogador 7 — estado final: ouro 139, nível 6, vida 12.0, colocação 7.
| Jogador 8 | 1-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 8 | 1-2 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.290 | 0.000 |
| Jogador 8 | 1-3 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 5 | 1 | 3 → 3 | 0.273 | 0.000 |
| Jogador 8 | 1-4 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | -0.001 | 0.000 |
| Jogador 8 | 2-1 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 12 | 2 | 4 → 4 | -0.123 | 0.879 |
| Jogador 8 | 2-2 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 17 | 3 | 4 → 4 | 0.100 | 0.837 |
| Jogador 8 | 2-3 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 20 | 3 | 4 → 4 | -0.029 | -0.791 |
| Jogador 8 | 2-4 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 20 → 23 | 3 | 4 → 4 | 0.046 | 0.000 |
| Jogador 8 | 2-5 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 23 → 28 | 3 | 4 → 5 | 0.028 | 0.862 |
| Jogador 8 | 2-6 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 28 → 32 | 3 | 5 → 5 | -0.027 | -0.791 |
| Jogador 8 | 2-7 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 32 → 36 | 3 | 5 → 5 | 0.029 | 0.000 |
| Jogador 8 | 3-1 | 3 | -2.000 | 10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 36 → 41 | 4 | 5 → 5 | -0.142 | 0.921 |
| Jogador 8 | 3-2 | 3 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 41 → 47 | 4 | 5 → 5 | 0.000 | 0.937 |
| Jogador 8 | 3-3 | 3 | 2.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 47 → 59 | 0 | 5 → 5 | 0.142 | 0.921 |
| Jogador 8 | 3-4 | 3 | 0.000 | -10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 59 → 75 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 8 | 3-5 | 3 | 2.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 75 → 90 | 0 | 5 → 5 | -0.006 | 0.987 |
| Jogador 8 | 3-6 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 90 → 106 | 0 | 5 → 5 | 0.000 | 0.954 |
| Jogador 8 | 3-7 | 3 | -2.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 106 → 121 | 0 | 5 → 5 | 0.006 | 0.000 |
| Jogador 8 | 4-1 | 3 | 2.000 | -10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 121 → 139 | 0 | 5 → 6 | 0.002 | 0.950 |
| Jogador 8 | 4-2 | 3 | 8.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 139 → 149 | 4 | 6 → 6 | 0.067 | 1.004 |
| Jogador 8 | 4-3 | 3 | 0.000 | 12.000 | 0 → 0 | 0 → 0 | 21% → 21% | 149 → 157 | 6 | 6 → 6 | 0.001 | 0.978 |
| Jogador 8 | 4-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 157 → 167 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 4-5 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 167 → 175 | 2 | 6 → 6 | 0.000 | -0.921 |
| Jogador 8 | 4-6 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 175 → 185 | 3 | 6 → 6 | 0.000 | 0.746 |
| Jogador 8 | 4-7 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 185 → 192 | 3 | 6 → 6 | -0.001 | 0.000 |
| Jogador 8 | 5-1 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 192 → 201 | 3 | 6 → 6 | 0.005 | 1.024 |
| Jogador 8 | 5-2 | 4 | 2.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 201 → 216 | 0 | 6 → 6 | -0.004 | 0.739 |
| Jogador 8 | 5-3 | 3 | 0.000 | -12.000 | 0 → 0 | 0 → 0 | 21% → 21% | 216 → 234 | 0 | 6 → 6 | 0.000 | 1.002 |
| Jogador 8 | 5-4 | 3 | -2.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 234 → 248 | 0 | 6 → 6 | 0.006 | 0.000 |
| Jogador 8 | 5-5 | 3 | 2.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 248 → 261 | 0 | 6 → 6 | -0.005 | -0.944 |
| Jogador 8 | 5-6 | 4 | 0.000 | -12.000 | 0 → 0 | 0 → 0 | 21% → 21% | 261 → 278 | 0 | 6 → 6 | 0.000 | -0.683 |
| Jogador 8 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 278 → 289 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 289 → 300 | 0 | 6 → 6 | 0.002 | 0.743 |
| Jogador 8 | 6-2 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 300 → 310 | 0 | 6 → 6 | 0.000 | -1.475 |
| Jogador 8 | 6-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 310 → 321 | 0 | 6 → 6 | 0.000 | -1.475 |
| Jogador 8 | 6-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 321 → 332 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 6-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 332 → 343 | 0 | 6 → 7 | 0.012 | 0.000 |
| Jogador 8 | 6-6 | 4 | 6.000 | 8.000 | 0 → 0 | 0 → 1 | 21% → 25% | 343 → 347 | 7 | 7 → 7 | -0.004 | -0.712 |
| Jogador 8 | 6-7 | 4 | 0.000 | 16.000 | 0 → 0 | 1 → 1 | 25% → 25% | 347 → 350 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 8 | 7-1 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 350 → 361 | 0 | 7 → 7 | -0.093 | 0.000 |
| Jogador 8 | 7-2 | 5 | -32.000 | -26.000 | 0 → 0 | 1 → 0 | 25% → 0% | 361 → 358 | 3 | 7 → 7 | -0.033 | -0.560 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 26, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 24 ações e piorou em 19.
- Jogador 8 — estado final: ouro 358, nível 7, vida 3.0, colocação 2.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 16 | 11 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 14 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 24 | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| Jogador 4 | 23 | 14 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| Jogador 5 | 12 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 6 | 18 | 11 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 15 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 27 | 15 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **3**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


## Ciclo de vida de compras, unidades e custo de oportunidade

| Jogador | Compras executadas | Compras inconclusivas/falhas | Vendas executadas | Rollbacks explícitos | Transições de unidade | Anomalias |
|---|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 16 | 0 | 11 | 0 | 75 | 0 |
- Jogador 1 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (3, step 8): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (4, step 10): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (5, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (5, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (6, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (7, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (7, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (8, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (9, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (9, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (10, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (11, step 31): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (12, step 34): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (13, step 37): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (14, step 40): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (15, step 44): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (17, step 49): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (19, step 55): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (20, step 58): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (20, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (21, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (22, step 64): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (22, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (23, step 67): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (24, step 70): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (24, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (24, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (25, step 74): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (26, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (26, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (27, step 80): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (28, step 85): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (29, step 87): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 2 | 14 | 0 | 7 | 0 | 117 | 0 |
- Jogador 2 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (5, step 13): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (5, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (6, step 16): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (6, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (7, step 19): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (7, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (8, step 22): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (9, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (9, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (10, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (11, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (12, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (13, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (14, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (19, step 55): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (20, step 58): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (20, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (21, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (22, step 64): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (22, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (23, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (24, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (24, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (25, step 74): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (25, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (26, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (26, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (27, step 80): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (28, step 84): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (28, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (29, step 87): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (31, step 93): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (31, step 94): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (31, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — SELL (32, step 97): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (38, step 120): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (38, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (38, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (39, step 124): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (39, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (39, step 126): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (40, step 129): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (40, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (41, step 132): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (41, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (41, step 134): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (41, step 135): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 3 | 24 | 0 | 17 | 0 | 74 | 0 |
- Jogador 3 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (5, step 13): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (5, step 14): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (6, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (7, step 19): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (7, step 20): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (8, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (9, step 25): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (9, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (10, step 28): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (11, step 31): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (12, step 34): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (13, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (14, step 40): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (15, step 43): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (16, step 47): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (17, step 50): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (18, step 53): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (19, step 56): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (20, step 58): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (20, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (21, step 62): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (22, step 64): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (22, step 65): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (23, step 67): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (24, step 70): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (25, step 74): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (26, step 77): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (27, step 80): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (28, step 84): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (28, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (29, step 87): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (29, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (30, step 90): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (30, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (31, step 93): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (31, step 94): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (31, step 95): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (32, step 97): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 4 | 23 | 0 | 14 | 0 | 58 | 0 |
- Jogador 4 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (5, step 13): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (5, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (6, step 17): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (7, step 19): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (7, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (8, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (9, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (9, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (10, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (11, step 31): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (11, step 32): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (12, step 34): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (12, step 35): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (15, step 44): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (16, step 47): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (17, step 50): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (18, step 53): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (19, step 56): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (20, step 58): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (20, step 59): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (21, step 62): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (22, step 64): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (22, step 65): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (23, step 67): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (23, step 68): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (24, step 70): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (24, step 71): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (24, step 72): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (25, step 74): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (25, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (26, step 77): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (26, step 78): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 5 | 12 | 0 | 4 | 0 | 64 | 0 |
- Jogador 5 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (2, step 4): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (5, step 13): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (5, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (6, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (7, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (7, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (8, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (9, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (9, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (10, step 28): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (11, step 31): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (12, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (13, step 37): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (14, step 40): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (15, step 43): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (18, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (20, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (21, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 6 | 18 | 0 | 11 | 0 | 116 | 0 |
- Jogador 6 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (2, step 4): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (5, step 13): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (5, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (6, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (7, step 19): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (7, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (8, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (9, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (9, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (10, step 28): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (11, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (12, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (13, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (14, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (15, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (16, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (18, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (20, step 58): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (20, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (21, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (22, step 64): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (22, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (23, step 67): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (24, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (24, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (25, step 74): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (25, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (26, step 77): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (27, step 80): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (27, step 81): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (27, step 82): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (28, step 84): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (29, step 87): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (29, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (30, step 90): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (32, step 97): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (32, step 98): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (33, step 101): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (33, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (34, step 104): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (35, step 110): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (36, step 112): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (36, step 113): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (36, step 114): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — SELL (37, step 116): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (38, step 121): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (38, step 122): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (39, step 124): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (39, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (39, step 126): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (40, step 129): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (40, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 7 | 15 | 0 | 7 | 0 | 58 | 0 |
- Jogador 7 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (4, step 10): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (5, step 13): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (5, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (6, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (7, step 19): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (7, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (8, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (9, step 25): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (9, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (10, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (11, step 31): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (12, step 34): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (13, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (14, step 40): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (17, step 50): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (18, step 53): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (19, step 55): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (20, step 58): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (20, step 59): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (21, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 8 | 27 | 0 | 15 | 0 | 98 | 0 |
- Jogador 8 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (3, step 7): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (4, step 10): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (5, step 13): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (5, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (6, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (7, step 19): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (7, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (8, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (9, step 25): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (9, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (10, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (11, step 31): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (12, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (14, step 40): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (15, step 43): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (15, step 44): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (16, step 46): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (17, step 49): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (18, step 52): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (18, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (19, step 55): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (21, step 61): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (21, step 62): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (22, step 64): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (23, step 67): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (24, step 70): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (24, step 71): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (25, step 74): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (25, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (26, step 77): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (26, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (27, step 80): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (27, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (27, step 82): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (28, step 84): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (28, step 85): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (29, step 87): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (29, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (30, step 90): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (30, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (31, step 93): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (31, step 94): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (38, step 120): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (38, step 121): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (38, step 122): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (39, step 124): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (39, step 125): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (39, step 126): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (40, step 129): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (40, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (41, step 132): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (41, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (41, step 134): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (41, step 135): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.

Custos realizados vêm de deltas observados. Custo potencial só deve ser estimado quando alternativas e premissas estiverem registradas; ausência de evidência permanece indisponível, não zero.
Identidade UUID é a referência forte. Fallback por campeão/estrela/local/slot é explicitamente fraco e não prova continuidade entre movimentos ou compactação.
Falha e rollback só são separados quando há evento explícito de rollback; sem isso o status permanece agrupado ou inconclusivo.


## Loops, indecisão e comportamento estratégico

| Jogador | Ações analisadas | Alertas | Sem mudança | Estado recorrente | Buy/sell/rebuy | Reroll sem progresso | XP/reroll | Pivots sem ganho | Pivot sem evidência nova | Troca de unidade | Plano inviável persistente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 56 | 32 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 31 | 0 |
- **Jogador 1 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 1 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 13** — ações: MOVE=1, SELL=1.
- **Jogador 1 · round 14** — ações: MOVE=1, SELL=1.
- **Jogador 1 · round 15** — ações: SELL=2.
- **Jogador 1 · round 16** — ações: SELL=1.
- **Jogador 1 · round 17** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 18** — ações: SELL=1.
- **Jogador 1 · round 19** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 22** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 23** — ações: MOVE=1, SELL=1.
- **Jogador 1 · round 24** — ações: MOVE=2, SELL=1.
- **Jogador 1 · round 25** — ações: SELL=1.
- **Jogador 1 · round 26** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 27** — ações: SELL=1.
- **Jogador 1 · round 28** — ações: BUY=1.
- **Jogador 1 · round 29** — ações: SELL=1.
- **Jogador 1 · round 3** — ações: BUY=2.
- **Jogador 1 · round 31** — ações: HOLD=1.
- **Jogador 1 · round 32** — ações: HOLD=1.
- **Jogador 1 · round 33** — ações: HOLD=1.
- **Jogador 1 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 5** — ações: MOVE=2.
- **Jogador 1 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 7** — ações: MOVE=2.
- **Jogador 1 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 9** — ações: MOVE=2.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 1 MOVE, step 11 MOVE, step 13 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 5 MOVE, step 13 MOVE, step 14 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 14 MOVE, step 17 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 13 MOVE, step 14 MOVE, step 17 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 19 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 13 MOVE, step 19 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 13 MOVE, step 19 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 19 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 19 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 19 MOVE, step 20 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 25 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 25 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 26 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 34 BUY, step 46 SELL, step 58 BUY. DA_18_MasterYi_AD: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 59 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 65 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 59 MOVE, step 62 MOVE, step 65 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 59 MOVE, step 62 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 65 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 68 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 65 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 68 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 71 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 72 MOVE, step 78 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 2 | 76 | 62 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 62 | 0 |
- **Jogador 2 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 2 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 11** — ações: MOVE=2.
- **Jogador 2 · round 12** — ações: MOVE=2.
- **Jogador 2 · round 13** — ações: MOVE=2.
- **Jogador 2 · round 14** — ações: MOVE=2.
- **Jogador 2 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 2 · round 18** — ações: SELL=1.
- **Jogador 2 · round 19** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 20** — ações: MOVE=2.
- **Jogador 2 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 22** — ações: MOVE=2.
- **Jogador 2 · round 23** — ações: MOVE=2.
- **Jogador 2 · round 24** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 25** — ações: MOVE=2.
- **Jogador 2 · round 26** — ações: MOVE=2.
- **Jogador 2 · round 27** — ações: SELL=1.
- **Jogador 2 · round 28** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 29** — ações: SELL=1.
- **Jogador 2 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 31** — ações: BUY=1, MOVE=2.
- **Jogador 2 · round 32** — ações: SELL=1.
- **Jogador 2 · round 34** — ações: HOLD=1.
- **Jogador 2 · round 35** — ações: HOLD=1.
- **Jogador 2 · round 36** — ações: HOLD=1.
- **Jogador 2 · round 37** — ações: HOLD=1.
- **Jogador 2 · round 38** — ações: BUY=1, MOVE=2.
- **Jogador 2 · round 39** — ações: BUY=1, MOVE=2.
- **Jogador 2 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 40** — ações: MOVE=2.
- **Jogador 2 · round 41** — ações: MOVE=4.
- **Jogador 2 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 9** — ações: MOVE=2.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 14 MOVE, step 17 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 26 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 31 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 31 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 34 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 34 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 37 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 37 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 38 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 35 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 40 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 40 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 44 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 50 MOVE, step 56 MOVE, step 58 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 41 MOVE, step 58 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 58 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 58 MOVE, step 59 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 58 MOVE, step 64 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 59 MOVE, step 62 MOVE, step 64 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 58 MOVE, step 64 MOVE, step 65 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 65 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 64 MOVE, step 67 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 64 MOVE, step 65 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 64 MOVE, step 67 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 68 MOVE, step 70 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 38 MOVE, step 70 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 67 MOVE, step 68 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 70 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 67 MOVE, step 74 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 68 MOVE, step 71 MOVE, step 74 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 67 MOVE, step 74 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 70 MOVE, step 71 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 74 MOVE, step 77 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 75 MOVE, step 77 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 74 MOVE, step 75 MOVE, step 78 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 74 MOVE, step 77 MOVE, step 78 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 77 MOVE, step 78 MOVE, step 85 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 85 MOVE, step 94 MOVE, step 95 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 75 MOVE, step 77 MOVE, step 95 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 94 MOVE, step 121 MOVE, step 122 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 94 MOVE, step 95 MOVE, step 122 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 121 MOVE, step 122 MOVE, step 126 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 121 MOVE, step 125 MOVE, step 126 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 122 MOVE, step 126 MOVE, step 129 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 125 MOVE, step 126 MOVE, step 130 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 125 MOVE, step 129 MOVE, step 130 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 126 MOVE, step 129 MOVE, step 132 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 126 MOVE, step 130 MOVE, step 132 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 129 MOVE, step 132 MOVE, step 133 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 130 MOVE, step 132 MOVE, step 134 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 132 MOVE, step 134 MOVE, step 135 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 2 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 129 MOVE, step 130 MOVE, step 135 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 3 | 59 | 18 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 15 | 0 |
- **Jogador 3 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 3 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 13** — ações: MOVE=2.
- **Jogador 3 · round 14** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 15** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 16** — ações: SELL=2.
- **Jogador 3 · round 17** — ações: SELL=2.
- **Jogador 3 · round 18** — ações: SELL=2.
- **Jogador 3 · round 19** — ações: SELL=2.
- **Jogador 3 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 20** — ações: BUY=2.
- **Jogador 3 · round 21** — ações: BUY=2.
- **Jogador 3 · round 22** — ações: BUY=2.
- **Jogador 3 · round 23** — ações: BUY=1.
- **Jogador 3 · round 24** — ações: BUY=1.
- **Jogador 3 · round 25** — ações: BUY=1.
- **Jogador 3 · round 26** — ações: SELL=1.
- **Jogador 3 · round 27** — ações: BUY=1.
- **Jogador 3 · round 28** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 29** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 30** — ações: MOVE=1, SELL=1.
- **Jogador 3 · round 31** — ações: SELL=3.
- **Jogador 3 · round 32** — ações: SELL=1.
- **Jogador 3 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 5** — ações: BUY=2.
- **Jogador 3 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 7** — ações: BUY=2.
- **Jogador 3 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 35 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 37 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 37 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 38 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 25 BUY, step 56 SELL, step 58 BUY. DA_18_Tristana: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 3 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 22 BUY, step 55 SELL, step 70 BUY. DA_18_Rengar: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 3 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 34 BUY, step 52 SELL, step 74 BUY. DA_Vi18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 41 MOVE, step 85 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 85 MOVE, step 88 MOVE, step 91 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 4 | 51 | 8 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 6 | 0 |
- **Jogador 4 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 4 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 11** — ações: BUY=2.
- **Jogador 4 · round 12** — ações: BUY=2.
- **Jogador 4 · round 13** — ações: HOLD=1.
- **Jogador 4 · round 14** — ações: HOLD=1.
- **Jogador 4 · round 15** — ações: BUY=1, SELL=1.
- **Jogador 4 · round 16** — ações: BUY=1, SELL=1.
- **Jogador 4 · round 17** — ações: SELL=2.
- **Jogador 4 · round 18** — ações: SELL=2.
- **Jogador 4 · round 19** — ações: SELL=2.
- **Jogador 4 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 20** — ações: BUY=2.
- **Jogador 4 · round 21** — ações: BUY=2.
- **Jogador 4 · round 22** — ações: BUY=2.
- **Jogador 4 · round 23** — ações: BUY=1, SELL=1.
- **Jogador 4 · round 24** — ações: BUY=1, SELL=2.
- **Jogador 4 · round 25** — ações: MOVE=1, SELL=1.
- **Jogador 4 · round 26** — ações: SELL=2.
- **Jogador 4 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 6** — ações: BUY=2.
- **Jogador 4 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 9** — ações: MOVE=2.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 20 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 25 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 25 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 44 BUY, step 53 SELL, step 58 BUY. DA_18_Yunara: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 4 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 10 BUY, step 46 SELL, step 64 BUY. DA_18_Teemo: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 29 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 5 | 42 | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29 | 0 |
- **Jogador 5 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 5 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 12** — ações: MOVE=2.
- **Jogador 5 · round 13** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 14** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 15** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 5 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 5 · round 18** — ações: MOVE=1, SELL=1.
- **Jogador 5 · round 19** — ações: MOVE=1, SELL=1.
- **Jogador 5 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 7** — ações: MOVE=2.
- **Jogador 5 · round 8** — ações: MOVE=2.
- **Jogador 5 · round 9** — ações: MOVE=2.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 17 MOVE, step 19 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 19 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 19 MOVE, step 22 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 22 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 19 MOVE, step 20 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 19 MOVE, step 22 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 26 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 22 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 29 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 34 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 34 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 41 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 44 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 44 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 44 MOVE, step 50 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 44 MOVE, step 47 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 50 MOVE, step 56 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 50 MOVE, step 53 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 5 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 50 MOVE, step 56 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 6 | 75 | 52 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 49 | 0 |
- **Jogador 6 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 6 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 11** — ações: MOVE=2.
- **Jogador 6 · round 12** — ações: MOVE=2.
- **Jogador 6 · round 13** — ações: MOVE=2.
- **Jogador 6 · round 14** — ações: MOVE=2.
- **Jogador 6 · round 15** — ações: MOVE=2.
- **Jogador 6 · round 16** — ações: MOVE=2.
- **Jogador 6 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 6 · round 18** — ações: MOVE=1, SELL=1.
- **Jogador 6 · round 19** — ações: SELL=1.
- **Jogador 6 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 22** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 23** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 24** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 25** — ações: MOVE=1, SELL=1.
- **Jogador 6 · round 26** — ações: SELL=1.
- **Jogador 6 · round 27** — ações: BUY=1, MOVE=1, SELL=1.
- **Jogador 6 · round 28** — ações: SELL=1.
- **Jogador 6 · round 29** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 30** — ações: SELL=1.
- **Jogador 6 · round 32** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 33** — ações: MOVE=2.
- **Jogador 6 · round 34** — ações: SELL=1.
- **Jogador 6 · round 35** — ações: BUY=1.
- **Jogador 6 · round 36** — ações: BUY=1, MOVE=1, SELL=1.
- **Jogador 6 · round 37** — ações: SELL=1.
- **Jogador 6 · round 38** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 39** — ações: BUY=1, MOVE=2.
- **Jogador 6 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 40** — ações: MOVE=2.
- **Jogador 6 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 8** — ações: MOVE=2.
- **Jogador 6 · round 9** — ações: MOVE=2.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 14 MOVE, step 17 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 22 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 22 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 22 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 23 MOVE, step 25 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 22 MOVE, step 25 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 25 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 29 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 25 MOVE, step 26 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 31 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 32 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 31 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 34 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 34 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 37 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 37 MOVE, step 40 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 40 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 35 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 40 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 41 MOVE, step 43 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 40 MOVE, step 43 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 44 MOVE, step 46 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 43 MOVE, step 46 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 38 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 43 MOVE, step 46 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 47 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 44 MOVE, step 46 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 46 MOVE, step 50 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 43 MOVE, step 44 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 47 MOVE, step 50 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 10 BUY, step 49 SELL, step 67 BUY. DA_Murkwolf18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 65 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 70 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 68 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 68 MOVE, step 70 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 68 MOVE, step 71 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 75 MOVE, step 82 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 58 BUY, step 80 SELL, step 97 BUY. DA_18_MasterYi_AD: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 70 MOVE, step 71 MOVE, step 101 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 88 MOVE, step 98 MOVE, step 101 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 101 MOVE, step 102 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 101 MOVE, step 102 MOVE, step 114 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 67 BUY, step 74 SELL, step 124 BUY. DA_Murkwolf18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 122 MOVE, step 125 MOVE, step 126 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 125 MOVE, step 129 MOVE, step 130 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 6 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 125 MOVE, step 126 MOVE, step 130 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 7 | 42 | 20 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 18 | 0 |
- **Jogador 7 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 7 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 13** — ações: MOVE=2.
- **Jogador 7 · round 14** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 15** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 7 · round 17** — ações: SELL=2.
- **Jogador 7 · round 18** — ações: SELL=2.
- **Jogador 7 · round 19** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 20** — ações: BUY=2.
- **Jogador 7 · round 21** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 14 MOVE, step 17 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 26 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 35 MOVE, step 37 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 37 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 37 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 41 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 38 MOVE, step 44 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 41 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 44 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 13 BUY, step 49 SELL, step 55 BUY. DA_18_Alistar: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 44 MOVE, step 47 MOVE, step 56 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 25 BUY, step 43 SELL, step 58 BUY. DA_18_Sejuani: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
| Jogador 8 | 76 | 41 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 35 | 0 |
- **Jogador 8 · round 1** — ações: HOLD=1, MOVE=1.
- **Jogador 8 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 12** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 13** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 14** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 15** — ações: SELL=2.
- **Jogador 8 · round 16** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 17** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 18** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 19** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 2** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 20** — ações: BUY=1.
- **Jogador 8 · round 21** — ações: BUY=2.
- **Jogador 8 · round 22** — ações: BUY=1.
- **Jogador 8 · round 23** — ações: BUY=1.
- **Jogador 8 · round 24** — ações: BUY=1, SELL=1.
- **Jogador 8 · round 25** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 26** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 27** — ações: MOVE=2, SELL=1.
- **Jogador 8 · round 28** — ações: SELL=2.
- **Jogador 8 · round 29** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 30** — ações: MOVE=1, SELL=1.
- **Jogador 8 · round 31** — ações: SELL=2.
- **Jogador 8 · round 34** — ações: HOLD=1.
- **Jogador 8 · round 35** — ações: HOLD=1.
- **Jogador 8 · round 36** — ações: HOLD=1.
- **Jogador 8 · round 37** — ações: HOLD=1.
- **Jogador 8 · round 38** — ações: BUY=3.
- **Jogador 8 · round 39** — ações: BUY=3.
- **Jogador 8 · round 4** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 40** — ações: MOVE=2.
- **Jogador 8 · round 41** — ações: BUY=1, MOVE=3.
- **Jogador 8 · round 5** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 7** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 9** — ações: BUY=1, MOVE=1.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 14 MOVE, step 17 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 20 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 14 MOVE, step 17 MOVE, step 23 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 23 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 20 MOVE, step 26 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 26 MOVE, step 29 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 26 MOVE, step 29 MOVE, step 32 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 29 MOVE, step 32 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 23 MOVE, step 35 MOVE, step 38 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 38 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 32 MOVE, step 35 MOVE, step 41 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 41 MOVE, step 47 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 41 MOVE, step 47 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 38 MOVE, step 50 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 50 MOVE, step 53 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 47 MOVE, step 50 MOVE, step 56 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 47 MOVE, step 53 MOVE, step 56 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 28 BUY, step 52 SELL, step 61 BUY. DA_18_Diana: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 19 BUY, step 44 SELL, step 70 BUY. DA_18_Cassiopeia: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 50 MOVE, step 53 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 53 MOVE, step 75 MOVE, step 78 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 53 MOVE, step 56 MOVE, step 78 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 78 MOVE, step 81 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 75 MOVE, step 78 MOVE, step 82 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 75 MOVE, step 81 MOVE, step 82 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 78 MOVE, step 82 MOVE, step 88 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 78 MOVE, step 81 MOVE, step 88 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 81 MOVE, step 88 MOVE, step 91 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 81 MOVE, step 82 MOVE, step 91 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 13 BUY, step 43 SELL, step 121 BUY. DA_18_Teemo: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 74 BUY, step 93 SELL, step 124 BUY. DA_18_Hecarim: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 70 BUY, step 94 SELL, step 125 BUY. DA_18_Cassiopeia: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 82 MOVE, step 88 MOVE, step 129 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 88 MOVE, step 129 MOVE, step 130 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 88 MOVE, step 91 MOVE, step 130 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 64 BUY, step 87 SELL, step 132 BUY. DA_Fiddlesticks18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 91 MOVE, step 130 MOVE, step 133 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 129 MOVE, step 133 MOVE, step 134 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 129 MOVE, step 130 MOVE, step 134 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 130 MOVE, step 134 MOVE, step 135 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 8 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 130 MOVE, step 133 MOVE, step 135 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.

Alertas de ciclo e pivot são hipóteses, não vereditos: a ausência de ganho mensurável não prova que a ação foi ruim. Cada evidência preserva referências para decisão, Evaluator, Planner/Controller, máscara e recompensas quando esses dados existem.
Máscaras, recomendações e rewards são contexto de auditoria; esta análise não altera ações, política ou recompensa PPO. Campos ausentes permanecem indisponíveis.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| MEDIUM | Jogador 1 | 4-5 | 67 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Teemo) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 5-4 | 87 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Krug18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| HIGH | Jogador 1 | 1-1 | 3 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 1-2 | 6 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 1-3 | 9 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 1-4 | 12 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 2-1 | 15 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 2-2 | 18 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 2-3 | 21 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 2-4 | 24 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 2-5 | 27 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 2-6 | 30 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 2-7 | 33 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 3-1 | 36 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 3-2 | 39 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 3-3 | 42 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 3-4 | 45 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 3-5 | 48 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 3-6 | 51 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 3-7 | 54 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 4-1 | 57 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 4-2 | 60 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 4-3 | 63 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 4-4 | 66 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 4-5 | 69 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 4-6 | 73 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 4-7 | 76 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 5-1 | 79 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 5-2 | 83 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 5-3 | 86 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 5-4 | 89 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 5-5 | 92 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 5-6 | 96 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 5-7 | 99 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 1 | 6-1 | 103 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| LOW | Jogador 1 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 1-4 | 189 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-1 | 237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-2 | 285 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-5 | 429 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-6 | 478 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-7 | 526 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-1 | 574 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-3 | 671 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-4 | 719 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-5 | 769 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-6 | 819 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-7 | 870 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-4 | 1065 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-5 | 1113 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-5 | 1114 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-6 | 1174 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-7 | 1224 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-1 | 1275 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-2 | 1340 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-3 | 1391 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-4 | 1442 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-5 | 1493 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-6 | 1530 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-7 | 1567 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-1 | 1618 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 6-1 | 1619 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| HIGH | Jogador 2 | 1-1 | 3 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 1-2 | 6 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 1-3 | 9 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 1-4 | 12 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 2-1 | 15 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 2-2 | 18 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 2-3 | 21 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 2-4 | 24 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 2-5 | 27 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 2-6 | 30 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 2-7 | 33 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 3-1 | 36 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 3-2 | 39 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 3-3 | 42 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 3-4 | 45 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 3-5 | 48 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 3-6 | 51 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 3-7 | 54 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 4-1 | 57 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 4-2 | 60 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 4-3 | 63 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 4-4 | 66 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 4-5 | 69 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 4-6 | 73 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 4-7 | 76 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 5-1 | 79 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 5-2 | 83 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 5-3 | 86 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 5-4 | 89 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 5-5 | 92 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 5-6 | 96 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 5-7 | 99 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 6-1 | 103 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 6-2 | 107 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 6-3 | 111 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 6-4 | 115 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 6-5 | 119 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 6-6 | 123 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 6-7 | 127 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 7-1 | 131 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 2 | 7-2 | 136 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| LOW | Jogador 2 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-1 | 45 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-4 | 189 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-1 | 237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-2 | 285 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-2 | 286 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-3 | 334 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-4 | 383 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-1 | 575 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-1 | 576 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-2 | 624 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-5 | 768 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-2 | 966 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-3 | 1014 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-3 | 1015 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-4 | 1067 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-5 | 1117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-6 | 1178 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-6 | 1179 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-7 | 1227 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-7 | 1228 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-1 | 1276 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-2 | 1338 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-3 | 1389 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-4 | 1441 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-5 | 1492 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-6 | 1557 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-6 | 1558 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-7 | 1608 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 5-7 | 1609 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-1 | 1674 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-1 | 1675 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-2 | 1713 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-2 | 1714 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-3 | 1752 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-3 | 1753 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-4 | 1791 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-4 | 1792 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-5 | 1830 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-5 | 1831 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-6 | 1898 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 6-6 | 1899 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-7 | 1964 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 7-1 | 2032 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 7-1 | 2033 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 7-2 | 2117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| HIGH | Jogador 3 | 1-1 | 3 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 1-2 | 6 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 1-3 | 9 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 1-4 | 12 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 2-1 | 15 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 2-2 | 18 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 2-3 | 21 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 2-4 | 24 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 2-5 | 27 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 2-6 | 30 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 2-7 | 33 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 3-1 | 36 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 3-2 | 39 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 3-3 | 42 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 3-4 | 45 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 3-5 | 48 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 3-6 | 51 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 3-7 | 54 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 4-1 | 57 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 4-2 | 60 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 4-3 | 63 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 4-4 | 66 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 4-5 | 69 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 4-6 | 73 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 4-7 | 76 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 5-1 | 79 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 5-2 | 83 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 5-3 | 86 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 5-4 | 89 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 5-5 | 92 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 5-6 | 96 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 5-7 | 99 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 3 | 6-1 | 103 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| LOW | Jogador 3 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-4 | 188 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 2-1 | 237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 3 | 2-5 | 430 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-6 | 478 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-7 | 526 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-2 | 623 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 672 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-4 | 720 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 769 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 817 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-7 | 865 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 913 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-2 | 961 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-3 | 1010 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-4 | 1059 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-5 | 1108 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-6 | 1170 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-7 | 1219 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-1 | 1270 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-2 | 1334 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-3 | 1387 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-4 | 1439 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-5 | 1491 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-6 | 1553 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-7 | 1606 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-1 | 1672 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 6-1 | 1673 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 4 | 4-7 | 74 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| HIGH | Jogador 4 | 1-1 | 3 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 1-2 | 6 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 1-3 | 9 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 1-4 | 12 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 2-1 | 15 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 2-2 | 18 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 2-3 | 21 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 2-4 | 24 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 2-5 | 27 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 2-6 | 30 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 2-7 | 33 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 3-1 | 36 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 3-2 | 39 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 3-3 | 42 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 3-4 | 45 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 3-5 | 48 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 3-6 | 51 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 3-7 | 54 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 4-1 | 57 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 4-2 | 60 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 4-3 | 63 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 4-4 | 66 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 4-5 | 69 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 4-6 | 73 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 4-7 | 76 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 4 | 5-1 | 79 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| LOW | Jogador 4 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-3 | 140 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-3 | 332 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-4 | 381 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-5 | 429 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-1 | 1247 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-1 | 1248 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| HIGH | Jogador 5 | 1-1 | 3 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 1-2 | 6 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 1-3 | 9 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 1-4 | 12 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 2-1 | 15 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 2-2 | 18 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 2-3 | 21 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 2-4 | 24 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 2-5 | 27 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 2-6 | 30 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 2-7 | 33 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 3-1 | 36 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 3-2 | 39 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 3-3 | 42 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 3-4 | 45 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 3-5 | 48 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 3-6 | 51 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 3-7 | 54 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 4-1 | 57 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 4-2 | 60 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 5 | 4-3 | 63 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| LOW | Jogador 5 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-3 | 140 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 1-4 | 188 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 1-4 | 189 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-1 | 237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-1 | 238 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-2 | 286 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-2 | 287 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-3 | 335 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-3 | 336 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-4 | 384 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-4 | 385 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-7 | 530 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-1 | 578 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-1 | 579 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-2 | 627 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-5 | 773 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-6 | 821 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-6 | 822 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-7 | 870 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-7 | 871 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-1 | 919 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-2 | 967 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-3 | 1016 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-3 | 1017 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 6 | 6-4 | 112 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| HIGH | Jogador 6 | 1-1 | 3 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 1-2 | 6 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 1-3 | 9 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 1-4 | 12 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 2-1 | 15 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 2-2 | 18 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 2-3 | 21 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 2-4 | 24 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 2-5 | 27 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 2-6 | 30 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 2-7 | 33 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 3-1 | 36 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 3-2 | 39 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 3-3 | 42 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 3-4 | 45 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 3-5 | 48 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 3-6 | 51 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 3-7 | 54 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 4-1 | 57 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 4-2 | 60 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 4-3 | 63 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 4-4 | 66 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 4-5 | 69 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 4-6 | 73 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 4-7 | 76 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 5-1 | 79 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 5-2 | 83 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 5-3 | 86 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 5-4 | 89 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 5-5 | 92 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 5-6 | 96 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 5-7 | 99 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 6-1 | 103 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 6-2 | 107 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 6-3 | 111 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 6-4 | 115 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 6-5 | 119 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 6-6 | 123 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 6-7 | 127 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 6 | 7-1 | 131 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| LOW | Jogador 6 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-1 | 45 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-3 | 141 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-3 | 334 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 2-4 | 382 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-6 | 478 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-1 | 574 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-1 | 575 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-2 | 623 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-2 | 624 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-3 | 672 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-5 | 768 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-5 | 769 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-6 | 818 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-6 | 819 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-7 | 867 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 868 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-1 | 917 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 918 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-2 | 968 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-3 | 1016 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-4 | 1064 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-5 | 1114 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-6 | 1175 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-6 | 1176 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-7 | 1226 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-1 | 1277 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-2 | 1339 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-3 | 1390 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-4 | 1440 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-5 | 1491 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-6 | 1554 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-7 | 1605 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-1 | 1671 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-2 | 1737 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-3 | 1801 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-4 | 1865 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-5 | 1931 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-6 | 1997 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-7 | 2062 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 7-1 | 2130 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 7-1 | 2131 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| HIGH | Jogador 7 | 1-1 | 3 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 1-2 | 6 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 1-3 | 9 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 1-4 | 12 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 2-1 | 15 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 2-2 | 18 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 2-3 | 21 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 2-4 | 24 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 2-5 | 27 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 2-6 | 30 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 2-7 | 33 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 3-1 | 36 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 3-2 | 39 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 3-3 | 42 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 3-4 | 45 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 3-5 | 48 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 3-6 | 51 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 3-7 | 54 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 4-1 | 57 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 4-2 | 60 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 7 | 4-3 | 63 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| LOW | Jogador 7 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-2 | 92 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-3 | 140 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 1-3 | 141 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-4 | 189 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-1 | 237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-1 | 238 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-2 | 286 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-2 | 287 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-3 | 335 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-3 | 336 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-4 | 385 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-4 | 386 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-5 | 434 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-5 | 435 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-6 | 483 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-7 | 531 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-1 | 580 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-2 | 628 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-3 | 677 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-4 | 725 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-5 | 773 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-6 | 821 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 870 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-1 | 918 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-2 | 966 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-3 | 1015 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-3 | 1016 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 8 | 4-6 | 71 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_LeBlanc) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| HIGH | Jogador 8 | 1-1 | 3 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 1-2 | 6 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 1-3 | 9 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 1-4 | 12 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 2-1 | 15 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 2-2 | 18 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 2-3 | 21 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 2-4 | 24 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 2-5 | 27 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 2-6 | 30 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 2-7 | 33 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 3-1 | 36 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 3-2 | 39 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 3-3 | 42 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 3-4 | 45 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 3-5 | 48 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 3-6 | 51 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 3-7 | 54 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 4-1 | 57 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 4-2 | 60 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 4-3 | 63 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 4-4 | 66 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 4-5 | 69 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 4-6 | 73 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 4-7 | 76 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 5-1 | 79 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 5-2 | 83 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 5-3 | 86 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 5-4 | 89 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 5-5 | 92 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 5-6 | 96 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 5-7 | 99 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 6-1 | 103 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 6-2 | 107 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 6-3 | 111 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 6-4 | 115 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 6-5 | 119 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 6-6 | 123 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 6-7 | 127 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 7-1 | 131 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| HIGH | Jogador 8 | 7-2 | 136 | ACTION_PARAMETER_MASK_MISMATCH | Parâmetros da ação não correspondem à máscara condicional capturada. |
| LOW | Jogador 8 | 1-1 | 44 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 1-2 | 92 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 3-2 | 623 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-3 | 672 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-4 | 721 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-5 | 769 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-1 | 914 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-2 | 963 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-3 | 1011 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-4 | 1060 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-5 | 1111 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-6 | 1176 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-7 | 1229 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-1 | 1281 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-2 | 1345 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-3 | 1396 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-4 | 1449 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-5 | 1499 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-6 | 1564 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-7 | 1615 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 6-1 | 1679 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 6-2 | 1716 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 6-3 | 1753 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 6-4 | 1790 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 6-5 | 1827 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 6-6 | 1889 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 6-7 | 1952 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 7-1 | 2019 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 7-1 | 2020 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 7-2 | 2101 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 7-2 | 2102 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

