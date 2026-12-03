<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **16**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3714**
- Achados: **258**
- CRITICAL: 0 | HIGH: 0 | MEDIUM: 71 | LOW: 187

## Metadados da sessão

- Match ID: 7304cca3-444d-4b39-aae5-59c4a41a56e5
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: c67104980c72050666d58dee5316783592d6ef733845e0dd7a9680b76606e721
- Policy: TFTPolicy | Observation dim: 1 | Action dims: [9, 5, 9, 28, 28, 28]
- Sidecars estruturados descobertos: 8

- Decisões analisadas enquanto os jogadores estavam vivos: **3187**
- Entradas posteriores à eliminação ignoradas: **527**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 229 | 8 | 30 | 2 | 25 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 315 | 7 | 4 | 10 | 28 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 7 | 220 | 6 | 0 | 4 | 14 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings posicionamento |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 124 | 11 | 5 | 0 | 0 | 28 | 72 | 0.0000 | 0 | 23 |
- Jogador 1 — ações por estratégia: None::BUY: 11, None::ITEM: 8, None::MOVE_BENCH: 66, None::MOVE_BOARD: 6, None::PASS: 28, None::SELL: 5
- Jogador 1 — recompensas por ação: BUY: média 0.0000 (n=11), ITEM: média 0.0000 (n=8), MOVE_BENCH: média 0.0000 (n=66), MOVE_BOARD: média 0.0000 (n=6), PASS: média 0.0000 (n=28), SELL: média 0.0000 (n=5)
| Jogador 2 | 132 | 26 | 20 | 0 | 0 | 23 | 54 | 0.0000 | 0 | 28 |
- Jogador 2 — ações por estratégia: None::BUY: 26, None::ITEM: 9, None::MOVE_BENCH: 53, None::MOVE_BOARD: 1, None::PASS: 23, None::SELL: 20
- Jogador 2 — recompensas por ação: BUY: média 0.0000 (n=26), ITEM: média 0.0000 (n=9), MOVE_BENCH: média 0.0000 (n=53), MOVE_BOARD: média 0.0000 (n=1), PASS: média 0.0000 (n=23), SELL: média 0.0000 (n=20)
| Jogador 3 | 97 | 10 | 4 | 0 | 5 | 21 | 52 | 0.0000 | 0 | 15 |
- Jogador 3 — ações por estratégia: None::BUY: 10, None::ITEM: 5, None::MOVE_BENCH: 50, None::MOVE_BOARD: 2, None::PASS: 21, None::REROLL: 5, None::SELL: 4
- Jogador 3 — recompensas por ação: BUY: média 0.0000 (n=10), ITEM: média 0.0000 (n=5), MOVE_BENCH: média 0.0000 (n=50), MOVE_BOARD: média 0.0000 (n=2), PASS: média 0.0000 (n=21), REROLL: média 0.0000 (n=5), SELL: média 0.0000 (n=4)
| Jogador 4 | 165 | 25 | 19 | 30 | 0 | 21 | 57 | 0.0000 | 0 | 22 |
- Jogador 4 — ações por estratégia: None::BUY: 25, None::BUY_XP: 30, None::ITEM: 13, None::MOVE_BENCH: 53, None::MOVE_BOARD: 4, None::PASS: 21, None::SELL: 19
- Jogador 4 — recompensas por ação: BUY: média 0.0000 (n=25), BUY_XP: média 0.0000 (n=30), ITEM: média 0.0000 (n=13), MOVE_BENCH: média 0.0000 (n=53), MOVE_BOARD: média 0.0000 (n=4), PASS: média 0.0000 (n=21), SELL: média 0.0000 (n=19)
| Jogador 5 | 76 | 11 | 7 | 0 | 0 | 16 | 39 | 0.0000 | 0 | 30 |
- Jogador 5 — ações por estratégia: None::BUY: 11, None::ITEM: 3, None::MOVE_BENCH: 8, None::MOVE_BOARD: 31, None::PASS: 16, None::SELL: 7
- Jogador 5 — recompensas por ação: BUY: média 0.0000 (n=11), ITEM: média 0.0000 (n=3), MOVE_BENCH: média 0.0000 (n=8), MOVE_BOARD: média 0.0000 (n=31), PASS: média 0.0000 (n=16), SELL: média 0.0000 (n=7)
| Jogador 6 | 147 | 28 | 21 | 4 | 1 | 25 | 60 | 0.0000 | 0 | 41 |
- Jogador 6 — ações por estratégia: None::BUY: 28, None::BUY_XP: 4, None::ITEM: 7, None::MOVE_BENCH: 58, None::MOVE_BOARD: 2, None::OTHER: 1, None::PASS: 25, None::REROLL: 1, None::SELL: 21
- Jogador 6 — recompensas por ação: BUY: média 0.0000 (n=28), BUY_XP: média 0.0000 (n=4), ITEM: média 0.0000 (n=7), MOVE_BENCH: média 0.0000 (n=58), MOVE_BOARD: média 0.0000 (n=2), OTHER: média 0.0000 (n=1), PASS: média 0.0000 (n=25), REROLL: média 0.0000 (n=1), SELL: média 0.0000 (n=21)
| Jogador 7 | 105 | 14 | 9 | 0 | 1 | 21 | 51 | 0.0000 | 0 | 22 |
- Jogador 7 — ações por estratégia: None::BUY: 14, None::ITEM: 9, None::MOVE_BENCH: 36, None::MOVE_BOARD: 15, None::PASS: 21, None::REROLL: 1, None::SELL: 9
- Jogador 7 — recompensas por ação: BUY: média 0.0000 (n=14), ITEM: média 0.0000 (n=9), MOVE_BENCH: média 0.0000 (n=36), MOVE_BOARD: média 0.0000 (n=15), PASS: média 0.0000 (n=21), REROLL: média 0.0000 (n=1), SELL: média 0.0000 (n=9)
| Jogador 8 | 106 | 21 | 16 | 7 | 0 | 18 | 42 | 0.0000 | 0 | 6 |
- Jogador 8 — ações por estratégia: None::BUY: 21, None::BUY_XP: 7, None::ITEM: 2, None::MOVE_BENCH: 39, None::MOVE_BOARD: 3, None::PASS: 18, None::SELL: 16
- Jogador 8 — recompensas por ação: BUY: média 0.0000 (n=21), BUY_XP: média 0.0000 (n=7), ITEM: média 0.0000 (n=2), MOVE_BENCH: média 0.0000 (n=39), MOVE_BOARD: média 0.0000 (n=3), PASS: média 0.0000 (n=18), SELL: média 0.0000 (n=16)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | ? | 11:13:37 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | ? | 11:13:39 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | ? | 11:13:39 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 11:13:44 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 11:13:45 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 11:13:47 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 11:13:52 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 11:13:53 | VENDEU: Grompe (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 11:13:54 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 11:13:55 | VENDEU: Karma (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 11:13:56 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 11:14:01 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 11:14:02 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 11:14:02 | VENDEU: Karma (i:2.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 11:14:03 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 11:14:04 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 11:14:05 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 11:14:06 | PASSOU TURNO | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 11:14:09 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Leona (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 11:14:11 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Leona (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 11:14:12 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 11:14:13 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 11:14:17 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 11:14:18 | MOVE Bench -> Board: Diana (i:6.0) <-> Kobuko (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 11:14:21 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Ornn (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 11:14:22 | PASSOU TURNO | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 11:14:27 | MOVE Bench -> Board: Ornn (i:2.0) <-> Diana (i:6.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 11:14:27 | MOVE Bench -> Board: Diana (i:6.0) <-> Sejuani (i:4.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 11:14:28 | PASSOU TURNO | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 11:14:36 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Ornn (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 11:14:39 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 11:14:40 | PASSOU TURNO | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 11:14:45 | MOVE Bench -> Board: Leona (i:2.0) <-> Diana (i:6.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 11:14:47 | MOVE Bench -> Board: Diana (i:6.0) <-> Sejuani (i:4.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 11:14:47 | PASSOU TURNO | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 11:14:57 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 11:14:58 | MOVE Bench -> Board: Leona (i:2.0) <-> Diana (i:6.0) | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 11:14:59 | PASSOU TURNO | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 11:15:02 | MOVE Bench -> Board: Diana (i:6.0) <-> Vazio | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 11:15:08 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 48 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 11:15:09 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Sejuani (i:4.0) | None | — | 48 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 11:15:10 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 48 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 11:15:11 | PASSOU TURNO | None | — | 48 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 11:15:19 | MOVE Bench -> Board: Leona (i:2.0) <-> Caitlyn (i:4.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 11:15:20 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Sejuani (i:4.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 11:15:20 | PASSOU TURNO | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 11:15:30 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 11:15:35 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 11:15:42 | MOVE Bench -> Board: Ornn (i:2.0) <-> Sejuani (i:4.0) | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 11:15:43 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Caitlyn (i:4.0) | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 11:15:43 | PASSOU TURNO | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 11:15:58 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Ornn (i:2.0) | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 11:15:59 | MOVE Bench -> Board: Ornn (i:2.0) <-> Sejuani (i:4.0) | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 11:16:00 | PASSOU TURNO | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 11:16:15 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Caitlyn (i:4.0) | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 11:16:16 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kobuko (i:2.0) | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 11:16:17 | PASSOU TURNO | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 11:16:33 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Ornn (i:2.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 11:16:34 | MOVE Bench -> Board: Ornn (i:2.0) <-> Caitlyn (i:4.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 11:16:34 | PASSOU TURNO | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 11:16:51 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kobuko (i:2.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 11:16:52 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Sejuani (i:4.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 11:16:52 | PASSOU TURNO | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 11:17:10 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Caitlyn (i:4.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 11:17:11 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kobuko (i:2.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 11:17:12 | PASSOU TURNO | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 11:17:29 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 11:17:30 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Caitlyn (i:4.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 11:17:31 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_RecurveBow -> Caitlyn (i:4.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 11:17:32 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_RecurveBow -> Caitlyn (i:4.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 11:17:33 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 11:17:33 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Kobuko (i:2.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 11:17:43 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Sejuani (i:4.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 11:17:44 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Caitlyn (i:4.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 11:18:00 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kobuko (i:2.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 11:18:01 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Master Yi (i:6.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 11:18:02 | PASSOU TURNO | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 11:18:14 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Caitlyn (i:4.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 11:18:31 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Ornn (i:2.0) | None | — | 184 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 11:18:32 | VENDEU: Ornn (i:2.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 11:18:33 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 11:18:34 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Kobuko (i:2.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 11:18:34 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Master Yi (i:6.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 11:18:35 | PASSOU TURNO | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 11:18:46 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Hecarim (i:6.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 11:18:47 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Kobuko (i:2.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 11:18:48 | PASSOU TURNO | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 11:19:02 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Master Yi (i:6.0) | None | — | 203 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 11:19:03 | VENDEU: Master Yi (i:6.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 11:19:04 | MOVE Board -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 11:19:24 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_ChainVest -> Leona (i:2.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 11:19:25 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_GiantsBelt -> Kobuko (i:2.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 11:19:27 | MOVE Board -> Board: Sejuani (i:4.0) <-> Kobuko (i:2.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 11:19:28 | MOVE Board -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 11:19:29 | PASSOU TURNO | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 11:19:41 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 11:19:42 | MOVE Bench -> Board: Krugue (i:6.0) <-> Hecarim (i:6.0) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 11:20:03 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Leona (i:2.0) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 11:20:04 | MOVE Bench -> Board: Leona (i:2.0) <-> Krugue (i:6.0) | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 11:20:04 | PASSOU TURNO | None | — | 239 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 11:20:29 | MOVE Bench -> Board: Krugue (i:6.0) <-> Hecarim (i:6.0) | None | — | 250 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 11:20:29 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Leona (i:2.0) | None | — | 250 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 11:20:30 | PASSOU TURNO | None | — | 250 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 11:20:47 | MOVE Bench -> Board: Leona (i:2.0) <-> Caitlyn (i:4.0) | None | — | 263 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 11:20:48 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Hecarim (i:6.0) | None | — | 263 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 11:21:11 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Leona (i:2.0) | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 11:21:11 | MOVE Bench -> Board: Leona (i:2.0) <-> Caitlyn (i:4.0) | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 11:21:12 | PASSOU TURNO | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 11:21:28 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Krugue (i:6.0) | None | — | 283 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 11:21:29 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 283 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 11:21:30 | PASSOU TURNO | None | — | 283 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-1 | 11:21:46 | MOVE Bench -> Board: Leona (i:2.0) <-> Caitlyn (i:4.0) | None | — | 294 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-1 | 11:21:47 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Krugue (i:6.0) | None | — | 294 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-1 | 11:21:47 | PASSOU TURNO | None | — | 294 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 11:22:17 | MOVE Bench -> Board: Krugue (i:6.0) <-> Hecarim (i:6.0) | None | — | 306 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 11:22:18 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Caitlyn (i:4.0) | None | — | 306 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 11:22:19 | PASSOU TURNO | None | — | 306 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-3 | 11:22:46 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Leona (i:2.0) | None | — | 316 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-3 | 11:22:47 | MOVE Bench -> Board: Leona (i:2.0) <-> Hecarim (i:6.0) | None | — | 316 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-3 | 11:22:48 | PASSOU TURNO | None | — | 316 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-4 | 11:23:17 | EQUIP_FROM_INVENTORY: TFT_Item_TitansResolve -> Krugue (i:6.0) (tabuleiro slot 24) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-4 | 11:23:17 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Caitlyn (i:4.0) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-4 | 11:23:18 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Leona (i:2.0) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-4 | 11:23:19 | PASSOU TURNO | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 2 | ? | 11:13:37 | VENDEU: Veigar (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 11:13:39 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 11:13:39 | VENDEU: Karma (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 11:13:40 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 11:13:41 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 11:13:42 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 11:13:42 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 11:13:44 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 11:13:45 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 11:13:47 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 11:13:48 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 11:13:49 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 11:13:49 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 11:13:52 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 11:13:53 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Ornn (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 11:13:54 | VENDEU: Ornn (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 11:13:55 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 11:13:56 | VENDEU: Rubrivirim (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 11:14:01 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 11:14:09 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Sejuani (i:4.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 11:14:11 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_GiantsBelt -> Sejuani (i:4.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 11:14:12 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 11:14:13 | MOVE Bench -> Board: Vi (i:6.0) <-> Sejuani (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 11:14:17 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 11:14:18 | MOVE Bench -> Board: Shen (i:4.0) <-> Vi (i:6.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 11:14:21 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 11:14:22 | PASSOU TURNO | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 11:14:27 | MOVE Bench -> Board: Leona (i:2.0) <-> Shen (i:4.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 11:14:27 | MOVE Bench -> Board: Shen (i:4.0) <-> Vi (i:6.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 11:14:28 | PASSOU TURNO | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 11:14:36 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 11:14:39 | MOVE Bench -> Board: Leona (i:2.0) <-> Sejuani (i:4.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 11:14:40 | PASSOU TURNO | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 11:14:45 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vi (i:6.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 11:14:47 | MOVE Bench -> Board: Vi (i:6.0) <-> Shen (i:4.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 11:14:47 | PASSOU TURNO | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 11:14:57 | MOVE Bench -> Board: Shen (i:4.0) <-> Sejuani (i:4.0) | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 11:14:58 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 11:14:59 | PASSOU TURNO | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 11:15:08 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 11:15:09 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Shen (i:4.0) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 11:15:10 | MOVE Bench -> Board: Shen (i:4.0) <-> Sejuani (i:4.0) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 11:15:11 | PASSOU TURNO | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 11:15:19 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Kha'Zix (i:6.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 11:15:20 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Shen (i:4.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 11:15:20 | PASSOU TURNO | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 11:15:30 | MOVE Bench -> Board: Shen (i:4.0) <-> Sejuani (i:4.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 11:15:35 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vi (i:6.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 11:15:42 | MOVE Bench -> Board: Vi (i:6.0) <-> Shen (i:4.0) | None | — | 79 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 11:15:43 | MOVE Bench -> Board: Shen (i:4.0) <-> Kha'Zix (i:6.0) | None | — | 79 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 11:15:43 | PASSOU TURNO | None | — | 79 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 11:15:58 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Vi (i:6.0) | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 11:15:59 | MOVE Bench -> Board: Vi (i:6.0) <-> Shen (i:4.0) | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 11:16:00 | PASSOU TURNO | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 11:16:15 | MOVE Bench -> Board: Shen (i:4.0) <-> Kha'Zix (i:6.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 11:16:16 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Sejuani (i:4.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 11:16:17 | PASSOU TURNO | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 11:16:33 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Shen (i:4.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 11:16:34 | MOVE Bench -> Board: Shen (i:4.0) <-> Vi (i:6.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 11:16:34 | PASSOU TURNO | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 11:16:51 | MOVE Bench -> Board: Vi (i:6.0) <-> Sejuani (i:4.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 11:16:52 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Shen (i:4.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 11:16:52 | PASSOU TURNO | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 11:17:10 | MOVE Bench -> Board: Shen (i:4.0) <-> Vi (i:6.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 11:17:11 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 11:17:12 | PASSOU TURNO | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 11:17:29 | MOVE Bench -> Board: Leona (i:2.0) <-> Shen (i:4.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 11:17:30 | MOVE Bench -> Board: Shen (i:4.0) <-> Sejuani (i:4.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 11:17:31 | PASSOU TURNO | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 11:17:33 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 11:17:43 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Sejuani (i:4.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 11:17:44 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_RecurveBow -> Shen (i:4.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:18:00 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:18:01 | VENDEU: Teemo (i:4.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:18:02 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:18:03 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Leona (i:2.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:18:03 | MOVE Bench -> Board: Leona (i:2.0) <-> Shen (i:4.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:18:04 | PASSOU TURNO | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 11:18:14 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_TearOfTheGoddess -> Kha'Zix (i:6.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 11:18:31 | MOVE Bench -> Board: Shen (i:4.0) <-> Aronguejo (i:4.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 11:18:32 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Leona (i:2.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 11:18:33 | PASSOU TURNO | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 11:18:46 | MOVE Bench -> Board: Leona (i:2.0) <-> Shen (i:4.0) | None | — | 196 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 11:18:47 | VENDEU: Shen (i:4.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 11:18:48 | EQUIP_FROM_INVENTORY: TFT_Item_RapidFireCannon -> Aronguejo (i:4.0) (tabuleiro slot 2) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 11:18:48 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 196 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 11:18:50 | MOVE Bench -> Board: Warwick (i:4.0) <-> Aronguejo (i:4.0) | None | — | 196 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 11:18:51 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Leona (i:2.0) | None | — | 196 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 11:19:02 | MOVE Bench -> Board: Leona (i:2.0) <-> Warwick (i:4.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 11:19:03 | MOVE Bench -> Board: Warwick (i:4.0) <-> Aronguejo (i:4.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 11:19:04 | PASSOU TURNO | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 11:19:24 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Leona (i:2.0) | None | — | 217 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 11:19:25 | MOVE Bench -> Board: Leona (i:2.0) <-> Kha'Zix (i:6.0) | None | — | 217 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 11:19:27 | PASSOU TURNO | None | — | 217 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 11:19:41 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Warwick (i:4.0) | None | — | 228 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 11:19:42 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_ChainVest -> Aronguejo (i:4.0) | None | — | 228 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 11:20:03 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_ChainVest -> Aronguejo (i:4.0) | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 11:20:04 | VENDEU: Warwick (i:4.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 11:20:04 | COMPROU: Ahri (Custo 4 \| i:8.0) | None | — | 238 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 11:20:05 | VENDEU: Ahri (i:8.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 11:20:06 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 11:20:06 | VENDEU: Shen (i:4.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 11:20:07 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 11:20:07 | VENDEU: Caitlyn (i:4.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 11:20:08 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 11:20:29 | VENDEU: Veigar (i:2.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 11:20:29 | COMPROU: Zyra (Custo 4 \| i:8.0) | None | — | 249 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 11:20:30 | VENDEU: Zyra (i:8.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 11:20:32 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 11:20:33 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 11:20:34 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 11:20:47 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 263 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 11:20:48 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 260 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 11:21:11 | VENDEU: Azir (i:6.0) | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 11:21:11 | COMPROU: Sett (Custo 4 \| i:8.0) | None | — | 270 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 11:21:12 | VENDEU: Sett (i:8.0) | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 11:21:13 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 271 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 11:21:14 | VENDEU: Master Yi (i:6.0) | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 11:21:14 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 11:21:15 | VENDEU: Kayle (i:4.0) | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 11:21:16 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 11:21:28 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Kha'Zix (i:6.0) (tabuleiro slot 11) | None | — | 282 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 11:21:29 | VENDEU: Alistar (i:4.0) | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 11:21:30 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 11:21:30 | VENDEU: Rammus (i:6.0) | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 11:21:31 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 11:21:32 | MOVE Bench -> Board: Krugue (i:6.0) <-> Aronguejo (i:4.0) | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 11:21:32 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Leona (i:2.0) | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 11:21:33 | PASSOU TURNO | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 11:21:46 | MOVE Bench -> Board: Leona (i:2.0) <-> Krugue (i:6.0) | None | — | 291 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 11:21:47 | MOVE Bench -> Board: Krugue (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 291 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 11:21:47 | PASSOU TURNO | None | — | 291 | 5 | — | — | 0.0000 |  |
| Jogador 3 | ? | 11:13:37 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | ? | 11:13:39 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | ? | 11:13:39 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 11:13:44 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 11:13:45 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 11:13:47 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 11:13:48 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Ornn (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 11:13:49 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 11:13:49 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 11:13:52 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 11:13:53 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 11:13:54 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Ornn (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 11:13:55 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 11:14:01 | VENDEU: Ornn (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 11:14:02 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 11:14:02 | VENDEU: Grompe (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 11:14:03 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 11:14:04 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 11:14:05 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 11:14:06 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 11:14:09 | VENDEU: Cascalho (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 11:14:11 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 11:14:12 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 11:14:13 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Aronguejo (i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 11:14:17 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 11:14:18 | MOVE Bench -> Board: Diana (i:6.0) <-> Sejuani (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 11:14:21 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Aronguejo (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 11:14:22 | PASSOU TURNO | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 11:14:27 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Diana (i:6.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 11:14:27 | MOVE Bench -> Board: Diana (i:6.0) <-> Sejuani (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 11:14:28 | PASSOU TURNO | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 11:14:36 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Aronguejo (i:4.0) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 11:14:39 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Akali (i:2.0) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 11:14:40 | PASSOU TURNO | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 11:14:45 | MOVE Bench -> Board: Akali (i:2.0) <-> Diana (i:6.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 11:14:47 | MOVE Bench -> Board: Diana (i:6.0) <-> Sejuani (i:4.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 11:14:47 | PASSOU TURNO | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 11:14:57 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 11:14:58 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Diana (i:6.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 11:14:59 | PASSOU TURNO | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 11:15:08 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 49 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 11:15:09 | MOVE Bench -> Board: Diana (i:6.0) <-> Diana (i:6.0) | None | — | 49 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 11:15:10 | MOVE Bench -> Board: Diana (i:6.0) <-> Akali (i:2.0) | None | — | 49 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 11:15:11 | PASSOU TURNO | None | — | 49 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 11:15:19 | MOVE Bench -> Board: Akali (i:2.0) <-> Aronguejo (i:4.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 11:15:20 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Diana (i:6.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 11:15:20 | PASSOU TURNO | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 11:15:30 | MOVE Bench -> Board: Diana (i:6.0) <-> Diana (i:6.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 11:15:35 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 11:15:42 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Diana (i:6.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 11:15:43 | MOVE Bench -> Board: Diana (i:6.0) <-> Diana (i:6.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 11:15:43 | PASSOU TURNO | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 11:15:58 | MOVE Bench -> Board: Diana (i:6.0) <-> Akali (i:2.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 11:15:59 | MOVE Bench -> Board: Akali (i:2.0) <-> Diana (i:6.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 11:16:00 | PASSOU TURNO | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 11:16:15 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 11:16:16 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Akali (i:2.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 11:16:17 | PASSOU TURNO | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 11:16:33 | MOVE Bench -> Board: Akali (i:2.0) <-> Diana (i:6.0) | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 11:16:34 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 11:16:34 | PASSOU TURNO | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 11:16:51 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Sejuani (i:4.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 11:16:52 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Diana (i:6.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 11:16:52 | PASSOU TURNO | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 11:17:10 | MOVE Bench -> Board: Diana (i:6.0) <-> Akali (i:2.0) | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 11:17:11 | MOVE Bench -> Board: Akali (i:2.0) <-> Sejuani (i:4.0) | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 11:17:12 | PASSOU TURNO | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 11:17:29 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Diana (i:6.0) | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 11:17:30 | MOVE Bench -> Board: Diana (i:6.0) <-> Vazio | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 11:17:31 | PASSOU TURNO | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 11:17:43 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_GiantsBelt -> Rek'Sai (i:2.0) | None | — | 155 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 11:17:44 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_TearOfTheGoddess -> Rek'Sai (i:2.0) | None | — | 155 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:18:00 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_ChainVest -> Rek'Sai (i:2.0) | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:18:01 | MOVE Board -> Board: Aronguejo (i:4.0) <-> Vazio | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:18:02 | REROLL | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:18:03 | REROLL | None | — | 162 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:18:03 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:18:04 | MOVE Bench -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:18:05 | MOVE Bench -> Board: Akali (i:2.0) <-> Sejuani (i:4.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 11:18:14 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Rengar (i:6.0) | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 11:18:31 | MOVE Bench -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 11:18:32 | MOVE Bench -> Board: Akali (i:2.0) <-> Sejuani (i:4.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 11:18:33 | PASSOU TURNO | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 11:18:46 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Diana (i:6.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 11:18:47 | MOVE Bench -> Board: Diana (i:6.0) <-> Rengar (i:6.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 11:18:48 | PASSOU TURNO | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 11:19:02 | MOVE Bench -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 11:19:03 | MOVE Bench -> Board: Akali (i:2.0) <-> Diana (i:6.0) | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 11:19:04 | PASSOU TURNO | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 11:19:24 | REROLL | None | — | 208 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 11:19:25 | REROLL | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 11:19:27 | REROLL | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 11:19:28 | MOVE Bench -> Board: Diana (i:6.0) <-> Diana (i:6.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 11:19:29 | MOVE Bench -> Board: Diana (i:6.0) <-> Akali (i:2.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 11:19:30 | PASSOU TURNO | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 11:19:41 | MOVE Bench -> Board: Akali (i:2.0) <-> Rengar (i:6.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 11:19:42 | MOVE Bench -> Board: Rengar (i:6.0) <-> Diana (i:6.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 4 | ? | 11:13:37 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | ? | 11:13:39 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | ? | 11:13:39 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 11:13:44 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 11:13:45 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 11:13:47 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 11:13:48 | VENDEU: Ornn (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 11:13:49 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 11:13:49 | MOVE Bench -> Board: Leona (i:2.0) <-> Camille (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 11:13:52 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 11:13:53 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 11:13:54 | VENDEU: Grompe (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 11:13:55 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 11:13:56 | MOVE Bench -> Board: Alistar (i:4.0) <-> Camille (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 11:14:01 | MOVE Bench -> Board: Camille (i:2.0) <-> Leona (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 11:14:02 | MOVE Bench -> Board: Leona (i:2.0) <-> Alistar (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 11:14:02 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 11:14:09 | MOVE Bench -> Board: Alistar (i:4.0) <-> Camille (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 11:14:11 | MOVE Bench -> Board: Camille (i:2.0) <-> Leona (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 11:14:12 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 11:14:17 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 11:14:18 | MOVE Bench -> Board: Krugue (i:6.0) <-> Camille (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 11:14:21 | MOVE Bench -> Board: Camille (i:2.0) <-> Alistar (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 11:14:22 | PASSOU TURNO | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 11:14:27 | MOVE Bench -> Board: Alistar (i:4.0) <-> Krugue (i:6.0) | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 11:14:27 | MOVE Bench -> Board: Krugue (i:6.0) <-> Camille (i:2.0) | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 11:14:28 | PASSOU TURNO | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 11:14:36 | MOVE Bench -> Board: Camille (i:2.0) <-> Alistar (i:4.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 11:14:39 | MOVE Bench -> Board: Alistar (i:4.0) <-> Rakan (i:2.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 11:14:40 | PASSOU TURNO | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 11:14:45 | MOVE Bench -> Board: Rakan (i:2.0) <-> Krugue (i:6.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 11:14:47 | MOVE Bench -> Board: Krugue (i:6.0) <-> Camille (i:2.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 11:14:47 | PASSOU TURNO | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 11:14:57 | MOVE Bench -> Board: Camille (i:2.0) <-> Rakan (i:2.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 11:14:58 | MOVE Bench -> Board: Rakan (i:2.0) <-> Krugue (i:6.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 11:14:59 | PASSOU TURNO | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 11:15:02 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vazio | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 11:15:08 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NegatronCloak -> Rakan (i:2.0) | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 11:15:09 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Rakan (i:2.0) | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 11:15:10 | PASSOU TURNO | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 11:15:19 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 58 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 11:15:20 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Rakan (i:2.0) | None | — | 58 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 11:15:20 | MOVE Bench -> Board: Rakan (i:2.0) <-> Camille (i:2.0) | None | — | 58 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 11:15:22 | PASSOU TURNO | None | — | 58 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 11:15:30 | MOVE Bench -> Board: Camille (i:2.0) <-> Alistar (i:4.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 11:15:35 | MOVE Bench -> Board: Alistar (i:4.0) <-> Rakan (i:2.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 11:15:42 | VENDEU: Rakan (i:2.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 11:15:43 | EQUIP_FROM_INVENTORY: TFT_Item_RunaansHurricane -> Alistar (i:4.0) (tabuleiro slot 2) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 11:15:43 | EQUIP_FROM_INVENTORY: TFT_Item_Redemption -> Alistar (i:4.0) (tabuleiro slot 2) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 11:15:44 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 11:15:45 | MOVE Bench -> Board: Vi (i:6.0) <-> Alistar (i:4.0) | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 11:15:45 | MOVE Bench -> Board: Alistar (i:4.0) <-> Camille (i:2.0) | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 11:15:46 | PASSOU TURNO | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 11:15:58 | MOVE Bench -> Board: Camille (i:2.0) <-> Vi (i:6.0) | None | — | 95 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 11:15:59 | MOVE Bench -> Board: Vi (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 95 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 11:16:00 | PASSOU TURNO | None | — | 95 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 11:16:15 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Camille (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 11:16:16 | MOVE Bench -> Board: Camille (i:2.0) <-> Vi (i:6.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 11:16:17 | PASSOU TURNO | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 11:16:33 | MOVE Bench -> Board: Vi (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 11:16:34 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Alistar (i:4.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 11:16:34 | PASSOU TURNO | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 11:16:51 | MOVE Bench -> Board: Alistar (i:4.0) <-> Vi (i:6.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 11:16:52 | MOVE Bench -> Board: Vi (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 11:16:52 | PASSOU TURNO | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 11:17:10 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Camille (i:2.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 11:17:11 | MOVE Bench -> Board: Camille (i:2.0) <-> Alistar (i:4.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 11:17:12 | PASSOU TURNO | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 11:17:29 | MOVE Bench -> Board: Alistar (i:4.0) <-> Vazio | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 11:17:30 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Camille (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 11:17:31 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_TearOfTheGoddess -> Camille (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 11:17:32 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_GiantsBelt -> Camille (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 11:17:33 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 11:17:33 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 11:17:43 | BUY XP | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 11:17:44 | BUY XP | None | — | 162 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:18:00 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:18:01 | VENDEU: Yunara (i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:18:02 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:18:03 | VENDEU: Teemo (i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:18:03 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:18:04 | VENDEU: Warwick (i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:18:05 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 11:18:14 | VENDEU: Yunara (i:4.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 11:18:31 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 11:18:32 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 11:18:33 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Camille (i:2.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 11:18:34 | PASSOU TURNO | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:18:46 | VENDEU: Camille (i:2.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:18:47 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Kha'Zix (i:6.0) (tabuleiro slot 2) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:18:48 | EQUIP_FROM_INVENTORY: TFT_Item_SpearOfShojin -> Kha'Zix (i:6.0) (tabuleiro slot 2) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:18:48 | EQUIP_FROM_INVENTORY: TFT_Item_WarmogsArmor -> Kha'Zix (i:6.0) (tabuleiro slot 2) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:18:50 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:18:51 | VENDEU: Caitlyn (i:4.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 11:19:02 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_TearOfTheGoddess -> Alistar (i:4.0) | None | — | 217 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 11:19:03 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_SparringGloves -> Leona (i:2.0) | None | — | 217 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 11:19:04 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 215 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:19:24 | VENDEU: Shen (i:4.0) | None | — | 229 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:19:25 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 226 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:19:27 | VENDEU: Master Yi (i:6.0) | None | — | 229 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:19:28 | BUY XP | None | — | 225 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:19:29 | BUY XP | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:19:30 | BUY XP | None | — | 217 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 11:19:41 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 224 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 11:19:42 | MOVE Bench -> Board: Krugue (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 224 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 11:20:03 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 11:20:04 | MOVE Bench -> Board: Rengar (i:6.0) <-> Krugue (i:6.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 11:20:04 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vi (i:6.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 11:20:05 | PASSOU TURNO | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 11:20:29 | MOVE Bench -> Board: Vi (i:6.0) <-> Rengar (i:6.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 11:20:29 | MOVE Bench -> Board: Rengar (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 11:20:30 | PASSOU TURNO | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 11:20:47 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Vi (i:6.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 11:20:48 | MOVE Bench -> Board: Vi (i:6.0) <-> Rengar (i:6.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:21:11 | VENDEU: Rengar (i:6.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:21:11 | COMPROU: Nidalee (Custo 4 \| i:8.0) | None | — | 262 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:21:12 | VENDEU: Nidalee (i:8.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:21:13 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 263 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:21:14 | VENDEU: Rammus (i:6.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:21:14 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 263 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:21:15 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Krugue (i:6.0) | None | — | 263 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:21:16 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vi (i:6.0) | None | — | 263 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 11:21:28 | EQUIP_FROM_INVENTORY: TFT_Item_Quicksilver -> Leona (i:2.0) (tabuleiro slot 21) | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 11:21:29 | MOVE Bench -> Board: Vi (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 11:21:30 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Krugue (i:6.0) | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 11:21:30 | PASSOU TURNO | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 11:21:46 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vi (i:6.0) | None | — | 285 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 11:21:47 | MOVE Bench -> Board: Vi (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 285 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 11:21:47 | PASSOU TURNO | None | — | 285 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:22:17 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:22:18 | VENDEU: Fiddlesticks (i:6.0) | None | — | 298 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:22:19 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:22:19 | VENDEU: Vi (i:6.0) | None | — | 298 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:22:20 | BUY XP | None | — | 294 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:22:20 | BUY XP | None | — | 290 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:22:21 | BUY XP | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:22:22 | BUY XP | None | — | 282 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:22:22 | BUY XP | None | — | 278 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:22:46 | COMPROU: Ezreal (Custo 4 \| i:8.0) | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:22:47 | VENDEU: Ezreal (i:8.0) | None | — | 288 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:22:48 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 285 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:22:49 | VENDEU: Rengar (i:6.0) | None | — | 288 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:22:49 | MOVE Board -> Board: Krugue (i:6.0) <-> Vazio | None | — | 288 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:22:50 | BUY XP | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:22:50 | BUY XP | None | — | 280 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:22:51 | BUY XP | None | — | 276 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:22:52 | BUY XP | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:17 | BUY XP | None | — | 278 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:17 | BUY XP | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:18 | BUY XP | None | — | 270 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:19 | BUY XP | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:19 | BUY XP | None | — | 262 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:20 | BUY XP | None | — | 258 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:21 | BUY XP | None | — | 254 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:21 | BUY XP | None | — | 250 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:22 | BUY XP | None | — | 246 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:48 | MOVE Board -> Board: Leona (i:2.0) <-> Krugue (i:6.0) | None | — | 257 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:49 | BUY XP | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:50 | BUY XP | None | — | 249 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:50 | MOVE Board -> Board: Krugue (i:6.0) <-> Vazio | None | — | 249 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:51 | BUY XP | None | — | 245 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:51 | BUY XP | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:52 | BUY XP | None | — | 237 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:52 | BUY XP | None | — | 233 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:53 | BUY XP | None | — | 229 | 5 | — | — | 0.0000 |  |
| Jogador 5 | ? | 11:13:37 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | ? | 11:13:39 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | ? | 11:13:39 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 11:13:44 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 11:13:45 | MOVE Bench -> Board: Elise (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 11:13:47 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 11:13:48 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 11:13:52 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 11:13:53 | VENDEU: Yunara (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 11:13:54 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 11:13:55 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 11:13:56 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 11:14:01 | VENDEU: Rubrivirim (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 11:14:02 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 11:14:02 | VENDEU: Kayle (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 11:14:03 | MOVE Board -> Board: Elise (i:4.0) <-> Yorick (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 11:14:04 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 11:14:05 | PASSOU TURNO | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 11:14:09 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_GiantsBelt -> Elise (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 11:14:11 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_SparringGloves -> Elise (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 11:14:12 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 11:14:13 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 11:14:17 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 11:14:18 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 11:14:21 | PASSOU TURNO | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 11:14:27 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 11:14:27 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 11:14:28 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Elise (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 11:14:29 | PASSOU TURNO | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 11:14:36 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 11:14:39 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 11:14:40 | PASSOU TURNO | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 11:14:45 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 11:14:47 | MOVE Bench -> Board: Rammus (i:6.0) <-> Camille (i:2.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 11:14:47 | MOVE Bench -> Board: Camille (i:2.0) <-> Yorick (i:2.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 11:14:48 | PASSOU TURNO | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:14:57 | VENDEU: Yorick (i:2.0) | None | — | 38 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:14:58 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:14:59 | VENDEU: Elise (i:4.0) | None | — | 38 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:15:00 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:15:00 | VENDEU: Rubrivirim (i:2.0) | None | — | 38 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:15:01 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:15:02 | MOVE Bench -> Board: Camille (i:2.0) <-> Rammus (i:6.0) | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:15:02 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vazio | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 11:15:08 | MOVE Board -> Board: Rammus (i:6.0) <-> Vazio | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 11:15:09 | MOVE Board -> Board: Rammus (i:6.0) <-> Camille (i:2.0) | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 11:15:10 | PASSOU TURNO | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 11:15:19 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Camille (i:2.0) | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 11:15:20 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 11:15:20 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 11:15:22 | PASSOU TURNO | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 11:15:30 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 11:15:35 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 11:15:42 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 11:15:43 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 11:15:43 | PASSOU TURNO | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 11:15:58 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 11:15:59 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Elise (i:4.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 11:16:00 | PASSOU TURNO | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 11:16:15 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 11:16:16 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 11:16:17 | PASSOU TURNO | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 11:16:33 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 11:16:34 | MOVE Board -> Board: Elise (i:4.0) <-> Camille (i:2.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 11:16:34 | PASSOU TURNO | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 11:16:51 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 11:16:52 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 11:16:52 | PASSOU TURNO | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 11:17:10 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Camille (i:2.0) | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 11:17:11 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 11:17:12 | PASSOU TURNO | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 11:17:29 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 11:17:30 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 11:17:31 | PASSOU TURNO | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 11:17:43 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 11:17:44 | MOVE Board -> Board: Cassiopeia (i:6.0) <-> Vazio | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 6 | ? | 11:13:37 | VENDEU: Cascalho (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 11:13:39 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 11:13:39 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 11:13:40 | MOVE Board -> Board: Leona (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 11:13:41 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 11:13:44 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 11:13:45 | VENDEU: Yunara (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 11:13:47 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 11:13:48 | VENDEU: Varus (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 11:13:49 | COMPROU: Xayah (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 11:13:49 | VENDEU: Xayah (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 11:13:52 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 11:13:53 | VENDEU: Teemo (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 11:13:54 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 11:13:55 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 11:13:56 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 11:14:01 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Caitlyn (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 11:14:02 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 11:14:02 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 11:14:09 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Leona (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 11:14:11 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Leona (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 11:14:12 | MOVE Board -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 11:14:13 | PASSOU TURNO | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 11:14:17 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 11:14:18 | VENDEU: Tristana (i:6.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 11:14:21 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 11:14:22 | MOVE Bench -> Board: Shen (i:4.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 11:14:22 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:14:27 | VENDEU: Kayle (i:4.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:14:27 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:14:28 | VENDEU: Teemo (i:4.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:14:29 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:14:30 | VENDEU: Grompe (i:4.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:14:30 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:14:31 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Shen (i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:14:31 | BUY XP | None | — | 12 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 11:14:36 | VENDEU: Shen (i:4.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 11:14:39 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 11:14:40 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 11:14:41 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 11:14:45 | VENDEU: Karma (i:2.0) | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 11:14:47 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 11:14:47 | MOVE Bench -> Board: Shen (i:4.0) <-> Hecarim (i:6.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 11:14:48 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Aronguejo (i:4.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 11:14:49 | PASSOU TURNO | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 11:14:57 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Shen (i:4.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 11:14:58 | REROLL | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 11:14:59 | MOVE Bench -> Board: Shen (i:4.0) <-> Hecarim (i:6.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 11:15:00 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Aronguejo (i:4.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 11:15:00 | PASSOU TURNO | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 11:15:08 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Caitlyn (i:4.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 11:15:09 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Hecarim (i:6.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 11:15:10 | PASSOU TURNO | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 11:15:19 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Shen (i:4.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 11:15:20 | MOVE Bench -> Board: Shen (i:4.0) <-> Caitlyn (i:4.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 11:15:20 | PASSOU TURNO | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 11:15:30 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Hecarim (i:6.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 11:15:35 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Aronguejo (i:4.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 11:15:42 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Caitlyn (i:4.0) | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 11:15:43 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Shen (i:4.0) | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 11:15:43 | PASSOU TURNO | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:15:58 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Hecarim (i:6.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:15:59 | VENDEU: Shen (i:4.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:16:00 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:16:00 | VENDEU: LeBlanc (i:4.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:16:01 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:16:02 | VENDEU: Teemo (i:4.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:16:02 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:16:03 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Caitlyn (i:4.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:16:03 | BUY XP | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 11:16:15 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Aronguejo (i:4.0) | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 11:16:16 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Sejuani (i:4.0) | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 11:16:17 | PASSOU TURNO | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 11:16:20 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 11:16:33 | COMPROU: Azuporã (Custo 4 \| i:8.0) | None | — | 95 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 11:16:34 | VENDEU: Azuporã (i:8.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 11:16:34 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 11:16:35 | MOVE Bench -> Board: Vi (i:6.0) <-> Aronguejo (i:4.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 11:16:35 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Caitlyn (i:4.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 11:16:36 | PASSOU TURNO | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 11:16:51 | PASSOU TURNO | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 11:17:10 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vi (i:6.0) | None | — | 119 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 11:17:11 | MOVE Bench -> Board: Vi (i:6.0) <-> Aronguejo (i:4.0) | None | — | 119 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 11:17:12 | PASSOU TURNO | None | — | 119 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 11:17:29 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Caitlyn (i:4.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 11:17:30 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Sejuani (i:4.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 11:17:31 | PASSOU TURNO | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 11:17:43 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Aronguejo (i:4.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 11:17:44 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Vi (i:6.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 11:18:00 | MOVE Bench -> Board: Vi (i:6.0) <-> Sejuani (i:4.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 11:18:01 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Aronguejo (i:4.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 11:18:02 | PASSOU TURNO | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 11:18:14 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Vi (i:6.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 11:18:31 | MOVE Bench -> Board: Vi (i:6.0) <-> Caitlyn (i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 11:18:32 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Sejuani (i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 11:18:33 | PASSOU TURNO | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 11:18:46 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Aronguejo (i:4.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 11:18:47 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Caitlyn (i:4.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 11:18:48 | PASSOU TURNO | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 11:19:02 | VENDEU: Caitlyn (i:4.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 11:19:03 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 11:19:04 | VENDEU: Hecarim (i:6.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 11:19:24 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Aronguejo (i:4.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 11:19:25 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_BFSword -> Aronguejo (i:4.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 11:19:27 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_ChainVest -> Aronguejo (i:4.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 11:19:28 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_SparringGloves -> Vi (i:6.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 11:19:29 | BUY XP | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 11:19:30 | BUY XP | None | — | 201 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 11:19:41 | COMPROU: Zyra (Custo 4 \| i:8.0) | None | — | 208 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 11:19:42 | VENDEU: Zyra (i:8.0) | None | — | 212 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 11:20:03 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 11:20:04 | MOVE Bench -> Board: Krugue (i:6.0) <-> Sejuani (i:4.0) | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 11:20:04 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Aronguejo (i:4.0) | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 11:20:05 | PASSOU TURNO | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 11:20:29 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Krugue (i:6.0) | None | — | 229 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 11:20:29 | MOVE Bench -> Board: Krugue (i:6.0) <-> Sejuani (i:4.0) | None | — | 229 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 11:20:30 | PASSOU TURNO | None | — | 229 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 11:20:34 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 229 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 11:20:47 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 237 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 11:20:48 | VENDEU: Cassiopeia (i:6.0) | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:21:11 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 249 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:21:11 | VENDEU: Cassiopeia (i:6.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:21:12 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 249 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:21:13 | VENDEU: Master Yi (i:6.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:21:14 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 249 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:21:14 | MOVE Bench -> Board: Krugue (i:6.0) <-> Aronguejo (i:4.0) | None | — | 249 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:21:15 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Krugue (i:6.0) | None | — | 249 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:21:16 | PASSOU TURNO | None | — | 249 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 11:21:28 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Vi (i:6.0) (tabuleiro slot 21) | None | — | 260 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 11:21:29 | MOVE Bench -> Board: Krugue (i:6.0) <-> Krugue (i:6.0) | None | — | 260 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 11:21:30 | MOVE Bench -> Board: Krugue (i:6.0) <-> Aronguejo (i:4.0) | None | — | 260 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 11:21:30 | PASSOU TURNO | None | — | 260 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 11:21:46 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Krugue (i:6.0) | None | — | 270 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 11:21:47 | MOVE Bench -> Board: Krugue (i:6.0) <-> Hecarim (i:6.0) | None | — | 270 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 11:21:47 | PASSOU TURNO | None | — | 270 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 11:22:17 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Aronguejo (i:4.0) | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 11:22:18 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Krugue (i:6.0) | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 11:22:19 | PASSOU TURNO | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 11:22:46 | MOVE Bench -> Board: Krugue (i:6.0) <-> Hecarim (i:6.0) | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 11:22:47 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Aronguejo (i:4.0) | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 11:22:48 | PASSOU TURNO | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 11:23:17 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Krugue (i:6.0) | None | — | 304 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 11:23:17 | MOVE Bench -> Board: Krugue (i:6.0) <-> Krugue (i:6.0) | None | — | 304 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 11:23:18 | PASSOU TURNO | None | — | 304 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 11:23:48 | MOVE Bench -> Board: Krugue (i:6.0) <-> Aronguejo (i:4.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 11:23:49 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Hecarim (i:6.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 11:23:50 | PASSOU TURNO | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 7 | ? | 11:13:37 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | ? | 11:13:39 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | ? | 11:13:39 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 11:13:44 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 11:13:45 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 11:13:47 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 11:13:48 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 11:13:49 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Akali (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 11:13:49 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 11:13:52 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 11:13:53 | MOVE Bench -> Board: Elise (i:4.0) <-> Kobuko (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 11:13:54 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 11:13:55 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 11:14:01 | MOVE Bench -> Board: Akali (i:2.0) <-> Elise (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 11:14:02 | MOVE Bench -> Board: Elise (i:4.0) <-> Kobuko (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 11:14:02 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 11:14:09 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 11:14:11 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 11:14:12 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 11:14:17 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Kobuko (i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 11:14:18 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_GiantsBelt -> Rek'Sai (i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 11:14:21 | MOVE Board -> Board: Elise (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 11:14:22 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 11:14:22 | PASSOU TURNO | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 11:14:27 | REROLL | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 11:14:27 | MOVE Board -> Board: Akali (i:2.0) <-> Elise (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 11:14:28 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 11:14:29 | PASSOU TURNO | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 11:14:36 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 11:14:39 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 11:14:40 | PASSOU TURNO | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 11:14:45 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 11:14:47 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 11:14:47 | PASSOU TURNO | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 11:14:57 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 11:14:58 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 11:14:59 | PASSOU TURNO | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 11:15:08 | MOVE Board -> Board: Elise (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 11:15:09 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 11:15:10 | PASSOU TURNO | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 11:15:19 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NeedlesslyLargeRod -> Kobuko (i:2.0) | None | — | 64 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 11:15:20 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 11:15:20 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Kobuko (i:2.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 11:15:22 | VENDEU: Kobuko (i:2.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 11:15:22 | EQUIP_FROM_INVENTORY: TFT_Item_Quicksilver -> Sejuani (i:4.0) (tabuleiro slot 2) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 11:15:23 | EQUIP_FROM_INVENTORY: TFT_Item_RabadonsDeathcap -> Sejuani (i:4.0) (tabuleiro slot 2) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 11:15:23 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 11:15:24 | VENDEU: Yunara (i:4.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 11:15:30 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 11:15:35 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vazio | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:15:42 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:15:43 | VENDEU: Diana (i:6.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:15:43 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:15:44 | VENDEU: Kog'Maw (i:6.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:15:45 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:15:45 | VENDEU: Cascalho (i:2.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:15:46 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:15:47 | VENDEU: Varus (i:2.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 11:15:58 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 11:15:59 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sejuani (i:4.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 11:16:00 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 11:16:00 | PASSOU TURNO | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 11:16:15 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 11:16:16 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sejuani (i:4.0) | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 11:16:17 | PASSOU TURNO | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 11:16:33 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 11:16:34 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Akali (i:2.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 11:16:34 | PASSOU TURNO | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 11:16:51 | VENDEU: Akali (i:2.0) | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 11:16:52 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 11:16:52 | MOVE Bench -> Board: Alistar (i:4.0) <-> Sejuani (i:4.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 11:16:53 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 11:16:54 | PASSOU TURNO | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 11:17:10 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Alistar (i:4.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 11:17:11 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NegatronCloak -> Sejuani (i:4.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 11:17:12 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_ChainVest -> Rek'Sai (i:2.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 11:17:12 | MOVE Bench -> Board: Alistar (i:4.0) <-> Sejuani (i:4.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 11:17:13 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 11:17:13 | PASSOU TURNO | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 11:17:29 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vazio | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 11:17:30 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 11:17:31 | MOVE Bench -> Board: Soraka (i:8.0) <-> Sejuani (i:4.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 11:17:32 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 11:17:33 | PASSOU TURNO | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 11:17:43 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Soraka (i:8.0) | None | — | 152 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 11:17:44 | MOVE Bench -> Board: Soraka (i:8.0) <-> Alistar (i:4.0) | None | — | 152 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 11:18:00 | MOVE Bench -> Board: Alistar (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 11:18:01 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sejuani (i:4.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 11:18:02 | PASSOU TURNO | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 11:18:14 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Alistar (i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 11:18:31 | MOVE Bench -> Board: Alistar (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 11:18:32 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sejuani (i:4.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 11:18:33 | PASSOU TURNO | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 11:18:46 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Soraka (i:8.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 11:18:47 | MOVE Bench -> Board: Soraka (i:8.0) <-> Fiddlesticks (i:6.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 11:18:48 | PASSOU TURNO | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 11:19:02 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Alistar (i:4.0) | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 11:19:03 | MOVE Bench -> Board: Alistar (i:4.0) <-> Soraka (i:8.0) | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 11:19:04 | PASSOU TURNO | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 11:19:24 | VENDEU: Soraka (i:8.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 11:19:25 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_ChainVest -> Rek'Sai (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 11:19:27 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_GiantsBelt -> Alistar (i:4.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 11:19:28 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 11:19:29 | VENDEU: Kayle (i:4.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 11:19:30 | MOVE Board -> Board: Fiddlesticks (i:6.0) <-> Rek'Sai (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 8 | ? | 11:13:37 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | ? | 11:13:39 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | ? | 11:13:39 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 11:13:44 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 11:13:45 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 11:13:47 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 11:13:48 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 11:13:49 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 11:13:49 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 11:13:52 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 11:13:53 | VENDEU: Karma (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 11:13:54 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 11:13:55 | VENDEU: Rubrivirim (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 11:13:56 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 11:14:01 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 11:14:02 | VENDEU: Rek'Sai (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 11:14:02 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 11:14:03 | VENDEU: Cascalho (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 11:14:04 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 11:14:05 | MOVE Bench -> Board: Leona (i:2.0) <-> Kobuko (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 11:14:06 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 11:14:09 | MOVE Bench -> Board: Leona (i:2.0) <-> Leona (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 11:14:11 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 11:14:12 | PASSOU TURNO | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 11:14:17 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 11:14:18 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 11:14:21 | MOVE Bench -> Board: Leona (i:2.0) <-> Leona (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 11:14:22 | PASSOU TURNO | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 11:14:27 | MOVE Bench -> Board: Leona (i:2.0) <-> Krugue (i:6.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 11:14:27 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 11:14:28 | PASSOU TURNO | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 11:14:36 | MOVE Bench -> Board: Leona (i:2.0) <-> Leona (i:2.0) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 11:14:39 | MOVE Bench -> Board: Leona (i:2.0) <-> Kobuko (i:2.0) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 11:14:40 | PASSOU TURNO | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 11:14:45 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Krugue (i:6.0) | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 11:14:47 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 11:14:47 | PASSOU TURNO | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 11:14:57 | MOVE Bench -> Board: Leona (i:2.0) <-> Kobuko (i:2.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 11:14:58 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Krugue (i:6.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 11:14:59 | PASSOU TURNO | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 11:15:02 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 11:15:08 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 48 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 11:15:09 | MOVE Bench -> Board: Vi (i:6.0) <-> Kobuko (i:2.0) | None | — | 48 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 11:15:10 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 48 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 11:15:11 | PASSOU TURNO | None | — | 48 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 11:15:19 | MOVE Bench -> Board: Leona (i:2.0) <-> Vi (i:6.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 11:15:20 | MOVE Bench -> Board: Vi (i:6.0) <-> Kobuko (i:2.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 11:15:20 | PASSOU TURNO | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 11:15:30 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 11:15:35 | MOVE Bench -> Board: Leona (i:2.0) <-> Leona (i:2.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 11:15:42 | MOVE Bench -> Board: Leona (i:2.0) <-> Kobuko (i:2.0) | None | — | 79 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 11:15:43 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vi (i:6.0) | None | — | 79 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 11:15:43 | PASSOU TURNO | None | — | 79 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 11:15:58 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 90 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 11:15:59 | MOVE Bench -> Board: Leona (i:2.0) <-> Kobuko (i:2.0) | None | — | 90 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 11:16:00 | PASSOU TURNO | None | — | 90 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 11:16:15 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 11:16:16 | MOVE Bench -> Board: Leona (i:2.0) <-> Leona (i:2.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 11:16:17 | PASSOU TURNO | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 11:16:33 | MOVE Bench -> Board: Leona (i:2.0) <-> Vi (i:6.0) | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 11:16:34 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 11:16:34 | PASSOU TURNO | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 11:16:51 | MOVE Bench -> Board: Leona (i:2.0) <-> Leona (i:2.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 11:16:52 | MOVE Bench -> Board: Leona (i:2.0) <-> Vi (i:6.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 11:16:52 | PASSOU TURNO | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 11:17:10 | MOVE Bench -> Board: Vi (i:6.0) <-> Kobuko (i:2.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 11:17:11 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 11:17:12 | PASSOU TURNO | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 11:17:29 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 11:17:30 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 11:17:31 | VENDEU: Sivir (i:8.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 11:17:32 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 11:17:33 | VENDEU: Tristana (i:6.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 11:17:33 | BUY XP | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 11:17:43 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Kobuko (i:2.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 11:17:44 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NeedlesslyLargeRod -> Rakan (i:2.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:18:00 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:18:01 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Leona (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:18:02 | VENDEU: Leona (i:2.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:18:03 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 158 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:18:03 | VENDEU: LeBlanc (i:4.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:18:04 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:18:05 | VENDEU: Camille (i:2.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 11:18:14 | BUY XP | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 11:18:31 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 11:18:32 | VENDEU: Cassiopeia (i:6.0) | None | — | 176 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 11:18:33 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 11:18:34 | VENDEU: Elise (i:4.0) | None | — | 176 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 11:18:34 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 11:18:35 | VENDEU: Rubrivirim (i:2.0) | None | — | 176 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 11:18:35 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 11:18:36 | VENDEU: Ornn (i:2.0) | None | — | 176 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 11:18:46 | MOVE Board -> Board: Fiddlesticks (i:6.0) <-> Rakan (i:2.0) | None | — | 188 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 11:18:47 | MOVE Board -> Board: Rakan (i:2.0) <-> Vi (i:6.0) | None | — | 188 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 11:18:48 | PASSOU TURNO | None | — | 188 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 11:19:02 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 11:19:03 | VENDEU: Sivir (i:8.0) | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 11:19:04 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 196 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 11:19:24 | VENDEU: Rammus (i:6.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 11:19:25 | BUY XP | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 11:19:27 | BUY XP | None | — | 201 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 11:19:28 | BUY XP | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 11:19:29 | BUY XP | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 11:19:30 | BUY XP | None | — | 189 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 11:19:41 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 11:19:42 | VENDEU: Hecarim (i:6.0) | None | — | 200 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings de posição |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 37 | 37 | 185 | 37 | 22 | 124 | 0 | 23 |
| Jogador 2 | 34 | 34 | 170 | 34 | 20 | 132 | 0 | 28 |
| Jogador 3 | 28 | 33 | 165 | 28 | 23 | 97 | 0 | 15 |
| Jogador 4 | 37 | 37 | 185 | 37 | 23 | 165 | 0 | 22 |
| Jogador 5 | 21 | 21 | 105 | 21 | 11 | 76 | 0 | 30 |
| Jogador 6 | 37 | 38 | 190 | 37 | 18 | 147 | 0 | 41 |
| Jogador 7 | 27 | 28 | 140 | 27 | 18 | 105 | 0 | 22 |
| Jogador 8 | 28 | 28 | 140 | 28 | 24 | 106 | 0 | 6 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 124 | 124 | 124 | 0 | 116 | 0 | 124 | 124 | 124 | 11/5 |
| Jogador 2 | 132 | 132 | 132 | 0 | 123 | 0 | 132 | 132 | 132 | 26/20 |
| Jogador 3 | 97 | 97 | 97 | 0 | 92 | 0 | 97 | 97 | 97 | 10/4 |
| Jogador 4 | 165 | 165 | 165 | 0 | 152 | 0 | 165 | 165 | 165 | 25/19 |
| Jogador 5 | 76 | 76 | 76 | 0 | 73 | 0 | 76 | 76 | 76 | 11/7 |
| Jogador 6 | 147 | 147 | 147 | 0 | 139 | 0 | 147 | 147 | 147 | 28/21 |
| Jogador 7 | 105 | 105 | 105 | 0 | 96 | 0 | 105 | 105 | 105 | 14/9 |
| Jogador 8 | 106 | 106 | 106 | 0 | 104 | 0 | 106 | 106 | 106 | 21/16 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 10 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 11 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 16 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +24247863-54d4-4674-86e9-9a45609a440e / -— |
| Jogador 1 | 1-3 | 17 | SELL | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -24247863-54d4-4674-86e9-9a45609a440e |
| Jogador 1 | 1-3 | 18 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +04858dd1-2820-447e-b4f1-ff4bb624c6fa / -— |
| Jogador 1 | 1-3 | 19 | SELL | UNKNOWN | 100.0 | 3 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -04858dd1-2820-447e-b4f1-ff4bb624c6fa |
| Jogador 1 | 1-3 | 20 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +699bd379-c986-4107-9c35-eeb8b49cf182 / -— |
| Jogador 1 | 1-4 | 22 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 23 | BUY | UNKNOWN | 100.0 | 3 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f712c9f5-96de-4ff5-93b8-5cad16b3cb05 / -— |
| Jogador 1 | 1-4 | 24 | SELL | UNKNOWN | 100.0 | 3 | 5 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f712c9f5-96de-4ff5-93b8-5cad16b3cb05 |
| Jogador 1 | 1-4 | 25 | BUY | UNKNOWN | 100.0 | 3 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 / -— |
| Jogador 1 | 1-4 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 5 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 27 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 5 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 28 | PASS | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 30 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 31 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 32 | BUY | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3a74be8d-bf7c-4449-9f1b-d76521e73e6f / -— |
| Jogador 1 | 2-1 | 33 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 35 | BUY | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3a43ff36-dccd-49a7-92d8-0b01e739ea89 / -— |
| Jogador 1 | 2-2 | 36 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 10 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 38 | PASS | UNKNOWN | 100.0 | 4 | 10 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 41 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 18 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 42 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 18 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 43 | PASS | UNKNOWN | 100.0 | 4 | 18 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 50 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 24 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 51 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 52 | PASS | UNKNOWN | 95.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 55 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 31 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 56 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 57 | PASS | UNKNOWN | 95.0 | 4 | 31 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 62 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 40 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 63 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 40 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 64 | PASS | UNKNOWN | 89.0 | 5 | 40 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 69 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 40 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 71 | BUY | UNKNOWN | 83.0 | 5 | 50 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +79786887-d318-4836-b2f0-c0f03e86cbe5 / -— |
| Jogador 1 | 2-7 | 72 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 48 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 73 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 48 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 74 | PASS | UNKNOWN | 83.0 | 5 | 48 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 81 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 58 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 82 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 58 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 83 | PASS | UNKNOWN | 83.0 | 5 | 58 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 90 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 69 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 91 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 69 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 93 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 81 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 94 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 81 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 95 | PASS | UNKNOWN | 83.0 | 5 | 81 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 102 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 93 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 103 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 93 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 104 | PASS | UNKNOWN | 83.0 | 5 | 93 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 112 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 104 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 113 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 104 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 114 | PASS | UNKNOWN | 83.0 | 5 | 104 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 122 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 114 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 123 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 114 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 124 | PASS | UNKNOWN | 73.0 | 5 | 114 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 132 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 125 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 133 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 125 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 134 | PASS | UNKNOWN | 73.0 | 5 | 125 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 142 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 135 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 143 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 135 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 144 | PASS | UNKNOWN | 73.0 | 5 | 135 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 152 | MOVE_BENCH | UNKNOWN | 61.0 | 6 | 145 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 153 | CRAFT_AND_EQUIP | UNKNOWN | 61.0 | 6 | 145 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 154 | CRAFT_AND_EQUIP | UNKNOWN | 61.0 | 6 | 145 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 155 | CRAFT_AND_EQUIP | UNKNOWN | 61.0 | 6 | 145 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 156 | BUY | UNKNOWN | 61.0 | 6 | 145 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +9bd6852a-b7a4-468c-a8cc-5318f7906eae / -— |
| Jogador 1 | 4-2 | 157 | MOVE_BENCH | UNKNOWN | 61.0 | 6 | 142 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 159 | MOVE_BENCH | UNKNOWN | 61.0 | 6 | 153 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 160 | MOVE_BENCH | UNKNOWN | 61.0 | 6 | 153 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 162 | MOVE_BENCH | UNKNOWN | 48.0 | 6 | 163 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 163 | MOVE_BENCH | UNKNOWN | 48.0 | 6 | 163 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 164 | PASS | UNKNOWN | 48.0 | 6 | 163 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 170 | MOVE_BENCH | UNKNOWN | 48.0 | 6 | 173 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 172 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 184 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 173 | SELL | UNKNOWN | 37.0 | 6 | 184 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ba82e61e-9068-4e02-b710-5419c194d2ff |
| Jogador 1 | 4-6 | 174 | BUY | UNKNOWN | 37.0 | 6 | 185 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +20a4e507-09d3-42d7-b748-4dde14e82ddf / -— |
| Jogador 1 | 4-6 | 175 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 182 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 176 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 182 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 177 | PASS | UNKNOWN | 37.0 | 6 | 182 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 181 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 193 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 182 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 193 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 183 | PASS | UNKNOWN | 37.0 | 6 | 193 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 188 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 203 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 189 | SELL | UNKNOWN | 37.0 | 6 | 203 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -9bd6852a-b7a4-468c-a8cc-5318f7906eae |
| Jogador 1 | 5-1 | 190 | MOVE_BOARD | UNKNOWN | 37.0 | 6 | 206 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 192 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 6 | 218 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 193 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 6 | 218 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 194 | MOVE_BOARD | UNKNOWN | 37.0 | 6 | 218 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 195 | MOVE_BOARD | UNKNOWN | 37.0 | 6 | 218 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 196 | PASS | UNKNOWN | 37.0 | 6 | 218 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 199 | BUY | UNKNOWN | 37.0 | 6 | 230 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d5c73756-6784-44e9-b521-5c61db813319 / -— |
| Jogador 1 | 5-3 | 200 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 227 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 202 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 239 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 203 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 239 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 204 | PASS | UNKNOWN | 37.0 | 6 | 239 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 212 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 250 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 213 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 250 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 214 | PASS | UNKNOWN | 37.0 | 6 | 250 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 219 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 263 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 220 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 263 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-7 | 222 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 273 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-7 | 223 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 273 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-7 | 224 | PASS | UNKNOWN | 21.0 | 6 | 273 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-1 | 231 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 283 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-1 | 232 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 283 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-1 | 233 | PASS | UNKNOWN | 21.0 | 6 | 283 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-2 | 241 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 294 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-2 | 242 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 294 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-2 | 243 | PASS | UNKNOWN | 21.0 | 6 | 294 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-3 | 252 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 306 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-3 | 253 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 306 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-3 | 254 | PASS | UNKNOWN | 21.0 | 6 | 306 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-4 | 262 | MOVE_BENCH | UNKNOWN | 3.0 | 6 | 316 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-4 | 263 | MOVE_BENCH | UNKNOWN | 3.0 | 6 | 316 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-4 | 264 | PASS | UNKNOWN | 3.0 | 6 | 316 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-5 | 272 | EQUIP_FROM_INVENTORY | UNKNOWN | 3.0 | 6 | 326 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-5 | 273 | MOVE_BENCH | UNKNOWN | 3.0 | 6 | 326 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-5 | 274 | MOVE_BENCH | UNKNOWN | 3.0 | 6 | 326 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-5 | 275 | PASS | UNKNOWN | 3.0 | 6 | 326 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 1 | SELL | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 |
| Jogador 2 | 1-1 | 2 | BUY | UNKNOWN | 100.0 | 2 | 1 | 0 | 0.0 | —/— | BUY, PASS | True | True | 0.0 | 0.0 | 0.0 | +2f83d3d4-5487-4aa7-8831-52a3e3a9035e / -— |
| Jogador 2 | 1-1 | 3 | SELL | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -2f83d3d4-5487-4aa7-8831-52a3e3a9035e |
| Jogador 2 | 1-1 | 4 | BUY | UNKNOWN | 100.0 | 2 | 1 | 0 | 0.0 | —/— | BUY, PASS | True | True | 0.0 | 0.0 | 0.0 | +c244eedf-de92-4fd9-af9a-8dbde57c5d60 / -— |
| Jogador 2 | 1-1 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 7 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e0168c63-e704-4dde-8311-b514c6f4093b / -— |
| Jogador 2 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +31859418-d0b3-4ff0-b880-a727d7e6ec42 / -— |
| Jogador 2 | 1-2 | 12 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 14 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 16 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +de00430a-8a57-423c-887c-317d53c2cdd3 / -— |
| Jogador 2 | 1-3 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 18 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -31859418-d0b3-4ff0-b880-a727d7e6ec42 |
| Jogador 2 | 1-3 | 19 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +18770ba0-b5a0-4c41-92a5-de4d5e3078b9 / -— |
| Jogador 2 | 1-3 | 20 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -18770ba0-b5a0-4c41-92a5-de4d5e3078b9 |
| Jogador 2 | 1-4 | 22 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 30 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 31 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 32 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3eefd13b-5716-4917-a616-c3589f115098 / -— |
| Jogador 2 | 2-1 | 33 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 35 | BUY | UNKNOWN | 100.0 | 4 | 11 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +561fb9a8-e987-4935-b11c-6c6104ced65d / -— |
| Jogador 2 | 2-2 | 36 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 9 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 38 | PASS | UNKNOWN | 100.0 | 4 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 41 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 14 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 42 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 14 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 43 | PASS | UNKNOWN | 95.0 | 4 | 14 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 50 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 21 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 51 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 21 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 52 | PASS | UNKNOWN | 95.0 | 4 | 21 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 55 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 28 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 56 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 28 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 57 | PASS | UNKNOWN | 95.0 | 4 | 28 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 62 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 37 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 63 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 37 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 64 | PASS | UNKNOWN | 95.0 | 5 | 37 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 71 | BUY | UNKNOWN | 95.0 | 5 | 47 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4a0403a3-c999-4d4c-83f0-7270e8576aed / -— |
| Jogador 2 | 2-7 | 72 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 44 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 73 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 44 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 74 | PASS | UNKNOWN | 95.0 | 5 | 44 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 81 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 82 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 54 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 83 | PASS | UNKNOWN | 95.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 90 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 66 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 91 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 66 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 93 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 79 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 94 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 79 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 95 | PASS | UNKNOWN | 95.0 | 5 | 79 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 102 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 89 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 103 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 89 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 104 | PASS | UNKNOWN | 85.0 | 5 | 89 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 112 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 99 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 113 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 99 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 114 | PASS | UNKNOWN | 85.0 | 5 | 99 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 122 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 110 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 123 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 110 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 124 | PASS | UNKNOWN | 85.0 | 5 | 110 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 132 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 120 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 133 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 120 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 134 | PASS | UNKNOWN | 75.0 | 5 | 120 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 142 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 130 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 143 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 130 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 144 | PASS | UNKNOWN | 75.0 | 5 | 130 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 152 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 141 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 153 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 141 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 154 | PASS | UNKNOWN | 75.0 | 6 | 141 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 157 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 141 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 159 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 153 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 160 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 153 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 162 | BUY | UNKNOWN | 75.0 | 6 | 165 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +b5b3098f-d48c-42b8-8022-639a25225980 / -— |
| Jogador 2 | 4-4 | 163 | SELL | UNKNOWN | 75.0 | 6 | 163 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -b5b3098f-d48c-42b8-8022-639a25225980 |
| Jogador 2 | 4-4 | 164 | BUY | UNKNOWN | 75.0 | 6 | 165 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +fb551efa-6ad5-4f97-aa05-bc5eb70943d4 / -— |
| Jogador 2 | 4-4 | 165 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 163 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 166 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 163 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 167 | PASS | UNKNOWN | 75.0 | 6 | 163 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 170 | CRAFT_AND_EQUIP | UNKNOWN | 75.0 | 6 | 174 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 172 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 186 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 173 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 186 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 174 | PASS | UNKNOWN | 75.0 | 6 | 186 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 181 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 196 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 182 | SELL | UNKNOWN | 64.0 | 6 | 196 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -561fb9a8-e987-4935-b11c-6c6104ced65d |
| Jogador 2 | 4-7 | 183 | EQUIP_FROM_INVENTORY | UNKNOWN | 64.0 | 6 | 198 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 184 | BUY | UNKNOWN | 64.0 | 6 | 198 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3a86599a-ebbe-4e57-8284-69fdd6e2d8a1 / -— |
| Jogador 2 | 4-7 | 185 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 196 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 186 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 196 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 188 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 206 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 189 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 206 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 190 | PASS | UNKNOWN | 64.0 | 6 | 206 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 192 | MOVE_BENCH | UNKNOWN | 48.0 | 6 | 217 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 193 | MOVE_BENCH | UNKNOWN | 48.0 | 6 | 217 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 194 | PASS | UNKNOWN | 48.0 | 6 | 217 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 199 | MOVE_BENCH | UNKNOWN | 48.0 | 6 | 228 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 200 | CRAFT_AND_EQUIP | UNKNOWN | 48.0 | 6 | 228 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 202 | CRAFT_AND_EQUIP | UNKNOWN | 48.0 | 6 | 240 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 203 | SELL | UNKNOWN | 48.0 | 6 | 240 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3a86599a-ebbe-4e57-8284-69fdd6e2d8a1 |
| Jogador 2 | 5-4 | 204 | BUY | UNKNOWN | 48.0 | 6 | 242 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +95a2e19e-619f-4497-ba52-e9bbf06b364f / -— |
| Jogador 2 | 5-4 | 205 | SELL | UNKNOWN | 48.0 | 6 | 238 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -95a2e19e-619f-4497-ba52-e9bbf06b364f |
| Jogador 2 | 5-4 | 206 | BUY | UNKNOWN | 48.0 | 6 | 242 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0e5921d4-a056-4f42-951e-93de5f2834bb / -— |
| Jogador 2 | 5-4 | 207 | SELL | UNKNOWN | 48.0 | 6 | 240 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -0e5921d4-a056-4f42-951e-93de5f2834bb |
| Jogador 2 | 5-4 | 208 | BUY | UNKNOWN | 48.0 | 6 | 242 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0b38218d-9c50-41ac-b761-115c054bf314 / -— |
| Jogador 2 | 5-4 | 209 | SELL | UNKNOWN | 48.0 | 6 | 240 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -0b38218d-9c50-41ac-b761-115c054bf314 |
| Jogador 2 | 5-4 | 210 | BUY | UNKNOWN | 48.0 | 6 | 242 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +edd2748e-d629-4a8a-8174-4c1ef3f5f852 / -— |
| Jogador 2 | 5-5 | 212 | SELL | UNKNOWN | 48.0 | 6 | 252 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -edd2748e-d629-4a8a-8174-4c1ef3f5f852 |
| Jogador 2 | 5-5 | 213 | BUY | UNKNOWN | 48.0 | 6 | 253 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +551e9535-d584-4055-a544-ed78d65ecacb / -— |
| Jogador 2 | 5-5 | 214 | SELL | UNKNOWN | 48.0 | 6 | 249 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -551e9535-d584-4055-a544-ed78d65ecacb |
| Jogador 2 | 5-5 | 215 | BUY | UNKNOWN | 48.0 | 6 | 253 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3c5f5211-f30d-44e7-ac68-0ce513a3d614 / -— |
| Jogador 2 | 5-5 | 216 | SELL | UNKNOWN | 48.0 | 6 | 251 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3c5f5211-f30d-44e7-ac68-0ce513a3d614 |
| Jogador 2 | 5-5 | 217 | BUY | UNKNOWN | 48.0 | 6 | 253 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +01c587bb-ca4f-4690-9e4b-d1e9c44fd33e / -— |
| Jogador 2 | 5-6 | 219 | SELL | UNKNOWN | 33.0 | 6 | 261 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -01c587bb-ca4f-4690-9e4b-d1e9c44fd33e |
| Jogador 2 | 5-6 | 220 | BUY | UNKNOWN | 33.0 | 6 | 263 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3c46b699-2b56-48d0-820c-b523c5153b9f / -— |
| Jogador 2 | 5-7 | 222 | SELL | UNKNOWN | 33.0 | 6 | 271 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3c46b699-2b56-48d0-820c-b523c5153b9f |
| Jogador 2 | 5-7 | 223 | BUY | UNKNOWN | 33.0 | 6 | 274 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +2a2b613e-8850-4c70-ab66-bc18356178e8 / -— |
| Jogador 2 | 5-7 | 224 | SELL | UNKNOWN | 33.0 | 6 | 270 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -2a2b613e-8850-4c70-ab66-bc18356178e8 |
| Jogador 2 | 5-7 | 225 | BUY | UNKNOWN | 33.0 | 6 | 274 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7d8564c6-8151-4e04-b028-2121cb064215 / -— |
| Jogador 2 | 5-7 | 226 | SELL | UNKNOWN | 33.0 | 6 | 271 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -7d8564c6-8151-4e04-b028-2121cb064215 |
| Jogador 2 | 5-7 | 227 | BUY | UNKNOWN | 33.0 | 6 | 274 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +194da7dc-39b4-40e3-869d-326ace65137b / -— |
| Jogador 2 | 5-7 | 228 | SELL | UNKNOWN | 33.0 | 6 | 272 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -194da7dc-39b4-40e3-869d-326ace65137b |
| Jogador 2 | 5-7 | 229 | BUY | UNKNOWN | 33.0 | 6 | 274 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c93990ff-0a6f-46bc-8fc1-12623d55abc1 / -— |
| Jogador 2 | 6-1 | 231 | EQUIP_FROM_INVENTORY | UNKNOWN | 33.0 | 6 | 282 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 232 | SELL | UNKNOWN | 33.0 | 6 | 282 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c93990ff-0a6f-46bc-8fc1-12623d55abc1 |
| Jogador 2 | 6-1 | 233 | BUY | UNKNOWN | 33.0 | 6 | 284 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +6b7f5603-ce44-4b91-8a3e-939c4fbb26ac / -— |
| Jogador 2 | 6-1 | 234 | SELL | UNKNOWN | 33.0 | 6 | 281 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -6b7f5603-ce44-4b91-8a3e-939c4fbb26ac |
| Jogador 2 | 6-1 | 235 | BUY | UNKNOWN | 33.0 | 6 | 284 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e7c18780-1d70-4a15-ad72-2eaa0f81df8d / -— |
| Jogador 2 | 6-1 | 236 | MOVE_BENCH | UNKNOWN | 33.0 | 6 | 281 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 237 | MOVE_BENCH | UNKNOWN | 33.0 | 6 | 281 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 238 | PASS | UNKNOWN | 33.0 | 6 | 281 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 241 | MOVE_BENCH | UNKNOWN | 16.0 | 6 | 291 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 242 | MOVE_BENCH | UNKNOWN | 16.0 | 6 | 291 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 243 | PASS | UNKNOWN | 16.0 | 6 | 291 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +bdef75b2-081b-43df-9efb-fc0bc5ee2935 / -— |
| Jogador 3 | 1-2 | 12 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 14 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 16 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +405de1b8-45c1-4b7f-b044-f12b819507c3 / -— |
| Jogador 3 | 1-3 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 19 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 22 | SELL | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -54a7d128-a897-4695-8240-9583c367fe28 |
| Jogador 3 | 1-4 | 23 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ab6084b0-65df-4a70-8591-687b320d98b6 / -— |
| Jogador 3 | 1-4 | 24 | SELL | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ab6084b0-65df-4a70-8591-687b320d98b6 |
| Jogador 3 | 1-4 | 25 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d15ca853-2585-49d0-9d7f-339dae104062 / -— |
| Jogador 3 | 1-4 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 27 | SELL | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -405de1b8-45c1-4b7f-b044-f12b819507c3 |
| Jogador 3 | 1-4 | 28 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +1ae45649-74e3-49be-bdb6-0d9f38e396ab / -— |
| Jogador 3 | 2-1 | 30 | SELL | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -1ae45649-74e3-49be-bdb6-0d9f38e396ab |
| Jogador 3 | 2-1 | 31 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +70d8224e-5996-4629-b4f6-761ef5f01525 / -— |
| Jogador 3 | 2-1 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 33 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 6 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 35 | BUY | UNKNOWN | 100.0 | 4 | 12 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +8a68772c-3f02-4f2e-882b-4fa69fbb6750 / -— |
| Jogador 3 | 2-2 | 36 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 9 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 38 | PASS | UNKNOWN | 100.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 41 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 42 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 17 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 43 | PASS | UNKNOWN | 100.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 50 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 25 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 51 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 25 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 52 | PASS | UNKNOWN | 100.0 | 4 | 25 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 55 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 33 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 56 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 33 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 57 | PASS | UNKNOWN | 100.0 | 4 | 33 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 62 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 43 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 63 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 5 | 43 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 64 | PASS | UNKNOWN | 100.0 | 5 | 43 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 71 | BUY | UNKNOWN | 94.0 | 5 | 52 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +6eee9a92-4235-46af-ae42-c38acd6847ef / -— |
| Jogador 3 | 2-7 | 72 | MOVE_BENCH | UNKNOWN | 94.0 | 5 | 49 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 73 | MOVE_BENCH | UNKNOWN | 94.0 | 5 | 49 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 74 | PASS | UNKNOWN | 94.0 | 5 | 49 | 4 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 81 | MOVE_BENCH | UNKNOWN | 94.0 | 5 | 58 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 82 | MOVE_BENCH | UNKNOWN | 94.0 | 5 | 58 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 83 | PASS | UNKNOWN | 94.0 | 5 | 58 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 90 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 69 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 91 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 69 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 93 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 80 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 94 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 80 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 95 | PASS | UNKNOWN | 75.0 | 5 | 80 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 102 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 91 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 103 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 91 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 104 | PASS | UNKNOWN | 75.0 | 5 | 91 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 112 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 101 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 113 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 101 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 114 | PASS | UNKNOWN | 75.0 | 5 | 101 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 122 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 113 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 123 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 113 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 124 | PASS | UNKNOWN | 75.0 | 5 | 113 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 132 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 123 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 133 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 123 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 134 | PASS | UNKNOWN | 63.0 | 5 | 123 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 142 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 133 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 143 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 133 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 144 | PASS | UNKNOWN | 63.0 | 5 | 133 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 152 | MOVE_BENCH | UNKNOWN | 51.0 | 6 | 144 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 153 | MOVE_BENCH | UNKNOWN | 51.0 | 6 | 144 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 154 | PASS | UNKNOWN | 51.0 | 6 | 144 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 159 | CRAFT_AND_EQUIP | UNKNOWN | 39.0 | 6 | 155 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 160 | CRAFT_AND_EQUIP | UNKNOWN | 39.0 | 6 | 155 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 162 | CRAFT_AND_EQUIP | UNKNOWN | 39.0 | 6 | 166 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 163 | MOVE_BOARD | UNKNOWN | 39.0 | 6 | 166 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 164 | REROLL | UNKNOWN | 39.0 | 6 | 166 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 165 | REROLL | UNKNOWN | 39.0 | 6 | 164 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 166 | BUY | UNKNOWN | 39.0 | 6 | 162 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +a58767a1-d7c1-48e9-94ae-df46a364ef92 / -— |
| Jogador 3 | 4-4 | 167 | MOVE_BENCH | UNKNOWN | 39.0 | 6 | 159 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 168 | MOVE_BENCH | UNKNOWN | 39.0 | 6 | 159 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 170 | MOVE_BENCH | UNKNOWN | 39.0 | 6 | 169 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 172 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 179 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 173 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 179 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 174 | PASS | UNKNOWN | 27.0 | 6 | 179 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 181 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 190 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 182 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 190 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 183 | PASS | UNKNOWN | 27.0 | 6 | 190 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 188 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 200 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 189 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 200 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 190 | PASS | UNKNOWN | 27.0 | 6 | 200 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 192 | REROLL | UNKNOWN | 12.0 | 6 | 210 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 193 | REROLL | UNKNOWN | 12.0 | 6 | 208 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 194 | REROLL | UNKNOWN | 12.0 | 6 | 206 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 195 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 204 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 196 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 204 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 197 | PASS | UNKNOWN | 12.0 | 6 | 204 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 199 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 214 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 200 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 214 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +95829f2e-ad17-448d-a385-fdcf81872dc8 / -— |
| Jogador 4 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +75da0978-cc05-4bcc-aefd-fb265a4c80c3 / -— |
| Jogador 4 | 1-2 | 12 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -75da0978-cc05-4bcc-aefd-fb265a4c80c3 |
| Jogador 4 | 1-2 | 13 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +1847f72c-476c-4ee7-9a78-7d5d74723e8f / -— |
| Jogador 4 | 1-2 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 16 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 17 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +a19fc47b-fc81-49b2-bc25-d25d58b8deef / -— |
| Jogador 4 | 1-3 | 18 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -a19fc47b-fc81-49b2-bc25-d25d58b8deef |
| Jogador 4 | 1-3 | 19 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3224c4b3-14ed-42e7-a497-24e0be0a691c / -— |
| Jogador 4 | 1-3 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 22 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 24 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 30 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 31 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 32 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 35 | BUY | UNKNOWN | 94.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +4e00fb2f-75c1-4580-bd09-cb73c31af01f / -— |
| Jogador 4 | 2-2 | 36 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 37 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 38 | PASS | UNKNOWN | 94.0 | 4 | 9 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 41 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 15 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 42 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 15 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 43 | PASS | UNKNOWN | 89.0 | 4 | 15 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 50 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 22 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 51 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 22 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 52 | PASS | UNKNOWN | 89.0 | 4 | 22 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 55 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 29 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 56 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 29 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 57 | PASS | UNKNOWN | 89.0 | 4 | 29 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 62 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 39 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 63 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 39 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 64 | PASS | UNKNOWN | 89.0 | 5 | 39 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 69 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 39 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 71 | CRAFT_AND_EQUIP | UNKNOWN | 89.0 | 5 | 50 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 72 | CRAFT_AND_EQUIP | UNKNOWN | 89.0 | 5 | 50 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 73 | PASS | UNKNOWN | 89.0 | 5 | 50 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 81 | BUY | UNKNOWN | 89.0 | 5 | 61 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +ab127012-83d7-46f0-a16c-b20582d1179b / -— |
| Jogador 4 | 3-1 | 82 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 58 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 83 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 58 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 84 | PASS | UNKNOWN | 89.0 | 5 | 58 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 90 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 70 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 91 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 70 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 93 | SELL | UNKNOWN | 89.0 | 5 | 83 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -9614eae9-6f31-48db-a3be-9b4b2c5034c8 |
| Jogador 4 | 3-3 | 94 | EQUIP_FROM_INVENTORY | UNKNOWN | 89.0 | 5 | 84 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 95 | EQUIP_FROM_INVENTORY | UNKNOWN | 89.0 | 5 | 84 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 96 | BUY | UNKNOWN | 89.0 | 5 | 84 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +25b16126-6e41-4649-a47f-42656ffc7a08 / -— |
| Jogador 4 | 3-3 | 97 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 81 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 98 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 81 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 99 | PASS | UNKNOWN | 89.0 | 5 | 81 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 102 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 95 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 103 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 95 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 104 | PASS | UNKNOWN | 89.0 | 5 | 95 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 112 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 108 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 113 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 108 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 114 | PASS | UNKNOWN | 89.0 | 5 | 108 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 122 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 122 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 123 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 122 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 124 | PASS | UNKNOWN | 89.0 | 5 | 122 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 132 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 136 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 133 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 136 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 134 | PASS | UNKNOWN | 89.0 | 5 | 136 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 142 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 149 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 143 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 149 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 144 | PASS | UNKNOWN | 89.0 | 5 | 149 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 152 | MOVE_BENCH | UNKNOWN | 78.0 | 6 | 159 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 153 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 6 | 159 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 154 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 6 | 159 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 155 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 6 | 159 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 156 | BUY | UNKNOWN | 78.0 | 6 | 159 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +93f7279f-b03b-407b-b623-c0a2bd88f877 / -— |
| Jogador 4 | 4-2 | 157 | SELL | UNKNOWN | 78.0 | 6 | 156 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -93f7279f-b03b-407b-b623-c0a2bd88f877 |
| Jogador 4 | 4-3 | 159 | BUY_XP | UNKNOWN | 78.0 | 6 | 170 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 160 | BUY_XP | UNKNOWN | 78.0 | 6 | 166 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 162 | BUY | UNKNOWN | 78.0 | 6 | 174 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e7c7b5ea-79ec-44e9-ae6c-6e881b84fe15 / -— |
| Jogador 4 | 4-4 | 163 | SELL | UNKNOWN | 78.0 | 6 | 172 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -e7c7b5ea-79ec-44e9-ae6c-6e881b84fe15 |
| Jogador 4 | 4-4 | 164 | BUY | UNKNOWN | 78.0 | 6 | 174 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +677ea844-e1bf-4c68-a0b0-136abb86ba7b / -— |
| Jogador 4 | 4-4 | 165 | SELL | UNKNOWN | 78.0 | 6 | 172 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -677ea844-e1bf-4c68-a0b0-136abb86ba7b |
| Jogador 4 | 4-4 | 166 | BUY | UNKNOWN | 78.0 | 6 | 174 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b755a0c5-f515-4f95-8f58-1e05f40ad302 / -— |
| Jogador 4 | 4-4 | 167 | SELL | UNKNOWN | 78.0 | 6 | 172 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -b755a0c5-f515-4f95-8f58-1e05f40ad302 |
| Jogador 4 | 4-4 | 168 | BUY | UNKNOWN | 78.0 | 6 | 174 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +15c93ffb-d63e-43e6-aa46-ba2beed9cb53 / -— |
| Jogador 4 | 4-5 | 170 | SELL | UNKNOWN | 78.0 | 6 | 183 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -15c93ffb-d63e-43e6-aa46-ba2beed9cb53 |
| Jogador 4 | 4-6 | 172 | BUY | UNKNOWN | 78.0 | 6 | 197 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +20821a31-3317-4f82-bbb2-b70cdebdd893 / -— |
| Jogador 4 | 4-6 | 173 | MOVE_BENCH | UNKNOWN | 78.0 | 6 | 194 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 174 | MOVE_BENCH | UNKNOWN | 78.0 | 6 | 194 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 175 | PASS | UNKNOWN | 78.0 | 6 | 194 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 181 | SELL | UNKNOWN | 78.0 | 6 | 205 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -95829f2e-ad17-448d-a385-fdcf81872dc8 |
| Jogador 4 | 4-7 | 182 | EQUIP_FROM_INVENTORY | UNKNOWN | 78.0 | 6 | 206 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 183 | EQUIP_FROM_INVENTORY | UNKNOWN | 78.0 | 6 | 206 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 184 | EQUIP_FROM_INVENTORY | UNKNOWN | 78.0 | 6 | 206 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 185 | BUY | UNKNOWN | 78.0 | 6 | 206 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d80c845d-24bc-4053-a60d-5d0122839b0c / -— |
| Jogador 4 | 4-7 | 186 | SELL | UNKNOWN | 78.0 | 6 | 204 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -d80c845d-24bc-4053-a60d-5d0122839b0c |
| Jogador 4 | 5-1 | 188 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 6 | 217 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 189 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 6 | 217 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 190 | BUY | UNKNOWN | 78.0 | 6 | 217 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e5f38fbd-826a-4067-a33f-86cf7eb98f30 / -— |
| Jogador 4 | 5-2 | 192 | SELL | UNKNOWN | 78.0 | 6 | 227 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -e5f38fbd-826a-4067-a33f-86cf7eb98f30 |
| Jogador 4 | 5-2 | 193 | BUY | UNKNOWN | 78.0 | 6 | 229 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b701c6c1-2e19-44b9-ad6e-e5d64e1d364c / -— |
| Jogador 4 | 5-2 | 194 | SELL | UNKNOWN | 78.0 | 6 | 226 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -b701c6c1-2e19-44b9-ad6e-e5d64e1d364c |
| Jogador 4 | 5-2 | 195 | BUY_XP | UNKNOWN | 78.0 | 6 | 229 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 196 | BUY_XP | UNKNOWN | 78.0 | 6 | 225 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 197 | BUY_XP | UNKNOWN | 78.0 | 6 | 221 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 199 | BUY | UNKNOWN | 62.0 | 7 | 227 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +2cdf9a6a-5786-4a2b-8c4e-6fb9b151a92d / -— |
| Jogador 4 | 5-3 | 200 | MOVE_BENCH | UNKNOWN | 62.0 | 7 | 224 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 202 | BUY | UNKNOWN | 62.0 | 7 | 235 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +150a2da3-f559-4a40-a058-005e9c74e11f / -— |
| Jogador 4 | 5-4 | 203 | MOVE_BENCH | UNKNOWN | 62.0 | 7 | 232 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 204 | MOVE_BENCH | UNKNOWN | 62.0 | 7 | 232 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 205 | PASS | UNKNOWN | 62.0 | 7 | 232 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 212 | MOVE_BENCH | UNKNOWN | 62.0 | 7 | 242 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 213 | MOVE_BENCH | UNKNOWN | 62.0 | 7 | 242 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 214 | PASS | UNKNOWN | 62.0 | 7 | 242 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 219 | MOVE_BENCH | UNKNOWN | 46.0 | 7 | 252 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 220 | MOVE_BENCH | UNKNOWN | 46.0 | 7 | 252 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 222 | SELL | UNKNOWN | 31.0 | 7 | 263 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -150a2da3-f559-4a40-a058-005e9c74e11f |
| Jogador 4 | 5-7 | 223 | BUY | UNKNOWN | 31.0 | 7 | 266 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e4cdd5ad-44bd-4dc3-875d-4606ef0ad140 / -— |
| Jogador 4 | 5-7 | 224 | SELL | UNKNOWN | 31.0 | 7 | 262 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -e4cdd5ad-44bd-4dc3-875d-4606ef0ad140 |
| Jogador 4 | 5-7 | 225 | BUY | UNKNOWN | 31.0 | 7 | 266 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +8538e488-6f36-433a-b261-73626f24bb07 / -— |
| Jogador 4 | 5-7 | 226 | SELL | UNKNOWN | 31.0 | 7 | 263 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -8538e488-6f36-433a-b261-73626f24bb07 |
| Jogador 4 | 5-7 | 227 | BUY | UNKNOWN | 31.0 | 7 | 266 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d632ff66-a7c4-43d3-afb3-b83c174cda35 / -— |
| Jogador 4 | 5-7 | 228 | MOVE_BENCH | UNKNOWN | 31.0 | 7 | 263 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 229 | MOVE_BENCH | UNKNOWN | 31.0 | 7 | 263 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 231 | EQUIP_FROM_INVENTORY | UNKNOWN | 31.0 | 7 | 274 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 232 | MOVE_BENCH | UNKNOWN | 31.0 | 7 | 274 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 233 | MOVE_BENCH | UNKNOWN | 31.0 | 7 | 274 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 234 | PASS | UNKNOWN | 31.0 | 7 | 274 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 241 | MOVE_BENCH | UNKNOWN | 31.0 | 7 | 285 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 242 | MOVE_BENCH | UNKNOWN | 31.0 | 7 | 285 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 243 | PASS | UNKNOWN | 31.0 | 7 | 285 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 252 | MOVE_BENCH | UNKNOWN | 13.0 | 7 | 295 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 253 | SELL | UNKNOWN | 13.0 | 7 | 295 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -d632ff66-a7c4-43d3-afb3-b83c174cda35 |
| Jogador 4 | 6-3 | 254 | BUY | UNKNOWN | 13.0 | 7 | 298 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f1ece814-0986-421f-b5df-0b457ebaa484 / -— |
| Jogador 4 | 6-3 | 255 | SELL | UNKNOWN | 13.0 | 7 | 295 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f1ece814-0986-421f-b5df-0b457ebaa484 |
| Jogador 4 | 6-3 | 256 | BUY_XP | UNKNOWN | 13.0 | 7 | 298 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 257 | BUY_XP | UNKNOWN | 13.0 | 7 | 294 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 258 | BUY_XP | UNKNOWN | 13.0 | 7 | 290 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 259 | BUY_XP | UNKNOWN | 13.0 | 7 | 286 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 260 | BUY_XP | UNKNOWN | 13.0 | 7 | 282 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-4 | 262 | BUY | UNKNOWN | 13.0 | 7 | 288 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +88eb7a9e-aada-4146-adaf-4d3e8a5bdd67 / -— |
| Jogador 4 | 6-4 | 263 | SELL | UNKNOWN | 13.0 | 7 | 284 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -88eb7a9e-aada-4146-adaf-4d3e8a5bdd67 |
| Jogador 4 | 6-4 | 264 | BUY | UNKNOWN | 13.0 | 7 | 288 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +2328111b-018a-4ca1-a9e7-f7cd9627fd43 / -— |
| Jogador 4 | 6-4 | 265 | SELL | UNKNOWN | 13.0 | 7 | 285 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -2328111b-018a-4ca1-a9e7-f7cd9627fd43 |
| Jogador 4 | 6-4 | 266 | MOVE_BOARD | UNKNOWN | 13.0 | 7 | 288 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-4 | 267 | BUY_XP | UNKNOWN | 13.0 | 7 | 288 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-4 | 268 | BUY_XP | UNKNOWN | 13.0 | 7 | 284 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-4 | 269 | BUY_XP | UNKNOWN | 13.0 | 7 | 280 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-4 | 270 | BUY_XP | UNKNOWN | 13.0 | 7 | 276 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 272 | BUY_XP | UNKNOWN | 13.0 | 7 | 282 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 273 | BUY_XP | UNKNOWN | 13.0 | 8 | 278 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 274 | BUY_XP | UNKNOWN | 13.0 | 8 | 274 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 275 | BUY_XP | UNKNOWN | 13.0 | 8 | 270 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 276 | BUY_XP | UNKNOWN | 13.0 | 8 | 266 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 277 | BUY_XP | UNKNOWN | 13.0 | 8 | 262 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 278 | BUY_XP | UNKNOWN | 13.0 | 8 | 258 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 279 | BUY_XP | UNKNOWN | 13.0 | 8 | 254 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 280 | BUY_XP | UNKNOWN | 13.0 | 8 | 250 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 282 | MOVE_BOARD | UNKNOWN | 13.0 | 8 | 257 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 283 | BUY_XP | UNKNOWN | 13.0 | 8 | 257 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 284 | BUY_XP | UNKNOWN | 13.0 | 8 | 253 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 285 | MOVE_BOARD | UNKNOWN | 13.0 | 8 | 249 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 286 | BUY_XP | UNKNOWN | 13.0 | 8 | 249 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 287 | BUY_XP | UNKNOWN | 13.0 | 8 | 245 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 288 | BUY_XP | UNKNOWN | 13.0 | 8 | 241 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 289 | BUY_XP | UNKNOWN | 13.0 | 8 | 237 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 290 | BUY_XP | UNKNOWN | 13.0 | 8 | 233 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +df7d3860-9b2e-45ed-b564-281d95e64e82 / -— |
| Jogador 5 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 12 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 16 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7098795b-11bf-4b73-837a-87f5d8aece4c / -— |
| Jogador 5 | 1-3 | 17 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -7098795b-11bf-4b73-837a-87f5d8aece4c |
| Jogador 5 | 1-3 | 18 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4a7ac9c5-c110-4566-80e5-25d9e6033799 / -— |
| Jogador 5 | 1-3 | 19 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -4a7ac9c5-c110-4566-80e5-25d9e6033799 |
| Jogador 5 | 1-3 | 20 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +05bab539-ccde-4173-a658-22c50c34f59b / -— |
| Jogador 5 | 1-4 | 22 | SELL | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -05bab539-ccde-4173-a658-22c50c34f59b |
| Jogador 5 | 1-4 | 23 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4c71fb0c-00db-4e1e-8563-2ca901248b7f / -— |
| Jogador 5 | 1-4 | 24 | SELL | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -4c71fb0c-00db-4e1e-8563-2ca901248b7f |
| Jogador 5 | 1-4 | 25 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 26 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 27 | PASS | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 30 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 31 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 32 | BUY | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +df330dae-9fc1-440f-896d-a733d052e5ba / -— |
| Jogador 5 | 2-1 | 33 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 35 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 36 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 37 | PASS | UNKNOWN | 94.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 41 | BUY | UNKNOWN | 88.0 | 4 | 18 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0da2c93c-0c62-4fe0-94ff-688f086141e3 / -— |
| Jogador 5 | 2-3 | 42 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 17 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 43 | MOVE_BOARD | UNKNOWN | 88.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 44 | PASS | UNKNOWN | 88.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 50 | MOVE_BOARD | UNKNOWN | 82.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 51 | MOVE_BOARD | UNKNOWN | 82.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 52 | PASS | UNKNOWN | 82.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 55 | BUY | UNKNOWN | 82.0 | 4 | 32 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f957e607-dd51-492b-9186-252da4e0c12f / -— |
| Jogador 5 | 2-5 | 56 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 29 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 57 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 29 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 58 | PASS | UNKNOWN | 82.0 | 4 | 29 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 62 | SELL | UNKNOWN | 77.0 | 5 | 37 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f9c418e0-f8aa-4492-8b97-8855ce3af370 |
| Jogador 5 | 2-6 | 63 | BUY | UNKNOWN | 77.0 | 5 | 38 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f5511428-5be8-475d-949c-1d840a0aed4d / -— |
| Jogador 5 | 2-6 | 64 | SELL | UNKNOWN | 77.0 | 5 | 36 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f5511428-5be8-475d-949c-1d840a0aed4d |
| Jogador 5 | 2-6 | 65 | BUY | UNKNOWN | 77.0 | 5 | 38 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +53bbd605-d60b-4555-b5e8-29f1cfbb83b4 / -— |
| Jogador 5 | 2-6 | 66 | SELL | UNKNOWN | 77.0 | 5 | 37 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -53bbd605-d60b-4555-b5e8-29f1cfbb83b4 |
| Jogador 5 | 2-6 | 67 | BUY | UNKNOWN | 77.0 | 5 | 38 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +fee4e511-e40e-4114-a8b6-c2de73117e82 / -— |
| Jogador 5 | 2-6 | 68 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 37 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 69 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 37 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 71 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 46 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 72 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 46 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 73 | PASS | UNKNOWN | 77.0 | 5 | 46 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 77.0 | 5 | 55 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 82 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 55 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 83 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 55 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 84 | PASS | UNKNOWN | 77.0 | 5 | 55 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 90 | MOVE_BOARD | UNKNOWN | 66.0 | 5 | 65 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 91 | MOVE_BOARD | UNKNOWN | 66.0 | 5 | 65 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 93 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 76 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 94 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 76 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 95 | PASS | UNKNOWN | 56.0 | 5 | 76 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 102 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 87 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 103 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 87 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 104 | PASS | UNKNOWN | 45.0 | 5 | 87 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 112 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 98 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 113 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 98 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 114 | PASS | UNKNOWN | 45.0 | 5 | 98 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 122 | MOVE_BOARD | UNKNOWN | 34.0 | 5 | 109 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 123 | MOVE_BOARD | UNKNOWN | 34.0 | 5 | 109 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 124 | PASS | UNKNOWN | 34.0 | 5 | 109 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 132 | MOVE_BOARD | UNKNOWN | 24.0 | 5 | 121 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 133 | MOVE_BOARD | UNKNOWN | 24.0 | 5 | 121 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 134 | PASS | UNKNOWN | 24.0 | 5 | 121 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 142 | MOVE_BOARD | UNKNOWN | 24.0 | 5 | 133 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 143 | MOVE_BOARD | UNKNOWN | 24.0 | 5 | 133 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 144 | PASS | UNKNOWN | 24.0 | 5 | 133 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 152 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 146 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 153 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 146 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 154 | PASS | UNKNOWN | 13.0 | 6 | 146 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 159 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 159 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 160 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 159 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 1 | SELL | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -698cc451-66f5-4a58-901b-20de596311c9 |
| Jogador 6 | 1-1 | 2 | BUY | UNKNOWN | 100.0 | 2 | 1 | 0 | 0.0 | —/— | BUY, PASS | True | True | 0.0 | 0.0 | 0.0 | +f89dac54-0abb-4bdb-98ed-62148673127c / -— |
| Jogador 6 | 1-1 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 5 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 / -— |
| Jogador 6 | 1-2 | 10 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 |
| Jogador 6 | 1-2 | 11 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c733a654-69b5-4b02-979e-21ef1dd5d04b / -— |
| Jogador 6 | 1-2 | 12 | SELL | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c733a654-69b5-4b02-979e-21ef1dd5d04b |
| Jogador 6 | 1-2 | 13 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3f36fd3d-e557-4f66-92c9-8800b482a6d2 / -— |
| Jogador 6 | 1-2 | 14 | SELL | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3f36fd3d-e557-4f66-92c9-8800b482a6d2 |
| Jogador 6 | 1-3 | 16 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 / -— |
| Jogador 6 | 1-3 | 17 | SELL | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 |
| Jogador 6 | 1-3 | 18 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f29b0444-8dd6-44a6-9a04-824febf737a0 / -— |
| Jogador 6 | 1-3 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 20 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +6a01f661-884f-4c25-9dbe-384a6fe3a5e6 / -— |
| Jogador 6 | 1-4 | 22 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 24 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 30 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 31 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 32 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 33 | PASS | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 35 | BUY | UNKNOWN | 95.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +43da0d73-facd-488b-b856-94e9496a97f9 / -— |
| Jogador 6 | 2-2 | 36 | SELL | UNKNOWN | 95.0 | 4 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -43da0d73-facd-488b-b856-94e9496a97f9 |
| Jogador 6 | 2-2 | 37 | BUY | UNKNOWN | 95.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f1876a44-285c-4a57-8129-205768cd6ee6 / -— |
| Jogador 6 | 2-2 | 38 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 11 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 39 | BUY | UNKNOWN | 95.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +048e9074-b134-49ed-a105-88dca63d1aa3 / -— |
| Jogador 6 | 2-3 | 41 | SELL | UNKNOWN | 95.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -048e9074-b134-49ed-a105-88dca63d1aa3 |
| Jogador 6 | 2-3 | 42 | BUY | UNKNOWN | 95.0 | 4 | 18 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +2ef60eed-d073-41a6-adec-4466c673b313 / -— |
| Jogador 6 | 2-3 | 43 | SELL | UNKNOWN | 95.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -2ef60eed-d073-41a6-adec-4466c673b313 |
| Jogador 6 | 2-3 | 44 | BUY | UNKNOWN | 95.0 | 4 | 18 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 / -— |
| Jogador 6 | 2-3 | 45 | SELL | UNKNOWN | 95.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 |
| Jogador 6 | 2-3 | 46 | BUY | UNKNOWN | 95.0 | 4 | 18 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0fff7760-179f-4d7c-8267-08d70cb6c1bd / -— |
| Jogador 6 | 2-3 | 47 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 48 | BUY_XP | UNKNOWN | 95.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 50 | SELL | UNKNOWN | 95.0 | 5 | 20 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f1876a44-285c-4a57-8129-205768cd6ee6 |
| Jogador 6 | 2-4 | 51 | BUY | UNKNOWN | 95.0 | 5 | 22 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +2c7e844d-925a-43bb-8be8-65a71d11f964 / -— |
| Jogador 6 | 2-4 | 52 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 19 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 53 | BUY | UNKNOWN | 95.0 | 5 | 19 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +2acae3f1-fe55-41b3-9880-d7a2eed8edbb / -— |
| Jogador 6 | 2-5 | 55 | SELL | UNKNOWN | 95.0 | 5 | 25 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -2acae3f1-fe55-41b3-9880-d7a2eed8edbb |
| Jogador 6 | 2-5 | 56 | BUY | UNKNOWN | 95.0 | 5 | 26 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +1d709136-338f-4fef-90fc-b2aa1b83d879 / -— |
| Jogador 6 | 2-5 | 57 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 24 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 58 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 59 | PASS | UNKNOWN | 95.0 | 5 | 24 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 62 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 33 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 63 | REROLL | UNKNOWN | 95.0 | 5 | 33 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 64 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 31 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 65 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 66 | PASS | UNKNOWN | 95.0 | 5 | 31 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 71 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 41 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 72 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 41 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 73 | PASS | UNKNOWN | 95.0 | 5 | 41 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 81 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 51 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 82 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 51 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 83 | PASS | UNKNOWN | 95.0 | 5 | 51 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 90 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 61 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 91 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 61 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 93 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 72 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 94 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 72 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 95 | PASS | UNKNOWN | 84.0 | 5 | 72 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 102 | CRAFT_AND_EQUIP | UNKNOWN | 74.0 | 5 | 82 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 103 | SELL | UNKNOWN | 74.0 | 5 | 82 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -1d709136-338f-4fef-90fc-b2aa1b83d879 |
| Jogador 6 | 3-4 | 104 | BUY | UNKNOWN | 74.0 | 5 | 84 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d5848998-33f3-4632-94c0-60388a7cc6b8 / -— |
| Jogador 6 | 3-4 | 105 | SELL | UNKNOWN | 74.0 | 5 | 82 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -d5848998-33f3-4632-94c0-60388a7cc6b8 |
| Jogador 6 | 3-4 | 106 | BUY | UNKNOWN | 74.0 | 5 | 84 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e8355df5-8ee7-44a3-ab88-3708c14fd5dc / -— |
| Jogador 6 | 3-4 | 107 | SELL | UNKNOWN | 74.0 | 5 | 82 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -e8355df5-8ee7-44a3-ab88-3708c14fd5dc |
| Jogador 6 | 3-4 | 108 | BUY | UNKNOWN | 74.0 | 5 | 84 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +41782483-877e-4dce-bef9-4f1f3d5757bd / -— |
| Jogador 6 | 3-4 | 109 | MOVE_BENCH | UNKNOWN | 74.0 | 5 | 82 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 110 | BUY_XP | UNKNOWN | 74.0 | 5 | 82 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 112 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 88 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 113 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 88 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 114 | PASS | UNKNOWN | 74.0 | 6 | 88 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 119 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 88 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 122 | BUY | UNKNOWN | 74.0 | 6 | 99 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b55260cd-3c6a-4cb8-99d0-b7c6471103ad / -— |
| Jogador 6 | 3-6 | 123 | SELL | UNKNOWN | 74.0 | 6 | 95 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -b55260cd-3c6a-4cb8-99d0-b7c6471103ad |
| Jogador 6 | 3-6 | 124 | BUY | UNKNOWN | 74.0 | 6 | 99 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +23366968-ed3f-43d0-9f24-bb7691bf5d45 / -— |
| Jogador 6 | 3-6 | 125 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 96 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 126 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 96 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 127 | PASS | UNKNOWN | 74.0 | 6 | 96 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 132 | PASS | UNKNOWN | 74.0 | 6 | 108 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 142 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 119 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 143 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 119 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 144 | PASS | UNKNOWN | 74.0 | 6 | 119 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 152 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 131 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 153 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 131 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 154 | PASS | UNKNOWN | 74.0 | 6 | 131 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 159 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 143 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 160 | MOVE_BENCH | UNKNOWN | 74.0 | 6 | 143 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 162 | MOVE_BENCH | UNKNOWN | 63.0 | 6 | 153 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 163 | MOVE_BENCH | UNKNOWN | 63.0 | 6 | 153 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 164 | PASS | UNKNOWN | 63.0 | 6 | 153 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 170 | MOVE_BENCH | UNKNOWN | 63.0 | 6 | 163 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 172 | MOVE_BENCH | UNKNOWN | 51.0 | 6 | 174 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 173 | MOVE_BENCH | UNKNOWN | 51.0 | 6 | 174 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 174 | PASS | UNKNOWN | 51.0 | 6 | 174 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 181 | MOVE_BENCH | UNKNOWN | 40.0 | 6 | 185 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 182 | MOVE_BENCH | UNKNOWN | 40.0 | 6 | 185 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 183 | PASS | UNKNOWN | 40.0 | 6 | 185 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 188 | SELL | UNKNOWN | 40.0 | 6 | 196 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -f29b0444-8dd6-44a6-9a04-824febf737a0 |
| Jogador 6 | 5-1 | 189 | BUY | UNKNOWN | 40.0 | 6 | 198 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +eeb774dc-b3d1-4a90-8a93-b71a9b754169 / -— |
| Jogador 6 | 5-1 | 190 | SELL | UNKNOWN | 40.0 | 6 | 195 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -eeb774dc-b3d1-4a90-8a93-b71a9b754169 |
| Jogador 6 | 5-2 | 192 | CRAFT_AND_EQUIP | UNKNOWN | 40.0 | 6 | 209 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 193 | CRAFT_AND_EQUIP | UNKNOWN | 40.0 | 6 | 209 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 194 | CRAFT_AND_EQUIP | UNKNOWN | 40.0 | 6 | 209 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 195 | CRAFT_AND_EQUIP | UNKNOWN | 40.0 | 6 | 209 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 196 | BUY_XP | UNKNOWN | 40.0 | 6 | 209 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 197 | BUY_XP | UNKNOWN | 40.0 | 6 | 205 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 199 | BUY | UNKNOWN | 40.0 | 6 | 212 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3329c812-11fa-4335-a982-f03e6ab28ee0 / -— |
| Jogador 6 | 5-3 | 200 | SELL | UNKNOWN | 40.0 | 6 | 208 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3329c812-11fa-4335-a982-f03e6ab28ee0 |
| Jogador 6 | 5-4 | 202 | BUY | UNKNOWN | 24.0 | 6 | 222 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7de5aac5-85d7-4add-b5a7-1c89be9d7e40 / -— |
| Jogador 6 | 5-4 | 203 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 219 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 204 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 219 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 205 | PASS | UNKNOWN | 24.0 | 6 | 219 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 212 | MOVE_BENCH | UNKNOWN | 24.0 | 7 | 229 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 213 | MOVE_BENCH | UNKNOWN | 24.0 | 7 | 229 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 214 | PASS | UNKNOWN | 24.0 | 7 | 229 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 217 | MOVE_BENCH | UNKNOWN | 24.0 | 7 | 229 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 219 | BUY | UNKNOWN | 24.0 | 7 | 240 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +6eff87be-d18f-4f46-a9c6-9ae977c887e0 / -— |
| Jogador 6 | 5-6 | 220 | SELL | UNKNOWN | 24.0 | 7 | 237 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -6eff87be-d18f-4f46-a9c6-9ae977c887e0 |
| Jogador 6 | 5-7 | 222 | BUY | UNKNOWN | 24.0 | 7 | 252 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b1d58916-6d8b-4071-a37d-a478395e6a1e / -— |
| Jogador 6 | 5-7 | 223 | SELL | UNKNOWN | 24.0 | 7 | 249 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -b1d58916-6d8b-4071-a37d-a478395e6a1e |
| Jogador 6 | 5-7 | 224 | BUY | UNKNOWN | 24.0 | 7 | 252 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e89905aa-6564-4e15-bc3a-c281646446bc / -— |
| Jogador 6 | 5-7 | 225 | SELL | UNKNOWN | 24.0 | 7 | 249 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -e89905aa-6564-4e15-bc3a-c281646446bc |
| Jogador 6 | 5-7 | 226 | BUY | UNKNOWN | 24.0 | 7 | 252 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4261ad99-2607-4d90-978c-9e9abffd6d95 / -— |
| Jogador 6 | 5-7 | 227 | MOVE_BENCH | UNKNOWN | 24.0 | 7 | 249 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 228 | MOVE_BENCH | UNKNOWN | 24.0 | 7 | 249 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 229 | PASS | UNKNOWN | 24.0 | 7 | 249 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 231 | EQUIP_FROM_INVENTORY | UNKNOWN | 24.0 | 7 | 260 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 232 | MOVE_BENCH | UNKNOWN | 24.0 | 7 | 260 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 233 | MOVE_BENCH | UNKNOWN | 24.0 | 7 | 260 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 234 | PASS | UNKNOWN | 24.0 | 7 | 260 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 241 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 270 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 242 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 270 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 243 | PASS | UNKNOWN | 7.0 | 7 | 270 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 252 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 281 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 253 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 281 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 254 | PASS | UNKNOWN | 7.0 | 7 | 281 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 262 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 293 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 263 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 293 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 264 | PASS | UNKNOWN | 7.0 | 7 | 293 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 272 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 304 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 273 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 304 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 274 | PASS | UNKNOWN | 7.0 | 7 | 304 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 282 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 315 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 283 | MOVE_BENCH | UNKNOWN | 7.0 | 7 | 315 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 284 | PASS | UNKNOWN | 7.0 | 7 | 315 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b21d3fc8-71ce-4669-b0ba-931c6e11cb69 / -— |
| Jogador 7 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +00a1ebb3-acfd-44df-9190-4f51a47d48c7 / -— |
| Jogador 7 | 1-2 | 12 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 14 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 16 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +42edb83f-b613-45e2-95e2-d603ddf9d104 / -— |
| Jogador 7 | 1-3 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 19 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 22 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 24 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 30 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 31 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 32 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 35 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 36 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 37 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 38 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 39 | PASS | UNKNOWN | 94.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 41 | REROLL | UNKNOWN | 89.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 42 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 43 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 44 | PASS | UNKNOWN | 89.0 | 4 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 50 | MOVE_BOARD | UNKNOWN | 84.0 | 4 | 24 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 51 | MOVE_BOARD | UNKNOWN | 84.0 | 4 | 24 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 52 | PASS | UNKNOWN | 84.0 | 4 | 24 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 55 | MOVE_BOARD | UNKNOWN | 84.0 | 4 | 32 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 56 | MOVE_BOARD | UNKNOWN | 84.0 | 4 | 32 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 57 | PASS | UNKNOWN | 84.0 | 4 | 32 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 62 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 41 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 63 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 41 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 64 | PASS | UNKNOWN | 79.0 | 5 | 41 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 71 | MOVE_BOARD | UNKNOWN | 73.0 | 5 | 52 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 72 | MOVE_BOARD | UNKNOWN | 73.0 | 5 | 52 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 73 | PASS | UNKNOWN | 73.0 | 5 | 52 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 73.0 | 5 | 64 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 82 | BUY | UNKNOWN | 73.0 | 5 | 64 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +145f7470-8c0f-4957-b8d6-97939ddaeba1 / -— |
| Jogador 7 | 3-1 | 83 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 62 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 84 | SELL | UNKNOWN | 73.0 | 5 | 62 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -00a1ebb3-acfd-44df-9190-4f51a47d48c7 |
| Jogador 7 | 3-1 | 85 | EQUIP_FROM_INVENTORY | UNKNOWN | 73.0 | 5 | 63 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 86 | EQUIP_FROM_INVENTORY | UNKNOWN | 73.0 | 5 | 63 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 87 | BUY | UNKNOWN | 73.0 | 5 | 63 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +9fe58106-e0c4-4ecc-b152-13c8c0eb564e / -— |
| Jogador 7 | 3-1 | 88 | SELL | UNKNOWN | 73.0 | 5 | 61 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -9fe58106-e0c4-4ecc-b152-13c8c0eb564e |
| Jogador 7 | 3-2 | 90 | BUY | UNKNOWN | 63.0 | 5 | 76 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +bb3be648-cee1-4b75-b472-59653324b9bd / -— |
| Jogador 7 | 3-2 | 91 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 73 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 93 | BUY | UNKNOWN | 53.0 | 5 | 86 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +bddefab1-7dd7-4954-816c-45dbd44b947b / -— |
| Jogador 7 | 3-3 | 94 | SELL | UNKNOWN | 53.0 | 5 | 83 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -bddefab1-7dd7-4954-816c-45dbd44b947b |
| Jogador 7 | 3-3 | 95 | BUY | UNKNOWN | 53.0 | 5 | 86 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +54b47885-6cb9-42e7-a9bb-049e0e2d2956 / -— |
| Jogador 7 | 3-3 | 96 | SELL | UNKNOWN | 53.0 | 5 | 83 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -54b47885-6cb9-42e7-a9bb-049e0e2d2956 |
| Jogador 7 | 3-3 | 97 | BUY | UNKNOWN | 53.0 | 5 | 86 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0450963e-c7e2-4ff5-a2f5-09e65fa63527 / -— |
| Jogador 7 | 3-3 | 98 | SELL | UNKNOWN | 53.0 | 5 | 85 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -0450963e-c7e2-4ff5-a2f5-09e65fa63527 |
| Jogador 7 | 3-3 | 99 | BUY | UNKNOWN | 53.0 | 5 | 86 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7a60e1b2-fc20-4070-b163-2f9fb6f93264 / -— |
| Jogador 7 | 3-3 | 100 | SELL | UNKNOWN | 53.0 | 5 | 85 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -7a60e1b2-fc20-4070-b163-2f9fb6f93264 |
| Jogador 7 | 3-4 | 102 | BUY | UNKNOWN | 53.0 | 5 | 97 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +9aa6122c-e49a-48a2-ba24-7adcd3b7cb56 / -— |
| Jogador 7 | 3-4 | 103 | MOVE_BENCH | UNKNOWN | 53.0 | 5 | 94 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 104 | MOVE_BENCH | UNKNOWN | 53.0 | 5 | 94 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 105 | PASS | UNKNOWN | 53.0 | 5 | 94 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 112 | MOVE_BENCH | UNKNOWN | 53.0 | 5 | 104 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 113 | MOVE_BENCH | UNKNOWN | 53.0 | 5 | 104 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 114 | PASS | UNKNOWN | 53.0 | 5 | 104 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 122 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 114 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 123 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 114 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 124 | PASS | UNKNOWN | 43.0 | 5 | 114 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 132 | SELL | UNKNOWN | 43.0 | 5 | 125 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 |
| Jogador 7 | 3-7 | 133 | BUY | UNKNOWN | 43.0 | 5 | 126 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +75d9034d-80ed-40d3-a330-44554cc2bb9e / -— |
| Jogador 7 | 3-7 | 134 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 124 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 135 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 124 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 136 | PASS | UNKNOWN | 43.0 | 5 | 124 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 142 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 134 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 143 | CRAFT_AND_EQUIP | UNKNOWN | 43.0 | 5 | 134 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 144 | CRAFT_AND_EQUIP | UNKNOWN | 43.0 | 5 | 134 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 145 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 134 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 146 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 134 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 147 | PASS | UNKNOWN | 43.0 | 5 | 134 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 152 | MOVE_BENCH | UNKNOWN | 43.0 | 6 | 146 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 153 | BUY | UNKNOWN | 43.0 | 6 | 146 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +5920dc34-fc7a-4b87-88cd-2fa9ea29f4d1 / -— |
| Jogador 7 | 4-2 | 154 | MOVE_BENCH | UNKNOWN | 43.0 | 6 | 142 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 155 | MOVE_BENCH | UNKNOWN | 43.0 | 6 | 142 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 156 | PASS | UNKNOWN | 43.0 | 6 | 142 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 159 | MOVE_BENCH | UNKNOWN | 31.0 | 6 | 152 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 160 | MOVE_BENCH | UNKNOWN | 31.0 | 6 | 152 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 162 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 163 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 163 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 163 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 164 | PASS | UNKNOWN | 19.0 | 6 | 163 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 170 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 174 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 172 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 185 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 173 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 185 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 174 | PASS | UNKNOWN | 19.0 | 6 | 185 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 181 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 195 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 182 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 195 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 183 | PASS | UNKNOWN | 7.0 | 6 | 195 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 188 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 205 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 189 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 205 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 190 | PASS | UNKNOWN | 7.0 | 6 | 205 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 192 | SELL | UNKNOWN | 7.0 | 6 | 216 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -5920dc34-fc7a-4b87-88cd-2fa9ea29f4d1 |
| Jogador 7 | 5-2 | 193 | CRAFT_AND_EQUIP | UNKNOWN | 7.0 | 6 | 220 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 194 | CRAFT_AND_EQUIP | UNKNOWN | 7.0 | 6 | 220 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 195 | BUY | UNKNOWN | 7.0 | 6 | 220 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +aee0c45d-0178-4238-987f-5ee83dae7bce / -— |
| Jogador 7 | 5-2 | 196 | SELL | UNKNOWN | 7.0 | 6 | 218 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -aee0c45d-0178-4238-987f-5ee83dae7bce |
| Jogador 7 | 5-2 | 197 | MOVE_BOARD | UNKNOWN | 7.0 | 6 | 220 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +fddba3f3-87f3-4c97-a7b2-e5d1ef789709 / -— |
| Jogador 8 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +47feb452-27a0-43f6-983f-ea1674f17ab8 / -— |
| Jogador 8 | 1-2 | 12 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 14 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 16 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +dfc76a7d-9a2b-4b35-b341-60eefe095b71 / -— |
| Jogador 8 | 1-3 | 17 | SELL | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -dfc76a7d-9a2b-4b35-b341-60eefe095b71 |
| Jogador 8 | 1-3 | 18 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +a8449841-8124-415a-bb0f-eac35a0bd605 / -— |
| Jogador 8 | 1-3 | 19 | SELL | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -a8449841-8124-415a-bb0f-eac35a0bd605 |
| Jogador 8 | 1-3 | 20 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 22 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +65a4f434-f421-47ab-ae23-86ad8971518d / -— |
| Jogador 8 | 1-4 | 23 | SELL | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -65a4f434-f421-47ab-ae23-86ad8971518d |
| Jogador 8 | 1-4 | 24 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +230d2dc1-4fa9-45ab-91f3-4db50a151f6e / -— |
| Jogador 8 | 1-4 | 25 | SELL | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -230d2dc1-4fa9-45ab-91f3-4db50a151f6e |
| Jogador 8 | 1-4 | 26 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +64f24363-3325-4538-972e-a6d8260b3787 / -— |
| Jogador 8 | 1-4 | 27 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 28 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 30 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 31 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 32 | PASS | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 35 | BUY | UNKNOWN | 100.0 | 4 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +4b4cc4ba-04a0-4e04-88f2-e6913a342285 / -— |
| Jogador 8 | 2-2 | 36 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 11 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 38 | PASS | UNKNOWN | 100.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 41 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 19 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 42 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 43 | PASS | UNKNOWN | 100.0 | 4 | 19 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 50 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 25 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 51 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 25 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 52 | PASS | UNKNOWN | 95.0 | 4 | 25 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 55 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 32 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 56 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 32 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 57 | PASS | UNKNOWN | 95.0 | 4 | 32 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 62 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 41 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 63 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 41 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 64 | PASS | UNKNOWN | 90.0 | 5 | 41 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 69 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 41 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 71 | BUY | UNKNOWN | 84.0 | 5 | 51 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +4312fba1-1471-4fb3-af6f-257248fa1437 / -— |
| Jogador 8 | 2-7 | 72 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 48 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 73 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 48 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 74 | PASS | UNKNOWN | 84.0 | 5 | 48 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 81 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 58 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 82 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 58 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 83 | PASS | UNKNOWN | 84.0 | 5 | 58 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 90 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 69 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 91 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 69 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 93 | MOVE_BENCH | UNKNOWN | 74.0 | 5 | 79 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 94 | MOVE_BENCH | UNKNOWN | 74.0 | 5 | 79 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 95 | PASS | UNKNOWN | 74.0 | 5 | 79 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 102 | MOVE_BENCH | UNKNOWN | 64.0 | 5 | 90 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 103 | MOVE_BENCH | UNKNOWN | 64.0 | 5 | 90 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 104 | PASS | UNKNOWN | 64.0 | 5 | 90 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 112 | MOVE_BENCH | UNKNOWN | 64.0 | 5 | 101 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 113 | MOVE_BENCH | UNKNOWN | 64.0 | 5 | 101 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 114 | PASS | UNKNOWN | 64.0 | 5 | 101 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 122 | MOVE_BENCH | UNKNOWN | 54.0 | 5 | 112 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 123 | MOVE_BENCH | UNKNOWN | 54.0 | 5 | 112 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 124 | PASS | UNKNOWN | 54.0 | 5 | 112 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 132 | MOVE_BENCH | UNKNOWN | 44.0 | 5 | 123 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 133 | MOVE_BENCH | UNKNOWN | 44.0 | 5 | 123 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 134 | PASS | UNKNOWN | 44.0 | 5 | 123 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 142 | MOVE_BENCH | UNKNOWN | 44.0 | 5 | 134 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 143 | MOVE_BENCH | UNKNOWN | 44.0 | 5 | 134 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 144 | PASS | UNKNOWN | 44.0 | 5 | 134 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 152 | MOVE_BENCH | UNKNOWN | 44.0 | 6 | 145 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 153 | BUY | UNKNOWN | 44.0 | 6 | 145 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +6538f28f-845f-4f45-92bf-120931553bec / -— |
| Jogador 8 | 4-2 | 154 | SELL | UNKNOWN | 44.0 | 6 | 141 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -6538f28f-845f-4f45-92bf-120931553bec |
| Jogador 8 | 4-2 | 155 | BUY | UNKNOWN | 44.0 | 6 | 145 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +caf1c554-2223-4090-9f96-b551e5c579ce / -— |
| Jogador 8 | 4-2 | 156 | SELL | UNKNOWN | 44.0 | 6 | 142 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -caf1c554-2223-4090-9f96-b551e5c579ce |
| Jogador 8 | 4-2 | 157 | BUY_XP | UNKNOWN | 44.0 | 6 | 145 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 159 | CRAFT_AND_EQUIP | UNKNOWN | 32.0 | 6 | 151 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 160 | CRAFT_AND_EQUIP | UNKNOWN | 32.0 | 6 | 151 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 162 | BUY | UNKNOWN | 32.0 | 6 | 162 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +ddae48a6-5360-4660-9fa1-143ac35635ee / -— |
| Jogador 8 | 4-4 | 163 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 159 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 164 | SELL | UNKNOWN | 32.0 | 6 | 159 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -fddba3f3-87f3-4c97-a7b2-e5d1ef789709 |
| Jogador 8 | 4-4 | 165 | BUY | UNKNOWN | 32.0 | 6 | 160 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +42cf45df-f7dd-418d-a241-d89e69523352 / -— |
| Jogador 8 | 4-4 | 166 | SELL | UNKNOWN | 32.0 | 6 | 158 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -42cf45df-f7dd-418d-a241-d89e69523352 |
| Jogador 8 | 4-4 | 167 | BUY | UNKNOWN | 32.0 | 6 | 160 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +5477420d-3b98-4863-b2e7-f414d3fa1f01 / -— |
| Jogador 8 | 4-4 | 168 | SELL | UNKNOWN | 32.0 | 6 | 159 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -5477420d-3b98-4863-b2e7-f414d3fa1f01 |
| Jogador 8 | 4-5 | 170 | BUY_XP | UNKNOWN | 32.0 | 6 | 170 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 172 | BUY | UNKNOWN | 32.0 | 6 | 176 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +27146a6e-fcf0-46e2-b3fc-5e7b659a5d47 / -— |
| Jogador 8 | 4-6 | 173 | SELL | UNKNOWN | 32.0 | 6 | 173 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -27146a6e-fcf0-46e2-b3fc-5e7b659a5d47 |
| Jogador 8 | 4-6 | 174 | BUY | UNKNOWN | 32.0 | 6 | 176 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +18e21ac6-f873-4310-95c8-bd8e62612479 / -— |
| Jogador 8 | 4-6 | 175 | SELL | UNKNOWN | 32.0 | 6 | 174 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -18e21ac6-f873-4310-95c8-bd8e62612479 |
| Jogador 8 | 4-6 | 176 | BUY | UNKNOWN | 32.0 | 6 | 176 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +8b75555c-d84d-4b8a-8d6c-012585a05b99 / -— |
| Jogador 8 | 4-6 | 177 | SELL | UNKNOWN | 32.0 | 6 | 175 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8b75555c-d84d-4b8a-8d6c-012585a05b99 |
| Jogador 8 | 4-6 | 178 | BUY | UNKNOWN | 32.0 | 6 | 176 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +590d07db-5e90-4705-a7ae-96f84fd06382 / -— |
| Jogador 8 | 4-6 | 179 | SELL | UNKNOWN | 32.0 | 6 | 175 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -590d07db-5e90-4705-a7ae-96f84fd06382 |
| Jogador 8 | 4-7 | 181 | MOVE_BOARD | UNKNOWN | 32.0 | 6 | 188 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 182 | MOVE_BOARD | UNKNOWN | 32.0 | 6 | 188 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 183 | PASS | UNKNOWN | 32.0 | 6 | 188 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 188 | BUY | UNKNOWN | 32.0 | 6 | 199 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +9af900db-c181-448a-9736-30f08f062a00 / -— |
| Jogador 8 | 5-1 | 189 | SELL | UNKNOWN | 32.0 | 6 | 195 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -9af900db-c181-448a-9736-30f08f062a00 |
| Jogador 8 | 5-1 | 190 | BUY | UNKNOWN | 32.0 | 6 | 199 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +89ef75a2-6ac2-4c6c-b2b8-492aec985a01 / -— |
| Jogador 8 | 5-2 | 192 | SELL | UNKNOWN | 18.0 | 6 | 206 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -89ef75a2-6ac2-4c6c-b2b8-492aec985a01 |
| Jogador 8 | 5-2 | 193 | BUY_XP | UNKNOWN | 18.0 | 6 | 209 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 194 | BUY_XP | UNKNOWN | 18.0 | 6 | 205 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 195 | BUY_XP | UNKNOWN | 18.0 | 6 | 201 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 196 | BUY_XP | UNKNOWN | 18.0 | 6 | 197 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 197 | BUY_XP | UNKNOWN | 18.0 | 7 | 193 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 199 | BUY | UNKNOWN | 3.0 | 7 | 200 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +95c9269d-881e-4c24-878b-d65e78fc7230 / -— |
| Jogador 8 | 5-3 | 200 | SELL | UNKNOWN | 3.0 | 7 | 197 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -95c9269d-881e-4c24-878b-d65e78fc7230 |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 124 | 22 | 8 | 1 | 0 | 0 | 0 | 0 | 326 | 28.0 |
- Jogador 1 — gasto por ação: BUY: 22g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 1 — gasto por estágio: stage 1: 6g, stage 2: 7g, stage 3: 0g, stage 4: 6g, stage 5: 3g, stage 6: 0g
| Jogador 2 | 132 | 58 | 44 | 1 | 0 | 0 | 0 | 0 | 291 | 24.0 |
- Jogador 2 — gasto por ação: BUY: 58g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 2 — gasto por estágio: stage 1: 7g, stage 2: 8g, stage 3: 0g, stage 4: 6g, stage 5: 31g, stage 6: 6g
| Jogador 3 | 97 | 30 | 6 | 2 | 0 | 0 | 5 | 0 | 214 | 24.0 |
- Jogador 3 — gasto por ação: BUY: 20g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, REROLL: 10g, SELL: 0g
- Jogador 3 — gasto por estágio: stage 1: 9g, stage 2: 8g, stage 3: 0g, stage 4: 7g, stage 5: 6g
| Jogador 4 | 165 | 183 | 46 | 1 | 29 | 1 | 0 | 0 | 229 | 36.0 |
- Jogador 4 — gasto por ação: BUY: 63g, BUY_XP: 120g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 7g, stage 2: 3g, stage 3: 6g, stage 4: 24g, stage 5: 33g, stage 6: 110g
| Jogador 5 | 76 | 20 | 11 | 1 | 0 | 0 | 0 | 0 | 159 | 20.0 |
- Jogador 5 — gasto por ação: BUY: 20g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 5 — gasto por estágio: stage 1: 9g, stage 2: 11g, stage 3: 0g, stage 4: 0g
| Jogador 6 | 147 | 82 | 47 | 2 | 4 | 0 | 1 | 0 | 315 | 30.0 |
- Jogador 6 — gasto por ação: BUY: 64g, BUY_XP: 16g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, REROLL: 2g, SELL: 0g
- Jogador 6 — gasto por estágio: stage 1: 10g, stage 2: 25g, stage 3: 17g, stage 4: 0g, stage 5: 30g, stage 6: 0g
| Jogador 7 | 105 | 32 | 18 | 0 | 0 | 0 | 1 | 0 | 220 | 26.0 |
- Jogador 7 — gasto por ação: BUY: 30g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, REROLL: 2g, SELL: 0g
- Jogador 7 — gasto por estágio: stage 1: 4g, stage 2: 2g, stage 3: 20g, stage 4: 4g, stage 5: 2g
| Jogador 8 | 106 | 71 | 32 | 1 | 6 | 1 | 0 | 0 | 200 | 24.0 |
- Jogador 8 — gasto por ação: BUY: 43g, BUY_XP: 28g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 8 — gasto por estágio: stage 1: 7g, stage 2: 6g, stage 3: 0g, stage 4: 28g, stage 5: 30g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 0 | 11 |
- Jogador 1 · 4-6 · step 177: PASS com 182g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 1 · 4-7 · step 183: PASS com 193g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 1 · 5-2 · step 196: PASS com 218g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 1 · 5-4 · step 204: PASS com 239g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 1 · 5-5 · step 214: PASS com 250g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 1 · 5-7 · step 224: PASS com 273g, HP 21, nível 6/8 (UNKNOWN).
- Jogador 1 · 6-1 · step 233: PASS com 283g, HP 21, nível 6/8 (UNKNOWN).
- Jogador 1 · 6-2 · step 243: PASS com 294g, HP 21, nível 6/8 (UNKNOWN).
- Jogador 1 · 6-3 · step 254: PASS com 306g, HP 21, nível 6/8 (UNKNOWN).
- Jogador 1 · 6-4 · step 264: PASS com 316g, HP 3, nível 6/8 (UNKNOWN).
- Jogador 1 · 6-5 · step 275: PASS com 326g, HP 3, nível 6/8 (UNKNOWN).
| Jogador 2 | 0 | 2 |
- Jogador 2 · 6-1 · step 238: PASS com 281g, HP 33, nível 6/8 (UNKNOWN).
- Jogador 2 · 6-2 · step 243: PASS com 291g, HP 16, nível 6/8 (UNKNOWN).
| Jogador 3 | 0 | 9 |
- Jogador 3 · 4-4 · step 164: REROLL com 166g, HP 39, nível 6/8 (UNKNOWN).
- Jogador 3 · 4-4 · step 165: REROLL com 164g, HP 39, nível 6/8 (UNKNOWN).
- Jogador 3 · 4-6 · step 174: PASS com 179g, HP 27, nível 6/8 (UNKNOWN).
- Jogador 3 · 4-7 · step 183: PASS com 190g, HP 27, nível 6/8 (UNKNOWN).
- Jogador 3 · 5-1 · step 190: PASS com 200g, HP 27, nível 6/8 (UNKNOWN).
- Jogador 3 · 5-2 · step 192: REROLL com 210g, HP 12, nível 6/8 (UNKNOWN).
- Jogador 3 · 5-2 · step 193: REROLL com 208g, HP 12, nível 6/8 (UNKNOWN).
- Jogador 3 · 5-2 · step 194: REROLL com 206g, HP 12, nível 6/8 (UNKNOWN).
- Jogador 3 · 5-2 · step 197: PASS com 204g, HP 12, nível 6/8 (UNKNOWN).
| Jogador 4 | 30 | 2 |
- Jogador 4 · 6-1 · step 234: PASS com 274g, HP 31, nível 7/8 (UNKNOWN).
- Jogador 4 · 6-2 · step 243: PASS com 285g, HP 31, nível 7/8 (UNKNOWN).
| Jogador 5 | 0 | 4 |
- Jogador 5 · 3-6 · step 124: PASS com 109g, HP 34, nível 5/8 (UNKNOWN).
- Jogador 5 · 3-7 · step 134: PASS com 121g, HP 24, nível 5/8 (UNKNOWN).
- Jogador 5 · 4-1 · step 144: PASS com 133g, HP 24, nível 5/8 (UNKNOWN).
- Jogador 5 · 4-2 · step 154: PASS com 146g, HP 13, nível 6/8 (UNKNOWN).
| Jogador 6 | 4 | 10 |
- Jogador 6 · 4-7 · step 183: PASS com 185g, HP 40, nível 6/8 (UNKNOWN).
- Jogador 6 · 5-4 · step 205: PASS com 219g, HP 24, nível 6/8 (UNKNOWN).
- Jogador 6 · 5-5 · step 214: PASS com 229g, HP 24, nível 7/8 (UNKNOWN).
- Jogador 6 · 5-7 · step 229: PASS com 249g, HP 24, nível 7/8 (UNKNOWN).
- Jogador 6 · 6-1 · step 234: PASS com 260g, HP 24, nível 7/8 (UNKNOWN).
- Jogador 6 · 6-2 · step 243: PASS com 270g, HP 7, nível 7/8 (UNKNOWN).
- Jogador 6 · 6-3 · step 254: PASS com 281g, HP 7, nível 7/8 (UNKNOWN).
- Jogador 6 · 6-4 · step 264: PASS com 293g, HP 7, nível 7/8 (UNKNOWN).
- Jogador 6 · 6-5 · step 274: PASS com 304g, HP 7, nível 7/8 (UNKNOWN).
- Jogador 6 · 6-6 · step 284: PASS com 315g, HP 7, nível 7/8 (UNKNOWN).
| Jogador 7 | 0 | 4 |
- Jogador 7 · 4-4 · step 164: PASS com 163g, HP 19, nível 6/8 (UNKNOWN).
- Jogador 7 · 4-6 · step 174: PASS com 185g, HP 19, nível 6/8 (UNKNOWN).
- Jogador 7 · 4-7 · step 183: PASS com 195g, HP 7, nível 6/8 (UNKNOWN).
- Jogador 7 · 5-1 · step 190: PASS com 205g, HP 7, nível 6/8 (UNKNOWN).
| Jogador 8 | 7 | 1 |
- Jogador 8 · 4-7 · step 183: PASS com 188g, HP 32, nível 6/8 (UNKNOWN).

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 124 | 39 | 39 | 46 | 0.0040 | 0.0752 | 0.0013 | 0.3126 | 0.0027 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0157 (11 ações), CRAFT_AND_EQUIP: Δ 0.0136 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.0117 (66 ações), MOVE_BOARD: Δ -0.0631 (6 ações), PASS: Δ 0.0000 (28 ações), SELL: Δ 0.0360 (5 ações)
| Jogador 2 | 132 | 35 | 34 | 63 | 0.0029 | 0.1779 | 0.0005 | 0.2852 | 0.0024 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ -0.0178 (26 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0111 (53 ações), MOVE_BOARD: Δ -0.1006 (1 ações), PASS: Δ 0.0000 (23 ações), SELL: Δ 0.0180 (20 ações)
| Jogador 3 | 97 | 33 | 23 | 41 | 0.0067 | 0.1593 | 0.0015 | 0.4243 | 0.0052 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0107 (10 ações), CRAFT_AND_EQUIP: Δ 0.0030 (5 ações), MOVE_BENCH: Δ 0.0116 (50 ações), MOVE_BOARD: Δ 0.0208 (2 ações), PASS: Δ 0.0000 (21 ações), REROLL: Δ 0.0000 (5 ações), SELL: Δ 0.0300 (4 ações)
| Jogador 4 | 165 | 36 | 35 | 94 | 0.0057 | 0.1978 | 0.0021 | 0.3872 | 0.0036 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0171 (25 ações), BUY_XP: Δ -0.0006 (30 ações), CRAFT_AND_EQUIP: Δ 0.0122 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (6 ações), MOVE_BENCH: Δ 0.0171 (53 ações), MOVE_BOARD: Δ 0.0074 (4 ações), PASS: Δ 0.0000 (21 ações), SELL: Δ 0.0189 (19 ações)
| Jogador 5 | 76 | 24 | 20 | 32 | 0.0065 | 0.1162 | 0.0019 | 0.4220 | 0.0045 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0209 (11 ações), CRAFT_AND_EQUIP: Δ 0.0120 (3 ações), MOVE_BENCH: Δ 0.0362 (8 ações), MOVE_BOARD: Δ 0.0069 (31 ações), PASS: Δ 0.0000 (16 ações), SELL: Δ 0.0257 (7 ações)
| Jogador 6 | 147 | 40 | 34 | 73 | 0.0046 | -0.0496 | 0.0016 | 0.4719 | 0.0030 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0247 (28 ações), BUY_XP: Δ 0.0000 (4 ações), CRAFT_AND_EQUIP: Δ 0.0192 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0060 (1 ações), MOVE_BENCH: Δ 0.0150 (58 ações), MOVE_BOARD: Δ -0.0235 (2 ações), PASS: Δ 0.0000 (25 ações), REROLL: Δ 0.0000 (1 ações), SELL: Δ 0.0195 (21 ações)
| Jogador 7 | 105 | 31 | 28 | 46 | 0.0060 | 0.2304 | 0.0018 | 0.3860 | 0.0042 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0208 (14 ações), CRAFT_AND_EQUIP: Δ 0.0064 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0165 (36 ações), MOVE_BOARD: Δ -0.0011 (15 ações), PASS: Δ 0.0000 (21 ações), REROLL: Δ 0.0000 (1 ações), SELL: Δ 0.0333 (9 ações)
| Jogador 8 | 106 | 26 | 27 | 53 | 0.0043 | 0.2028 | 0.0020 | 0.2654 | 0.0023 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0249 (21 ações), BUY_XP: Δ -0.0026 (7 ações), CRAFT_AND_EQUIP: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0165 (39 ações), MOVE_BOARD: Δ -0.0235 (3 ações), PASS: Δ 0.0000 (18 ações), SELL: Δ 0.0263 (16 ações)
- Jogador 1 — rounds avaliados: 37; correlação estrutural/combate: -0.088; posicional/combate: 0.198.
- Jogador 1 — combate positive: score estrutural prévio 0.096
  score posicional prévio 0.333
- Jogador 1 — combate negative: score estrutural prévio 0.145
  score posicional prévio 0.291
- Jogador 2 — rounds avaliados: 34; correlação estrutural/combate: 0.284; posicional/combate: 0.046.
- Jogador 2 — combate positive: score estrutural prévio 0.233
  score posicional prévio 0.291
- Jogador 2 — combate negative: score estrutural prévio 0.184
  score posicional prévio 0.288
- Jogador 3 — rounds avaliados: 28; correlação estrutural/combate: 0.067; posicional/combate: 0.130.
- Jogador 3 — combate positive: score estrutural prévio 0.189
  score posicional prévio 0.435
- Jogador 3 — combate negative: score estrutural prévio 0.168
  score posicional prévio 0.412
- Jogador 4 — rounds avaliados: 37; correlação estrutural/combate: 0.457; posicional/combate: -0.022.
- Jogador 4 — combate positive: score estrutural prévio 0.272
  score posicional prévio 0.389
- Jogador 4 — combate negative: score estrutural prévio 0.151
  score posicional prévio 0.388
- Jogador 5 — rounds avaliados: 21; correlação estrutural/combate: 0.084; posicional/combate: -0.333.
- Jogador 5 — combate positive: score estrutural prévio 0.162
  score posicional prévio 0.286
- Jogador 5 — combate negative: score estrutural prévio 0.109
  score posicional prévio 0.426
- Jogador 6 — rounds avaliados: 37; correlação estrutural/combate: -0.103; posicional/combate: -0.184.
- Jogador 6 — combate positive: score estrutural prévio -0.052
  score posicional prévio 0.474
- Jogador 6 — combate negative: score estrutural prévio 0.000
  score posicional prévio 0.513
- Jogador 7 — rounds avaliados: 27; correlação estrutural/combate: -0.188; posicional/combate: 0.124.
- Jogador 7 — combate positive: score estrutural prévio 0.215
  score posicional prévio 0.421
- Jogador 7 — combate negative: score estrutural prévio 0.254
  score posicional prévio 0.390
- Jogador 8 — rounds avaliados: 28; correlação estrutural/combate: -0.267; posicional/combate: -0.056.
- Jogador 8 — combate positive: score estrutural prévio 0.225
  score posicional prévio 0.270
- Jogador 8 — combate negative: score estrutural prévio 0.265
  score posicional prévio 0.277

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 160 | OK (160) | 5 | 3 | 0 | 0 | 8 | 1 |
- Jogador 1 — IDs equipados observados: TFT_Item_Crownguard, TFT_Item_IonicSpark, TFT_Item_MadredsBloodrazor, TFT_Item_PowerGauntlet, TFT_Item_Redemption, TFT_Item_TitansResolve; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 165 | OK (165) | 6 | 2 | 0 | 0 | 8 | 1 |
- Jogador 2 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_BrambleVest, TFT_Item_Crownguard, TFT_Item_GargoyleStoneplate, TFT_Item_IonicSpark, TFT_Item_PowerGauntlet, TFT_Item_RapidFireCannon, TFT_Item_UnstableConcoction; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 3 | 124 | OK (124) | 4 | 1 | 0 | 4 | 5 | 0 |
- Jogador 3 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_BlueBuff, TFT_Item_Leviathan, TFT_Item_NightHarvester, TFT_Item_Redemption; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 5 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 202 | OK (202) | 8 | 0 | 0 | 0 | 8 | 3 |
- Jogador 4 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_Quicksilver, TFT_Item_Redemption, TFT_Item_RunaansHurricane, TFT_Item_SpearOfShojin, TFT_Item_ThiefsGloves, TFT_Item_WarmogsArmor; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 96 | OK (96) | 3 | 0 | 0 | 5 | 3 | 0 |
- Jogador 5 — IDs equipados observados: TFT_Item_InfinityEdge, TFT_Item_IonicSpark, TFT_Item_Leviathan; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves.
| Jogador 6 | 184 | OK (184) | 7 | 1 | 0 | 0 | 8 | 1 |
- Jogador 6 — IDs equipados observados: DA_18_EmblemSpellweaver, TFT_Item_ArchangelsStaff, TFT_Item_Deathblade, TFT_Item_IonicSpark, TFT_Item_RedBuff, TFT_Item_SteraksGage, TFT_Item_UnstableConcoction; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 7 | 131 | OK (131) | 7 | 0 | 0 | 0 | 7 | 2 |
- Jogador 7 — IDs equipados observados: TFT_Item_FrozenHeart, TFT_Item_Quicksilver, TFT_Item_RabadonsDeathcap, TFT_Item_RedBuff, TFT_Item_RunaansHurricane, TFT_Item_TitansResolve, TFT_Item_WarmogsArmor; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 133 | OK (133) | 2 | 0 | 0 | 10 | 2 | 0 |
- Jogador 8 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_HextechGunblade; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 2 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.084 | 0.000 |
| Jogador 1 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.111 | 0.000 |
| Jogador 1 | 1-3 | 6 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 6 | 4 | 3 → 3 | 0.011 | 0.000 |
| Jogador 1 | 1-4 | 8 | 4.000 | -2.000 | 0 → 0 | 0 → 0 | 4% → 11% | 6 → 9 | 2 | 3 → 4 | 0.072 | 0.000 |
| Jogador 1 | 2-1 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 9 → 13 | 2 | 4 → 4 | -0.009 | 0.517 |
| Jogador 1 | 2-2 | 5 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 18 | 3 | 4 → 4 | -0.013 | 0.502 |
| Jogador 1 | 2-3 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 18 → 24 | 0 | 4 → 4 | 0.019 | -0.593 |
| Jogador 1 | 2-4 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 31 | 0 | 4 → 4 | -0.019 | 0.000 |
| Jogador 1 | 2-5 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 31 → 40 | 0 | 4 → 5 | 0.030 | -0.607 |
| Jogador 1 | 2-6 | 5 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 18% | 40 → 50 | 0 | 5 → 5 | -0.018 | -0.486 |
| Jogador 1 | 2-7 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 50 → 58 | 2 | 5 → 5 | -0.072 | 0.000 |
| Jogador 1 | 3-1 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 58 → 69 | 0 | 5 → 5 | -0.000 | 0.703 |
| Jogador 1 | 3-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 69 → 81 | 0 | 5 → 5 | -0.040 | 0.905 |
| Jogador 1 | 3-3 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 81 → 93 | 0 | 5 → 5 | 0.097 | 0.690 |
| Jogador 1 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 93 → 104 | 0 | 5 → 5 | -0.039 | 0.000 |
| Jogador 1 | 3-5 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 104 → 114 | 0 | 5 → 5 | 0.077 | -0.671 |
| Jogador 1 | 3-6 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 114 → 125 | 0 | 5 → 5 | -0.032 | 0.690 |
| Jogador 1 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 125 → 135 | 0 | 5 → 5 | -0.082 | 0.000 |
| Jogador 1 | 4-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 135 → 145 | 0 | 5 → 6 | 0.050 | -0.691 |
| Jogador 1 | 4-2 | 7 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 145 → 153 | 3 | 6 → 6 | -0.001 | 0.433 |
| Jogador 1 | 4-3 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 153 → 163 | 0 | 6 → 6 | 0.043 | -0.950 |
| Jogador 1 | 4-4 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 163 → 173 | 0 | 6 → 6 | -0.063 | 0.000 |
| Jogador 1 | 4-5 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 173 → 184 | 0 | 6 → 6 | 0.067 | -1.338 |
| Jogador 1 | 4-6 | 7 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 184 → 193 | 3 | 6 → 6 | 0.021 | 0.412 |
| Jogador 1 | 4-7 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 193 → 203 | 0 | 6 → 6 | 0.005 | 0.000 |
| Jogador 1 | 5-1 | 4 | -4.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 203 → 218 | 0 | 6 → 6 | 0.038 | 0.755 |
| Jogador 1 | 5-2 | 6 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 218 → 230 | 0 | 6 → 6 | 0.005 | 0.495 |
| Jogador 1 | 5-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 230 → 239 | 3 | 6 → 6 | -0.003 | 1.012 |
| Jogador 1 | 5-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 239 → 250 | 0 | 6 → 6 | 0.003 | 0.000 |
| Jogador 1 | 5-5 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 250 → 263 | 0 | 6 → 6 | 0.009 | 0.743 |
| Jogador 1 | 5-6 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 263 → 273 | 0 | 6 → 6 | -0.080 | -0.950 |
| Jogador 1 | 5-7 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 273 → 283 | 0 | 6 → 6 | 0.027 | 0.000 |
| Jogador 1 | 6-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 283 → 294 | 0 | 6 → 6 | 0.066 | 0.759 |
| Jogador 1 | 6-2 | 4 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 294 → 306 | 0 | 6 → 6 | -0.091 | 0.759 |
| Jogador 1 | 6-3 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 306 → 316 | 0 | 6 → 6 | 0.024 | -0.700 |
| Jogador 1 | 6-4 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 316 → 326 | 0 | 6 → 6 | 0.055 | 0.000 |
| Jogador 1 | 6-5 | 5 | -24.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 0% | 326 → 326 | 0 | 6 → 6 | -0.146 | -0.550 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 11; mudanças de composição: 0; posicionamento melhorou em 42 ações e piorou em 42.
- Jogador 1 — estado final: ouro 326, nível 6, vida 3.0, colocação 3.
| Jogador 2 | 1-1 | 8 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 2 | 2 → 3 | 0.042 | 0.000 |
| Jogador 2 | 1-2 | 7 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.021 | 0.000 |
| Jogador 2 | 1-3 | 6 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 4 | 3 | 3 → 3 | -0.004 | 0.000 |
| Jogador 2 | 1-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 8 | 0 | 3 → 4 | 0.008 | 0.000 |
| Jogador 2 | 2-1 | 5 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 11 | 3 | 4 → 4 | -0.008 | 0.537 |
| Jogador 2 | 2-2 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 11 → 14 | 2 | 4 → 4 | 0.002 | -0.474 |
| Jogador 2 | 2-3 | 4 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 14 → 21 | 0 | 4 → 4 | 0.007 | 0.628 |
| Jogador 2 | 2-4 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 21 → 28 | 0 | 4 → 4 | 0.013 | 0.000 |
| Jogador 2 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 28 → 37 | 0 | 4 → 5 | -0.023 | 0.616 |
| Jogador 2 | 2-6 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 18% | 37 → 47 | 0 | 5 → 5 | 0.054 | 0.634 |
| Jogador 2 | 2-7 | 5 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 47 → 54 | 3 | 5 → 5 | 0.001 | 0.000 |
| Jogador 2 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 54 → 66 | 0 | 5 → 5 | -0.027 | 0.725 |
| Jogador 2 | 3-2 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 66 → 79 | 0 | 5 → 5 | 0.033 | 0.921 |
| Jogador 2 | 3-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 79 → 89 | 0 | 5 → 5 | 0.000 | -0.646 |
| Jogador 2 | 3-4 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 89 → 99 | 0 | 5 → 5 | -0.025 | 0.000 |
| Jogador 2 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 99 → 110 | 0 | 5 → 5 | 0.027 | 0.703 |
| Jogador 2 | 3-6 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 110 → 120 | 0 | 5 → 5 | -0.053 | -0.646 |
| Jogador 2 | 3-7 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 120 → 130 | 0 | 5 → 5 | 0.028 | 0.000 |
| Jogador 2 | 4-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 130 → 141 | 0 | 5 → 6 | -0.002 | 0.733 |
| Jogador 2 | 4-2 | 5 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 21% | 141 → 153 | 0 | 6 → 6 | -0.006 | 0.560 |
| Jogador 2 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 153 → 165 | 0 | 6 → 6 | 0.000 | 0.933 |
| Jogador 2 | 4-4 | 7 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 165 → 174 | 4 | 6 → 6 | -0.006 | 0.000 |
| Jogador 2 | 4-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 174 → 186 | 0 | 6 → 6 | 0.000 | 1.425 |
| Jogador 2 | 4-6 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 186 → 196 | 0 | 6 → 6 | 0.014 | -0.656 |
| Jogador 2 | 4-7 | 7 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 196 → 206 | 2 | 6 → 6 | -0.003 | 0.000 |
| Jogador 2 | 5-1 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 206 → 217 | 0 | 6 → 6 | -0.008 | -0.712 |
| Jogador 2 | 5-2 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 217 → 228 | 0 | 6 → 6 | 0.002 | 0.764 |
| Jogador 2 | 5-3 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 228 → 240 | 0 | 6 → 6 | 0.013 | 0.985 |
| Jogador 2 | 5-4 | 10 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 240 → 252 | 9 | 6 → 6 | -0.018 | 0.000 |
| Jogador 2 | 5-5 | 7 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 252 → 261 | 8 | 6 → 6 | 0.026 | -0.393 |
| Jogador 2 | 5-6 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 261 → 271 | 3 | 6 → 6 | -0.020 | 0.968 |
| Jogador 2 | 5-7 | 9 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 271 → 282 | 11 | 6 → 6 | -0.006 | 0.000 |
| Jogador 2 | 6-1 | 9 | 4.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 282 → 291 | 6 | 6 → 6 | 0.002 | -0.317 |
| Jogador 2 | 6-2 | 4 | -28.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 0% | 291 → 291 | 0 | 6 → 6 | -0.104 | -0.712 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 26; mudanças de composição: 0; posicionamento melhorou em 36 ações e piorou em 38.
- Jogador 2 — estado final: ouro 291, nível 6, vida 16.0, colocação 4.
| Jogador 3 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 3 | 1-2 | 7 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.002 | 0.000 |
| Jogador 3 | 1-3 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 3 | 2 | 3 → 3 | 0.036 | 0.000 |
| Jogador 3 | 1-4 | 8 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 7 | 5 | 3 → 4 | -0.006 | 0.000 |
| Jogador 3 | 2-1 | 5 | 4.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 12 | 2 | 4 → 4 | 0.022 | 0.502 |
| Jogador 3 | 2-2 | 5 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 17 | 3 | 4 → 4 | 0.021 | 0.502 |
| Jogador 3 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 25 | 0 | 4 → 4 | 0.000 | 0.659 |
| Jogador 3 | 2-4 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 25 → 33 | 0 | 4 → 4 | -0.007 | 0.000 |
| Jogador 3 | 2-5 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 33 → 43 | 0 | 4 → 5 | 0.010 | 0.616 |
| Jogador 3 | 2-6 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 18% | 43 → 52 | 0 | 5 → 5 | -0.023 | -0.595 |
| Jogador 3 | 2-7 | 5 | 4.000 | 2.000 | 0 → 0 | 0 → 1 | 18% → 18% | 52 → 58 | 3 | 5 → 5 | -0.020 | 0.000 |
| Jogador 3 | 3-1 | 4 | -4.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 58 → 69 | 0 | 5 → 5 | 0.026 | -0.671 |
| Jogador 3 | 3-2 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 69 → 80 | 0 | 5 → 5 | -0.016 | -0.846 |
| Jogador 3 | 3-3 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 80 → 91 | 0 | 5 → 5 | -0.041 | 0.713 |
| Jogador 3 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 91 → 101 | 0 | 5 → 5 | 0.003 | 0.000 |
| Jogador 3 | 3-5 | 4 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 101 → 113 | 0 | 5 → 5 | -0.002 | 0.690 |
| Jogador 3 | 3-6 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 113 → 123 | 0 | 5 → 5 | -0.014 | -0.691 |
| Jogador 3 | 3-7 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 123 → 133 | 0 | 5 → 5 | 0.012 | 0.000 |
| Jogador 3 | 4-1 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 133 → 144 | 0 | 5 → 6 | -0.016 | -0.691 |
| Jogador 3 | 4-2 | 4 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 21% | 144 → 155 | 0 | 6 → 6 | 0.024 | -0.679 |
| Jogador 3 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 155 → 166 | 0 | 6 → 6 | 0.005 | 0.978 |
| Jogador 3 | 4-4 | 8 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 166 → 169 | 7 | 6 → 6 | 0.008 | 0.000 |
| Jogador 3 | 4-5 | 2 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 169 → 179 | 0 | 6 → 6 | 0.001 | -1.357 |
| Jogador 3 | 4-6 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 179 → 190 | 0 | 6 → 6 | 0.003 | 0.700 |
| Jogador 3 | 4-7 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 190 → 200 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 5-1 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 200 → 210 | 0 | 6 → 6 | 0.009 | -0.700 |
| Jogador 3 | 5-2 | 7 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 210 → 214 | 6 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 5-3 | 3 | -28.000 | -2.000 | 0 → 0 | 1 → 0 | 21% → 0% | 214 → 214 | 0 | 6 → 6 | -0.212 | -0.933 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 9, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 35 ações e piorou em 25.
- Jogador 3 — estado final: ouro 214, nível 6, vida 12.0, colocação 6.
| Jogador 4 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 4 | 1-2 | 7 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 3 | 3 → 3 | 0.022 | 0.000 |
| Jogador 4 | 1-3 | 6 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 4 | 3 → 3 | 0.008 | 0.000 |
| Jogador 4 | 1-4 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 7 | 0 | 3 → 4 | -0.033 | 0.000 |
| Jogador 4 | 2-1 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 12 | 0 | 4 → 4 | 0.002 | -0.607 |
| Jogador 4 | 2-2 | 5 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 15 | 3 | 4 → 4 | 0.014 | -0.474 |
| Jogador 4 | 2-3 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 15 → 22 | 0 | 4 → 4 | 0.047 | 0.616 |
| Jogador 4 | 2-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 22 → 29 | 0 | 4 → 4 | 0.002 | 0.000 |
| Jogador 4 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 29 → 39 | 0 | 4 → 5 | 0.000 | 0.628 |
| Jogador 4 | 2-6 | 5 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 39 → 50 | 0 | 5 → 5 | -0.030 | 0.517 |
| Jogador 4 | 2-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 50 → 61 | 0 | 5 → 5 | 0.010 | 0.000 |
| Jogador 4 | 3-1 | 5 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 61 → 70 | 3 | 5 → 5 | 0.019 | 0.572 |
| Jogador 4 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 70 → 83 | 0 | 5 → 5 | -0.020 | 0.937 |
| Jogador 4 | 3-3 | 8 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 83 → 95 | 3 | 5 → 5 | 0.008 | 0.345 |
| Jogador 4 | 3-4 | 4 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 95 → 108 | 0 | 5 → 5 | -0.023 | 0.000 |
| Jogador 4 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 108 → 122 | 0 | 5 → 5 | 0.010 | 0.715 |
| Jogador 4 | 3-6 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 122 → 136 | 0 | 5 → 5 | -0.030 | 0.690 |
| Jogador 4 | 3-7 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 136 → 149 | 0 | 5 → 5 | 0.024 | 0.000 |
| Jogador 4 | 4-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 149 → 159 | 0 | 5 → 6 | -0.033 | -0.669 |
| Jogador 4 | 4-2 | 7 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 159 → 170 | 3 | 6 → 6 | 0.027 | 0.412 |
| Jogador 4 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 170 → 174 | 8 | 6 → 6 | 0.000 | 1.004 |
| Jogador 4 | 4-4 | 8 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 174 → 183 | 8 | 6 → 6 | -0.008 | 0.000 |
| Jogador 4 | 4-5 | 2 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 183 → 197 | 0 | 6 → 6 | 0.030 | 1.442 |
| Jogador 4 | 4-6 | 5 | 4.000 | 2.000 | 0 → 0 | 0 → 1 | 21% → 21% | 197 → 205 | 3 | 6 → 6 | -0.003 | 0.000 |
| Jogador 4 | 4-7 | 7 | 0.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 205 → 217 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 5-1 | 4 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 217 → 227 | 2 | 6 → 6 | 0.000 | 0.739 |
| Jogador 4 | 5-2 | 7 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 227 → 227 | 15 | 6 → 7 | -0.036 | -0.400 |
| Jogador 4 | 5-3 | 3 | 6.000 | 0.000 | 0 → 0 | 1 → 2 | 21% → 25% | 227 → 235 | 3 | 7 → 7 | -0.013 | 0.991 |
| Jogador 4 | 5-4 | 5 | 0.000 | 6.000 | 0 → 0 | 2 → 2 | 25% → 25% | 235 → 242 | 3 | 7 → 7 | -0.003 | 0.000 |
| Jogador 4 | 5-5 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 242 → 252 | 0 | 7 → 7 | 0.005 | -0.700 |
| Jogador 4 | 5-6 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 252 → 263 | 0 | 7 → 7 | -0.006 | -0.917 |
| Jogador 4 | 5-7 | 9 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 263 → 274 | 10 | 7 → 7 | 0.006 | 0.000 |
| Jogador 4 | 6-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 274 → 285 | 0 | 7 → 7 | 0.029 | 0.587 |
| Jogador 4 | 6-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 285 → 295 | 0 | 7 → 7 | 0.000 | -0.688 |
| Jogador 4 | 6-3 | 10 | 0.000 | -6.000 | 0 → 0 | 2 → 2 | 25% → 25% | 295 → 288 | 23 | 7 → 7 | -0.007 | 0.000 |
| Jogador 4 | 6-4 | 10 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 288 → 282 | 23 | 7 → 7 | -0.001 | 0.000 |
| Jogador 4 | 6-5 | 10 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 282 → 257 | 36 | 7 → 8 | -0.002 | 0.294 |
| Jogador 4 | 6-6 | 9 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 257 → 229 | 28 | 8 → 8 | 0.009 | 0.000 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 22, PAIR_POTENTIAL: 3; mudanças de composição: 0; posicionamento melhorou em 37 ações e piorou em 40.
- Jogador 4 — estado final: ouro 229, nível 8, vida 13.0, colocação None.
| Jogador 5 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.096 | 0.000 |
| Jogador 5 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.026 | 0.000 |
| Jogador 5 | 1-3 | 6 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 7% | 2 → 4 | 5 | 3 → 3 | 0.002 | 0.000 |
| Jogador 5 | 1-4 | 7 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 7% | 4 → 9 | 2 | 3 → 4 | 0.022 | 0.000 |
| Jogador 5 | 2-1 | 5 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 9 → 11 | 3 | 4 → 4 | -0.032 | -0.506 |
| Jogador 5 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 11 → 18 | 0 | 4 → 4 | -0.016 | -0.632 |
| Jogador 5 | 2-3 | 5 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 18 → 24 | 1 | 4 → 4 | 0.049 | -0.496 |
| Jogador 5 | 2-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 32 | 0 | 4 → 4 | -0.024 | 0.000 |
| Jogador 5 | 2-5 | 5 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 32 → 37 | 3 | 4 → 5 | -0.002 | -0.464 |
| Jogador 5 | 2-6 | 9 | 2.000 | -2.000 | 0 → 0 | 0 → 1 | 14% → 18% | 37 → 46 | 4 | 5 → 5 | -0.016 | 0.287 |
| Jogador 5 | 2-7 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 46 → 55 | 0 | 5 → 5 | 0.029 | 0.000 |
| Jogador 5 | 3-1 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 55 → 65 | 0 | 5 → 5 | -0.006 | -0.545 |
| Jogador 5 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 65 → 76 | 0 | 5 → 5 | -0.066 | -0.878 |
| Jogador 5 | 3-3 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 76 → 87 | 0 | 5 → 5 | 0.063 | -0.669 |
| Jogador 5 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 87 → 98 | 0 | 5 → 5 | 0.005 | 0.000 |
| Jogador 5 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 98 → 109 | 0 | 5 → 5 | 0.011 | -0.681 |
| Jogador 5 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 109 → 121 | 0 | 5 → 5 | -0.025 | -0.646 |
| Jogador 5 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 121 → 133 | 0 | 5 → 5 | -0.060 | 0.000 |
| Jogador 5 | 4-1 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 133 → 146 | 0 | 5 → 6 | 0.042 | -0.669 |
| Jogador 5 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 146 → 159 | 0 | 6 → 6 | 0.009 | -0.656 |
| Jogador 5 | 4-3 | 3 | -20.000 | 0.000 | 0 → 0 | 1 → 0 | 18% → 0% | 159 → 159 | 0 | 6 → 6 | -0.172 | -0.921 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 9, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 25 ações e piorou em 21.
- Jogador 5 — estado final: ouro 159, nível 6, vida 2.0, colocação 8.
| Jogador 6 | 1-1 | 6 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 1 | 2 → 3 | 0.066 | 0.000 |
| Jogador 6 | 1-2 | 7 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 4 | 3 → 3 | 0.000 | 0.000 |
| Jogador 6 | 1-3 | 6 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 4 → 4 | 5 | 3 → 3 | -0.048 | 0.000 |
| Jogador 6 | 1-4 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 4 → 8 | 0 | 3 → 4 | 0.018 | 0.000 |
| Jogador 6 | 2-1 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 8 → 13 | 0 | 4 → 4 | 0.014 | -0.474 |
| Jogador 6 | 2-2 | 6 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 13 → 16 | 7 | 4 → 4 | -0.013 | 0.419 |
| Jogador 6 | 2-3 | 9 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 16 → 20 | 10 | 4 → 5 | 0.000 | 0.279 |
| Jogador 6 | 2-4 | 5 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 20 → 25 | 4 | 5 → 5 | 0.010 | 0.000 |
| Jogador 6 | 2-5 | 6 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 25 → 33 | 2 | 5 → 5 | 0.004 | 0.431 |
| Jogador 6 | 2-6 | 6 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 33 → 41 | 2 | 5 → 5 | 0.000 | 0.440 |
| Jogador 6 | 2-7 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 41 → 51 | 0 | 5 → 5 | 0.016 | 0.000 |
| Jogador 6 | 3-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 51 → 61 | 0 | 5 → 5 | 0.078 | -0.681 |
| Jogador 6 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 61 → 72 | 0 | 5 → 5 | -0.124 | 0.937 |
| Jogador 6 | 3-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 72 → 82 | 0 | 5 → 5 | 0.010 | -0.646 |
| Jogador 6 | 3-4 | 10 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 82 → 88 | 10 | 5 → 6 | 0.030 | 0.000 |
| Jogador 6 | 3-5 | 5 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 88 → 99 | 0 | 6 → 6 | -0.074 | 0.580 |
| Jogador 6 | 3-6 | 7 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 99 → 108 | 7 | 6 → 6 | 0.042 | 0.419 |
| Jogador 6 | 3-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 108 → 119 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 4-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 119 → 131 | 0 | 6 → 6 | -0.060 | 0.733 |
| Jogador 6 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 131 → 143 | 0 | 6 → 6 | 0.089 | 0.721 |
| Jogador 6 | 4-3 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 143 → 153 | 0 | 6 → 6 | -0.003 | -0.875 |
| Jogador 6 | 4-4 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 153 → 163 | 0 | 6 → 6 | 0.007 | 0.000 |
| Jogador 6 | 4-5 | 2 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 163 → 174 | 0 | 6 → 6 | -0.004 | -1.382 |
| Jogador 6 | 4-6 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 174 → 185 | 0 | 6 → 6 | -0.044 | -0.656 |
| Jogador 6 | 4-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 185 → 196 | 0 | 6 → 6 | 0.015 | 0.000 |
| Jogador 6 | 5-1 | 4 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 196 → 209 | 3 | 6 → 6 | 0.015 | 0.000 |
| Jogador 6 | 5-2 | 7 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 209 → 212 | 8 | 6 → 6 | 0.000 | 0.415 |
| Jogador 6 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 212 → 222 | 4 | 6 → 6 | -0.003 | -0.933 |
| Jogador 6 | 5-4 | 5 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 222 → 229 | 3 | 6 → 7 | 0.000 | 0.000 |
| Jogador 6 | 5-5 | 5 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 25% | 229 → 240 | 0 | 7 → 7 | 0.017 | 0.581 |
| Jogador 6 | 5-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 240 → 252 | 3 | 7 → 7 | 0.000 | 1.007 |
| Jogador 6 | 5-7 | 9 | 0.000 | 6.000 | 0 → 0 | 0 → 1 | 25% → 25% | 252 → 260 | 9 | 7 → 7 | 0.000 | 0.000 |
| Jogador 6 | 6-1 | 5 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 260 → 270 | 0 | 7 → 7 | -0.002 | -0.550 |
| Jogador 6 | 6-2 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 270 → 281 | 0 | 7 → 7 | -0.003 | 0.737 |
| Jogador 6 | 6-3 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 281 → 293 | 0 | 7 → 7 | 0.007 | 0.749 |
| Jogador 6 | 6-4 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 293 → 304 | 0 | 7 → 7 | -0.004 | 0.000 |
| Jogador 6 | 6-5 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 304 → 315 | 0 | 7 → 7 | 0.004 | 0.000 |
| Jogador 6 | 6-6 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 315 → 315 | 0 | 7 → 7 | -0.010 | 0.000 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 26, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 41 ações e piorou em 36.
- Jogador 6 — estado final: ouro 315, nível 7, vida 7.0, colocação None.
| Jogador 7 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.086 | 0.000 |
| Jogador 7 | 1-2 | 7 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.030 | 0.000 |
| Jogador 7 | 1-3 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 3 | 2 | 3 → 3 | 0.018 | 0.000 |
| Jogador 7 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 7 | 0 | 3 → 4 | -0.041 | 0.000 |
| Jogador 7 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 12 | 0 | 4 → 4 | 0.017 | -0.620 |
| Jogador 7 | 2-2 | 6 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 19 | 0 | 4 → 4 | 0.010 | -0.395 |
| Jogador 7 | 2-3 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 24 | 2 | 4 → 4 | 0.010 | -0.474 |
| Jogador 7 | 2-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 32 | 0 | 4 → 4 | 0.005 | 0.000 |
| Jogador 7 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 32 → 41 | 0 | 4 → 5 | -0.004 | -0.593 |
| Jogador 7 | 2-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 41 → 52 | 0 | 5 → 5 | 0.003 | -0.607 |
| Jogador 7 | 2-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 52 → 64 | 0 | 5 → 5 | 0.003 | 0.000 |
| Jogador 7 | 3-1 | 9 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 64 → 76 | 4 | 5 → 5 | -0.006 | -0.293 |
| Jogador 7 | 3-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 76 → 86 | 3 | 5 → 5 | -0.025 | -0.878 |
| Jogador 7 | 3-3 | 9 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 86 → 97 | 8 | 5 → 5 | 0.000 | 0.312 |
| Jogador 7 | 3-4 | 5 | 0.000 | 6.000 | 0 → 0 | 0 → 1 | 18% → 18% | 97 → 104 | 3 | 5 → 5 | 0.000 | 0.000 |
| Jogador 7 | 3-5 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 104 → 114 | 0 | 5 → 5 | -0.006 | -0.646 |
| Jogador 7 | 3-6 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 114 → 125 | 0 | 5 → 5 | 0.013 | 0.690 |
| Jogador 7 | 3-7 | 6 | -2.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 125 → 134 | 2 | 5 → 5 | 0.025 | 0.000 |
| Jogador 7 | 4-1 | 7 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 134 → 146 | 0 | 5 → 6 | -0.000 | 0.407 |
| Jogador 7 | 4-2 | 6 | 8.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 21% | 146 → 152 | 4 | 6 → 6 | 0.009 | -0.452 |
| Jogador 7 | 4-3 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 152 → 163 | 0 | 6 → 6 | -0.056 | -0.905 |
| Jogador 7 | 4-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 163 → 174 | 0 | 6 → 6 | 0.036 | 0.000 |
| Jogador 7 | 4-5 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 174 → 185 | 0 | 6 → 6 | -0.072 | 1.467 |
| Jogador 7 | 4-6 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 185 → 195 | 0 | 6 → 6 | 0.036 | -0.679 |
| Jogador 7 | 4-7 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 195 → 205 | 0 | 6 → 6 | -0.020 | 0.000 |
| Jogador 7 | 5-1 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 205 → 216 | 0 | 6 → 6 | -0.008 | 0.734 |
| Jogador 7 | 5-2 | 7 | -26.000 | -8.000 | 0 → 0 | 1 → 0 | 21% → 0% | 216 → 220 | 2 | 6 → 6 | -0.094 | -0.393 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 13, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 33 ações e piorou em 30.
- Jogador 7 — estado final: ouro 220, nível 6, vida 7.0, colocação 7.
| Jogador 8 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.086 | 0.000 |
| Jogador 8 | 1-2 | 7 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | -0.003 | 0.000 |
| Jogador 8 | 1-3 | 6 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 5 | 2 | 3 → 3 | 0.000 | 0.000 |
| Jogador 8 | 1-4 | 8 | 0.000 | 2.000 | 0 → 0 | 0 → 1 | 11% → 11% | 5 → 8 | 3 | 3 → 4 | 0.010 | 0.000 |
| Jogador 8 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 11% → 14% | 8 → 14 | 0 | 4 → 4 | 0.009 | 0.659 |
| Jogador 8 | 2-2 | 5 | 4.000 | 2.000 | 0 → 0 | 1 → 1 | 14% → 14% | 14 → 19 | 3 | 4 → 4 | 0.038 | 0.537 |
| Jogador 8 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 19 → 25 | 0 | 4 → 4 | 0.005 | -0.580 |
| Jogador 8 | 2-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 25 → 32 | 0 | 4 → 4 | -0.033 | 0.000 |
| Jogador 8 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 32 → 41 | 0 | 4 → 5 | 0.031 | -0.580 |
| Jogador 8 | 2-6 | 5 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 14% → 18% | 41 → 51 | 0 | 5 → 5 | -0.029 | -0.496 |
| Jogador 8 | 2-7 | 5 | 4.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 51 → 58 | 3 | 5 → 5 | 0.019 | 0.000 |
| Jogador 8 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 58 → 69 | 0 | 5 → 5 | -0.032 | 0.725 |
| Jogador 8 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 69 → 79 | 0 | 5 → 5 | 0.048 | -0.861 |
| Jogador 8 | 3-3 | 4 | -4.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 79 → 90 | 0 | 5 → 5 | -0.027 | -0.658 |
| Jogador 8 | 3-4 | 4 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 90 → 101 | 0 | 5 → 5 | -0.013 | 0.000 |
| Jogador 8 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 101 → 112 | 0 | 5 → 5 | 0.036 | -0.658 |
| Jogador 8 | 3-6 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 112 → 123 | 0 | 5 → 5 | 0.004 | -0.646 |
| Jogador 8 | 3-7 | 4 | -4.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 123 → 134 | 0 | 5 → 5 | -0.027 | 0.000 |
| Jogador 8 | 4-1 | 4 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 134 → 145 | 0 | 5 → 6 | 0.013 | 0.713 |
| Jogador 8 | 4-2 | 7 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 21% | 145 → 151 | 11 | 6 → 6 | -0.021 | -0.409 |
| Jogador 8 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 151 → 162 | 0 | 6 → 6 | 0.000 | 0.961 |
| Jogador 8 | 4-4 | 8 | 4.000 | 0.000 | 0 → 0 | 1 → 0 | 21% → 21% | 162 → 170 | 6 | 6 → 6 | 0.008 | 0.000 |
| Jogador 8 | 4-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 170 → 176 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 4-6 | 9 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 176 → 188 | 7 | 6 → 6 | 0.000 | 0.311 |
| Jogador 8 | 4-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 188 → 199 | 0 | 6 → 6 | 0.008 | 0.000 |
| Jogador 8 | 5-1 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 199 → 206 | 7 | 6 → 6 | 0.000 | -0.696 |
| Jogador 8 | 5-2 | 7 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 206 → 200 | 20 | 6 → 7 | -0.003 | -0.414 |
| Jogador 8 | 5-3 | 3 | -24.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 0% | 200 → 200 | 3 | 7 → 7 | -0.160 | -0.961 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 20, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 28 ações e piorou em 29.
- Jogador 8 — estado final: ouro 200, nível 7, vida 3.0, colocação 5.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 11 | 5 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 26 | 20 | 11 | 14 | 15 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Jogador 3 | 10 | 4 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 25 | 19 | 10 | 12 | 12 | 1 | 0 | 0 | 0 | 2 | 0 | 0 |
| Jogador 5 | 11 | 7 | 2 | 3 | 3 | 1 | 0 | 0 | 0 | 2 | 0 | 0 |
| Jogador 6 | 28 | 21 | 13 | 15 | 15 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| Jogador 7 | 14 | 9 | 6 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 21 | 16 | 14 | 15 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **4**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| MEDIUM | Jogador 1 | 1-3 | 17 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 1-3 | 19 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Karma18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 1-4 | 24 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Karma18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 1 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 1-2 | 115 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-3 | 199 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-7 | 782 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-1 | 843 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-2 | 895 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-4 | 1013 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-7 | 1190 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-1 | 1249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-2 | 1348 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-2 | 1349 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-3 | 1400 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-4 | 1462 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-6 | 1599 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-7 | 1659 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-4 | 1925 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-6 | 2042 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-7 | 2107 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-1 | 2172 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-2 | 2237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 6-2 | 2238 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-5 | 2445 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 6-5 | 2446 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 2 | 1-3 | 20 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Cinderling18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 4-4 | 163 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Teemo) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-4 | 205 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Ahri) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-4 | 207 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Shen) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-4 | 209 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Caitlyn) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-5 | 212 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Veigar) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-5 | 214 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Zyra) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-5 | 216 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Murkwolf18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-6 | 219 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Murkwolf18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-7 | 222 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Azir) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-7 | 224 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sett) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-7 | 226 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_MasterYi_AD) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 5-7 | 228 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Kayle) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 6-1 | 232 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Alistar) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 6-1 | 234 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Rammus) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 2 | 1-1 | 104 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-1 | 394 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-2 | 465 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-3 | 524 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-4 | 585 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-2 | 895 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-3 | 954 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-4 | 1013 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-5 | 1074 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-6 | 1135 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-7 | 1198 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-1 | 1257 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-2 | 1332 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-3 | 1382 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-4 | 1481 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-5 | 1519 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-6 | 1582 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-7 | 1689 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-1 | 1752 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-2 | 1817 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-3 | 1870 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-4 | 2005 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-5 | 2103 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-6 | 2153 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-7 | 2277 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-1 | 2403 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-2 | 2467 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 6-2 | 2468 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 3 | 1-4 | 24 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 3 | 2-1 | 30 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sentry) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 3 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 2-6 | 719 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-7 | 796 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-1 | 860 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-2 | 913 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 977 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-4 | 1039 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 1103 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 1165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-7 | 1227 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 1287 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-2 | 1347 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-3 | 1398 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-3 | 1886 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 5-3 | 1887 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 4 | 4-2 | 157 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_CrimsonRaptor18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 4-4 | 163 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yunara) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 4-4 | 165 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Teemo) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 4-4 | 167 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Warwick) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 4-5 | 170 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yunara) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 4-7 | 186 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Caitlyn) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 5-2 | 192 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Shen) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 5-2 | 194 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_MasterYi_AD) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 5-7 | 224 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Nidalee18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 5-7 | 226 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Rammus) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 6-4 | 263 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Ezreal) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 6-4 | 265 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Rengar) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 4 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-2 | 152 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-3 | 236 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-4 | 295 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 4-2 | 1376 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-3 | 1423 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-4 | 1532 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-5 | 1569 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-6 | 1643 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-7 | 1745 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-1 | 1808 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-2 | 1903 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-3 | 1954 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-4 | 2028 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-5 | 2091 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-6 | 2143 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-7 | 2266 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-1 | 2344 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-2 | 2407 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-3 | 2538 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-4 | 2670 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-5 | 2795 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| MEDIUM | Jogador 5 | 1-4 | 22 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Cinderling18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 1-4 | 24 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Kayle) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 2-6 | 66 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Cinderling18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 5 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-2 | 127 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-3 | 211 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-4 | 306 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-2 | 439 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-2 | 440 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-3 | 514 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-3 | 515 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-4 | 578 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-4 | 579 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-5 | 650 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-5 | 651 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-6 | 771 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-6 | 772 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-7 | 831 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-7 | 832 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-1 | 908 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-1 | 909 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-2 | 958 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-2 | 959 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-3 | 1019 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-4 | 1081 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-6 | 1209 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-7 | 1269 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-7 | 1270 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-1 | 1334 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-2 | 1396 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-2 | 1397 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-3 | 1447 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-3 | 1448 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 6 | 1-2 | 12 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Varus) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 1-2 | 14 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Xayah) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 1-3 | 17 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Teemo) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 2-2 | 36 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Tristana) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 2-3 | 41 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Kayle) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 2-3 | 43 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Teemo) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 2-3 | 45 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 2-5 | 55 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Karma18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 3-4 | 105 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_LeBlanc) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 3-4 | 107 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Teemo) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 3-6 | 123 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Sentinel18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 5-3 | 200 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Zyra) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 5-6 | 220 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 5-7 | 223 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 5-7 | 225 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_MasterYi_AD) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 6 | 1-1 | 80 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-2 | 176 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-3 | 260 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-3 | 261 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-4 | 320 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-4 | 321 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-1 | 394 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-1 | 395 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-2 | 479 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-2 | 480 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-3 | 599 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-3 | 600 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-4 | 672 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-4 | 673 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-5 | 756 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-5 | 757 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-6 | 840 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-6 | 841 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-7 | 900 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-7 | 901 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-1 | 960 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-2 | 1008 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-2 | 1009 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-3 | 1068 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-3 | 1069 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-4 | 1201 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-5 | 1273 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-5 | 1274 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-6 | 1371 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-7 | 1407 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-1 | 1467 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 1468 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-6 | 1734 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-5 | 2157 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-6 | 2208 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-7 | 2336 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-1 | 2413 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-2 | 2479 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-3 | 2545 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-4 | 2611 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-5 | 2675 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| MEDIUM | Jogador 7 | 3-1 | 88 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yunara) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 3-3 | 94 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Diana) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 3-3 | 96 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 3-3 | 98 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sentry) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 3-3 | 100 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Varus) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 5-2 | 196 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Kayle) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 7 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-4 | 281 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-1 | 340 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-5 | 621 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-7 | 745 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-1 | 873 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-2 | 922 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-3 | 1043 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-4 | 1119 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-5 | 1181 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-6 | 1243 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 1331 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-1 | 1433 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-2 | 1522 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-3 | 1571 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-4 | 1633 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-5 | 1672 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-6 | 1734 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-7 | 1796 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-1 | 1856 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-2 | 1959 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-2 | 1960 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 8 | 1-3 | 17 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Karma18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 1-3 | 19 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Cinderling18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 1-4 | 23 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_RekSai) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 1-4 | 25 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sentry) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-2 | 154 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sivir) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-2 | 156 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Tristana) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-4 | 166 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_LeBlanc) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-4 | 168 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Camille) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-6 | 173 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-6 | 175 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Elise) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-6 | 177 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Cinderling18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-6 | 179 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Ornn) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 5-1 | 189 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sivir) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 5-2 | 192 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Rammus) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 5-3 | 200 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Hecarim) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 8 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 4-4 | 1508 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-5 | 1544 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-6 | 1667 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-3 | 1936 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-3 | 1937 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- Alertas de posicionamento dependem de role/row nos dados; em tabuleiro achatado assume-se grade 4x7 com rows 0-1 na frontline, convenção a validar no Viewer.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
