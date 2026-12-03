<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **16**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3106**
- Achados: **237**
- CRITICAL: 0 | HIGH: 0 | MEDIUM: 37 | LOW: 200

## Metadados da sessão

- Match ID: 1b270c6d-d62f-4cf8-aff2-e8f3c160adaa
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: c67104980c72050666d58dee5316783592d6ef733845e0dd7a9680b76606e721
- Policy: TFTPolicy | Observation dim: 1 | Action dims: [9, 5, 9, 28, 28, 28]
- Sidecars estruturados descobertos: 8

- Decisões analisadas enquanto os jogadores estavam vivos: **2731**
- Entradas posteriores à eliminação ignoradas: **375**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 285 | 6 | 0 | 0 | 11 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 318 | 7 | 3 | 0 | 15 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 7 | 216 | 6 | 0 | 0 | 10 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings posicionamento |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 75 | 15 | 9 | 0 | 0 | 9 | 36 | 0.0000 | 0 | 21 |
- Jogador 1 — ações por estratégia: None::BUY: 15, None::ITEM: 6, None::MOVE_BENCH: 33, None::MOVE_BOARD: 3, None::PASS: 9, None::SELL: 9
- Jogador 1 — recompensas por ação: BUY: média 0.0000 (n=15), ITEM: média 0.0000 (n=6), MOVE_BENCH: média 0.0000 (n=33), MOVE_BOARD: média 0.0000 (n=3), PASS: média 0.0000 (n=9), SELL: média 0.0000 (n=9)
| Jogador 2 | 71 | 15 | 9 | 0 | 0 | 8 | 34 | 0.0000 | 0 | 26 |
- Jogador 2 — ações por estratégia: None::BUY: 15, None::ITEM: 5, None::MOVE_BENCH: 32, None::MOVE_BOARD: 2, None::PASS: 8, None::SELL: 9
- Jogador 2 — recompensas por ação: BUY: média 0.0000 (n=15), ITEM: média 0.0000 (n=5), MOVE_BENCH: média 0.0000 (n=32), MOVE_BOARD: média 0.0000 (n=2), PASS: média 0.0000 (n=8), SELL: média 0.0000 (n=9)
| Jogador 3 | 65 | 10 | 5 | 0 | 0 | 10 | 34 | 0.0000 | 0 | 24 |
- Jogador 3 — ações por estratégia: None::BUY: 10, None::ITEM: 6, None::MOVE_BENCH: 30, None::MOVE_BOARD: 4, None::PASS: 10, None::SELL: 5
- Jogador 3 — recompensas por ação: BUY: média 0.0000 (n=10), ITEM: média 0.0000 (n=6), MOVE_BENCH: média 0.0000 (n=30), MOVE_BOARD: média 0.0000 (n=4), PASS: média 0.0000 (n=10), SELL: média 0.0000 (n=5)
| Jogador 4 | 78 | 11 | 5 | 0 | 0 | 9 | 46 | 0.0000 | 0 | 13 |
- Jogador 4 — ações por estratégia: None::BUY: 11, None::ITEM: 7, None::MOVE_BENCH: 35, None::MOVE_BOARD: 11, None::PASS: 9, None::SELL: 5
- Jogador 4 — recompensas por ação: BUY: média 0.0000 (n=11), ITEM: média 0.0000 (n=7), MOVE_BENCH: média 0.0000 (n=35), MOVE_BOARD: média 0.0000 (n=11), PASS: média 0.0000 (n=9), SELL: média 0.0000 (n=5)
| Jogador 5 | 84 | 21 | 15 | 0 | 0 | 7 | 31 | 0.0000 | 0 | 50 |
- Jogador 5 — ações por estratégia: None::BUY: 21, None::ITEM: 10, None::MOVE_BENCH: 5, None::MOVE_BOARD: 26, None::PASS: 7, None::SELL: 15
- Jogador 5 — recompensas por ação: BUY: média 0.0000 (n=21), ITEM: média 0.0000 (n=10), MOVE_BENCH: média 0.0000 (n=5), MOVE_BOARD: média 0.0000 (n=26), PASS: média 0.0000 (n=7), SELL: média 0.0000 (n=15)
| Jogador 6 | 84 | 15 | 8 | 3 | 0 | 8 | 40 | 0.0000 | 0 | 36 |
- Jogador 6 — ações por estratégia: None::BUY: 15, None::BUY_XP: 3, None::ITEM: 9, None::MOVE_BENCH: 27, None::MOVE_BOARD: 13, None::OTHER: 1, None::PASS: 8, None::SELL: 8
- Jogador 6 — recompensas por ação: BUY: média 0.0000 (n=15), BUY_XP: média 0.0000 (n=3), ITEM: média 0.0000 (n=9), MOVE_BENCH: média 0.0000 (n=27), MOVE_BOARD: média 0.0000 (n=13), OTHER: média 0.0000 (n=1), PASS: média 0.0000 (n=8), SELL: média 0.0000 (n=8)
| Jogador 7 | 69 | 10 | 4 | 0 | 0 | 10 | 39 | 0.0000 | 0 | 18 |
- Jogador 7 — ações por estratégia: None::BUY: 10, None::ITEM: 6, None::MOVE_BENCH: 35, None::MOVE_BOARD: 4, None::PASS: 10, None::SELL: 4
- Jogador 7 — recompensas por ação: BUY: média 0.0000 (n=10), ITEM: média 0.0000 (n=6), MOVE_BENCH: média 0.0000 (n=35), MOVE_BOARD: média 0.0000 (n=4), PASS: média 0.0000 (n=10), SELL: média 0.0000 (n=4)
| Jogador 8 | 66 | 12 | 6 | 0 | 0 | 9 | 34 | 0.0000 | 0 | 12 |
- Jogador 8 — ações por estratégia: None::BUY: 12, None::ITEM: 5, None::MOVE_BENCH: 31, None::MOVE_BOARD: 3, None::PASS: 9, None::SELL: 6
- Jogador 8 — recompensas por ação: BUY: média 0.0000 (n=12), ITEM: média 0.0000 (n=5), MOVE_BENCH: média 0.0000 (n=31), MOVE_BOARD: média 0.0000 (n=3), PASS: média 0.0000 (n=9), SELL: média 0.0000 (n=6)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | ? | 13:06:27 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | ? | 13:06:29 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | ? | 13:06:30 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 13:06:34 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 13:06:35 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 13:06:37 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 13:06:43 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 13:06:44 | VENDEU: Grompe (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 13:06:46 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 13:06:47 | VENDEU: Karma (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 13:06:48 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 13:06:53 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 13:06:54 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 13:06:58 | MOVE Bench -> Board: Karma (i:2.0) <-> Vazio | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 13:07:03 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Karma (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 13:07:05 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Karma (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 13:07:06 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 13:07:08 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 13:07:14 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 13:07:16 | VENDEU: Diana (i:6.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 13:07:18 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 13:07:29 | MOVE Bench -> Board: Warwick (i:4.0) <-> Sejuani (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 13:07:32 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Karma (i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 13:07:33 | PASSOU TURNO | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 13:07:42 | VENDEU: Karma (i:2.0) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 13:07:44 | EQUIP_FROM_INVENTORY: TFT_Item_IonicSpark -> Sejuani (i:4.0) (tabuleiro slot 21) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 13:07:46 | EQUIP_FROM_INVENTORY: TFT_Item_Redemption -> Sejuani (i:4.0) (tabuleiro slot 21) | None | — | 25 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 13:07:55 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 13:07:57 | MOVE Bench -> Board: Vi (i:6.0) <-> Warwick (i:4.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 13:07:59 | MOVE Bench -> Board: Warwick (i:4.0) <-> Sejuani (i:4.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 13:08:00 | PASSOU TURNO | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 13:08:10 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 13:08:12 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 36 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 13:08:14 | VENDEU: Cassiopeia (i:6.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 13:08:25 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 47 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 13:08:44 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vi (i:6.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 13:08:46 | MOVE Bench -> Board: Vi (i:6.0) <-> Sejuani (i:4.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 13:08:48 | PASSOU TURNO | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 13:09:00 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Caitlyn (i:4.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 13:09:02 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vi (i:6.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 13:09:04 | PASSOU TURNO | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 13:09:17 | MOVE Bench -> Board: Vi (i:6.0) <-> Sejuani (i:4.0) | None | — | 77 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 13:09:39 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Ornn (i:2.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 13:09:42 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vi (i:6.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 13:09:44 | PASSOU TURNO | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 13:10:00 | MOVE Bench -> Board: Vi (i:6.0) <-> Caitlyn (i:4.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 13:10:02 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Ornn (i:2.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 13:10:05 | PASSOU TURNO | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 13:10:21 | MOVE Bench -> Board: Ornn (i:2.0) <-> Warwick (i:4.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 13:10:48 | MOVE Bench -> Board: Warwick (i:4.0) <-> Caitlyn (i:4.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 13:10:51 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vi (i:6.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 13:10:53 | PASSOU TURNO | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 13:11:11 | MOVE Bench -> Board: Vi (i:6.0) <-> Warwick (i:4.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 13:11:14 | MOVE Bench -> Board: Warwick (i:4.0) <-> Sejuani (i:4.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 13:11:32 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Caitlyn (i:4.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 13:11:35 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vi (i:6.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 13:12:08 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 13:12:12 | MOVE Bench -> Board: Rengar (i:6.0) <-> Sejuani (i:4.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 13:12:34 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Caitlyn (i:4.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 13:12:38 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Ornn (i:2.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 13:12:58 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Rengar (i:6.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 13:13:22 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 13:13:58 | VENDEU: Ornn (i:2.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 13:14:02 | VENDEU: Hecarim (i:6.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 13:14:24 | COMPROU: Sett (Custo 4 \| i:8.0) | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 13:14:28 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_BFSword -> Rengar (i:6.0) | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 13:14:51 | VENDEU: Sett (i:8.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 13:14:55 | COMPROU: Amumu (Custo 4 \| i:8.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 13:15:18 | VENDEU: Amumu (i:8.0) | None | — | 224 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 13:15:22 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 13:15:49 | MOVE Bench -> Board: Krugue (i:6.0) <-> Sejuani (i:4.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 13:15:52 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Rengar (i:6.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 13:16:17 | MOVE Bench -> Board: Rengar (i:6.0) <-> Krugue (i:6.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 13:16:20 | MOVE Bench -> Board: Krugue (i:6.0) <-> Sejuani (i:4.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 13:16:44 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Rengar (i:6.0) | None | — | 254 | 5 | — | — | 0.0000 |  |
| Jogador 2 | ? | 13:06:27 | VENDEU: Veigar (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 13:06:29 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 13:06:30 | VENDEU: Karma (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 13:06:31 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 13:06:31 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 13:06:32 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 13:06:34 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 13:06:35 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 13:06:37 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 13:06:39 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 13:06:43 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 13:06:44 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 13:06:46 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 13:06:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 13:06:53 | MOVE Bench -> Board: Ornn (i:2.0) <-> Sejuani (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 13:06:54 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 13:06:58 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 13:07:03 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 13:07:05 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 13:07:06 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 13:07:14 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Leona (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 13:07:16 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_GiantsBelt -> Sejuani (i:4.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 13:07:18 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 13:07:29 | MOVE Bench -> Board: Shen (i:4.0) <-> Leona (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 13:07:32 | MOVE Bench -> Board: Leona (i:2.0) <-> Sejuani (i:4.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 13:07:33 | PASSOU TURNO | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 13:07:42 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Shen (i:4.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 13:07:44 | MOVE Bench -> Board: Shen (i:4.0) <-> Leona (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 13:07:46 | PASSOU TURNO | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 13:07:55 | MOVE Bench -> Board: Leona (i:2.0) <-> Sejuani (i:4.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 13:07:57 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Ornn (i:2.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 13:07:59 | PASSOU TURNO | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 13:08:10 | VENDEU: Ornn (i:2.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 13:08:12 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 13:08:14 | VENDEU: Kog'Maw (i:6.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 13:08:25 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 13:08:44 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_RecurveBow -> Leona (i:2.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 13:08:46 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 60 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 13:08:48 | VENDEU: Master Yi (i:6.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 13:09:00 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 13:09:02 | VENDEU: Cascalho (i:2.0) | None | — | 74 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 13:09:04 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 13:09:17 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Leona (i:2.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 13:09:39 | MOVE Bench -> Board: Leona (i:2.0) <-> Shen (i:4.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 13:09:42 | VENDEU: Shen (i:4.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 13:09:44 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 13:10:00 | MOVE Bench -> Board: Elise (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 13:10:02 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Sejuani (i:4.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 13:10:05 | PASSOU TURNO | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 13:10:21 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Elise (i:4.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 13:10:48 | MOVE Bench -> Board: Elise (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 129 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 13:10:51 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Sejuani (i:4.0) | None | — | 129 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 13:10:53 | PASSOU TURNO | None | — | 129 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 13:11:11 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 13:11:14 | MOVE Bench -> Board: Leona (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 13:11:32 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 13:11:35 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Leona (i:2.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 13:12:08 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_TearOfTheGoddess -> Sejuani (i:4.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 13:12:12 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 13:12:34 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 13:12:38 | VENDEU: Teemo (i:4.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 13:12:58 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 13:13:22 | VENDEU: Tristana (i:6.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 13:13:58 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 202 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 13:14:02 | MOVE Bench -> Board: Warwick (i:4.0) <-> Leona (i:2.0) | None | — | 202 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 13:14:24 | MOVE Bench -> Board: Leona (i:2.0) <-> Sejuani (i:4.0) | None | — | 212 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 13:14:28 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Warwick (i:4.0) | None | — | 212 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 13:14:51 | MOVE Bench -> Board: Warwick (i:4.0) <-> Leona (i:2.0) | None | — | 222 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 13:14:55 | MOVE Bench -> Board: Leona (i:2.0) <-> Sejuani (i:4.0) | None | — | 222 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 13:15:18 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Elise (i:4.0) | None | — | 233 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 13:15:22 | MOVE Bench -> Board: Elise (i:4.0) <-> Leona (i:2.0) | None | — | 233 | 5 | — | — | 0.0000 |  |
| Jogador 3 | ? | 13:06:27 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | ? | 13:06:29 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | ? | 13:06:30 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 13:06:34 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 13:06:35 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 13:06:37 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 13:06:39 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 13:06:43 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 13:06:44 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Ornn (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 13:06:46 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 13:06:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 13:06:53 | VENDEU: Rek'Sai (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 13:06:54 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 13:06:58 | VENDEU: Grompe (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 13:07:03 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 13:07:05 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 13:07:06 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 13:07:08 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 13:07:14 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Ornn (i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 13:07:16 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_TearOfTheGoddess -> Ornn (i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 13:07:18 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 13:07:29 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 13:07:32 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Akali (i:2.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 13:07:33 | PASSOU TURNO | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 13:07:42 | MOVE Bench -> Board: Akali (i:2.0) <-> Diana (i:6.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 13:07:44 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 13:07:46 | PASSOU TURNO | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 13:07:55 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Akali (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 13:07:57 | MOVE Bench -> Board: Akali (i:2.0) <-> Ornn (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 13:07:59 | PASSOU TURNO | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 13:08:10 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 13:08:12 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 13:08:14 | VENDEU: Yunara (i:4.0) | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 13:08:25 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 13:08:44 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 13:08:46 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Ornn (i:2.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 13:08:48 | PASSOU TURNO | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 13:09:00 | MOVE Bench -> Board: Ornn (i:2.0) <-> Diana (i:6.0) | None | — | 64 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 13:09:02 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 64 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 13:09:04 | PASSOU TURNO | None | — | 64 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 13:09:17 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Ornn (i:2.0) | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 13:09:39 | MOVE Bench -> Board: Ornn (i:2.0) <-> Diana (i:6.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 13:09:42 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 13:09:44 | PASSOU TURNO | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 13:10:00 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Diana (i:6.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 13:10:02 | MOVE Bench -> Board: Diana (i:6.0) <-> Diana (i:6.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 13:10:05 | PASSOU TURNO | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 13:10:21 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 13:10:48 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Diana (i:6.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 13:10:51 | MOVE Bench -> Board: Diana (i:6.0) <-> Akali (i:2.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 13:10:53 | PASSOU TURNO | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 13:11:11 | MOVE Bench -> Board: Akali (i:2.0) <-> Aronguejo (i:4.0) | None | — | 128 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 13:11:14 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Diana (i:6.0) | None | — | 128 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 13:11:32 | MOVE Bench -> Board: Diana (i:6.0) <-> Vazio | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 13:11:35 | MOVE Board -> Board: Diana (i:6.0) <-> Vazio | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 13:12:08 | MOVE Board -> Board: Aronguejo (i:4.0) <-> Diana (i:6.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 13:12:12 | MOVE Board -> Board: Diana (i:6.0) <-> Vazio | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 13:12:34 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_SparringGloves -> Diana (i:6.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 13:12:38 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_RecurveBow -> Diana (i:6.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 13:12:58 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_ChainVest -> Aronguejo (i:4.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 13:13:22 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 13:13:58 | MOVE Bench -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 13:14:02 | MOVE Bench -> Board: Akali (i:2.0) <-> Diana (i:6.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 13:14:24 | VENDEU: Diana (i:6.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 13:14:28 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Aronguejo (i:4.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 4 | ? | 13:06:27 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | ? | 13:06:29 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | ? | 13:06:30 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 13:06:34 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 13:06:35 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 13:06:37 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 13:06:39 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 13:06:43 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 13:06:44 | VENDEU: Grompe (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 13:06:46 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 13:06:47 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 13:06:48 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 13:06:53 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 13:06:54 | VENDEU: Teemo (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 13:06:58 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 13:07:03 | MOVE Bench -> Board: Camille (i:2.0) <-> Camille (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 13:07:05 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 13:07:06 | PASSOU TURNO | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 13:07:14 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 13:07:16 | MOVE Bench -> Board: Krugue (i:6.0) <-> Camille (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 13:07:18 | MOVE Bench -> Board: Camille (i:2.0) <-> Camille (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 13:07:29 | MOVE Bench -> Board: Camille (i:2.0) <-> Krugue (i:6.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 13:07:32 | MOVE Bench -> Board: Krugue (i:6.0) <-> Camille (i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 13:07:33 | PASSOU TURNO | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 13:07:42 | MOVE Bench -> Board: Camille (i:2.0) <-> Camille (i:2.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 13:07:44 | MOVE Bench -> Board: Camille (i:2.0) <-> Ornn (i:2.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 13:07:46 | PASSOU TURNO | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 13:07:55 | MOVE Bench -> Board: Ornn (i:2.0) <-> Krugue (i:6.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 13:07:57 | MOVE Bench -> Board: Krugue (i:6.0) <-> Camille (i:2.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 13:07:59 | PASSOU TURNO | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 13:08:10 | MOVE Bench -> Board: Camille (i:2.0) <-> Ornn (i:2.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 13:08:12 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 13:08:14 | PASSOU TURNO | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 13:08:25 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 48 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 13:08:44 | MOVE Board -> Board: Krugue (i:6.0) <-> Ornn (i:2.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 13:08:46 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Ornn (i:2.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 13:08:48 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_SparringGloves -> Ornn (i:2.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 13:09:00 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Krugue (i:6.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 13:09:02 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 13:09:04 | MOVE Board -> Board: Krugue (i:6.0) <-> Vazio | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 13:09:17 | MOVE Board -> Board: Krugue (i:6.0) <-> Ornn (i:2.0) | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 13:09:39 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 13:09:42 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 13:09:44 | PASSOU TURNO | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 13:10:00 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 13:10:02 | VENDEU: Yunara (i:4.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 13:10:05 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 13:10:21 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Camille (i:2.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 13:10:48 | MOVE Bench -> Board: Camille (i:2.0) <-> Rakan (i:2.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 13:10:51 | MOVE Bench -> Board: Rakan (i:2.0) <-> Aronguejo (i:4.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 13:10:53 | PASSOU TURNO | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 13:11:11 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Camille (i:2.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 13:11:14 | MOVE Bench -> Board: Camille (i:2.0) <-> Rakan (i:2.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 13:11:32 | VENDEU: Rakan (i:2.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 13:11:35 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Camille (i:2.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 13:12:08 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Camille (i:2.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 13:12:12 | MOVE Board -> Board: Krugue (i:6.0) <-> Vazio | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 13:12:34 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 13:12:38 | VENDEU: Yunara (i:4.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 13:12:58 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 13:13:22 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 13:13:58 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Camille (i:2.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 13:14:02 | MOVE Bench -> Board: Camille (i:2.0) <-> Camille (i:2.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 13:14:24 | MOVE Bench -> Board: Camille (i:2.0) <-> Kha'Zix (i:6.0) | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 13:14:28 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Camille (i:2.0) | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 13:14:51 | MOVE Bench -> Board: Camille (i:2.0) <-> Camille (i:2.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 13:14:55 | MOVE Bench -> Board: Camille (i:2.0) <-> Aronguejo (i:4.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 13:15:18 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Camille (i:2.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 13:15:22 | MOVE Bench -> Board: Camille (i:2.0) <-> Kha'Zix (i:6.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 13:15:49 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Aronguejo (i:4.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 13:15:52 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Camille (i:2.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 13:16:17 | MOVE Bench -> Board: Camille (i:2.0) <-> Kha'Zix (i:6.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 13:16:20 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Camille (i:2.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 13:16:44 | MOVE Bench -> Board: Camille (i:2.0) <-> Camille (i:2.0) | None | — | 263 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 13:17:26 | MOVE Bench -> Board: Camille (i:2.0) <-> Aronguejo (i:4.0) | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 13:17:29 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Camille (i:2.0) | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 13:17:55 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_TearOfTheGoddess -> Kha'Zix (i:6.0) | None | — | 285 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 13:17:58 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_GiantsBelt -> Kha'Zix (i:6.0) | None | — | 285 | 5 | — | — | 0.0000 |  |
| Jogador 5 | ? | 13:06:27 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | ? | 13:06:29 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | ? | 13:06:30 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 13:06:34 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 13:06:35 | MOVE Bench -> Board: Elise (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 13:06:37 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 13:06:39 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 13:06:43 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 13:06:44 | VENDEU: Yunara (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 13:06:46 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 13:06:47 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 13:06:48 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 13:06:53 | VENDEU: Rubrivirim (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 13:06:54 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 13:06:58 | MOVE Bench -> Board: Kayle (i:4.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 13:07:03 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_SparringGloves -> Kayle (i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 13:07:05 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Kayle (i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 13:07:06 | MOVE Board -> Board: Elise (i:4.0) <-> Yorick (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 13:07:08 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 13:07:14 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 13:07:16 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 13:07:18 | MOVE Board -> Board: Kayle (i:4.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 13:07:29 | MOVE Board -> Board: Rammus (i:6.0) <-> Kayle (i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 13:07:32 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 13:07:33 | MOVE Bench -> Board: Camille (i:2.0) <-> Kayle (i:4.0) | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 13:07:35 | VENDEU: Kayle (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 13:07:42 | EQUIP_FROM_INVENTORY: TFT_Item_LastWhisper -> Elise (i:4.0) (tabuleiro slot 9) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 13:07:44 | EQUIP_FROM_INVENTORY: TFT_Item_SteraksGage -> Elise (i:4.0) (tabuleiro slot 9) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 13:07:46 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 13:07:55 | VENDEU: Kog'Maw (i:6.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 13:07:57 | MOVE Board -> Board: Rammus (i:6.0) <-> Elise (i:4.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 13:07:59 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 13:08:00 | PASSOU TURNO | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 13:08:10 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 37 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 13:08:12 | VENDEU: Elise (i:4.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 13:08:14 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 38 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 13:08:25 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Elise (i:4.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 13:08:44 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Elise (i:4.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 13:08:46 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 13:08:48 | MOVE Board -> Board: Camille (i:2.0) <-> Rammus (i:6.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 13:09:00 | MOVE Board -> Board: Rammus (i:6.0) <-> Elise (i:4.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 13:09:02 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 13:09:04 | PASSOU TURNO | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 13:09:17 | MOVE Board -> Board: Rammus (i:6.0) <-> Vazio | None | — | 77 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 13:09:39 | MOVE Board -> Board: Rammus (i:6.0) <-> Camille (i:2.0) | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 13:09:42 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 13:09:44 | PASSOU TURNO | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 13:10:00 | MOVE Board -> Board: Elise (i:4.0) <-> Camille (i:2.0) | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 13:10:02 | MOVE Board -> Board: Camille (i:2.0) <-> Rammus (i:6.0) | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 13:10:05 | PASSOU TURNO | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 13:10:21 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 13:10:48 | MOVE Board -> Board: Rammus (i:6.0) <-> Vazio | None | — | 119 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 13:10:51 | MOVE Board -> Board: Elise (i:4.0) <-> Rammus (i:6.0) | None | — | 119 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 13:10:53 | PASSOU TURNO | None | — | 119 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 13:11:11 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 13:11:14 | MOVE Board -> Board: Rammus (i:6.0) <-> Vazio | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 13:11:32 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Rammus (i:6.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 13:11:35 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_ChainVest -> Rammus (i:6.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 13:12:08 | MOVE Board -> Board: Rammus (i:6.0) <-> Vazio | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 13:12:12 | MOVE Board -> Board: Rammus (i:6.0) <-> Camille (i:2.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 13:12:34 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 13:12:38 | VENDEU: Shen (i:4.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 13:12:58 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 13:13:22 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 183 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-6 | 13:13:58 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-6 | 13:14:02 | COMPROU: Aphelios (Custo 4 \| i:8.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 13:14:24 | VENDEU: Aphelios (i:8.0) | None | — | 211 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 13:14:28 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_RecurveBow -> Camille (i:2.0) | None | — | 211 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 13:14:51 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_SparringGloves -> Camille (i:2.0) | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 13:14:55 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-2 | 13:15:18 | VENDEU: Diana (i:6.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-2 | 13:15:22 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-3 | 13:15:49 | VENDEU: Caitlyn (i:4.0) | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-3 | 13:15:52 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-4 | 13:16:17 | VENDEU: Diana (i:6.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-4 | 13:16:20 | COMPROU: Ahri (Custo 4 \| i:8.0) | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-5 | 13:16:44 | VENDEU: Ahri (i:8.0) | None | — | 267 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-6 | 13:17:26 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 276 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-6 | 13:17:29 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 279 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-7 | 13:17:55 | EQUIP_FROM_INVENTORY: TFT_Item_MadredsBloodrazor -> Camille (i:2.0) (tabuleiro slot 12) | None | — | 290 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-7 | 13:17:58 | COMPROU: Amumu (Custo 4 \| i:8.0) | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 6-1 | 13:18:24 | VENDEU: Amumu (i:8.0) | None | — | 301 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 6-1 | 13:18:27 | MOVE Board -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 301 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 6-2 | 13:18:56 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 307 | 5 | — | — | 0.0000 |  |
| Jogador 6 | ? | 13:06:27 | VENDEU: Cascalho (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 13:06:29 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 13:06:30 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 13:06:31 | MOVE Board -> Board: Leona (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 13:06:31 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 13:06:34 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 13:06:35 | VENDEU: Yunara (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 13:06:37 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 13:06:39 | MOVE Bench -> Board: Varus (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 13:06:43 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 13:06:44 | VENDEU: Teemo (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 13:06:46 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 13:06:47 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 13:06:48 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 13:06:53 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Caitlyn (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 13:06:54 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Varus (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 13:06:58 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 13:07:03 | MOVE Bench -> Board: Varus (i:2.0) <-> Kobuko (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 13:07:05 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 13:07:06 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 13:07:14 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NeedlesslyLargeRod -> Caitlyn (i:4.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 13:07:16 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Caitlyn (i:4.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 13:07:18 | MOVE Board -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 13:07:29 | MOVE Board -> Board: Caitlyn (i:4.0) <-> Kobuko (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 13:07:32 | MOVE Board -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 13:07:33 | PASSOU TURNO | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 13:07:42 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 24 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 13:07:44 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Varus (i:2.0) | None | — | 24 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 13:07:46 | VENDEU: Varus (i:2.0) | None | — | 25 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 13:07:55 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 13:07:57 | VENDEU: Grompe (i:4.0) | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 13:07:59 | MOVE Board -> Board: Leona (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 13:08:00 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 13:08:10 | VENDEU: Varus (i:2.0) | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 13:08:12 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 13:08:14 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vazio | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 13:08:25 | MOVE Board -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 13:08:44 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Rammus (i:6.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 13:08:46 | MOVE Board -> Board: Caitlyn (i:4.0) <-> Leona (i:2.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 13:08:48 | MOVE Board -> Board: Leona (i:2.0) <-> Kobuko (i:2.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 13:09:00 | MOVE Board -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 13:09:02 | MOVE Board -> Board: Kobuko (i:2.0) <-> Rammus (i:6.0) | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 13:09:04 | PASSOU TURNO | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 13:09:17 | MOVE Board -> Board: Rammus (i:6.0) <-> Caitlyn (i:4.0) | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 13:09:39 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 13:09:42 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Hecarim (i:6.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 13:09:44 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Caitlyn (i:4.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 13:10:00 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Kha'Zix (i:6.0) | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 13:10:02 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Hecarim (i:6.0) | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 13:10:05 | PASSOU TURNO | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 13:10:21 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Caitlyn (i:4.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 13:10:48 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Leona (i:2.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 13:10:51 | MOVE Bench -> Board: Leona (i:2.0) <-> Hecarim (i:6.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 13:10:53 | PASSOU TURNO | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 13:11:11 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_BFSword -> Rammus (i:6.0) | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 13:11:14 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_BFSword -> Rammus (i:6.0) | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 13:11:32 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Vazio | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 13:11:35 | PASSOU TURNO | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 13:12:08 | COMPROU: Amumu (Custo 4 \| i:8.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 13:12:12 | MOVE Bench -> Board: Amumu (i:8.0) <-> Hecarim (i:6.0) | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 13:12:34 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Leona (i:2.0) | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 13:12:38 | MOVE Bench -> Board: Leona (i:2.0) <-> Amumu (i:8.0) | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 13:12:58 | MOVE Bench -> Board: Amumu (i:8.0) <-> Hecarim (i:6.0) | None | — | 183 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 13:13:22 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Leona (i:2.0) | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 13:13:58 | MOVE Bench -> Board: Leona (i:2.0) <-> Kha'Zix (i:6.0) | None | — | 211 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 13:14:02 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Amumu (i:8.0) | None | — | 211 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 13:14:24 | VENDEU: Amumu (i:8.0) | None | — | 228 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 13:14:28 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Kha'Zix (i:6.0) | None | — | 228 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 13:14:51 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_TearOfTheGoddess -> Kha'Zix (i:6.0) | None | — | 242 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 13:14:55 | BUY XP | None | — | 238 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 13:15:18 | BUY XP | None | — | 248 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 13:15:22 | BUY XP | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 13:15:49 | COMPROU: Zyra (Custo 4 \| i:8.0) | None | — | 254 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 13:15:52 | MOVE Bench -> Board: Zyra (i:8.0) <-> Kha'Zix (i:6.0) | None | — | 254 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 13:16:17 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Caitlyn (i:4.0) | None | — | 267 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 13:16:20 | VENDEU: Caitlyn (i:4.0) | None | — | 269 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 13:16:44 | EQUIP_FROM_INVENTORY: TFT_Item_HextechGunblade -> Zyra (i:8.0) (tabuleiro slot 2) | None | — | 279 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 13:17:26 | EQUIP_FROM_INVENTORY: TFT_Item_Redemption -> Zyra (i:8.0) (tabuleiro slot 2) | None | — | 290 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 13:17:29 | MOVE Board -> Board: Leona (i:2.0) <-> Kobuko (i:2.0) | None | — | 290 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 13:17:55 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Leona (i:2.0) (tabuleiro slot 8) | None | — | 300 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 13:17:58 | MOVE Board -> Board: Hecarim (i:6.0) <-> Leona (i:2.0) | None | — | 300 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 13:18:24 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 309 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 13:18:27 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Leona (i:2.0) | None | — | 309 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 13:18:56 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 318 | 5 | — | — | 0.0000 |  |
| Jogador 7 | ? | 13:06:27 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | ? | 13:06:29 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | ? | 13:06:30 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 13:06:34 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 13:06:35 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 13:06:37 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 13:06:39 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 13:06:43 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 13:06:44 | MOVE Bench -> Board: Elise (i:4.0) <-> Kobuko (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 13:06:46 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 13:06:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 13:06:53 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Elise (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 13:06:54 | MOVE Bench -> Board: Elise (i:4.0) <-> Kobuko (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 13:06:58 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 13:07:03 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 13:07:05 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Kobuko (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 13:07:06 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_ChainVest -> Rek'Sai (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 13:07:08 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 13:07:14 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 13:07:16 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Kobuko (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 13:07:18 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Elise (i:4.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 13:07:29 | MOVE Bench -> Board: Elise (i:4.0) <-> Hecarim (i:6.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 13:07:32 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Kobuko (i:2.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 13:07:33 | PASSOU TURNO | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 13:07:42 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Elise (i:4.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 13:07:44 | MOVE Bench -> Board: Elise (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 13:07:46 | PASSOU TURNO | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 13:07:55 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Kobuko (i:2.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 13:07:57 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Hecarim (i:6.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 13:07:59 | PASSOU TURNO | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 13:08:10 | VENDEU: Hecarim (i:6.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 13:08:12 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 38 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 13:08:14 | VENDEU: Kog'Maw (i:6.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 13:08:25 | MOVE Board -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 13:08:44 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NeedlesslyLargeRod -> Elise (i:4.0) | None | — | 60 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 13:08:46 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 60 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 13:08:48 | MOVE Board -> Board: Elise (i:4.0) <-> Akali (i:2.0) | None | — | 60 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 13:09:00 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 13:09:02 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 13:09:04 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 13:09:17 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 13:09:39 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sejuani (i:4.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 13:09:42 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 13:09:44 | PASSOU TURNO | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 13:10:00 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Akali (i:2.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 13:10:02 | MOVE Bench -> Board: Akali (i:2.0) <-> Sejuani (i:4.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 13:10:05 | PASSOU TURNO | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 13:10:21 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 107 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 13:10:48 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Akali (i:2.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 13:10:51 | MOVE Bench -> Board: Akali (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 13:10:53 | PASSOU TURNO | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 13:11:11 | VENDEU: Rek'Sai (i:2.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 13:11:14 | EQUIP_FROM_INVENTORY: TFT_Item_RedBuff -> Fiddlesticks (i:6.0) (tabuleiro slot 2) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 13:11:32 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NegatronCloak -> Sejuani (i:4.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 13:11:35 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Sejuani (i:4.0) | None | — | 141 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 13:12:08 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 13:12:12 | MOVE Bench -> Board: Soraka (i:8.0) <-> Sejuani (i:4.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 13:12:34 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 155 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 13:12:38 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Soraka (i:8.0) | None | — | 155 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 13:12:58 | MOVE Bench -> Board: Soraka (i:8.0) <-> Fiddlesticks (i:6.0) | None | — | 165 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 13:13:22 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 13:13:58 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Soraka (i:8.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 13:14:02 | MOVE Bench -> Board: Soraka (i:8.0) <-> Fiddlesticks (i:6.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 13:14:24 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Akali (i:2.0) | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 13:14:28 | VENDEU: Akali (i:2.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 13:14:51 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 13:14:55 | MOVE Bench -> Board: Rengar (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 13:15:18 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Soraka (i:8.0) | None | — | 216 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 13:15:22 | MOVE Bench -> Board: Soraka (i:8.0) <-> Rengar (i:6.0) | None | — | 216 | 5 | — | — | 0.0000 |  |
| Jogador 8 | ? | 13:06:27 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | ? | 13:06:29 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | ? | 13:06:30 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 13:06:34 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 13:06:35 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 13:06:37 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 13:06:39 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 13:06:43 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 13:06:44 | VENDEU: Karma (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 13:06:46 | MOVE Board -> Board: Leona (i:2.0) <-> Rakan (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 13:06:47 | MOVE Board -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 13:06:48 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 13:06:53 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 13:06:54 | VENDEU: Rek'Sai (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 13:06:58 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 13:07:03 | VENDEU: Cascalho (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 13:07:05 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Rakan (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 13:07:06 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_TearOfTheGoddess -> Leona (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 13:07:08 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 13:07:14 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 13:07:16 | MOVE Bench -> Board: Krugue (i:6.0) <-> Rakan (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 13:07:18 | VENDEU: Rakan (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 13:07:29 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Krugue (i:6.0) (tabuleiro slot 11) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 13:07:32 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 13:07:33 | VENDEU: Cassiopeia (i:6.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 13:07:35 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 13:07:42 | VENDEU: Rubrivirim (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 13:07:44 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 13:07:46 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Krugue (i:6.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 13:07:55 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 13:07:57 | MOVE Bench -> Board: Leona (i:2.0) <-> Kha'Zix (i:6.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 13:07:59 | PASSOU TURNO | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 13:08:10 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Vazio | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 13:08:12 | PASSOU TURNO | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 13:08:25 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 13:08:44 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 13:08:46 | MOVE Bench -> Board: Leona (i:2.0) <-> Krugue (i:6.0) | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 13:08:48 | PASSOU TURNO | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 13:09:00 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vi (i:6.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 13:09:02 | MOVE Bench -> Board: Vi (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 13:09:04 | PASSOU TURNO | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 13:09:17 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Krugue (i:6.0) | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 13:09:39 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vi (i:6.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 13:09:42 | MOVE Bench -> Board: Vi (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 13:09:44 | PASSOU TURNO | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 13:10:00 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Leona (i:2.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 13:10:02 | MOVE Bench -> Board: Leona (i:2.0) <-> Vi (i:6.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 13:10:05 | PASSOU TURNO | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 13:10:21 | MOVE Bench -> Board: Vi (i:6.0) <-> Krugue (i:6.0) | None | — | 105 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 13:10:48 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 13:10:51 | MOVE Bench -> Board: Leona (i:2.0) <-> Vi (i:6.0) | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 13:10:53 | PASSOU TURNO | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 13:11:11 | MOVE Bench -> Board: Vi (i:6.0) <-> Krugue (i:6.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 13:11:14 | MOVE Bench -> Board: Krugue (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 13:11:32 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Vi (i:6.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 13:11:35 | MOVE Bench -> Board: Vi (i:6.0) <-> Vazio | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 13:12:08 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NeedlesslyLargeRod -> Kha'Zix (i:6.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 13:12:12 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_BFSword -> Kha'Zix (i:6.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 13:12:34 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 13:12:38 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 13:12:58 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Leona (i:2.0) | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 13:13:22 | MOVE Bench -> Board: Leona (i:2.0) <-> Fiddlesticks (i:6.0) | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 13:13:58 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 13:14:02 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Leona (i:2.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 13:14:24 | MOVE Bench -> Board: Leona (i:2.0) <-> Vi (i:6.0) | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 13:14:28 | MOVE Bench -> Board: Vi (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 197 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings de posição |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 31 | 31 | 155 | 31 | 21 | 75 | 0 | 21 |
| Jogador 2 | 28 | 28 | 140 | 28 | 19 | 71 | 0 | 26 |
| Jogador 3 | 26 | 26 | 130 | 26 | 17 | 65 | 0 | 24 |
| Jogador 4 | 33 | 33 | 165 | 33 | 30 | 78 | 0 | 13 |
| Jogador 5 | 34 | 34 | 170 | 34 | 19 | 84 | 0 | 50 |
| Jogador 6 | 34 | 34 | 170 | 34 | 21 | 84 | 0 | 36 |
| Jogador 7 | 28 | 28 | 140 | 28 | 18 | 69 | 0 | 18 |
| Jogador 8 | 26 | 26 | 130 | 26 | 17 | 66 | 0 | 12 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 75 | 75 | 75 | 0 | 69 | 0 | 75 | 75 | 75 | 15/9 |
| Jogador 2 | 71 | 71 | 71 | 0 | 66 | 0 | 71 | 71 | 71 | 15/9 |
| Jogador 3 | 65 | 65 | 65 | 0 | 59 | 0 | 65 | 65 | 65 | 10/5 |
| Jogador 4 | 78 | 78 | 78 | 0 | 71 | 0 | 78 | 78 | 78 | 11/5 |
| Jogador 5 | 84 | 84 | 84 | 0 | 74 | 0 | 84 | 84 | 84 | 21/15 |
| Jogador 6 | 84 | 84 | 84 | 0 | 74 | 0 | 84 | 84 | 84 | 15/8 |
| Jogador 7 | 69 | 69 | 69 | 0 | 63 | 0 | 69 | 69 | 69 | 10/4 |
| Jogador 8 | 66 | 66 | 66 | 0 | 61 | 0 | 66 | 66 | 66 | 12/6 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 10 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 13 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +24247863-54d4-4674-86e9-9a45609a440e / -— |
| Jogador 1 | 1-3 | 14 | SELL | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -24247863-54d4-4674-86e9-9a45609a440e |
| Jogador 1 | 1-3 | 15 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +04858dd1-2820-447e-b4f1-ff4bb624c6fa / -— |
| Jogador 1 | 1-3 | 16 | SELL | UNKNOWN | 100.0 | 3 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -04858dd1-2820-447e-b4f1-ff4bb624c6fa |
| Jogador 1 | 1-3 | 17 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +699bd379-c986-4107-9c35-eeb8b49cf182 / -— |
| Jogador 1 | 1-4 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 20 | BUY | UNKNOWN | 100.0 | 3 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f712c9f5-96de-4ff5-93b8-5cad16b3cb05 / -— |
| Jogador 1 | 1-4 | 21 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 5 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 23 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 24 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 25 | BUY | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3a74be8d-bf7c-4449-9f1b-d76521e73e6f / -— |
| Jogador 1 | 2-1 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 28 | BUY | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3a43ff36-dccd-49a7-92d8-0b01e739ea89 / -— |
| Jogador 1 | 2-2 | 29 | SELL | UNKNOWN | 100.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3a43ff36-dccd-49a7-92d8-0b01e739ea89 |
| Jogador 1 | 2-2 | 30 | BUY | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +56a8c7e1-c6a6-47e0-9a00-6416cf6f068f / -— |
| Jogador 1 | 2-3 | 32 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 33 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 34 | PASS | UNKNOWN | 94.0 | 4 | 17 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 37 | SELL | UNKNOWN | 89.0 | 4 | 24 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f712c9f5-96de-4ff5-93b8-5cad16b3cb05 |
| Jogador 1 | 2-4 | 38 | EQUIP_FROM_INVENTORY | UNKNOWN | 89.0 | 4 | 25 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 39 | EQUIP_FROM_INVENTORY | UNKNOWN | 89.0 | 4 | 25 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 41 | BUY | UNKNOWN | 89.0 | 4 | 33 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0c9ac713-08bd-4fa7-a94a-2ab70d7815ff / -— |
| Jogador 1 | 2-5 | 42 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 30 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 43 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 30 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 44 | PASS | UNKNOWN | 89.0 | 4 | 30 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 46 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 39 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 47 | BUY | UNKNOWN | 83.0 | 5 | 39 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +15893185-b1a5-4725-9e46-964e149ec287 / -— |
| Jogador 1 | 2-6 | 48 | SELL | UNKNOWN | 83.0 | 5 | 36 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -15893185-b1a5-4725-9e46-964e149ec287 |
| Jogador 1 | 2-7 | 50 | BUY | UNKNOWN | 83.0 | 5 | 49 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +07130d94-c79f-4052-b3e9-7f867421f01b / -— |
| Jogador 1 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 56 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 83.0 | 5 | 56 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 54 | PASS | UNKNOWN | 83.0 | 5 | 56 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 56 | MOVE_BENCH | UNKNOWN | 74.0 | 5 | 66 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 74.0 | 5 | 66 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 58 | PASS | UNKNOWN | 74.0 | 5 | 66 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 60 | MOVE_BENCH | UNKNOWN | 74.0 | 5 | 77 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 62 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 87 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 63 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 87 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 64 | PASS | UNKNOWN | 63.0 | 5 | 87 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 66 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 97 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 67 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 97 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 68 | PASS | UNKNOWN | 63.0 | 5 | 97 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 70 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 108 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 72 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 120 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 73 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 120 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 74 | PASS | UNKNOWN | 63.0 | 5 | 120 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 76 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 131 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 77 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 131 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 79 | MOVE_BENCH | UNKNOWN | 51.0 | 6 | 141 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 80 | MOVE_BENCH | UNKNOWN | 51.0 | 6 | 141 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 82 | BUY | UNKNOWN | 39.0 | 6 | 152 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +6388773b-0e99-40a9-8d68-895dcf16fce6 / -— |
| Jogador 1 | 4-3 | 83 | MOVE_BENCH | UNKNOWN | 39.0 | 6 | 149 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 85 | MOVE_BENCH | UNKNOWN | 28.0 | 6 | 160 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 86 | MOVE_BENCH | UNKNOWN | 28.0 | 6 | 160 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 28.0 | 6 | 171 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 90 | BUY | UNKNOWN | 28.0 | 6 | 182 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +4c1dab77-0e6d-401b-a341-40117b445957 / -— |
| Jogador 1 | 4-7 | 92 | SELL | UNKNOWN | 16.0 | 6 | 189 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ba82e61e-9068-4e02-b710-5419c194d2ff |
| Jogador 1 | 4-7 | 93 | SELL | UNKNOWN | 16.0 | 6 | 190 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4c1dab77-0e6d-401b-a341-40117b445957 |
| Jogador 1 | 5-1 | 95 | BUY | UNKNOWN | 16.0 | 6 | 203 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +ecf369a7-649e-45fe-ad90-8f29e1714fe6 / -— |
| Jogador 1 | 5-1 | 96 | CRAFT_AND_EQUIP | UNKNOWN | 16.0 | 6 | 199 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 98 | SELL | UNKNOWN | 16.0 | 6 | 210 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ecf369a7-649e-45fe-ad90-8f29e1714fe6 |
| Jogador 1 | 5-2 | 99 | BUY | UNKNOWN | 16.0 | 6 | 214 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +45ae38c5-7e69-41bb-9a93-f14db3af3587 / -— |
| Jogador 1 | 5-3 | 101 | SELL | UNKNOWN | 2.0 | 6 | 220 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -45ae38c5-7e69-41bb-9a93-f14db3af3587 |
| Jogador 1 | 5-3 | 102 | BUY | UNKNOWN | 2.0 | 6 | 224 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +8b8aaa92-8fe0-46ad-857e-af3bae9b26a4 / -— |
| Jogador 1 | 5-4 | 104 | MOVE_BENCH | UNKNOWN | 2.0 | 6 | 232 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 105 | MOVE_BENCH | UNKNOWN | 2.0 | 6 | 232 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 107 | MOVE_BENCH | UNKNOWN | 2.0 | 6 | 242 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 108 | MOVE_BENCH | UNKNOWN | 2.0 | 6 | 242 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 110 | MOVE_BENCH | UNKNOWN | 2.0 | 6 | 254 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 1 | SELL | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 |
| Jogador 2 | 1-1 | 2 | BUY | UNKNOWN | 100.0 | 2 | 1 | 0 | 0.0 | —/— | BUY, PASS | True | True | 0.0 | 0.0 | 0.0 | +2f83d3d4-5487-4aa7-8831-52a3e3a9035e / -— |
| Jogador 2 | 1-1 | 3 | SELL | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -2f83d3d4-5487-4aa7-8831-52a3e3a9035e |
| Jogador 2 | 1-1 | 4 | BUY | UNKNOWN | 100.0 | 2 | 1 | 0 | 0.0 | —/— | BUY, PASS | True | True | 0.0 | 0.0 | 0.0 | +c244eedf-de92-4fd9-af9a-8dbde57c5d60 / -— |
| Jogador 2 | 1-1 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 8 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e0168c63-e704-4dde-8311-b514c6f4093b / -— |
| Jogador 2 | 1-2 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 10 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +31859418-d0b3-4ff0-b880-a727d7e6ec42 / -— |
| Jogador 2 | 1-2 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 13 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +de00430a-8a57-423c-887c-317d53c2cdd3 / -— |
| Jogador 2 | 1-3 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 16 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 21 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 25 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 28 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 29 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 30 | BUY | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +561fb9a8-e987-4935-b11c-6c6104ced65d / -— |
| Jogador 2 | 2-3 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 33 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 19 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 34 | PASS | UNKNOWN | 100.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 28 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 38 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 28 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 39 | PASS | UNKNOWN | 100.0 | 4 | 28 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 41 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 36 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 42 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 36 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 43 | PASS | UNKNOWN | 100.0 | 4 | 36 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 46 | SELL | UNKNOWN | 100.0 | 5 | 46 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -31859418-d0b3-4ff0-b880-a727d7e6ec42 |
| Jogador 2 | 2-6 | 47 | BUY | UNKNOWN | 100.0 | 5 | 47 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +97fc5647-5995-4f21-aa03-13454546919a / -— |
| Jogador 2 | 2-6 | 48 | SELL | UNKNOWN | 100.0 | 5 | 44 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -97fc5647-5995-4f21-aa03-13454546919a |
| Jogador 2 | 2-7 | 50 | BUY | UNKNOWN | 93.0 | 5 | 56 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +729ccd5b-adc5-4bca-9523-dcb532e93ecb / -— |
| Jogador 2 | 3-1 | 52 | CRAFT_AND_EQUIP | UNKNOWN | 93.0 | 5 | 63 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 53 | BUY | UNKNOWN | 93.0 | 5 | 63 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e8c696ca-2d5c-4eb0-a8f4-55decc1e21f5 / -— |
| Jogador 2 | 3-1 | 54 | SELL | UNKNOWN | 93.0 | 5 | 60 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -e8c696ca-2d5c-4eb0-a8f4-55decc1e21f5 |
| Jogador 2 | 3-2 | 56 | BUY | UNKNOWN | 93.0 | 5 | 74 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f0f7bd0a-19e6-44d8-a0e2-e4e4dc2b9e68 / -— |
| Jogador 2 | 3-2 | 57 | SELL | UNKNOWN | 93.0 | 5 | 73 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f0f7bd0a-19e6-44d8-a0e2-e4e4dc2b9e68 |
| Jogador 2 | 3-2 | 58 | BUY | UNKNOWN | 93.0 | 5 | 74 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e6614d74-9c11-4502-8719-4d49167f44ab / -— |
| Jogador 2 | 3-3 | 60 | MOVE_BENCH | UNKNOWN | 93.0 | 5 | 85 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 62 | MOVE_BENCH | UNKNOWN | 93.0 | 5 | 97 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 63 | SELL | UNKNOWN | 93.0 | 5 | 97 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -561fb9a8-e987-4935-b11c-6c6104ced65d |
| Jogador 2 | 3-4 | 64 | BUY | UNKNOWN | 93.0 | 5 | 99 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ff0d9869-c346-4210-be85-1e802a25dd8b / -— |
| Jogador 2 | 3-5 | 66 | MOVE_BENCH | UNKNOWN | 93.0 | 5 | 108 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 67 | MOVE_BENCH | UNKNOWN | 93.0 | 5 | 108 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 68 | PASS | UNKNOWN | 93.0 | 5 | 108 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 70 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 118 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 72 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 129 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 73 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 129 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 74 | PASS | UNKNOWN | 84.0 | 5 | 129 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 76 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 139 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 77 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 139 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 79 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 149 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 73.0 | 6 | 149 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 82 | CRAFT_AND_EQUIP | UNKNOWN | 63.0 | 6 | 160 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 83 | MOVE_BOARD | UNKNOWN | 63.0 | 6 | 160 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 85 | BUY | UNKNOWN | 50.0 | 6 | 171 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e1867f53-f97a-4c7a-bce3-24aa037ce27f / -— |
| Jogador 2 | 4-4 | 86 | SELL | UNKNOWN | 50.0 | 6 | 169 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -e1867f53-f97a-4c7a-bce3-24aa037ce27f |
| Jogador 2 | 4-5 | 88 | BUY | UNKNOWN | 50.0 | 6 | 182 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d1f19609-8b5f-489d-a2cf-d015fe7ed27e / -— |
| Jogador 2 | 4-6 | 90 | SELL | UNKNOWN | 37.0 | 6 | 190 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -d1f19609-8b5f-489d-a2cf-d015fe7ed27e |
| Jogador 2 | 4-7 | 92 | BUY | UNKNOWN | 37.0 | 6 | 204 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +68301141-c9f1-4303-9775-753520772836 / -— |
| Jogador 2 | 4-7 | 93 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 202 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 95 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 212 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 96 | MOVE_BENCH | UNKNOWN | 37.0 | 6 | 212 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 98 | MOVE_BENCH | UNKNOWN | 22.0 | 6 | 222 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 99 | MOVE_BENCH | UNKNOWN | 22.0 | 6 | 222 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 101 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 233 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 102 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 233 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 8 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 10 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +bdef75b2-081b-43df-9efb-fc0bc5ee2935 / -— |
| Jogador 3 | 1-2 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 13 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +405de1b8-45c1-4b7f-b044-f12b819507c3 / -— |
| Jogador 3 | 1-3 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 16 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 19 | SELL | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -bdef75b2-081b-43df-9efb-fc0bc5ee2935 |
| Jogador 3 | 1-4 | 20 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ab6084b0-65df-4a70-8591-687b320d98b6 / -— |
| Jogador 3 | 1-4 | 21 | SELL | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ab6084b0-65df-4a70-8591-687b320d98b6 |
| Jogador 3 | 2-1 | 23 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +c70251e8-af44-4466-808f-d49e9e5f57e9 / -— |
| Jogador 3 | 2-1 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 25 | SELL | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -405de1b8-45c1-4b7f-b044-f12b819507c3 |
| Jogador 3 | 2-1 | 26 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +70d8224e-5996-4629-b4f6-761ef5f01525 / -— |
| Jogador 3 | 2-2 | 28 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 12 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 29 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 12 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 30 | BUY | UNKNOWN | 100.0 | 4 | 12 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +8a68772c-3f02-4f2e-882b-4fa69fbb6750 / -— |
| Jogador 3 | 2-3 | 32 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 14 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 33 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 14 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 34 | PASS | UNKNOWN | 96.0 | 4 | 14 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 37 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 21 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 38 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 21 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 39 | PASS | UNKNOWN | 96.0 | 4 | 21 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 41 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 28 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 42 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 28 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 43 | PASS | UNKNOWN | 96.0 | 4 | 28 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 46 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 37 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 47 | BUY | UNKNOWN | 96.0 | 5 | 37 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d97b6383-1870-48d1-a9b8-6a8ce153c9ce / -— |
| Jogador 3 | 2-6 | 48 | SELL | UNKNOWN | 96.0 | 5 | 35 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -d97b6383-1870-48d1-a9b8-6a8ce153c9ce |
| Jogador 3 | 2-7 | 50 | BUY | UNKNOWN | 96.0 | 5 | 47 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +79786887-d318-4836-b2f0-c0f03e86cbe5 / -— |
| Jogador 3 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 54 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 54 | PASS | UNKNOWN | 96.0 | 5 | 54 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 56 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 64 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 64 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 58 | PASS | UNKNOWN | 86.0 | 5 | 64 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 60 | MOVE_BENCH | UNKNOWN | 76.0 | 5 | 75 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 62 | MOVE_BENCH | UNKNOWN | 66.0 | 5 | 86 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 63 | MOVE_BENCH | UNKNOWN | 66.0 | 5 | 86 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 64 | PASS | UNKNOWN | 66.0 | 5 | 86 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 66 | MOVE_BENCH | UNKNOWN | 66.0 | 5 | 97 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 67 | MOVE_BENCH | UNKNOWN | 66.0 | 5 | 97 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 68 | PASS | UNKNOWN | 66.0 | 5 | 97 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 70 | MOVE_BENCH | UNKNOWN | 66.0 | 5 | 108 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 72 | MOVE_BENCH | UNKNOWN | 55.0 | 5 | 118 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 73 | MOVE_BENCH | UNKNOWN | 55.0 | 5 | 118 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 74 | PASS | UNKNOWN | 55.0 | 5 | 118 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 76 | MOVE_BENCH | UNKNOWN | 55.0 | 5 | 128 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 77 | MOVE_BENCH | UNKNOWN | 55.0 | 5 | 128 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 79 | MOVE_BENCH | UNKNOWN | 55.0 | 6 | 139 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 80 | MOVE_BOARD | UNKNOWN | 55.0 | 6 | 139 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 82 | MOVE_BOARD | UNKNOWN | 44.0 | 6 | 149 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 83 | MOVE_BOARD | UNKNOWN | 44.0 | 6 | 149 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 85 | CRAFT_AND_EQUIP | UNKNOWN | 33.0 | 6 | 160 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 86 | CRAFT_AND_EQUIP | UNKNOWN | 33.0 | 6 | 160 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 33.0 | 6 | 171 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 90 | BUY | UNKNOWN | 21.0 | 6 | 182 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +cba152f4-af54-4d82-a35d-67aa165174be / -— |
| Jogador 3 | 4-7 | 92 | MOVE_BENCH | UNKNOWN | 10.0 | 6 | 190 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 93 | MOVE_BENCH | UNKNOWN | 10.0 | 6 | 190 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 95 | SELL | UNKNOWN | 10.0 | 6 | 201 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8a68772c-3f02-4f2e-882b-4fa69fbb6750 |
| Jogador 3 | 5-1 | 96 | CRAFT_AND_EQUIP | UNKNOWN | 10.0 | 6 | 204 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 8 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +95829f2e-ad17-448d-a385-fdcf81872dc8 / -— |
| Jogador 4 | 1-2 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 10 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +75da0978-cc05-4bcc-aefd-fb265a4c80c3 / -— |
| Jogador 4 | 1-2 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 13 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +a19fc47b-fc81-49b2-bc25-d25d58b8deef / -— |
| Jogador 4 | 1-3 | 14 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -a19fc47b-fc81-49b2-bc25-d25d58b8deef |
| Jogador 4 | 1-3 | 15 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 16 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 17 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 19 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +df71e10d-846b-4b12-8eb4-53633834303f / -— |
| Jogador 4 | 1-4 | 20 | SELL | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -df71e10d-846b-4b12-8eb4-53633834303f |
| Jogador 4 | 1-4 | 21 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4fbb2e46-1524-47c6-85a1-79266fd4da28 / -— |
| Jogador 4 | 2-1 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 25 | PASS | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 28 | BUY | UNKNOWN | 95.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +4e00fb2f-75c1-4580-bd09-cb73c31af01f / -— |
| Jogador 4 | 2-2 | 29 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 30 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 32 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 17 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 33 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 17 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 34 | PASS | UNKNOWN | 95.0 | 4 | 17 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 37 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 23 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 38 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 23 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 39 | PASS | UNKNOWN | 89.0 | 4 | 23 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 41 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 30 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 42 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 30 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 43 | PASS | UNKNOWN | 89.0 | 4 | 30 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 46 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 39 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 47 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 39 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 48 | PASS | UNKNOWN | 84.0 | 5 | 39 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 50 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 48 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 52 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 58 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 53 | CRAFT_AND_EQUIP | UNKNOWN | 77.0 | 5 | 58 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 54 | CRAFT_AND_EQUIP | UNKNOWN | 77.0 | 5 | 58 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 56 | CRAFT_AND_EQUIP | UNKNOWN | 77.0 | 5 | 69 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 57 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 69 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 58 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 69 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 60 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 81 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 62 | MOVE_BOARD | UNKNOWN | 67.0 | 5 | 91 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 63 | MOVE_BOARD | UNKNOWN | 67.0 | 5 | 91 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 64 | PASS | UNKNOWN | 67.0 | 5 | 91 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 66 | BUY | UNKNOWN | 67.0 | 5 | 101 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +fe6546c3-86ef-40e1-aa7e-ff7e400fe628 / -— |
| Jogador 4 | 3-5 | 67 | SELL | UNKNOWN | 67.0 | 5 | 99 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -fe6546c3-86ef-40e1-aa7e-ff7e400fe628 |
| Jogador 4 | 3-5 | 68 | BUY | UNKNOWN | 67.0 | 5 | 101 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +62b9f2fe-f0ec-474d-9b5d-1c589c8fa2b2 / -— |
| Jogador 4 | 3-6 | 70 | MOVE_BENCH | UNKNOWN | 57.0 | 5 | 110 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 72 | MOVE_BENCH | UNKNOWN | 57.0 | 5 | 121 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 73 | MOVE_BENCH | UNKNOWN | 57.0 | 5 | 121 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 74 | PASS | UNKNOWN | 57.0 | 5 | 121 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 76 | MOVE_BENCH | UNKNOWN | 57.0 | 5 | 131 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 77 | MOVE_BENCH | UNKNOWN | 57.0 | 5 | 131 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 79 | SELL | UNKNOWN | 47.0 | 6 | 141 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -9614eae9-6f31-48db-a3be-9b4b2c5034c8 |
| Jogador 4 | 4-2 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 47.0 | 6 | 142 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 82 | CRAFT_AND_EQUIP | UNKNOWN | 47.0 | 6 | 153 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 83 | MOVE_BOARD | UNKNOWN | 47.0 | 6 | 153 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 85 | BUY | UNKNOWN | 47.0 | 6 | 165 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +29a44465-8a09-49e7-abfc-a27e987543f1 / -— |
| Jogador 4 | 4-4 | 86 | SELL | UNKNOWN | 47.0 | 6 | 163 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -29a44465-8a09-49e7-abfc-a27e987543f1 |
| Jogador 4 | 4-5 | 88 | BUY | UNKNOWN | 47.0 | 6 | 176 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +9d2d95f2-c079-43eb-a4cd-37b224a473a8 / -— |
| Jogador 4 | 4-6 | 90 | BUY | UNKNOWN | 47.0 | 6 | 185 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +99182042-c4b9-4801-b66a-1f4432d301f3 / -— |
| Jogador 4 | 4-7 | 92 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 194 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 93 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 194 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 95 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 205 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 96 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 205 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 98 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 218 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 99 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 218 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 101 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 232 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 102 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 232 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 104 | MOVE_BENCH | UNKNOWN | 33.0 | 6 | 242 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 105 | MOVE_BENCH | UNKNOWN | 33.0 | 6 | 242 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 107 | MOVE_BENCH | UNKNOWN | 33.0 | 6 | 252 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 108 | MOVE_BENCH | UNKNOWN | 33.0 | 6 | 252 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 110 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 263 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 112 | MOVE_BENCH | UNKNOWN | 4.0 | 6 | 274 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 113 | MOVE_BENCH | UNKNOWN | 4.0 | 6 | 274 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 115 | CRAFT_AND_EQUIP | UNKNOWN | 4.0 | 6 | 285 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 116 | CRAFT_AND_EQUIP | UNKNOWN | 4.0 | 6 | 285 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 8 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +df7d3860-9b2e-45ed-b564-281d95e64e82 / -— |
| Jogador 5 | 1-2 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 10 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 11 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 13 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7098795b-11bf-4b73-837a-87f5d8aece4c / -— |
| Jogador 5 | 1-3 | 14 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -7098795b-11bf-4b73-837a-87f5d8aece4c |
| Jogador 5 | 1-3 | 15 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4a7ac9c5-c110-4566-80e5-25d9e6033799 / -— |
| Jogador 5 | 1-3 | 16 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -4a7ac9c5-c110-4566-80e5-25d9e6033799 |
| Jogador 5 | 1-3 | 17 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +05bab539-ccde-4173-a658-22c50c34f59b / -— |
| Jogador 5 | 1-4 | 19 | SELL | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -05bab539-ccde-4173-a658-22c50c34f59b |
| Jogador 5 | 1-4 | 20 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4c71fb0c-00db-4e1e-8563-2ca901248b7f / -— |
| Jogador 5 | 1-4 | 21 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 23 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 24 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 25 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 26 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 28 | BUY | UNKNOWN | 95.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +9bb3da58-fe6f-4298-8529-859cceb4857e / -— |
| Jogador 5 | 2-2 | 29 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 30 | MOVE_BOARD | UNKNOWN | 95.0 | 4 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 32 | MOVE_BOARD | UNKNOWN | 95.0 | 4 | 16 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 33 | BUY | UNKNOWN | 95.0 | 4 | 16 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0da2c93c-0c62-4fe0-94ff-688f086141e3 / -— |
| Jogador 5 | 2-3 | 34 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 15 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 35 | SELL | UNKNOWN | 95.0 | 4 | 15 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -4c71fb0c-00db-4e1e-8563-2ca901248b7f |
| Jogador 5 | 2-4 | 37 | EQUIP_FROM_INVENTORY | UNKNOWN | 89.0 | 4 | 23 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 38 | EQUIP_FROM_INVENTORY | UNKNOWN | 89.0 | 4 | 23 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 39 | BUY | UNKNOWN | 89.0 | 4 | 23 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0f1b15a2-9978-4691-a15e-483ccd03db7f / -— |
| Jogador 5 | 2-5 | 41 | SELL | UNKNOWN | 89.0 | 4 | 27 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -0f1b15a2-9978-4691-a15e-483ccd03db7f |
| Jogador 5 | 2-5 | 42 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 30 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 43 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 30 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 44 | PASS | UNKNOWN | 89.0 | 4 | 30 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 46 | BUY | UNKNOWN | 84.0 | 5 | 39 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ae570779-3ae8-49b3-acdb-607fc512fcea / -— |
| Jogador 5 | 2-6 | 47 | SELL | UNKNOWN | 84.0 | 5 | 37 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ae570779-3ae8-49b3-acdb-607fc512fcea |
| Jogador 5 | 2-6 | 48 | BUY | UNKNOWN | 84.0 | 5 | 39 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +53312511-4e10-4904-82c0-8a8e69c039cd / -— |
| Jogador 5 | 2-7 | 50 | MOVE_BOARD | UNKNOWN | 84.0 | 5 | 47 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 52 | CRAFT_AND_EQUIP | UNKNOWN | 84.0 | 5 | 56 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 53 | MOVE_BOARD | UNKNOWN | 84.0 | 5 | 56 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 54 | MOVE_BOARD | UNKNOWN | 84.0 | 5 | 56 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 56 | MOVE_BOARD | UNKNOWN | 74.0 | 5 | 66 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 57 | MOVE_BOARD | UNKNOWN | 74.0 | 5 | 66 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 58 | PASS | UNKNOWN | 74.0 | 5 | 66 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 60 | MOVE_BOARD | UNKNOWN | 65.0 | 5 | 77 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 62 | MOVE_BOARD | UNKNOWN | 65.0 | 5 | 88 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 63 | MOVE_BOARD | UNKNOWN | 65.0 | 5 | 88 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 64 | PASS | UNKNOWN | 65.0 | 5 | 88 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 66 | MOVE_BOARD | UNKNOWN | 65.0 | 5 | 98 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 67 | MOVE_BOARD | UNKNOWN | 65.0 | 5 | 98 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 68 | PASS | UNKNOWN | 65.0 | 5 | 98 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 70 | MOVE_BOARD | UNKNOWN | 54.0 | 5 | 108 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 72 | MOVE_BOARD | UNKNOWN | 43.0 | 5 | 119 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 73 | MOVE_BOARD | UNKNOWN | 43.0 | 5 | 119 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 74 | PASS | UNKNOWN | 43.0 | 5 | 119 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 76 | MOVE_BOARD | UNKNOWN | 43.0 | 5 | 130 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 77 | MOVE_BOARD | UNKNOWN | 43.0 | 5 | 130 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 79 | CRAFT_AND_EQUIP | UNKNOWN | 43.0 | 6 | 141 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 43.0 | 6 | 141 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 82 | MOVE_BOARD | UNKNOWN | 43.0 | 6 | 153 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 83 | MOVE_BOARD | UNKNOWN | 43.0 | 6 | 153 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 85 | BUY | UNKNOWN | 43.0 | 6 | 165 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ad19ac66-9f86-4c29-8ae7-7222164aece1 / -— |
| Jogador 5 | 4-4 | 86 | SELL | UNKNOWN | 43.0 | 6 | 163 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ad19ac66-9f86-4c29-8ae7-7222164aece1 |
| Jogador 5 | 4-5 | 88 | BUY | UNKNOWN | 43.0 | 6 | 176 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +8d6123c4-0ba0-4ff7-b01b-57c4f9e8780e / -— |
| Jogador 5 | 4-6 | 90 | BUY | UNKNOWN | 43.0 | 6 | 186 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +241a8a03-6e6f-4a9a-8550-e9154f3e1e76 / -— |
| Jogador 5 | 4-7 | 92 | SELL | UNKNOWN | 43.0 | 6 | 196 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -241a8a03-6e6f-4a9a-8550-e9154f3e1e76 |
| Jogador 5 | 4-7 | 93 | BUY | UNKNOWN | 43.0 | 6 | 199 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +a3def045-2a10-4672-a6d6-255c40fd1c90 / -— |
| Jogador 5 | 5-1 | 95 | SELL | UNKNOWN | 43.0 | 6 | 207 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -a3def045-2a10-4672-a6d6-255c40fd1c90 |
| Jogador 5 | 5-1 | 96 | CRAFT_AND_EQUIP | UNKNOWN | 43.0 | 6 | 211 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 98 | CRAFT_AND_EQUIP | UNKNOWN | 29.0 | 6 | 221 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 99 | BUY | UNKNOWN | 29.0 | 6 | 221 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c7762d7d-bcfa-4694-a3fc-038d7242207f / -— |
| Jogador 5 | 5-3 | 101 | SELL | UNKNOWN | 29.0 | 6 | 229 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c7762d7d-bcfa-4694-a3fc-038d7242207f |
| Jogador 5 | 5-3 | 102 | BUY | UNKNOWN | 29.0 | 6 | 232 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d5c73756-6784-44e9-b521-5c61db813319 / -— |
| Jogador 5 | 5-4 | 104 | SELL | UNKNOWN | 29.0 | 6 | 242 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -d5c73756-6784-44e9-b521-5c61db813319 |
| Jogador 5 | 5-4 | 105 | BUY | UNKNOWN | 29.0 | 6 | 244 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3faf4ab2-44b3-4779-985b-658c64791c28 / -— |
| Jogador 5 | 5-5 | 107 | SELL | UNKNOWN | 29.0 | 6 | 252 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3faf4ab2-44b3-4779-985b-658c64791c28 |
| Jogador 5 | 5-5 | 108 | BUY | UNKNOWN | 29.0 | 6 | 255 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +407092ea-3a14-4555-9ebd-64a36c41d1d0 / -— |
| Jogador 5 | 5-6 | 110 | SELL | UNKNOWN | 29.0 | 6 | 263 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -407092ea-3a14-4555-9ebd-64a36c41d1d0 |
| Jogador 5 | 5-7 | 112 | BUY | UNKNOWN | 29.0 | 6 | 279 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b58c0c0e-9c6f-4977-91d1-177b7113c439 / -— |
| Jogador 5 | 5-7 | 113 | SELL | UNKNOWN | 29.0 | 6 | 276 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -b58c0c0e-9c6f-4977-91d1-177b7113c439 |
| Jogador 5 | 6-1 | 115 | EQUIP_FROM_INVENTORY | UNKNOWN | 29.0 | 6 | 290 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 6-1 | 116 | BUY | UNKNOWN | 29.0 | 6 | 290 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7d8564c6-8151-4e04-b028-2121cb064215 / -— |
| Jogador 5 | 6-2 | 118 | SELL | UNKNOWN | 29.0 | 6 | 297 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -7d8564c6-8151-4e04-b028-2121cb064215 |
| Jogador 5 | 6-2 | 119 | MOVE_BOARD | UNKNOWN | 29.0 | 6 | 301 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 6-3 | 121 | BUY | UNKNOWN | 11.0 | 6 | 311 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +63c47a3f-6712-4cfa-9376-6140da170089 / -— |
| Jogador 6 | 1-1 | 1 | SELL | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -698cc451-66f5-4a58-901b-20de596311c9 |
| Jogador 6 | 1-1 | 2 | BUY | UNKNOWN | 100.0 | 2 | 1 | 0 | 0.0 | —/— | BUY, PASS | True | True | 0.0 | 0.0 | 0.0 | +f89dac54-0abb-4bdb-98ed-62148673127c / -— |
| Jogador 6 | 1-1 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 5 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 8 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 / -— |
| Jogador 6 | 1-2 | 9 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 |
| Jogador 6 | 1-2 | 10 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c733a654-69b5-4b02-979e-21ef1dd5d04b / -— |
| Jogador 6 | 1-2 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 13 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 / -— |
| Jogador 6 | 1-3 | 14 | SELL | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 |
| Jogador 6 | 1-3 | 15 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f29b0444-8dd6-44a6-9a04-824febf737a0 / -— |
| Jogador 6 | 1-3 | 16 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 17 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +6a01f661-884f-4c25-9dbe-384a6fe3a5e6 / -— |
| Jogador 6 | 1-4 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 21 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 25 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 28 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 29 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 30 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 32 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 33 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 34 | PASS | UNKNOWN | 89.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 37 | BUY | UNKNOWN | 89.0 | 4 | 27 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +a1c62c5f-385c-49ba-ac65-9dff28493faf / -— |
| Jogador 6 | 2-4 | 38 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 24 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 39 | SELL | UNKNOWN | 89.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c733a654-69b5-4b02-979e-21ef1dd5d04b |
| Jogador 6 | 2-5 | 41 | BUY | UNKNOWN | 89.0 | 4 | 32 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c7d30607-e33e-4e6e-902a-3fd37223a8de / -— |
| Jogador 6 | 2-5 | 42 | SELL | UNKNOWN | 89.0 | 4 | 30 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c7d30607-e33e-4e6e-902a-3fd37223a8de |
| Jogador 6 | 2-5 | 43 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 32 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 44 | BUY | UNKNOWN | 89.0 | 4 | 32 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f957e607-dd51-492b-9186-252da4e0c12f / -— |
| Jogador 6 | 2-6 | 46 | SELL | UNKNOWN | 89.0 | 5 | 41 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f957e607-dd51-492b-9186-252da4e0c12f |
| Jogador 6 | 2-6 | 47 | BUY | UNKNOWN | 89.0 | 5 | 42 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +2938180d-94e5-4bb7-832e-baa51f820ba2 / -— |
| Jogador 6 | 2-6 | 48 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 39 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 50 | MOVE_BOARD | UNKNOWN | 83.0 | 5 | 47 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 52 | CRAFT_AND_EQUIP | UNKNOWN | 83.0 | 5 | 56 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 53 | MOVE_BOARD | UNKNOWN | 83.0 | 5 | 56 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 54 | MOVE_BOARD | UNKNOWN | 83.0 | 5 | 56 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 56 | MOVE_BOARD | UNKNOWN | 73.0 | 5 | 67 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 57 | MOVE_BOARD | UNKNOWN | 73.0 | 5 | 67 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 58 | PASS | UNKNOWN | 73.0 | 5 | 67 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 60 | MOVE_BOARD | UNKNOWN | 73.0 | 5 | 78 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 62 | BUY | UNKNOWN | 73.0 | 5 | 90 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d056a271-6a74-4e71-bde6-087b97d2c527 / -— |
| Jogador 6 | 3-4 | 63 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 87 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 64 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 87 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 66 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 98 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 67 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 98 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 68 | PASS | UNKNOWN | 73.0 | 5 | 98 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 70 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 110 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 72 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 122 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 73 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 122 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 74 | PASS | UNKNOWN | 73.0 | 5 | 122 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 76 | CRAFT_AND_EQUIP | UNKNOWN | 73.0 | 5 | 133 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 77 | CRAFT_AND_EQUIP | UNKNOWN | 73.0 | 5 | 133 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 79 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 146 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 80 | PASS | UNKNOWN | 73.0 | 6 | 146 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 82 | BUY | UNKNOWN | 73.0 | 6 | 160 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +03e5f6e4-e80d-49c1-b5bb-e5b158d96f51 / -— |
| Jogador 6 | 4-3 | 83 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 156 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 85 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 170 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 86 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 170 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 88 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 183 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 90 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 197 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 92 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 211 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 93 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 211 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 95 | SELL | UNKNOWN | 73.0 | 6 | 224 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -03e5f6e4-e80d-49c1-b5bb-e5b158d96f51 |
| Jogador 6 | 5-1 | 96 | CRAFT_AND_EQUIP | UNKNOWN | 73.0 | 6 | 228 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 98 | CRAFT_AND_EQUIP | UNKNOWN | 73.0 | 6 | 242 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 99 | BUY_XP | UNKNOWN | 73.0 | 6 | 242 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 101 | BUY_XP | UNKNOWN | 73.0 | 6 | 252 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 102 | BUY_XP | UNKNOWN | 73.0 | 6 | 248 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 104 | BUY | UNKNOWN | 73.0 | 6 | 258 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +8da82a9e-0746-43e1-81c3-fa22ec3bb863 / -— |
| Jogador 6 | 5-4 | 105 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 254 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 107 | MOVE_BENCH | UNKNOWN | 73.0 | 6 | 267 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 108 | SELL | UNKNOWN | 73.0 | 6 | 267 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f29b0444-8dd6-44a6-9a04-824febf737a0 |
| Jogador 6 | 5-6 | 110 | EQUIP_FROM_INVENTORY | UNKNOWN | 58.0 | 6 | 279 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 112 | EQUIP_FROM_INVENTORY | UNKNOWN | 58.0 | 7 | 290 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 113 | MOVE_BOARD | UNKNOWN | 58.0 | 7 | 290 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 115 | EQUIP_FROM_INVENTORY | UNKNOWN | 58.0 | 7 | 300 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 116 | MOVE_BOARD | UNKNOWN | 58.0 | 7 | 300 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 118 | BUY | UNKNOWN | 58.0 | 7 | 312 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +bfe7ca8a-6e89-4673-b142-262e012398a9 / -— |
| Jogador 6 | 6-2 | 119 | MOVE_BENCH | UNKNOWN | 58.0 | 7 | 309 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 121 | BUY | UNKNOWN | 58.0 | 7 | 321 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d79de824-d9b2-4dfb-a7be-a359b416aea1 / -— |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 8 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b21d3fc8-71ce-4669-b0ba-931c6e11cb69 / -— |
| Jogador 7 | 1-2 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 10 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +00a1ebb3-acfd-44df-9190-4f51a47d48c7 / -— |
| Jogador 7 | 1-2 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 13 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +42edb83f-b613-45e2-95e2-d603ddf9d104 / -— |
| Jogador 7 | 1-3 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 16 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 21 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 24 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 25 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 26 | PASS | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 28 | BUY | UNKNOWN | 96.0 | 4 | 12 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0cf5c315-d2f3-4854-a95b-07912b83ea81 / -— |
| Jogador 7 | 2-2 | 29 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 30 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 32 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 33 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 34 | PASS | UNKNOWN | 96.0 | 4 | 16 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 37 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 22 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 38 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 22 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 39 | PASS | UNKNOWN | 91.0 | 4 | 22 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 41 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 29 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 42 | MOVE_BENCH | UNKNOWN | 91.0 | 4 | 29 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 43 | PASS | UNKNOWN | 91.0 | 4 | 29 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 46 | SELL | UNKNOWN | 91.0 | 5 | 38 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -0cf5c315-d2f3-4854-a95b-07912b83ea81 |
| Jogador 7 | 2-6 | 47 | BUY | UNKNOWN | 91.0 | 5 | 41 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +6c691ca5-c042-46de-8d64-493514f2d793 / -— |
| Jogador 7 | 2-6 | 48 | SELL | UNKNOWN | 91.0 | 5 | 38 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -6c691ca5-c042-46de-8d64-493514f2d793 |
| Jogador 7 | 2-7 | 50 | MOVE_BOARD | UNKNOWN | 86.0 | 5 | 50 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 52 | CRAFT_AND_EQUIP | UNKNOWN | 86.0 | 5 | 60 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 53 | MOVE_BOARD | UNKNOWN | 86.0 | 5 | 60 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 54 | MOVE_BOARD | UNKNOWN | 86.0 | 5 | 60 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 56 | BUY | UNKNOWN | 86.0 | 5 | 71 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +46320c4e-6bc0-49d6-b150-be378fa422cf / -— |
| Jogador 7 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 69 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 58 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 69 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 60 | BUY | UNKNOWN | 75.0 | 5 | 79 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f116ca4e-dbe8-457e-83a5-958525aa384a / -— |
| Jogador 7 | 3-4 | 62 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 87 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 63 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 87 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 64 | PASS | UNKNOWN | 75.0 | 5 | 87 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 66 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 97 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 67 | MOVE_BENCH | UNKNOWN | 75.0 | 5 | 97 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 68 | PASS | UNKNOWN | 75.0 | 5 | 97 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 70 | MOVE_BENCH | UNKNOWN | 65.0 | 5 | 107 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 72 | MOVE_BENCH | UNKNOWN | 55.0 | 5 | 118 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 73 | MOVE_BENCH | UNKNOWN | 55.0 | 5 | 118 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 74 | PASS | UNKNOWN | 55.0 | 5 | 118 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 76 | SELL | UNKNOWN | 55.0 | 5 | 129 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -b21d3fc8-71ce-4669-b0ba-931c6e11cb69 |
| Jogador 7 | 4-1 | 77 | EQUIP_FROM_INVENTORY | UNKNOWN | 55.0 | 5 | 130 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 79 | CRAFT_AND_EQUIP | UNKNOWN | 55.0 | 6 | 141 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 55.0 | 6 | 141 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 82 | BUY | UNKNOWN | 43.0 | 6 | 151 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +80c51b33-0a85-4f21-a797-9551aa10760f / -— |
| Jogador 7 | 4-3 | 83 | MOVE_BENCH | UNKNOWN | 43.0 | 6 | 147 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 85 | BUY | UNKNOWN | 43.0 | 6 | 158 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +17170204-1921-4cf1-b92b-cc73bb0701ea / -— |
| Jogador 7 | 4-4 | 86 | MOVE_BENCH | UNKNOWN | 43.0 | 6 | 155 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 88 | MOVE_BENCH | UNKNOWN | 43.0 | 6 | 165 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 90 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 175 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 92 | MOVE_BENCH | UNKNOWN | 20.0 | 6 | 186 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 93 | MOVE_BENCH | UNKNOWN | 20.0 | 6 | 186 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 95 | MOVE_BENCH | UNKNOWN | 20.0 | 6 | 197 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 96 | SELL | UNKNOWN | 20.0 | 6 | 197 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -66b7d7c5-62d3-49aa-b8f4-b3f936b1f987 |
| Jogador 7 | 5-2 | 98 | BUY | UNKNOWN | 20.0 | 6 | 209 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +22f3c707-2635-41cb-a228-10d5ed1883b3 / -— |
| Jogador 7 | 5-2 | 99 | MOVE_BENCH | UNKNOWN | 20.0 | 6 | 206 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 101 | MOVE_BENCH | UNKNOWN | 5.0 | 6 | 216 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 102 | MOVE_BENCH | UNKNOWN | 5.0 | 6 | 216 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 8 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +fddba3f3-87f3-4c97-a7b2-e5d1ef789709 / -— |
| Jogador 8 | 1-2 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 10 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +47feb452-27a0-43f6-983f-ea1674f17ab8 / -— |
| Jogador 8 | 1-2 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 13 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +dfc76a7d-9a2b-4b35-b341-60eefe095b71 / -— |
| Jogador 8 | 1-3 | 14 | SELL | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -dfc76a7d-9a2b-4b35-b341-60eefe095b71 |
| Jogador 8 | 1-3 | 15 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 16 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 17 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 19 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +65a4f434-f421-47ab-ae23-86ad8971518d / -— |
| Jogador 8 | 1-4 | 20 | SELL | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -65a4f434-f421-47ab-ae23-86ad8971518d |
| Jogador 8 | 1-4 | 21 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +230d2dc1-4fa9-45ab-91f3-4db50a151f6e / -— |
| Jogador 8 | 2-1 | 23 | SELL | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -230d2dc1-4fa9-45ab-91f3-4db50a151f6e |
| Jogador 8 | 2-1 | 24 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 25 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 26 | BUY | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +a524fad3-c7d3-4fa7-9c62-1803c8e7c865 / -— |
| Jogador 8 | 2-2 | 28 | BUY | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4b4cc4ba-04a0-4e04-88f2-e6913a342285 / -— |
| Jogador 8 | 2-2 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 30 | SELL | UNKNOWN | 100.0 | 4 | 10 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -0832c739-e0cc-4b9d-9f18-a4dbfa570a02 |
| Jogador 8 | 2-3 | 32 | EQUIP_FROM_INVENTORY | UNKNOWN | 95.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 33 | BUY | UNKNOWN | 95.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b280845c-ba0a-4ef6-95ae-eae11f4882a1 / -— |
| Jogador 8 | 2-3 | 34 | SELL | UNKNOWN | 95.0 | 4 | 14 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -b280845c-ba0a-4ef6-95ae-eae11f4882a1 |
| Jogador 8 | 2-3 | 35 | BUY | UNKNOWN | 95.0 | 4 | 17 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +491eb6b6-54f4-4de8-bc63-d96c6c1d9cce / -— |
| Jogador 8 | 2-4 | 37 | SELL | UNKNOWN | 95.0 | 4 | 23 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -491eb6b6-54f4-4de8-bc63-d96c6c1d9cce |
| Jogador 8 | 2-4 | 38 | BUY | UNKNOWN | 95.0 | 4 | 24 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7915a339-3bda-4275-80ae-9941370ea609 / -— |
| Jogador 8 | 2-4 | 39 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 21 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 41 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 28 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 42 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 28 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 43 | PASS | UNKNOWN | 95.0 | 4 | 28 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 46 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 35 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 47 | PASS | UNKNOWN | 89.0 | 5 | 35 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 50 | BUY | UNKNOWN | 89.0 | 5 | 44 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +57903c42-49ca-43e1-8f86-42429c189fb5 / -— |
| Jogador 8 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 50 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 50 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 54 | PASS | UNKNOWN | 89.0 | 5 | 50 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 56 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 62 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 62 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 58 | PASS | UNKNOWN | 89.0 | 5 | 62 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 60 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 72 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 62 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 83 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 63 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 83 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 64 | PASS | UNKNOWN | 69.0 | 5 | 83 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 66 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 94 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 67 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 94 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 68 | PASS | UNKNOWN | 69.0 | 5 | 94 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 70 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 105 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 72 | MOVE_BENCH | UNKNOWN | 59.0 | 5 | 115 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 73 | MOVE_BENCH | UNKNOWN | 59.0 | 5 | 115 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 74 | PASS | UNKNOWN | 59.0 | 5 | 115 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 76 | MOVE_BENCH | UNKNOWN | 59.0 | 5 | 125 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 77 | MOVE_BENCH | UNKNOWN | 59.0 | 5 | 125 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 79 | MOVE_BENCH | UNKNOWN | 49.0 | 6 | 136 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 80 | MOVE_BENCH | UNKNOWN | 49.0 | 6 | 136 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 82 | CRAFT_AND_EQUIP | UNKNOWN | 49.0 | 6 | 147 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 83 | CRAFT_AND_EQUIP | UNKNOWN | 49.0 | 6 | 147 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 85 | BUY | UNKNOWN | 38.0 | 6 | 157 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +167110eb-b0d0-4873-9ffe-38286dcc5ca2 / -— |
| Jogador 8 | 4-4 | 86 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 154 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 88 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 164 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 90 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 175 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 92 | MOVE_BENCH | UNKNOWN | 13.0 | 6 | 186 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 93 | MOVE_BENCH | UNKNOWN | 13.0 | 6 | 186 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 95 | MOVE_BENCH | UNKNOWN | 13.0 | 6 | 197 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 96 | MOVE_BENCH | UNKNOWN | 13.0 | 6 | 197 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 75 | 37 | 22 | 0 | 0 | 0 | 0 | 0 | 254 | 26.0 |
- Jogador 1 — gasto por ação: BUY: 37g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 1 — gasto por estágio: stage 1: 5g, stage 2: 15g, stage 3: 0g, stage 4: 6g, stage 5: 11g
| Jogador 2 | 71 | 28 | 17 | 0 | 0 | 0 | 0 | 0 | 233 | 22.0 |
- Jogador 2 — gasto por ação: BUY: 28g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 2 — gasto por estágio: stage 1: 6g, stage 2: 8g, stage 3: 7g, stage 4: 7g, stage 5: 0g
| Jogador 3 | 65 | 21 | 10 | 1 | 0 | 0 | 0 | 0 | 204 | 24.0 |
- Jogador 3 — gasto por ação: BUY: 21g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 3 — gasto por estágio: stage 1: 6g, stage 2: 12g, stage 3: 0g, stage 4: 3g, stage 5: 0g
| Jogador 4 | 78 | 22 | 9 | 0 | 0 | 0 | 0 | 0 | 285 | 26.0 |
- Jogador 4 — gasto por ação: BUY: 22g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 7g, stage 2: 3g, stage 3: 4g, stage 4: 8g, stage 5: 0g, stage 6: 0g
| Jogador 5 | 84 | 53 | 40 | 1 | 0 | 0 | 0 | 0 | 307 | 20.0 |
- Jogador 5 — gasto por ação: BUY: 53g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 5 — gasto por estágio: stage 1: 9g, stage 2: 10g, stage 3: 0g, stage 4: 11g, stage 5: 15g, stage 6: 8g
| Jogador 6 | 84 | 47 | 15 | 1 | 3 | 0 | 0 | 0 | 318 | 36.0 |
- Jogador 6 — gasto por ação: BUY: 35g, BUY_XP: 12g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 6 — gasto por estágio: stage 1: 9g, stage 2: 9g, stage 3: 3g, stage 4: 4g, stage 5: 16g, stage 6: 6g
| Jogador 7 | 69 | 25 | 8 | 2 | 0 | 0 | 0 | 0 | 216 | 30.0 |
- Jogador 7 — gasto por ação: BUY: 25g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 7 — gasto por estágio: stage 1: 4g, stage 2: 6g, stage 3: 5g, stage 4: 7g, stage 5: 3g
| Jogador 8 | 66 | 23 | 8 | 0 | 0 | 0 | 0 | 0 | 197 | 26.0 |
- Jogador 8 — gasto por ação: BUY: 23g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 8 — gasto por estágio: stage 1: 5g, stage 2: 15g, stage 3: 0g, stage 4: 3g, stage 5: 0g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 0 | 0 |
| Jogador 2 | 0 | 0 |
| Jogador 3 | 0 | 0 |
| Jogador 4 | 0 | 0 |
| Jogador 5 | 0 | 0 |
| Jogador 6 | 3 | 0 |
| Jogador 7 | 0 | 0 |
| Jogador 8 | 0 | 0 |

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 75 | 24 | 22 | 29 | 0.0057 | 0.0038 | -0.0002 | 0.2634 | 0.0059 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0155 (15 ações), CRAFT_AND_EQUIP: Δ -0.0057 (4 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0318 (33 ações), MOVE_BOARD: Δ -0.1817 (3 ações), PASS: Δ 0.0000 (9 ações), SELL: Δ 0.0200 (9 ações)
| Jogador 2 | 71 | 22 | 21 | 28 | 0.0070 | 0.1883 | 0.0014 | 0.2912 | 0.0056 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ -0.0155 (15 ações), CRAFT_AND_EQUIP: Δ 0.0065 (5 ações), MOVE_BENCH: Δ -0.0063 (32 ações), MOVE_BOARD: Δ 0.3287 (2 ações), PASS: Δ 0.0000 (8 ações), SELL: Δ 0.0267 (9 ações)
| Jogador 3 | 65 | 21 | 17 | 27 | 0.0083 | 0.2183 | 0.0014 | 0.3833 | 0.0070 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0107 (10 ações), CRAFT_AND_EQUIP: Δ 0.0000 (6 ações), MOVE_BENCH: Δ 0.0263 (30 ações), MOVE_BOARD: Δ -0.0649 (4 ações), PASS: Δ 0.0000 (10 ações), SELL: Δ 0.0240 (5 ações)
| Jogador 4 | 78 | 22 | 26 | 30 | 0.0070 | 0.0804 | 0.0013 | 0.3584 | 0.0058 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0209 (11 ações), CRAFT_AND_EQUIP: Δ 0.0079 (7 ações), MOVE_BENCH: Δ 0.0139 (35 ações), MOVE_BOARD: Δ -0.0003 (11 ações), PASS: Δ 0.0000 (9 ações), SELL: Δ 0.0480 (5 ações)
| Jogador 5 | 84 | 22 | 16 | 46 | 0.0052 | 0.0873 | 0.0015 | 0.3121 | 0.0037 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0138 (21 ações), CRAFT_AND_EQUIP: Δ 0.0043 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (3 ações), MOVE_BENCH: Δ 0.0727 (5 ações), MOVE_BOARD: Δ 0.0036 (26 ações), PASS: Δ 0.0000 (7 ações), SELL: Δ 0.0160 (15 ações)
| Jogador 6 | 84 | 25 | 19 | 40 | 0.0099 | 0.0737 | 0.0037 | 0.4003 | 0.0062 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0053 (15 ações), BUY_XP: Δ 0.0000 (3 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0015 (3 ações), MOVE_BENCH: Δ 0.0251 (27 ações), MOVE_BOARD: Δ 0.0082 (13 ações), PASS: Δ 0.0000 (8 ações), SELL: Δ 0.0150 (8 ações)
| Jogador 7 | 69 | 21 | 21 | 27 | 0.0087 | 0.2119 | 0.0023 | 0.3036 | 0.0064 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0052 (10 ações), CRAFT_AND_EQUIP: Δ 0.0000 (5 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.0157 (35 ações), MOVE_BOARD: Δ 0.0070 (4 ações), PASS: Δ 0.0000 (10 ações), SELL: Δ 0.0189 (4 ações)
| Jogador 8 | 66 | 18 | 20 | 28 | 0.0059 | 0.2519 | 0.0017 | 0.3241 | 0.0042 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0094 (12 ações), CRAFT_AND_EQUIP: Δ 0.0000 (4 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.0156 (31 ações), MOVE_BOARD: Δ -0.0335 (3 ações), PASS: Δ 0.0000 (9 ações), SELL: Δ 0.0200 (6 ações)
- Jogador 1 — rounds avaliados: 31; correlação estrutural/combate: 0.148; posicional/combate: 0.207.
- Jogador 1 — combate positive: score estrutural prévio 0.048
  score posicional prévio 0.302
- Jogador 1 — combate negative: score estrutural prévio -0.005
  score posicional prévio 0.254
- Jogador 2 — rounds avaliados: 28; correlação estrutural/combate: 0.412; posicional/combate: -0.150.
- Jogador 2 — combate positive: score estrutural prévio 0.257
  score posicional prévio 0.313
- Jogador 2 — combate negative: score estrutural prévio 0.177
  score posicional prévio 0.324
- Jogador 3 — rounds avaliados: 26; correlação estrutural/combate: 0.252; posicional/combate: 0.192.
- Jogador 3 — combate positive: score estrutural prévio 0.284
  score posicional prévio 0.400
- Jogador 3 — combate negative: score estrutural prévio 0.208
  score posicional prévio 0.374
- Jogador 4 — rounds avaliados: 33; correlação estrutural/combate: -0.182; posicional/combate: 0.129.
- Jogador 4 — combate positive: score estrutural prévio 0.071
  score posicional prévio 0.360
- Jogador 4 — combate negative: score estrutural prévio 0.100
  score posicional prévio 0.341
- Jogador 5 — rounds avaliados: 34; correlação estrutural/combate: -0.004; posicional/combate: -0.272.
- Jogador 5 — combate positive: score estrutural prévio 0.095
  score posicional prévio 0.255
- Jogador 5 — combate negative: score estrutural prévio 0.099
  score posicional prévio 0.310
- Jogador 6 — rounds avaliados: 34; correlação estrutural/combate: 0.288; posicional/combate: -0.186.
- Jogador 6 — combate positive: score estrutural prévio 0.186
  score posicional prévio 0.393
- Jogador 6 — combate negative: score estrutural prévio 0.029
  score posicional prévio 0.423
- Jogador 7 — rounds avaliados: 28; correlação estrutural/combate: -0.046; posicional/combate: 0.002.
- Jogador 7 — combate positive: score estrutural prévio 0.245
  score posicional prévio 0.360
- Jogador 7 — combate negative: score estrutural prévio 0.243
  score posicional prévio 0.346
- Jogador 8 — rounds avaliados: 26; correlação estrutural/combate: -0.087; posicional/combate: -0.262.
- Jogador 8 — combate positive: score estrutural prévio 0.283
  score posicional prévio 0.321
- Jogador 8 — combate negative: score estrutural prévio 0.297
  score posicional prévio 0.355

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 105 | OK (105) | 2 | 2 | 0 | 6 | 4 | 2 |
- Jogador 1 — IDs equipados observados: TFT_Item_HextechGunblade, TFT_Item_IonicSpark, TFT_Item_Redemption; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 4 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 98 | OK (98) | 2 | 3 | 0 | 4 | 5 | 0 |
- Jogador 2 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_IonicSpark, TFT_Item_PowerGauntlet, TFT_Item_RapidFireCannon, TFT_Item_UnstableConcoction; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 5 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 3 | 90 | OK (90) | 6 | 0 | 0 | 2 | 6 | 0 |
- Jogador 3 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_GuardianAngel, TFT_Item_Redemption, TFT_Item_SpectralGauntlet, TFT_Item_StatikkShiv, TFT_Item_UnstableConcoction; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 6 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 110 | OK (110) | 7 | 0 | 1 | 0 | 7 | 1 |
- Jogador 4 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_LastWhisper, TFT_Item_PowerGauntlet, TFT_Item_Redemption, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 118 | OK (118) | 8 | 0 | 0 | 0 | 8 | 2 |
- Jogador 5 — IDs equipados observados: TFT_Item_BrambleVest, TFT_Item_GuinsoosRageblade, TFT_Item_IonicSpark, TFT_Item_LastWhisper, TFT_Item_MadredsBloodrazor, TFT_Item_PowerGauntlet, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
| Jogador 6 | 118 | OK (118) | 8 | 0 | 0 | 0 | 8 | 2 |
- Jogador 6 — IDs equipados observados: DA_18_EmblemSpellweaver, TFT_Item_FrozenHeart, TFT_Item_HextechGunblade, TFT_Item_IonicSpark, TFT_Item_Quicksilver, TFT_Item_Redemption, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 7 | 96 | OK (96) | 5 | 0 | 0 | 4 | 5 | 1 |
- Jogador 7 — IDs equipados observados: TFT_Item_Quicksilver, TFT_Item_RabadonsDeathcap, TFT_Item_RedBuff, TFT_Item_Redemption, TFT_Item_RunaansHurricane; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 5 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 91 | OK (91) | 2 | 2 | 0 | 6 | 4 | 1 |
- Jogador 8 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_MadredsBloodrazor, TFT_Item_RabadonsDeathcap, TFT_Item_Redemption; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 4 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.084 | 0.000 |
| Jogador 1 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.111 | 0.000 |
| Jogador 1 | 1-3 | 6 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 6 | 4 | 3 → 3 | 0.011 | 0.000 |
| Jogador 1 | 1-4 | 4 | 4.000 | -2.000 | 0 → 0 | 0 → 0 | 4% → 11% | 6 → 9 | 1 | 3 → 4 | 0.110 | 0.000 |
| Jogador 1 | 2-1 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 9 → 13 | 2 | 4 → 4 | -0.025 | 0.492 |
| Jogador 1 | 2-2 | 4 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 17 | 5 | 4 → 4 | 0.000 | -0.620 |
| Jogador 1 | 2-3 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 24 | 0 | 4 → 4 | -0.006 | -0.593 |
| Jogador 1 | 2-4 | 4 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 24 → 33 | 0 | 4 → 4 | 0.000 | 0.000 |
| Jogador 1 | 2-5 | 5 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 33 → 39 | 3 | 4 → 5 | 0.010 | -0.496 |
| Jogador 1 | 2-6 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 18% | 39 → 49 | 3 | 5 → 5 | 0.045 | 0.676 |
| Jogador 1 | 2-7 | 2 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 49 → 56 | 2 | 5 → 5 | -0.030 | 0.000 |
| Jogador 1 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 56 → 66 | 0 | 5 → 5 | -0.082 | -0.647 |
| Jogador 1 | 3-2 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 66 → 77 | 0 | 5 → 5 | 0.029 | 0.690 |
| Jogador 1 | 3-3 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 77 → 87 | 0 | 5 → 5 | -0.048 | -1.363 |
| Jogador 1 | 3-4 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 87 → 97 | 0 | 5 → 5 | -0.028 | 0.000 |
| Jogador 1 | 3-5 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 97 → 108 | 0 | 5 → 5 | 0.003 | 0.715 |
| Jogador 1 | 3-6 | 2 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 108 → 120 | 0 | 5 → 5 | 0.007 | 1.500 |
| Jogador 1 | 3-7 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 120 → 131 | 0 | 5 → 5 | -0.007 | 0.000 |
| Jogador 1 | 4-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 131 → 141 | 0 | 5 → 6 | 0.042 | -0.938 |
| Jogador 1 | 4-2 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 141 → 152 | 0 | 6 → 6 | -0.026 | -0.905 |
| Jogador 1 | 4-3 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 152 → 160 | 3 | 6 → 6 | -0.001 | -0.875 |
| Jogador 1 | 4-4 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 160 → 171 | 0 | 6 → 6 | 0.159 | 0.000 |
| Jogador 1 | 4-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 171 → 182 | 0 | 6 → 6 | 0.000 | 1.481 |
| Jogador 1 | 4-6 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 182 → 189 | 3 | 6 → 6 | 0.000 | -1.357 |
| Jogador 1 | 4-7 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 189 → 203 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 5-1 | 3 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 203 → 210 | 4 | 6 → 6 | 0.000 | 1.007 |
| Jogador 1 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 210 → 220 | 4 | 6 → 6 | 0.000 | -0.911 |
| Jogador 1 | 5-3 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 220 → 232 | 3 | 6 → 6 | 0.000 | 0.962 |
| Jogador 1 | 5-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 232 → 242 | 0 | 6 → 6 | -0.008 | 0.000 |
| Jogador 1 | 5-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 242 → 254 | 0 | 6 → 6 | -0.001 | 0.968 |
| Jogador 1 | 5-6 | 2 | -28.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 0% | 254 → 254 | 0 | 6 → 6 | -0.250 | -1.366 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 15; mudanças de composição: 0; posicionamento melhorou em 28 ações e piorou em 25.
- Jogador 1 — estado final: ouro 254, nível 6, vida 2.0, colocação 4.
| Jogador 2 | 1-1 | 7 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 2 | 2 → 3 | 0.054 | 0.000 |
| Jogador 2 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.024 | 0.000 |
| Jogador 2 | 1-3 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 3 | 2 | 3 → 3 | -0.005 | 0.000 |
| Jogador 2 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 7 | 0 | 3 → 4 | -0.012 | 0.000 |
| Jogador 2 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 13 | 0 | 4 → 4 | 0.038 | 0.641 |
| Jogador 2 | 2-2 | 4 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 19 | 2 | 4 → 4 | 0.000 | 0.659 |
| Jogador 2 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 28 | 0 | 4 → 4 | 0.031 | 0.628 |
| Jogador 2 | 2-4 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 28 → 36 | 0 | 4 → 4 | -0.017 | 0.000 |
| Jogador 2 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 36 → 46 | 0 | 4 → 5 | 0.008 | 0.616 |
| Jogador 2 | 2-6 | 4 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 46 → 56 | 3 | 5 → 5 | 0.000 | -0.646 |
| Jogador 2 | 2-7 | 2 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 56 → 63 | 3 | 5 → 5 | -0.029 | 0.000 |
| Jogador 2 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 63 → 74 | 3 | 5 → 5 | 0.000 | 0.715 |
| Jogador 2 | 3-2 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 74 → 85 | 2 | 5 → 5 | 0.000 | 0.692 |
| Jogador 2 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 85 → 97 | 0 | 5 → 5 | -0.064 | 1.406 |
| Jogador 2 | 3-4 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 97 → 108 | 2 | 5 → 5 | -0.002 | 0.000 |
| Jogador 2 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 108 → 118 | 0 | 5 → 5 | -0.004 | -0.634 |
| Jogador 2 | 3-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 118 → 129 | 0 | 5 → 5 | 0.001 | 1.381 |
| Jogador 2 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 129 → 139 | 0 | 5 → 5 | 0.003 | 0.000 |
| Jogador 2 | 4-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 139 → 149 | 0 | 5 → 6 | -0.004 | -0.892 |
| Jogador 2 | 4-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 21% | 149 → 160 | 0 | 6 → 6 | 0.003 | -0.878 |
| Jogador 2 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 160 → 171 | 0 | 6 → 6 | 0.015 | -0.933 |
| Jogador 2 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 171 → 182 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 4-5 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 182 → 190 | 3 | 6 → 6 | -0.030 | -1.400 |
| Jogador 2 | 4-6 | 2 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 190 → 204 | 0 | 6 → 6 | 0.030 | 1.481 |
| Jogador 2 | 4-7 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 204 → 212 | 2 | 6 → 6 | -0.030 | 0.000 |
| Jogador 2 | 5-1 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 212 → 222 | 0 | 6 → 6 | 0.030 | -0.933 |
| Jogador 2 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 222 → 233 | 0 | 6 → 6 | 0.016 | -0.967 |
| Jogador 2 | 5-3 | 3 | -20.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 0% | 233 → 233 | 0 | 6 → 6 | -0.184 | -0.967 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 15; mudanças de composição: 0; posicionamento melhorou em 24 ações e piorou em 24.
- Jogador 2 — estado final: ouro 233, nível 6, vida 7.0, colocação 6.
| Jogador 3 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 3 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.003 | 0.000 |
| Jogador 3 | 1-3 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 3 | 2 | 3 → 3 | 0.035 | 0.000 |
| Jogador 3 | 1-4 | 4 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 8 | 2 | 3 → 4 | 0.008 | 0.000 |
| Jogador 3 | 2-1 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 12 | 4 | 4 → 4 | -0.019 | 0.527 |
| Jogador 3 | 2-2 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 14 | 3 | 4 → 4 | 0.000 | -0.565 |
| Jogador 3 | 2-3 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 14 → 21 | 0 | 4 → 4 | 0.020 | 0.659 |
| Jogador 3 | 2-4 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 21 → 28 | 0 | 4 → 4 | 0.006 | 0.000 |
| Jogador 3 | 2-5 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 28 → 37 | 0 | 4 → 5 | 0.028 | 0.647 |
| Jogador 3 | 2-6 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 37 → 47 | 2 | 5 → 5 | -0.000 | 0.689 |
| Jogador 3 | 2-7 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 1 | 18% → 18% | 47 → 54 | 3 | 5 → 5 | 0.000 | 0.000 |
| Jogador 3 | 3-1 | 4 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 54 → 64 | 0 | 5 → 5 | -0.004 | -0.646 |
| Jogador 3 | 3-2 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 64 → 75 | 0 | 5 → 5 | -0.008 | -0.646 |
| Jogador 3 | 3-3 | 2 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 75 → 86 | 0 | 5 → 5 | 0.015 | -1.341 |
| Jogador 3 | 3-4 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 86 → 97 | 0 | 5 → 5 | -0.008 | 0.000 |
| Jogador 3 | 3-5 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 97 → 108 | 0 | 5 → 5 | 0.012 | 0.690 |
| Jogador 3 | 3-6 | 2 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 108 → 118 | 0 | 5 → 5 | -0.023 | -1.338 |
| Jogador 3 | 3-7 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 118 → 128 | 0 | 5 → 5 | -0.027 | 0.000 |
| Jogador 3 | 4-1 | 3 | -4.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 128 → 139 | 0 | 5 → 6 | 0.033 | 0.950 |
| Jogador 3 | 4-2 | 3 | 6.000 | -6.000 | 0 → 0 | 1 → 1 | 18% → 21% | 139 → 149 | 0 | 6 → 6 | 0.007 | -0.892 |
| Jogador 3 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 149 → 160 | 0 | 6 → 6 | -0.097 | -0.925 |
| Jogador 3 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 160 → 171 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 4-5 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 171 → 182 | 0 | 6 → 6 | 0.000 | -1.357 |
| Jogador 3 | 4-6 | 2 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 182 → 190 | 3 | 6 → 6 | 0.000 | -1.338 |
| Jogador 3 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 190 → 201 | 0 | 6 → 6 | 0.031 | 0.000 |
| Jogador 3 | 5-1 | 3 | -24.000 | -6.000 | 0 → 0 | 1 → 0 | 21% → 0% | 201 → 204 | 0 | 6 → 6 | -0.169 | -0.950 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 9, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 23 ações e piorou em 20.
- Jogador 3 — estado final: ouro 204, nível 6, vida 10.0, colocação 8.
| Jogador 4 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 4 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.003 | 0.000 |
| Jogador 4 | 1-3 | 6 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 5 | 2 | 3 → 3 | 0.007 | 0.000 |
| Jogador 4 | 1-4 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 1 | 11% → 11% | 5 → 8 | 3 | 3 → 4 | 0.021 | 0.000 |
| Jogador 4 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 11% → 14% | 8 → 13 | 0 | 4 → 4 | -0.008 | -0.580 |
| Jogador 4 | 2-2 | 4 | 4.000 | 2.000 | 0 → 0 | 1 → 1 | 14% → 14% | 13 → 17 | 3 | 4 → 4 | 0.019 | 0.628 |
| Jogador 4 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 17 → 23 | 0 | 4 → 4 | 0.005 | -0.620 |
| Jogador 4 | 2-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 23 → 30 | 0 | 4 → 4 | -0.004 | 0.000 |
| Jogador 4 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 30 → 39 | 0 | 4 → 5 | -0.002 | -0.605 |
| Jogador 4 | 2-6 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 14% → 18% | 39 → 48 | 0 | 5 → 5 | -0.031 | -0.634 |
| Jogador 4 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 48 → 58 | 0 | 5 → 5 | 0.028 | 0.000 |
| Jogador 4 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 58 → 69 | 0 | 5 → 5 | -0.001 | 0.690 |
| Jogador 4 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 69 → 81 | 0 | 5 → 5 | -0.018 | 0.679 |
| Jogador 4 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 81 → 91 | 0 | 5 → 5 | -0.018 | -1.316 |
| Jogador 4 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 91 → 101 | 0 | 5 → 5 | -0.012 | 0.000 |
| Jogador 4 | 3-5 | 4 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 18% | 101 → 110 | 4 | 5 → 5 | 0.000 | -0.671 |
| Jogador 4 | 3-6 | 2 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 110 → 121 | 0 | 5 → 5 | 0.008 | 1.431 |
| Jogador 4 | 3-7 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 121 → 131 | 0 | 5 → 5 | -0.028 | 0.000 |
| Jogador 4 | 4-1 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 131 → 141 | 0 | 5 → 6 | 0.006 | -0.878 |
| Jogador 4 | 4-2 | 3 | 0.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 141 → 153 | 0 | 6 → 6 | 0.000 | 0.950 |
| Jogador 4 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 153 → 165 | 0 | 6 → 6 | 0.052 | 0.933 |
| Jogador 4 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 165 → 176 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 4-5 | 2 | 6.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 21% | 176 → 185 | 3 | 6 → 6 | -0.010 | 1.442 |
| Jogador 4 | 4-6 | 2 | 0.000 | 6.000 | 0 → 0 | 1 → 2 | 21% → 21% | 185 → 194 | 3 | 6 → 6 | 0.000 | 1.417 |
| Jogador 4 | 4-7 | 3 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 194 → 205 | 0 | 6 → 6 | 0.002 | 0.000 |
| Jogador 4 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 205 → 218 | 0 | 6 → 6 | -0.015 | 0.985 |
| Jogador 4 | 5-2 | 3 | -2.000 | 2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 218 → 232 | 0 | 6 → 6 | -0.007 | 1.002 |
| Jogador 4 | 5-3 | 3 | -2.000 | 2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 232 → 242 | 0 | 6 → 6 | 0.008 | -0.911 |
| Jogador 4 | 5-4 | 3 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 242 → 252 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 252 → 263 | 0 | 6 → 6 | 0.015 | -0.911 |
| Jogador 4 | 5-6 | 2 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 263 → 274 | 0 | 6 → 6 | -0.023 | -1.400 |
| Jogador 4 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 274 → 285 | 0 | 6 → 6 | 0.015 | 0.000 |
| Jogador 4 | 6-1 | 3 | -26.000 | -2.000 | 0 → 0 | 2 → 0 | 21% → 0% | 285 → 285 | 0 | 6 → 6 | -0.141 | -0.917 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 9, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 23 ações e piorou em 31.
- Jogador 4 — estado final: ouro 285, nível 6, vida 4.0, colocação 3.
| Jogador 5 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.096 | 0.000 |
| Jogador 5 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.026 | 0.000 |
| Jogador 5 | 1-3 | 6 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 7% | 2 → 4 | 5 | 3 → 3 | 0.002 | 0.000 |
| Jogador 5 | 1-4 | 4 | 4.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 4 → 7 | 2 | 3 → 4 | -0.006 | 0.000 |
| Jogador 5 | 2-1 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 7 → 12 | 0 | 4 → 4 | -0.020 | -0.484 |
| Jogador 5 | 2-2 | 4 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 12 → 16 | 3 | 4 → 4 | -0.007 | 0.628 |
| Jogador 5 | 2-3 | 5 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 16 → 23 | 1 | 4 → 4 | 0.030 | -0.496 |
| Jogador 5 | 2-4 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 23 → 27 | 3 | 4 → 4 | -0.015 | 0.000 |
| Jogador 5 | 2-5 | 5 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 27 → 39 | 0 | 4 → 5 | 0.023 | -0.464 |
| Jogador 5 | 2-6 | 4 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 39 → 47 | 3 | 5 → 5 | -0.017 | 0.641 |
| Jogador 5 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 47 → 56 | 0 | 5 → 5 | -0.193 | 0.000 |
| Jogador 5 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 56 → 66 | 0 | 5 → 5 | 0.059 | -0.658 |
| Jogador 5 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 66 → 77 | 0 | 5 → 5 | 0.011 | -0.634 |
| Jogador 5 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 77 → 88 | 0 | 5 → 5 | -0.052 | 1.431 |
| Jogador 5 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 88 → 98 | 0 | 5 → 5 | 0.027 | 0.000 |
| Jogador 5 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 98 → 108 | 0 | 5 → 5 | -0.001 | -0.681 |
| Jogador 5 | 3-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 108 → 119 | 0 | 5 → 5 | -0.091 | -1.413 |
| Jogador 5 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 119 → 130 | 0 | 5 → 5 | 0.021 | 0.000 |
| Jogador 5 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 130 → 141 | 0 | 5 → 6 | 0.012 | 0.921 |
| Jogador 5 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 141 → 153 | 0 | 6 → 6 | 0.000 | 0.937 |
| Jogador 5 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 153 → 165 | 0 | 6 → 6 | -0.011 | 0.983 |
| Jogador 5 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 165 → 176 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 5 | 4-5 | 2 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 176 → 186 | 2 | 6 → 6 | 0.008 | 1.400 |
| Jogador 5 | 4-6 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 186 → 196 | 3 | 6 → 6 | 0.000 | 1.425 |
| Jogador 5 | 4-7 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 196 → 207 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 5 | 5-1 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 207 → 221 | 0 | 6 → 6 | 0.000 | -0.927 |
| Jogador 5 | 5-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 221 → 229 | 3 | 6 → 6 | 0.010 | 1.018 |
| Jogador 5 | 5-3 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 229 → 242 | 2 | 6 → 6 | 0.000 | 0.962 |
| Jogador 5 | 5-4 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 242 → 252 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 5 | 5-5 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 252 → 263 | 4 | 6 → 6 | 0.000 | 0.962 |
| Jogador 5 | 5-6 | 2 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 263 → 279 | 0 | 6 → 6 | 0.000 | 1.443 |
| Jogador 5 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 279 → 290 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 5 | 6-1 | 3 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 290 → 297 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 5 | 6-2 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 297 → 311 | 0 | 6 → 6 | 0.040 | -0.950 |
| Jogador 5 | 6-3 | 1 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 311 → 307 | 4 | 6 → 6 | 0.000 | 0.000 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 20, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 25 ações e piorou em 18.
- Jogador 5 — estado final: ouro 307, nível 6, vida 11.0, colocação None.
| Jogador 6 | 1-1 | 6 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 1 | 2 → 3 | 0.066 | 0.000 |
| Jogador 6 | 1-2 | 5 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 3 | 3 → 3 | -0.017 | 0.000 |
| Jogador 6 | 1-3 | 6 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 3 | 5 | 3 → 3 | -0.044 | 0.000 |
| Jogador 6 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 7 | 0 | 3 → 4 | 0.098 | 0.000 |
| Jogador 6 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 12 | 0 | 4 → 4 | -0.128 | -0.620 |
| Jogador 6 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 19 | 0 | 4 → 4 | 0.029 | -0.593 |
| Jogador 6 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 27 | 0 | 4 → 4 | -0.012 | 0.628 |
| Jogador 6 | 2-4 | 4 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 27 → 32 | 3 | 4 → 4 | 0.128 | 0.000 |
| Jogador 6 | 2-5 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 32 → 41 | 3 | 4 → 5 | 0.018 | 0.527 |
| Jogador 6 | 2-6 | 4 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 41 → 47 | 3 | 5 → 5 | 0.055 | -0.607 |
| Jogador 6 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 47 → 56 | 0 | 5 → 5 | -0.048 | 0.000 |
| Jogador 6 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 56 → 67 | 0 | 5 → 5 | 0.030 | -0.671 |
| Jogador 6 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 67 → 78 | 0 | 5 → 5 | -0.018 | 0.713 |
| Jogador 6 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 78 → 90 | 0 | 5 → 5 | -0.010 | 1.450 |
| Jogador 6 | 3-4 | 4 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 90 → 98 | 3 | 5 → 5 | -0.018 | 0.000 |
| Jogador 6 | 3-5 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 98 → 110 | 0 | 5 → 5 | -0.032 | 0.725 |
| Jogador 6 | 3-6 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 110 → 122 | 0 | 5 → 5 | 0.065 | 1.425 |
| Jogador 6 | 3-7 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 122 → 133 | 0 | 5 → 5 | -0.035 | 0.000 |
| Jogador 6 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 133 → 146 | 0 | 5 → 6 | 0.010 | 0.995 |
| Jogador 6 | 4-2 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 21% | 146 → 160 | 0 | 6 → 6 | 0.025 | 0.978 |
| Jogador 6 | 4-3 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 160 → 170 | 4 | 6 → 6 | 0.003 | 0.987 |
| Jogador 6 | 4-4 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 170 → 183 | 0 | 6 → 6 | 0.002 | 0.000 |
| Jogador 6 | 4-5 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 183 → 197 | 0 | 6 → 6 | 0.005 | 1.492 |
| Jogador 6 | 4-6 | 2 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 197 → 211 | 0 | 6 → 6 | -0.049 | 1.442 |
| Jogador 6 | 4-7 | 3 | -6.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 211 → 224 | 0 | 6 → 6 | 0.040 | 0.000 |
| Jogador 6 | 5-1 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 21% → 21% | 224 → 242 | 0 | 6 → 6 | -0.078 | 0.978 |
| Jogador 6 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 242 → 252 | 4 | 6 → 6 | 0.000 | 0.962 |
| Jogador 6 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 252 → 258 | 8 | 6 → 6 | 0.000 | 1.018 |
| Jogador 6 | 5-4 | 3 | 2.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 258 → 267 | 4 | 6 → 6 | 0.009 | 0.000 |
| Jogador 6 | 5-5 | 3 | 2.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 267 → 279 | 0 | 6 → 6 | 0.054 | -0.917 |
| Jogador 6 | 5-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 279 → 290 | 0 | 6 → 7 | -0.017 | 1.478 |
| Jogador 6 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 290 → 300 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 6 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 300 → 312 | 0 | 7 → 7 | 0.001 | 0.978 |
| Jogador 6 | 6-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 1 | 21% → 25% | 312 → 321 | 3 | 7 → 7 | -0.012 | 1.016 |
| Jogador 6 | 6-3 | 1 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 25% → 25% | 321 → 318 | 3 | 7 → 7 | 0.000 | 0.000 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 14, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 26 ações e piorou em 22.
- Jogador 6 — estado final: ouro 318, nível 7, vida 58.0, colocação None.
| Jogador 7 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.086 | 0.000 |
| Jogador 7 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.001 | 0.000 |
| Jogador 7 | 1-3 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 3 | 2 | 3 → 3 | -0.019 | 0.000 |
| Jogador 7 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 7 | 0 | 3 → 4 | 0.006 | 0.000 |
| Jogador 7 | 2-1 | 5 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 12 | 0 | 4 → 4 | 0.039 | -0.452 |
| Jogador 7 | 2-2 | 4 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 12 → 16 | 3 | 4 → 4 | 0.013 | 0.595 |
| Jogador 7 | 2-3 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 16 → 22 | 0 | 4 → 4 | -0.020 | -0.593 |
| Jogador 7 | 2-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 22 → 29 | 0 | 4 → 4 | -0.013 | 0.000 |
| Jogador 7 | 2-5 | 4 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 29 → 38 | 0 | 4 → 5 | 0.035 | 0.641 |
| Jogador 7 | 2-6 | 4 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 38 → 50 | 3 | 5 → 5 | 0.000 | -0.605 |
| Jogador 7 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 50 → 60 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 7 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 60 → 71 | 0 | 5 → 5 | 0.032 | 0.692 |
| Jogador 7 | 3-2 | 4 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 71 → 79 | 2 | 5 → 5 | 0.014 | -0.669 |
| Jogador 7 | 3-3 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 79 → 87 | 3 | 5 → 5 | 0.000 | 1.475 |
| Jogador 7 | 3-4 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 87 → 97 | 0 | 5 → 5 | -0.021 | 0.000 |
| Jogador 7 | 3-5 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 97 → 107 | 0 | 5 → 5 | 0.017 | -0.646 |
| Jogador 7 | 3-6 | 2 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 107 → 118 | 0 | 5 → 5 | -0.022 | -1.291 |
| Jogador 7 | 3-7 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 118 → 129 | 0 | 5 → 5 | -0.007 | 0.000 |
| Jogador 7 | 4-1 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 129 → 141 | 0 | 5 → 6 | -0.006 | 0.937 |
| Jogador 7 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 141 → 151 | 0 | 6 → 6 | 0.000 | -0.921 |
| Jogador 7 | 4-3 | 3 | 8.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 151 → 158 | 4 | 6 → 6 | -0.011 | 0.950 |
| Jogador 7 | 4-4 | 3 | -2.000 | 8.000 | 0 → 0 | 0 → 1 | 21% → 21% | 158 → 165 | 3 | 6 → 6 | -0.010 | 0.000 |
| Jogador 7 | 4-5 | 2 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 165 → 175 | 0 | 6 → 6 | 0.016 | -1.313 |
| Jogador 7 | 4-6 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 175 → 186 | 0 | 6 → 6 | 0.000 | -1.332 |
| Jogador 7 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 186 → 197 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 5-1 | 3 | 4.000 | -6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 197 → 209 | 0 | 6 → 6 | -0.003 | 0.985 |
| Jogador 7 | 5-2 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 209 → 216 | 3 | 6 → 6 | 0.018 | -0.950 |
| Jogador 7 | 5-3 | 3 | -30.000 | -6.000 | 0 → 0 | 1 → 0 | 21% → 0% | 216 → 216 | 0 | 6 → 6 | -0.208 | -0.911 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 9, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 23 ações e piorou em 24.
- Jogador 7 — estado final: ouro 216, nível 6, vida 5.0, colocação 5.
| Jogador 8 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.086 | 0.000 |
| Jogador 8 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | -0.004 | 0.000 |
| Jogador 8 | 1-3 | 6 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 5 | 1 | 3 → 3 | 0.000 | 0.000 |
| Jogador 8 | 1-4 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 8 | 2 | 3 → 4 | 0.006 | 0.000 |
| Jogador 8 | 2-1 | 5 | 4.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 13 | 2 | 4 → 4 | 0.032 | 0.476 |
| Jogador 8 | 2-2 | 4 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 17 | 3 | 4 → 4 | 0.042 | -0.593 |
| Jogador 8 | 2-3 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 17 → 23 | 4 | 4 → 4 | 0.000 | 0.527 |
| Jogador 8 | 2-4 | 4 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 23 → 28 | 3 | 4 → 4 | -0.022 | 0.000 |
| Jogador 8 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 28 → 35 | 0 | 4 → 5 | 0.030 | -0.607 |
| Jogador 8 | 2-6 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 14% → 18% | 35 → 44 | 0 | 5 → 5 | -0.008 | 0.862 |
| Jogador 8 | 2-7 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 44 → 50 | 3 | 5 → 5 | 0.000 | 0.000 |
| Jogador 8 | 3-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 50 → 62 | 0 | 5 → 5 | -0.032 | 0.703 |
| Jogador 8 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 62 → 72 | 0 | 5 → 5 | 0.026 | -0.647 |
| Jogador 8 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 72 → 83 | 0 | 5 → 5 | -0.052 | -1.388 |
| Jogador 8 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 83 → 94 | 0 | 5 → 5 | 0.026 | 0.000 |
| Jogador 8 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 94 → 105 | 0 | 5 → 5 | 0.006 | 0.679 |
| Jogador 8 | 3-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 105 → 115 | 0 | 5 → 5 | -0.064 | -1.341 |
| Jogador 8 | 3-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 115 → 125 | 0 | 5 → 5 | 0.032 | 0.000 |
| Jogador 8 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 125 → 136 | 0 | 5 → 6 | 0.002 | -0.861 |
| Jogador 8 | 4-2 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 21% | 136 → 147 | 0 | 6 → 6 | 0.003 | 0.961 |
| Jogador 8 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 147 → 157 | 0 | 6 → 6 | 0.000 | -0.892 |
| Jogador 8 | 4-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 157 → 164 | 3 | 6 → 6 | 0.012 | 0.000 |
| Jogador 8 | 4-5 | 2 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 164 → 175 | 0 | 6 → 6 | 0.007 | -1.407 |
| Jogador 8 | 4-6 | 2 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 175 → 186 | 0 | 6 → 6 | -0.025 | -1.400 |
| Jogador 8 | 4-7 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 186 → 197 | 0 | 6 → 6 | 0.017 | 0.000 |
| Jogador 8 | 5-1 | 3 | -30.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 0% | 197 → 197 | 0 | 6 → 6 | -0.249 | -0.933 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 12; mudanças de composição: 0; posicionamento melhorou em 22 ações e piorou em 21.
- Jogador 8 — estado final: ouro 197, nível 6, vida 13.0, colocação 7.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 15 | 9 | 4 | 5 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 15 | 9 | 4 | 5 | 5 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Jogador 3 | 10 | 5 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 11 | 5 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 5 | 21 | 15 | 2 | 11 | 11 | 1 | 0 | 0 | 0 | 2 | 0 | 0 |
| Jogador 6 | 15 | 8 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| Jogador 7 | 10 | 4 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 12 | 6 | 3 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **2**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| MEDIUM | Jogador 1 | 1-3 | 14 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 1-3 | 16 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Karma18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 2-2 | 29 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Diana) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 2-6 | 48 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 4-7 | 93 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Hecarim) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 5-2 | 98 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sett) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 5-3 | 101 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Amumu18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 1 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 1-2 | 115 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-3 | 199 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-3 | 454 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 2-4 | 518 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-1 | 750 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-2 | 811 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-3 | 849 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-4 | 910 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-4 | 911 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-5 | 970 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-5 | 971 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-6 | 1007 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-6 | 1008 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-7 | 1067 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-7 | 1068 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-1 | 1118 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-2 | 1168 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-3 | 1218 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-6 | 1687 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 5-6 | 1688 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 2 | 2-6 | 48 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 3-1 | 54 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_MasterYi_AD) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 3-2 | 57 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sentry) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 4-4 | 86 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Teemo) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 4-6 | 90 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Tristana) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 2 | 1-1 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-4 | 295 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-1 | 354 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-2 | 417 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-4 | 545 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-5 | 609 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-6 | 671 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-7 | 708 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-1 | 770 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-2 | 831 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-3 | 870 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-4 | 933 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-5 | 995 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-6 | 1034 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-7 | 1096 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-1 | 1149 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-2 | 1199 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-3 | 1249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-4 | 1298 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-5 | 1335 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-6 | 1372 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-7 | 1423 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-1 | 1476 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-2 | 1529 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-3 | 1583 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 5-3 | 1584 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 3 | 1-4 | 21 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 3 | 2-6 | 48 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yunara) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 3 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 2-1 | 331 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-2 | 393 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-3 | 452 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-4 | 511 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-5 | 572 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-6 | 634 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-7 | 671 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-1 | 732 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-2 | 793 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 831 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-4 | 892 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 951 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 987 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-7 | 1046 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 1094 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-2 | 1142 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-3 | 1190 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-4 | 1240 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-5 | 1278 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-6 | 1316 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-7 | 1366 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-1 | 1419 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 5-1 | 1420 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 4 | 1-3 | 14 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 1-4 | 20 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Teemo) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 3-5 | 67 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yunara) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 4-4 | 86 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yunara) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 4 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 4-5 | 1290 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-6 | 1328 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-7 | 1382 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-1 | 1434 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-2 | 1486 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-3 | 1540 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-4 | 1592 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-5 | 1644 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-6 | 1684 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-7 | 1736 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-1 | 1789 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 6-1 | 1790 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 5 | 1-4 | 19 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Cinderling18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 2-5 | 41 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 4-4 | 86 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Shen) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 4-7 | 92 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_CrimsonRaptor18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 5-1 | 95 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Aphelios) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 5-3 | 101 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Diana) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 5-4 | 104 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Caitlyn) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 5-5 | 107 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Diana) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 5-6 | 110 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Ahri) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 5-7 | 113 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_CrimsonRaptor18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 5 | 6-2 | 118 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Amumu18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 5 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-2 | 127 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-3 | 211 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-2 | 407 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-2 | 408 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-7 | 723 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-7 | 724 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-1 | 787 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-1 | 788 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-2 | 851 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-3 | 887 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-3 | 888 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-4 | 947 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-5 | 1008 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-6 | 1046 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-6 | 1047 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-7 | 1108 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-7 | 1109 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-1 | 1159 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-1 | 1160 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-2 | 1210 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-2 | 1211 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-3 | 1264 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-3 | 1265 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-4 | 1314 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-4 | 1315 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-5 | 1352 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-5 | 1353 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-6 | 1390 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-6 | 1391 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-7 | 1440 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-7 | 1441 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-1 | 1491 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-1 | 1492 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-2 | 1543 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-2 | 1544 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-3 | 1595 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-3 | 1596 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-4 | 1647 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-4 | 1648 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-5 | 1698 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-5 | 1699 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-6 | 1737 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-6 | 1738 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-7 | 1788 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-7 | 1789 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 6-1 | 1841 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 6-1 | 1842 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 6-2 | 1893 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 6-2 | 1894 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| MEDIUM | Jogador 6 | 2-5 | 42 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 2-6 | 46 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Varus) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 6 | 1-1 | 80 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-3 | 236 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-1 | 354 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-2 | 416 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-3 | 477 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-4 | 537 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-5 | 609 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-5 | 610 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-6 | 670 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-6 | 671 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-1 | 772 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-2 | 834 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-2 | 835 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-4 | 937 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-5 | 999 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-5 | 1000 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-6 | 1039 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 3-7 | 1101 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 1102 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-1 | 1153 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 1154 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-2 | 1202 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-2 | 1203 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-3 | 1252 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-3 | 1253 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-4 | 1302 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-4 | 1303 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-5 | 1340 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-5 | 1341 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-6 | 1378 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-6 | 1379 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-7 | 1428 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-1 | 1478 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-2 | 1528 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-3 | 1576 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-4 | 1628 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| MEDIUM | Jogador 7 | 2-6 | 48 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 7 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-3 | 199 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 1-4 | 258 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-1 | 331 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-3 | 458 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-4 | 522 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-5 | 586 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-6 | 647 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-7 | 686 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-3 | 1239 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-4 | 1291 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-5 | 1332 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-6 | 1373 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-7 | 1426 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-1 | 1479 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-2 | 1530 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-3 | 1582 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-3 | 1583 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 8 | 1-3 | 14 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Karma18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 1-4 | 20 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_RekSai) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 2-1 | 23 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sentry) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 2-3 | 34 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 2-4 | 37 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Cinderling18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 8 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-6 | 658 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 2-7 | 695 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-1 | 759 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-5 | 986 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-6 | 1025 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-7 | 1089 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-5 | 1334 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-6 | 1374 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-7 | 1428 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-1 | 1483 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-1 | 1484 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- Alertas de posicionamento dependem de role/row nos dados; em tabuleiro achatado assume-se grade 4x7 com rows 0-1 na frontline, convenção a validar no Viewer.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
