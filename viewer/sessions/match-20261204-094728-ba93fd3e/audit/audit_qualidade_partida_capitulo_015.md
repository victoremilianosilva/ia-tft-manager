<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **16**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3117**
- Achados: **222**
- CRITICAL: 0 | HIGH: 0 | MEDIUM: 37 | LOW: 185

## Metadados da sessão

- Match ID: ba93fd3e-954d-4ba4-a26e-e451674f5bc3
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: c67104980c72050666d58dee5316783592d6ef733845e0dd7a9680b76606e721
- Policy: TFTPolicy | Observation dim: 1 | Action dims: [9, 5, 9, 28, 28, 28]
- Sidecars estruturados descobertos: 8

- Decisões analisadas enquanto os jogadores estavam vivos: **2722**
- Entradas posteriores à eliminação ignoradas: **395**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 235 | 6 | 0 | 0 | 10 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 288 | 6 | 0 | 0 | 17 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 7 | 266 | 6 | 0 | 0 | 10 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings posicionamento |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 72 | 17 | 12 | 0 | 0 | 3 | 32 | 0.0000 | 0 | 39 |
- Jogador 1 — ações por estratégia: None::BUY: 17, None::ITEM: 8, None::MOVE_BENCH: 21, None::MOVE_BOARD: 11, None::PASS: 3, None::SELL: 12
- Jogador 1 — recompensas por ação: BUY: média 0.0000 (n=17), ITEM: média 0.0000 (n=8), MOVE_BENCH: média 0.0000 (n=21), MOVE_BOARD: média 0.0000 (n=11), PASS: média 0.0000 (n=3), SELL: média 0.0000 (n=12)
| Jogador 2 | 71 | 16 | 10 | 0 | 0 | 3 | 29 | 0.0000 | 0 | 14 |
- Jogador 2 — ações por estratégia: None::BUY: 16, None::ITEM: 13, None::MOVE_BENCH: 25, None::MOVE_BOARD: 4, None::PASS: 3, None::SELL: 10
- Jogador 2 — recompensas por ação: BUY: média 0.0000 (n=16), ITEM: média 0.0000 (n=13), MOVE_BENCH: média 0.0000 (n=25), MOVE_BOARD: média 0.0000 (n=4), PASS: média 0.0000 (n=3), SELL: média 0.0000 (n=10)
| Jogador 3 | 73 | 17 | 10 | 3 | 0 | 2 | 33 | 0.0000 | 0 | 31 |
- Jogador 3 — ações por estratégia: None::BUY: 17, None::BUY_XP: 3, None::ITEM: 8, None::MOVE_BENCH: 24, None::MOVE_BOARD: 9, None::PASS: 2, None::SELL: 10
- Jogador 3 — recompensas por ação: BUY: média 0.0000 (n=17), BUY_XP: média 0.0000 (n=3), ITEM: média 0.0000 (n=8), MOVE_BENCH: média 0.0000 (n=24), MOVE_BOARD: média 0.0000 (n=9), PASS: média 0.0000 (n=2), SELL: média 0.0000 (n=10)
| Jogador 4 | 56 | 10 | 5 | 0 | 0 | 2 | 31 | 0.0000 | 0 | 10 |
- Jogador 4 — ações por estratégia: None::BUY: 10, None::ITEM: 8, None::MOVE_BENCH: 28, None::MOVE_BOARD: 3, None::PASS: 2, None::SELL: 5
- Jogador 4 — recompensas por ação: BUY: média 0.0000 (n=10), ITEM: média 0.0000 (n=8), MOVE_BENCH: média 0.0000 (n=28), MOVE_BOARD: média 0.0000 (n=3), PASS: média 0.0000 (n=2), SELL: média 0.0000 (n=5)
| Jogador 5 | 58 | 11 | 6 | 0 | 1 | 4 | 31 | 0.0000 | 0 | 24 |
- Jogador 5 — ações por estratégia: None::BUY: 11, None::ITEM: 5, None::MOVE_BENCH: 26, None::MOVE_BOARD: 5, None::PASS: 4, None::REROLL: 1, None::SELL: 6
- Jogador 5 — recompensas por ação: BUY: média 0.0000 (n=11), ITEM: média 0.0000 (n=5), MOVE_BENCH: média 0.0000 (n=26), MOVE_BOARD: média 0.0000 (n=5), PASS: média 0.0000 (n=4), REROLL: média 0.0000 (n=1), SELL: média 0.0000 (n=6)
| Jogador 6 | 71 | 17 | 12 | 0 | 0 | 3 | 27 | 0.0000 | 0 | 36 |
- Jogador 6 — ações por estratégia: None::BUY: 17, None::ITEM: 12, None::MOVE_BENCH: 20, None::MOVE_BOARD: 7, None::PASS: 3, None::SELL: 12
- Jogador 6 — recompensas por ação: BUY: média 0.0000 (n=17), ITEM: média 0.0000 (n=12), MOVE_BENCH: média 0.0000 (n=20), MOVE_BOARD: média 0.0000 (n=7), PASS: média 0.0000 (n=3), SELL: média 0.0000 (n=12)
| Jogador 7 | 65 | 10 | 4 | 0 | 1 | 4 | 39 | 0.0000 | 0 | 25 |
- Jogador 7 — ações por estratégia: None::BUY: 10, None::ITEM: 7, None::MOVE_BENCH: 22, None::MOVE_BOARD: 17, None::PASS: 4, None::REROLL: 1, None::SELL: 4
- Jogador 7 — recompensas por ação: BUY: média 0.0000 (n=10), ITEM: média 0.0000 (n=7), MOVE_BENCH: média 0.0000 (n=22), MOVE_BOARD: média 0.0000 (n=17), PASS: média 0.0000 (n=4), REROLL: média 0.0000 (n=1), SELL: média 0.0000 (n=4)
| Jogador 8 | 58 | 14 | 8 | 0 | 0 | 2 | 31 | 0.0000 | 0 | 6 |
- Jogador 8 — ações por estratégia: None::BUY: 14, None::ITEM: 3, None::MOVE_BENCH: 28, None::MOVE_BOARD: 3, None::PASS: 2, None::SELL: 8
- Jogador 8 — recompensas por ação: BUY: média 0.0000 (n=14), ITEM: média 0.0000 (n=3), MOVE_BENCH: média 0.0000 (n=28), MOVE_BOARD: média 0.0000 (n=3), PASS: média 0.0000 (n=2), SELL: média 0.0000 (n=8)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | ? | 09:47:33 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | ? | 09:47:35 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | ? | 09:47:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 09:47:41 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 09:47:43 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 09:47:45 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 09:47:53 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 09:47:55 | VENDEU: Grompe (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 09:47:57 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 09:48:03 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 09:48:05 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 09:48:06 | MOVE Board -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 09:48:13 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Kobuko (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 09:48:18 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Kobuko (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 09:48:27 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 09:48:29 | VENDEU: Diana (i:6.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 09:48:39 | MOVE Board -> Board: Karma (i:2.0) <-> Kobuko (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 09:48:42 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 09:48:43 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 09:48:53 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 09:49:11 | VENDEU: Kog'Maw (i:6.0) | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 09:49:13 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 09:49:15 | MOVE Bench -> Board: Vi (i:6.0) <-> Ornn (i:2.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 09:49:26 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 09:49:29 | MOVE Board -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 09:49:31 | PASSOU TURNO | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 09:49:44 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 09:50:07 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_SparringGloves -> Kobuko (i:2.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 09:50:10 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 09:50:25 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 09:50:28 | MOVE Board -> Board: Karma (i:2.0) <-> Vi (i:6.0) | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 09:50:43 | MOVE Board -> Board: Vi (i:6.0) <-> Vazio | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 09:50:46 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 09:51:02 | MOVE Bench -> Board: Rengar (i:6.0) <-> Karma (i:2.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 09:51:06 | VENDEU: Karma (i:2.0) | None | — | 100 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 09:51:23 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 111 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 09:51:26 | VENDEU: Yunara (i:4.0) | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 09:51:44 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 09:51:47 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 09:52:06 | COMPROU: Nidalee (Custo 4 \| i:8.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 09:52:39 | VENDEU: Nidalee (i:8.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 09:52:42 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 09:53:02 | MOVE Bench -> Board: Rammus (i:6.0) <-> Ornn (i:2.0) | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 09:53:05 | VENDEU: Ornn (i:2.0) | None | — | 155 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 09:53:27 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 09:53:31 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vazio | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 09:53:56 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Vi (i:6.0) | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 09:54:00 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_RecurveBow -> Vi (i:6.0) | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 09:54:25 | COMPROU: Malphite (Custo 4 \| i:8.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 09:54:29 | MOVE Bench -> Board: Malphite (i:8.0) <-> Rammus (i:6.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 09:54:56 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rammus (i:6.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 09:55:00 | MOVE Bench -> Board: Rammus (i:6.0) <-> Malphite (i:8.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 09:55:27 | MOVE Bench -> Board: Malphite (i:8.0) <-> Rammus (i:6.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 09:56:16 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rammus (i:6.0) | None | — | 217 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 09:56:20 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rengar (i:6.0) | None | — | 217 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 09:56:48 | MOVE Bench -> Board: Rengar (i:6.0) <-> Rammus (i:6.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 09:56:52 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_RecurveBow -> Vi (i:6.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 09:57:22 | MOVE Bench -> Board: Rammus (i:6.0) <-> Malphite (i:8.0) | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 09:57:27 | MOVE Bench -> Board: Malphite (i:8.0) <-> Rammus (i:6.0) | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 09:57:56 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_ChainVest -> Rengar (i:6.0) | None | — | 258 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 09:58:01 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 256 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 09:58:31 | VENDEU: Shen (i:4.0) | None | — | 271 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 09:58:36 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rengar (i:6.0) | None | — | 271 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 09:59:17 | MOVE Bench -> Board: Rengar (i:6.0) <-> Rammus (i:6.0) | None | — | 285 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 09:59:53 | VENDEU: Rammus (i:6.0) | None | — | 302 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 09:59:58 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 299 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 10:00:59 | EQUIP_FROM_INVENTORY: TFT_Item_TitansResolve -> Rammus (i:6.0) (tabuleiro slot 11) | None | — | 312 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 10:01:04 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Rengar (i:6.0) | None | — | 312 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-1 | 10:01:38 | MOVE Bench -> Board: Rengar (i:6.0) <-> Malphite (i:8.0) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-1 | 10:01:43 | VENDEU: Malphite (i:8.0) | None | — | 330 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 10:02:17 | COMPROU: Nidalee (Custo 4 \| i:8.0) | None | — | 336 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 10:02:21 | VENDEU: Nidalee (i:8.0) | None | — | 340 | 5 | — | — | 0.0000 |  |
| Jogador 2 | ? | 09:47:33 | VENDEU: Veigar (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 09:47:35 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 09:47:36 | VENDEU: Karma (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 09:47:37 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | ? | 09:47:38 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 09:47:41 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 09:47:43 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 09:47:45 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 09:47:47 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 09:47:53 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 09:47:55 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 09:47:57 | MOVE Bench -> Board: Leona (i:2.0) <-> Camille (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 09:48:03 | MOVE Bench -> Board: Camille (i:2.0) <-> Sejuani (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 09:48:05 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Leona (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 09:48:06 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 09:48:13 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 09:48:18 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Camille (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 09:48:27 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_GiantsBelt -> Camille (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 09:48:29 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 09:48:39 | MOVE Bench -> Board: Shen (i:4.0) <-> Camille (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 09:48:42 | MOVE Bench -> Board: Camille (i:2.0) <-> Sejuani (i:4.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 09:48:43 | PASSOU TURNO | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 09:48:53 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Shen (i:4.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 09:49:11 | MOVE Bench -> Board: Shen (i:4.0) <-> Camille (i:2.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 09:49:13 | MOVE Bench -> Board: Camille (i:2.0) <-> Sejuani (i:4.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 09:49:15 | PASSOU TURNO | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 09:49:26 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 09:49:29 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 09:49:31 | VENDEU: Kog'Maw (i:6.0) | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 09:49:44 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 09:50:07 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Camille (i:2.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 09:50:10 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_RecurveBow -> Kha'Zix (i:6.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 09:50:25 | VENDEU: Camille (i:2.0) | None | — | 74 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 09:50:28 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Shen (i:4.0) (tabuleiro slot 2) | None | — | 74 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 09:50:43 | EQUIP_FROM_INVENTORY: TFT_Item_PowerGauntlet -> Shen (i:4.0) (tabuleiro slot 2) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 09:50:46 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 09:51:02 | VENDEU: Cassiopeia (i:6.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 09:51:06 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 95 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 09:51:23 | MOVE Bench -> Board: Elise (i:4.0) <-> Leona (i:2.0) | None | — | 106 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 09:51:26 | MOVE Bench -> Board: Leona (i:2.0) <-> Shen (i:4.0) | None | — | 106 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 09:51:44 | VENDEU: Shen (i:4.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 09:51:47 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Leona (i:2.0) (tabuleiro slot 2) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 09:52:06 | EQUIP_FROM_INVENTORY: TFT_Item_PowerGauntlet -> Kha'Zix (i:6.0) (tabuleiro slot 11) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 09:52:39 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 09:52:42 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Leona (i:2.0) | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 09:53:02 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 09:53:05 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Kha'Zix (i:6.0) | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 09:53:27 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_ChainVest -> Ornn (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 09:53:31 | MOVE Board -> Board: Kha'Zix (i:6.0) <-> Vazio | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 09:53:56 | MOVE Board -> Board: Leona (i:2.0) <-> Kha'Zix (i:6.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 09:54:00 | MOVE Board -> Board: Kha'Zix (i:6.0) <-> Ornn (i:2.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 09:54:25 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 09:54:29 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 09:54:56 | VENDEU: Tristana (i:6.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 09:55:00 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 09:55:27 | VENDEU: LeBlanc (i:4.0) | None | — | 203 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 09:56:16 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_ChainVest -> Leona (i:2.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 09:56:20 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_ChainVest -> Leona (i:2.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 09:56:48 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 222 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 09:56:52 | MOVE Bench -> Board: Rengar (i:6.0) <-> Hecarim (i:6.0) | None | — | 222 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 09:57:22 | VENDEU: Hecarim (i:6.0) | None | — | 237 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 09:57:27 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 234 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 09:57:56 | MOVE Bench -> Board: Diana (i:6.0) <-> Rengar (i:6.0) | None | — | 245 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 09:58:01 | MOVE Bench -> Board: Rengar (i:6.0) <-> Ornn (i:2.0) | None | — | 245 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 09:58:31 | MOVE Bench -> Board: Ornn (i:2.0) <-> Diana (i:6.0) | None | — | 256 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 09:58:36 | MOVE Bench -> Board: Diana (i:6.0) <-> Rengar (i:6.0) | None | — | 256 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 09:59:17 | MOVE Bench -> Board: Rengar (i:6.0) <-> Ornn (i:2.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 09:59:53 | VENDEU: Ornn (i:2.0) | None | — | 278 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 09:59:58 | EQUIP_FROM_INVENTORY: TFT_Item_Crownguard -> Rengar (i:6.0) (tabuleiro slot 2) | None | — | 278 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 10:00:59 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Rengar (i:6.0) (tabuleiro slot 2) | None | — | 289 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 10:01:04 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 3 | ? | 09:47:33 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | ? | 09:47:35 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | ? | 09:47:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 09:47:41 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 09:47:43 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 09:47:45 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 09:47:47 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 09:47:53 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 09:47:55 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Ornn (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 09:47:57 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 09:48:03 | VENDEU: Rek'Sai (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 09:48:05 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 09:48:06 | VENDEU: Grompe (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 09:48:13 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 09:48:18 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 09:48:27 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 09:48:29 | MOVE Bench -> Board: Diana (i:6.0) <-> Akali (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 09:48:39 | MOVE Bench -> Board: Akali (i:2.0) <-> Lobo Trevoguari (i:4.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 09:48:42 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 16 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 09:48:43 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 09:48:53 | MOVE Bench -> Board: Rammus (i:6.0) <-> Akali (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 09:49:11 | MOVE Bench -> Board: Akali (i:2.0) <-> Diana (i:6.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 09:49:13 | MOVE Bench -> Board: Diana (i:6.0) <-> Rammus (i:6.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 09:49:15 | PASSOU TURNO | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 09:49:26 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vazio | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 09:49:29 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Ornn (i:2.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 09:49:31 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Ornn (i:2.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 09:49:44 | MOVE Board -> Board: Rammus (i:6.0) <-> Vazio | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 09:50:07 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 09:50:10 | MOVE Bench -> Board: Vi (i:6.0) <-> Diana (i:6.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 09:50:25 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_TearOfTheGoddess -> Ornn (i:2.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 09:50:28 | MOVE Bench -> Board: Diana (i:6.0) <-> Akali (i:2.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 09:50:43 | VENDEU: Akali (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 09:50:46 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 09:51:02 | VENDEU: Sivir (i:8.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 09:51:06 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 09:51:23 | MOVE Bench -> Board: Alistar (i:4.0) <-> Vi (i:6.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 09:51:26 | MOVE Bench -> Board: Vi (i:6.0) <-> Diana (i:6.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 09:51:44 | VENDEU: Diana (i:6.0) | None | — | 107 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 09:51:47 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 105 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 09:52:06 | VENDEU: Kayle (i:4.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 09:52:39 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_ChainVest -> Rammus (i:6.0) | None | — | 129 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 09:52:42 | MOVE Board -> Board: Ornn (i:2.0) <-> Rammus (i:6.0) | None | — | 129 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 09:53:02 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_SparringGloves -> Alistar (i:4.0) | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 09:53:05 | MOVE Board -> Board: Rammus (i:6.0) <-> Vazio | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 09:53:27 | MOVE Board -> Board: Aronguejo (i:4.0) <-> Ornn (i:2.0) | None | — | 152 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 09:53:31 | MOVE Board -> Board: Aronguejo (i:4.0) <-> Rammus (i:6.0) | None | — | 152 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 09:53:56 | MOVE Board -> Board: Rammus (i:6.0) <-> Vazio | None | — | 162 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 09:54:00 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 162 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 09:54:25 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 09:54:29 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vazio | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 09:54:56 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 09:55:00 | MOVE Bench -> Board: Rengar (i:6.0) <-> Alistar (i:4.0) | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 09:55:27 | MOVE Bench -> Board: Alistar (i:4.0) <-> Krugue (i:6.0) | None | — | 189 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 09:56:16 | MOVE Bench -> Board: Krugue (i:6.0) <-> Rengar (i:6.0) | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 09:56:20 | MOVE Bench -> Board: Rengar (i:6.0) <-> Vi (i:6.0) | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 09:56:48 | VENDEU: Vi (i:6.0) | None | — | 213 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 09:56:52 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Krugue (i:6.0) | None | — | 213 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 09:57:22 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_ChainVest -> Krugue (i:6.0) | None | — | 223 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 09:57:27 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 09:57:56 | VENDEU: Master Yi (i:6.0) | None | — | 234 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 09:58:01 | BUY XP | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-4 | 09:58:31 | BUY XP | None | — | 236 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-4 | 09:58:36 | BUY XP | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 09:59:17 | MOVE Board -> Board: Alistar (i:4.0) <-> Ornn (i:2.0) | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 09:59:53 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 09:59:58 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Vazio | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 10:00:59 | EQUIP_FROM_INVENTORY: TFT_Item_GuinsoosRageblade -> Rammus (i:6.0) (tabuleiro slot 23) | None | — | 264 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 10:01:04 | COMPROU: Ahri (Custo 4 \| i:8.0) | None | — | 260 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 10:01:38 | VENDEU: Ahri (i:8.0) | None | — | 276 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 10:01:43 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 10:02:17 | MOVE Bench -> Board: Rengar (i:6.0) <-> Rengar (i:6.0) | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 10:02:21 | MOVE Bench -> Board: Rengar (i:6.0) <-> Krugue (i:6.0) | None | — | 286 | 5 | — | — | 0.0000 |  |
| Jogador 4 | ? | 09:47:33 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | ? | 09:47:35 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | ? | 09:47:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 09:47:41 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 09:47:43 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 09:47:45 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 09:47:47 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 09:47:53 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 09:47:55 | VENDEU: Grompe (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 09:47:57 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 09:48:03 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 09:48:05 | VENDEU: Teemo (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 09:48:06 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 09:48:13 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NegatronCloak -> Ornn (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 09:48:18 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Ornn (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 09:48:27 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 09:48:29 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vazio | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 09:48:39 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 09:48:42 | VENDEU: LeBlanc (i:4.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 09:48:43 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 09:48:53 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Krugue (i:6.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 09:49:11 | MOVE Bench -> Board: Krugue (i:6.0) <-> Camille (i:2.0) | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 09:49:13 | MOVE Bench -> Board: Camille (i:2.0) <-> Kobuko (i:2.0) | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 09:49:15 | PASSOU TURNO | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 09:49:26 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Krugue (i:6.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 09:49:29 | MOVE Bench -> Board: Krugue (i:6.0) <-> Camille (i:2.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 09:49:31 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 09:49:44 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 09:50:07 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Kobuko (i:2.0) | None | — | 68 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 09:50:10 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Rakan (i:2.0) | None | — | 68 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 09:50:25 | MOVE Bench -> Board: Rakan (i:2.0) <-> Master Yi (i:6.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 09:50:28 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Kobuko (i:2.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 09:50:43 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Krugue (i:6.0) | None | — | 92 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 09:50:46 | MOVE Bench -> Board: Krugue (i:6.0) <-> Rakan (i:2.0) | None | — | 92 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 09:51:02 | MOVE Bench -> Board: Rakan (i:2.0) <-> Kobuko (i:2.0) | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 09:51:06 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Krugue (i:6.0) | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 09:51:23 | MOVE Bench -> Board: Krugue (i:6.0) <-> Rakan (i:2.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 09:51:26 | MOVE Bench -> Board: Rakan (i:2.0) <-> Camille (i:2.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 09:51:44 | MOVE Bench -> Board: Camille (i:2.0) <-> Krugue (i:6.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 09:51:47 | MOVE Bench -> Board: Krugue (i:6.0) <-> Kobuko (i:2.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 09:52:06 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Camille (i:2.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 09:52:39 | MOVE Bench -> Board: Camille (i:2.0) <-> Krugue (i:6.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 09:52:42 | MOVE Bench -> Board: Krugue (i:6.0) <-> Kobuko (i:2.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 09:53:02 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 09:53:05 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Camille (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 09:53:27 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_TearOfTheGoddess -> Ornn (i:2.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 09:53:31 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_GiantsBelt -> Camille (i:2.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 09:53:56 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 183 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 09:54:00 | VENDEU: Yunara (i:4.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 09:54:25 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 09:54:29 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Krugue (i:6.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 09:54:56 | MOVE Bench -> Board: Krugue (i:6.0) <-> Camille (i:2.0) | None | — | 208 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 09:55:00 | VENDEU: Camille (i:2.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 09:55:27 | EQUIP_FROM_INVENTORY: TFT_Item_Bloodthirster -> Krugue (i:6.0) (tabuleiro slot 2) | None | — | 222 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 09:56:16 | EQUIP_FROM_INVENTORY: TFT_Item_WarmogsArmor -> Krugue (i:6.0) (tabuleiro slot 2) | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 09:56:20 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_TearOfTheGoddess -> Krugue (i:6.0) | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 5 | ? | 09:47:33 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | ? | 09:47:35 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | ? | 09:47:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 09:47:41 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 09:47:43 | MOVE Bench -> Board: Elise (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 09:47:45 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 09:47:47 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 09:47:53 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 09:47:55 | VENDEU: Yunara (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 09:47:57 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 09:48:03 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 09:48:05 | VENDEU: Kayle (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 09:48:06 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 09:48:13 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 09:48:18 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_GiantsBelt -> Sejuani (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 09:48:27 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 09:48:29 | MOVE Bench -> Board: Rammus (i:6.0) <-> Sejuani (i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 09:48:39 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Lobo Trevoguari (i:4.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 09:48:42 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 09:48:43 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 09:48:53 | MOVE Bench -> Board: Camille (i:2.0) <-> Rammus (i:6.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 09:49:11 | MOVE Bench -> Board: Rammus (i:6.0) <-> Sejuani (i:4.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 09:49:13 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Camille (i:2.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 09:49:15 | PASSOU TURNO | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 09:49:26 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 09:49:29 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_SparringGloves -> Sejuani (i:4.0) | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 09:49:31 | PASSOU TURNO | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 09:49:44 | REROLL | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 09:50:07 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Sejuani (i:4.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 09:50:10 | MOVE Board -> Board: Sejuani (i:4.0) <-> Elise (i:4.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 09:50:25 | COMPROU: Ahri (Custo 4 \| i:8.0) | None | — | 59 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 09:50:28 | MOVE Bench -> Board: Ahri (i:8.0) <-> Camille (i:2.0) | None | — | 59 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 09:50:43 | MOVE Bench -> Board: Camille (i:2.0) <-> Elise (i:4.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 09:50:46 | MOVE Bench -> Board: Elise (i:4.0) <-> Ahri (i:8.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 09:51:02 | MOVE Bench -> Board: Ahri (i:8.0) <-> Rammus (i:6.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 09:51:06 | MOVE Bench -> Board: Rammus (i:6.0) <-> Elise (i:4.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 09:51:23 | MOVE Bench -> Board: Elise (i:4.0) <-> Ahri (i:8.0) | None | — | 90 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 09:51:26 | VENDEU: Ahri (i:8.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 09:51:44 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 09:51:47 | MOVE Bench -> Board: Vi (i:6.0) <-> Rammus (i:6.0) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 09:52:06 | MOVE Bench -> Board: Rammus (i:6.0) <-> Camille (i:2.0) | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 09:52:39 | MOVE Bench -> Board: Camille (i:2.0) <-> Vi (i:6.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 09:52:42 | MOVE Bench -> Board: Vi (i:6.0) <-> Rammus (i:6.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 09:53:02 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vazio | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 09:53:05 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Vi (i:6.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 09:53:27 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_ChainVest -> Vi (i:6.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 09:53:31 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 09:53:56 | MOVE Bench -> Board: Shen (i:4.0) <-> Rammus (i:6.0) | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 09:54:00 | MOVE Bench -> Board: Rammus (i:6.0) <-> Camille (i:2.0) | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 09:54:25 | MOVE Bench -> Board: Camille (i:2.0) <-> Shen (i:4.0) | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 09:54:29 | VENDEU: Shen (i:4.0) | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 09:54:56 | MOVE Board -> Board: Vi (i:6.0) <-> Sejuani (i:4.0) | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 09:55:00 | MOVE Board -> Board: Sejuani (i:4.0) <-> Vazio | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-6 | 09:55:27 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 09:56:16 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Camille (i:2.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 09:56:20 | MOVE Bench -> Board: Camille (i:2.0) <-> Rammus (i:6.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 09:56:48 | MOVE Bench -> Board: Rammus (i:6.0) <-> Master Yi (i:6.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 09:56:52 | VENDEU: Master Yi (i:6.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 6 | ? | 09:47:33 | VENDEU: Cascalho (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 09:47:35 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 09:47:36 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 09:47:37 | MOVE Board -> Board: Leona (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | ? | 09:47:38 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 09:47:41 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 09:47:43 | VENDEU: Yunara (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 09:47:45 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 09:47:47 | MOVE Bench -> Board: Varus (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 09:47:53 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 09:47:55 | VENDEU: Teemo (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 09:47:57 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 09:48:03 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 09:48:05 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 09:48:06 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 09:48:13 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_BFSword -> Varus (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 09:48:18 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 09:48:27 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Varus (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 09:48:29 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 09:48:39 | MOVE Bench -> Board: Tristana (i:6.0) <-> Varus (i:2.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 09:48:42 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 09:48:43 | PASSOU TURNO | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 09:48:53 | VENDEU: Cascalho (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 09:49:11 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 29 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 09:49:13 | VENDEU: Grompe (i:4.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 09:49:15 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 09:49:26 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 09:49:29 | MOVE Board -> Board: Tristana (i:6.0) <-> Vazio | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 09:49:31 | PASSOU TURNO | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 09:49:44 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 46 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 09:50:07 | MOVE Bench -> Board: Vi (i:6.0) <-> Camille (i:2.0) | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 09:50:10 | MOVE Bench -> Board: Camille (i:2.0) <-> Leona (i:2.0) | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 09:50:25 | MOVE Bench -> Board: Leona (i:2.0) <-> Vi (i:6.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 09:50:28 | MOVE Bench -> Board: Vi (i:6.0) <-> Camille (i:2.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 09:50:43 | MOVE Bench -> Board: Camille (i:2.0) <-> Leona (i:2.0) | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 09:50:46 | MOVE Bench -> Board: Leona (i:2.0) <-> Varus (i:2.0) | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 09:51:02 | VENDEU: Varus (i:2.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 09:51:06 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Tristana (i:6.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 09:51:23 | EQUIP_FROM_INVENTORY: TFT_Item_HextechGunblade -> Camille (i:2.0) (tabuleiro slot 2) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 09:51:26 | EQUIP_FROM_INVENTORY: TFT_Item_Redemption -> Camille (i:2.0) (tabuleiro slot 2) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 09:51:44 | MOVE Board -> Board: Caitlyn (i:4.0) <-> Tristana (i:6.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 09:51:47 | MOVE Board -> Board: Tristana (i:6.0) <-> Vazio | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 09:52:06 | COMPROU: Azuporã (Custo 4 \| i:8.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 09:52:39 | VENDEU: Azuporã (i:8.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 09:52:42 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_BFSword -> Camille (i:2.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 09:53:02 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 150 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 09:53:05 | VENDEU: Master Yi (i:6.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 09:53:27 | COMPROU: Amumu (Custo 4 \| i:8.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 09:53:31 | VENDEU: Amumu (i:8.0) | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 09:53:56 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 09:54:00 | MOVE Bench -> Board: Rengar (i:6.0) <-> Vazio | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 09:54:25 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NeedlesslyLargeRod -> Caitlyn (i:4.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 09:54:29 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 180 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 09:54:56 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 09:55:00 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 09:55:27 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Camille (i:2.0) | None | — | 200 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 09:56:16 | MOVE Bench -> Board: Camille (i:2.0) <-> Rengar (i:6.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 09:56:20 | MOVE Bench -> Board: Rengar (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 09:56:48 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Camille (i:2.0) | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 09:56:52 | MOVE Bench -> Board: Camille (i:2.0) <-> Rengar (i:6.0) | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 09:57:22 | MOVE Bench -> Board: Rengar (i:6.0) <-> Vi (i:6.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 09:57:27 | MOVE Bench -> Board: Vi (i:6.0) <-> Camille (i:2.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 09:57:56 | VENDEU: Camille (i:2.0) | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 09:58:01 | EQUIP_FROM_INVENTORY: TFT_Item_SteraksGage -> Vi (i:6.0) (tabuleiro slot 2) | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 09:58:31 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Vi (i:6.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 09:58:36 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_ChainVest -> Vi (i:6.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 09:59:17 | EQUIP_FROM_INVENTORY: TFT_Item_HextechGunblade -> Caitlyn (i:4.0) (tabuleiro slot 8) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 09:59:53 | MOVE Board -> Board: Tristana (i:6.0) <-> Caitlyn (i:4.0) | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 09:59:58 | MOVE Board -> Board: Caitlyn (i:4.0) <-> Kha'Zix (i:6.0) | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 10:00:59 | MOVE Board -> Board: Kha'Zix (i:6.0) <-> Vazio | None | — | 288 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 10:01:04 | EQUIP_FROM_INVENTORY: TFT_Item_Redemption -> Tristana (i:6.0) (tabuleiro slot 8) | None | — | 288 | 5 | — | — | 0.0000 |  |
| Jogador 7 | ? | 09:47:33 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | ? | 09:47:35 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | ? | 09:47:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 09:47:41 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 09:47:43 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 09:47:45 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 09:47:47 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 09:47:53 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 09:47:55 | MOVE Bench -> Board: Elise (i:4.0) <-> Kobuko (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 09:47:57 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 09:48:03 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Elise (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 09:48:05 | MOVE Bench -> Board: Elise (i:4.0) <-> Kobuko (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 09:48:06 | PASSOU TURNO | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 09:48:13 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 09:48:18 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Kobuko (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 09:48:27 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 09:48:29 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Kobuko (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 09:48:39 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 09:48:42 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Hecarim (i:6.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 09:48:43 | PASSOU TURNO | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 09:48:53 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Elise (i:4.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 09:49:11 | MOVE Bench -> Board: Elise (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 09:49:13 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Hecarim (i:6.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 09:49:15 | PASSOU TURNO | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 09:49:26 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Vazio | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 09:49:29 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_GiantsBelt -> Kobuko (i:2.0) | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 09:49:31 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Akali (i:2.0) | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 09:49:44 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 09:50:07 | MOVE Board -> Board: Elise (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 09:50:10 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 09:50:25 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Kobuko (i:2.0) | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 09:50:28 | MOVE Board -> Board: Elise (i:4.0) <-> Akali (i:2.0) | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 09:50:43 | MOVE Board -> Board: Akali (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 09:50:46 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 09:51:02 | MOVE Board -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 09:51:06 | MOVE Board -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 09:51:23 | MOVE Board -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 09:51:26 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 09:51:44 | MOVE Board -> Board: Akali (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 09:51:47 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 09:52:06 | MOVE Bench -> Board: Krugue (i:6.0) <-> Hecarim (i:6.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 09:52:39 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Krugue (i:6.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 09:52:42 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_ChainVest -> Krugue (i:6.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 09:53:02 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Vazio | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 09:53:05 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 09:53:27 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Krugue (i:6.0) | None | — | 157 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 09:53:31 | MOVE Bench -> Board: Krugue (i:6.0) <-> Hecarim (i:6.0) | None | — | 157 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 09:53:56 | VENDEU: Hecarim (i:6.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 09:54:00 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 09:54:25 | REROLL | None | — | 180 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 09:54:29 | VENDEU: Fiddlesticks (i:6.0) | None | — | 183 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 09:54:56 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 190 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 09:55:00 | VENDEU: Rammus (i:6.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 09:55:27 | MOVE Board -> Board: Krugue (i:6.0) <-> Rek'Sai (i:2.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 09:56:16 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_ChainVest -> Krugue (i:6.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 09:56:20 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_GiantsBelt -> Sejuani (i:4.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 09:56:48 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 224 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 09:56:52 | VENDEU: Kayle (i:4.0) | None | — | 226 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 09:57:22 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Kobuko (i:2.0) | None | — | 238 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 09:57:27 | MOVE Board -> Board: Kobuko (i:2.0) <-> Elise (i:4.0) | None | — | 238 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 09:57:56 | MOVE Board -> Board: Elise (i:4.0) <-> Vazio | None | — | 248 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 09:58:01 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 245 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 09:58:31 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Sejuani (i:4.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 09:58:36 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Elise (i:4.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 09:59:17 | MOVE Bench -> Board: Elise (i:4.0) <-> Kha'Zix (i:6.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 8 | ? | 09:47:33 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | ? | 09:47:35 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | ? | 09:47:36 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 09:47:41 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 09:47:43 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 09:47:45 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 09:47:47 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 09:47:53 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 09:47:55 | VENDEU: Karma (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 09:47:57 | MOVE Board -> Board: Leona (i:2.0) <-> Rakan (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 09:48:03 | MOVE Board -> Board: Kobuko (i:2.0) <-> Leona (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 09:48:05 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 09:48:06 | VENDEU: Rek'Sai (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 09:48:13 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Rakan (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 09:48:18 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_TearOfTheGoddess -> Leona (i:2.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 09:48:27 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 09:48:29 | MOVE Bench -> Board: Krugue (i:6.0) <-> Rakan (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 09:48:39 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 09:48:42 | VENDEU: Cassiopeia (i:6.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 09:48:43 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 09:48:53 | VENDEU: Rubrivirim (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 09:49:11 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 09:49:13 | MOVE Bench -> Board: Rammus (i:6.0) <-> Krugue (i:6.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 09:49:15 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 09:49:26 | MOVE Bench -> Board: Leona (i:2.0) <-> Rammus (i:6.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 09:49:29 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vazio | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 09:49:31 | PASSOU TURNO | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 09:49:44 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 09:50:07 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 09:50:10 | MOVE Bench -> Board: Leona (i:2.0) <-> Rammus (i:6.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 09:50:25 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vi (i:6.0) | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 09:50:28 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 65 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 09:50:43 | MOVE Bench -> Board: Leona (i:2.0) <-> Rammus (i:6.0) | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 09:50:46 | MOVE Bench -> Board: Rammus (i:6.0) <-> Krugue (i:6.0) | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 09:51:02 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 09:51:06 | MOVE Bench -> Board: Leona (i:2.0) <-> Vi (i:6.0) | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 09:51:23 | MOVE Bench -> Board: Vi (i:6.0) <-> Krugue (i:6.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 09:51:26 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 09:51:44 | MOVE Bench -> Board: Leona (i:2.0) <-> Rammus (i:6.0) | None | — | 106 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 09:51:47 | VENDEU: Rammus (i:6.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 09:52:06 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 09:52:39 | VENDEU: Lobo Trevoguari (i:4.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 09:52:42 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 09:53:02 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 09:53:05 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 09:53:27 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 144 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 09:53:31 | VENDEU: Diana (i:6.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 09:53:56 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 155 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 09:54:00 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NeedlesslyLargeRod -> Leona (i:2.0) | None | — | 155 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 09:54:25 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Krugue (i:6.0) | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 09:54:29 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 166 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 09:54:56 | MOVE Bench -> Board: Leona (i:2.0) <-> Fiddlesticks (i:6.0) | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 09:55:00 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vi (i:6.0) | None | — | 177 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 09:55:27 | MOVE Bench -> Board: Vi (i:6.0) <-> Leona (i:2.0) | None | — | 188 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 09:56:16 | MOVE Bench -> Board: Leona (i:2.0) <-> Fiddlesticks (i:6.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 09:56:20 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vi (i:6.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 09:56:48 | MOVE Bench -> Board: Vi (i:6.0) <-> Krugue (i:6.0) | None | — | 208 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 09:56:52 | MOVE Bench -> Board: Krugue (i:6.0) <-> Leona (i:2.0) | None | — | 208 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings de posição |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 35 | 35 | 175 | 35 | 20 | 72 | 0 | 39 |
| Jogador 2 | 33 | 33 | 165 | 33 | 20 | 71 | 0 | 14 |
| Jogador 3 | 35 | 35 | 175 | 35 | 24 | 73 | 0 | 31 |
| Jogador 4 | 26 | 26 | 130 | 26 | 18 | 56 | 0 | 10 |
| Jogador 5 | 27 | 28 | 140 | 27 | 22 | 58 | 0 | 24 |
| Jogador 6 | 33 | 33 | 165 | 33 | 26 | 71 | 0 | 36 |
| Jogador 7 | 31 | 32 | 160 | 31 | 21 | 65 | 0 | 25 |
| Jogador 8 | 27 | 27 | 135 | 27 | 17 | 58 | 0 | 6 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 72 | 72 | 72 | 0 | 64 | 0 | 72 | 72 | 72 | 17/12 |
| Jogador 2 | 71 | 71 | 71 | 0 | 58 | 0 | 71 | 71 | 71 | 16/10 |
| Jogador 3 | 73 | 73 | 73 | 0 | 65 | 0 | 73 | 73 | 73 | 17/10 |
| Jogador 4 | 56 | 56 | 56 | 0 | 48 | 0 | 56 | 56 | 56 | 10/5 |
| Jogador 5 | 58 | 58 | 58 | 0 | 53 | 0 | 58 | 58 | 58 | 11/6 |
| Jogador 6 | 71 | 71 | 71 | 0 | 59 | 0 | 71 | 71 | 71 | 17/12 |
| Jogador 7 | 65 | 65 | 65 | 0 | 58 | 0 | 65 | 65 | 65 | 10/4 |
| Jogador 8 | 58 | 58 | 58 | 0 | 55 | 0 | 58 | 58 | 58 | 14/8 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 9 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 12 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +24247863-54d4-4674-86e9-9a45609a440e / -— |
| Jogador 1 | 1-3 | 13 | SELL | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -24247863-54d4-4674-86e9-9a45609a440e |
| Jogador 1 | 1-3 | 14 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +04858dd1-2820-447e-b4f1-ff4bb624c6fa / -— |
| Jogador 1 | 1-4 | 16 | BUY | UNKNOWN | 100.0 | 3 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 / -— |
| Jogador 1 | 1-4 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 5 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 18 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 20 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 21 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 23 | BUY | UNKNOWN | 95.0 | 4 | 14 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3a43ff36-dccd-49a7-92d8-0b01e739ea89 / -— |
| Jogador 1 | 2-2 | 24 | SELL | UNKNOWN | 95.0 | 4 | 11 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3a43ff36-dccd-49a7-92d8-0b01e739ea89 |
| Jogador 1 | 2-3 | 26 | MOVE_BOARD | UNKNOWN | 90.0 | 4 | 21 | 2 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 27 | BUY | UNKNOWN | 90.0 | 4 | 21 | 2 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ff10e482-7085-4e73-8a0c-fdd3f4938128 / -— |
| Jogador 1 | 2-3 | 28 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 19 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 30 | BUY | UNKNOWN | 85.0 | 4 | 26 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +d01cae02-d8ba-491e-841f-bf3120953933 / -— |
| Jogador 1 | 2-5 | 32 | SELL | UNKNOWN | 85.0 | 4 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -d01cae02-d8ba-491e-841f-bf3120953933 |
| Jogador 1 | 2-5 | 33 | BUY | UNKNOWN | 85.0 | 4 | 34 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0c9ac713-08bd-4fa7-a94a-2ab70d7815ff / -— |
| Jogador 1 | 2-5 | 34 | MOVE_BENCH | UNKNOWN | 85.0 | 4 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 36 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 40 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 37 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 40 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 38 | PASS | UNKNOWN | 79.0 | 5 | 40 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 40 | MOVE_BOARD | UNKNOWN | 72.0 | 5 | 51 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 42 | CRAFT_AND_EQUIP | UNKNOWN | 72.0 | 5 | 63 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 43 | MOVE_BOARD | UNKNOWN | 72.0 | 5 | 63 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 45 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 76 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 46 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 76 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 48 | MOVE_BOARD | UNKNOWN | 53.0 | 5 | 89 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 49 | BUY | UNKNOWN | 53.0 | 5 | 89 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c30a99f5-ce2d-4bbf-9aab-93017ad40255 / -— |
| Jogador 1 | 3-4 | 51 | MOVE_BENCH | UNKNOWN | 43.0 | 5 | 99 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 52 | SELL | UNKNOWN | 43.0 | 5 | 99 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -04858dd1-2820-447e-b4f1-ff4bb624c6fa |
| Jogador 1 | 3-5 | 54 | BUY | UNKNOWN | 43.0 | 5 | 113 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c5a8f36d-74b1-4944-a3db-bfb601a89b59 / -— |
| Jogador 1 | 3-5 | 55 | SELL | UNKNOWN | 43.0 | 5 | 111 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c5a8f36d-74b1-4944-a3db-bfb601a89b59 |
| Jogador 1 | 3-6 | 57 | BUY | UNKNOWN | 43.0 | 5 | 124 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f1efd93e-603e-437a-a598-cafd605ddea8 / -— |
| Jogador 1 | 3-6 | 58 | SELL | UNKNOWN | 43.0 | 5 | 121 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f1efd93e-603e-437a-a598-cafd605ddea8 |
| Jogador 1 | 3-7 | 60 | BUY | UNKNOWN | 43.0 | 5 | 136 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ed0dab77-fd87-4677-8428-7505ccd34b86 / -— |
| Jogador 1 | 4-1 | 62 | SELL | UNKNOWN | 43.0 | 5 | 143 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ed0dab77-fd87-4677-8428-7505ccd34b86 |
| Jogador 1 | 4-1 | 63 | BUY | UNKNOWN | 43.0 | 5 | 147 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +f00503d7-4e8f-4514-acc1-d3206151acc2 / -— |
| Jogador 1 | 4-2 | 65 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 154 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 66 | SELL | UNKNOWN | 32.0 | 6 | 154 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -ba82e61e-9068-4e02-b710-5419c194d2ff |
| Jogador 1 | 4-3 | 68 | BUY | UNKNOWN | 32.0 | 6 | 166 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +104aaac3-252c-4c1b-9ad8-fc10a35c6cda / -— |
| Jogador 1 | 4-3 | 69 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 163 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 71 | CRAFT_AND_EQUIP | UNKNOWN | 32.0 | 6 | 175 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 72 | CRAFT_AND_EQUIP | UNKNOWN | 32.0 | 6 | 175 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 74 | BUY | UNKNOWN | 32.0 | 6 | 186 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e65701f6-4dac-4c89-8ac2-f38a1cf52fa8 / -— |
| Jogador 1 | 4-5 | 75 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 182 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 77 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 194 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 78 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 194 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 80 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 206 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 82 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 217 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 83 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 217 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 85 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 230 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 86 | CRAFT_AND_EQUIP | UNKNOWN | 32.0 | 6 | 230 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 88 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 244 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 89 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 244 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 91 | CRAFT_AND_EQUIP | UNKNOWN | 32.0 | 6 | 258 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 92 | BUY | UNKNOWN | 32.0 | 6 | 258 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +95c9269d-881e-4c24-878b-d65e78fc7230 / -— |
| Jogador 1 | 5-5 | 94 | SELL | UNKNOWN | 32.0 | 6 | 269 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -95c9269d-881e-4c24-878b-d65e78fc7230 |
| Jogador 1 | 5-5 | 95 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 271 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 97 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 285 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-7 | 99 | SELL | UNKNOWN | 32.0 | 6 | 299 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -104aaac3-252c-4c1b-9ad8-fc10a35c6cda |
| Jogador 1 | 5-7 | 100 | BUY | UNKNOWN | 32.0 | 6 | 302 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +93581e04-3f00-4430-8e5b-c953196bc1de / -— |
| Jogador 1 | 6-1 | 102 | EQUIP_FROM_INVENTORY | UNKNOWN | 32.0 | 6 | 312 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-1 | 103 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 312 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-2 | 105 | MOVE_BENCH | UNKNOWN | 32.0 | 6 | 326 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-2 | 106 | SELL | UNKNOWN | 32.0 | 6 | 326 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -e65701f6-4dac-4c89-8ac2-f38a1cf52fa8 |
| Jogador 1 | 6-3 | 108 | BUY | UNKNOWN | 14.0 | 6 | 340 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ffd44f6f-388e-4792-ae4f-77f2faa3e95f / -— |
| Jogador 1 | 6-3 | 109 | SELL | UNKNOWN | 14.0 | 6 | 336 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ffd44f6f-388e-4792-ae4f-77f2faa3e95f |
| Jogador 2 | 1-1 | 1 | SELL | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 |
| Jogador 2 | 1-1 | 2 | BUY | UNKNOWN | 100.0 | 2 | 1 | 0 | 0.0 | —/— | BUY, PASS | True | True | 0.0 | 0.0 | 0.0 | +2f83d3d4-5487-4aa7-8831-52a3e3a9035e / -— |
| Jogador 2 | 1-1 | 3 | SELL | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -2f83d3d4-5487-4aa7-8831-52a3e3a9035e |
| Jogador 2 | 1-1 | 4 | BUY | UNKNOWN | 100.0 | 2 | 1 | 0 | 0.0 | —/— | BUY, PASS | True | True | 0.0 | 0.0 | 0.0 | +c244eedf-de92-4fd9-af9a-8dbde57c5d60 / -— |
| Jogador 2 | 1-1 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e0168c63-e704-4dde-8311-b514c6f4093b / -— |
| Jogador 2 | 1-2 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +31859418-d0b3-4ff0-b880-a727d7e6ec42 / -— |
| Jogador 2 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 12 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +de00430a-8a57-423c-887c-317d53c2cdd3 / -— |
| Jogador 2 | 1-3 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 16 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 18 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 21 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 23 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 24 | BUY | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +561fb9a8-e987-4935-b11c-6c6104ced65d / -— |
| Jogador 2 | 2-3 | 26 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 19 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 28 | PASS | UNKNOWN | 100.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 30 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 28 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 36 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 33 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 36 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 34 | PASS | UNKNOWN | 100.0 | 4 | 36 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 36 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 46 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 37 | BUY | UNKNOWN | 100.0 | 5 | 46 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +97fc5647-5995-4f21-aa03-13454546919a / -— |
| Jogador 2 | 2-6 | 38 | SELL | UNKNOWN | 100.0 | 5 | 43 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -97fc5647-5995-4f21-aa03-13454546919a |
| Jogador 2 | 2-7 | 40 | BUY | UNKNOWN | 94.0 | 5 | 55 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +729ccd5b-adc5-4bca-9523-dcb532e93ecb / -— |
| Jogador 2 | 3-1 | 42 | MOVE_BENCH | UNKNOWN | 94.0 | 5 | 62 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 43 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 5 | 62 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 45 | SELL | UNKNOWN | 84.0 | 5 | 73 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c244eedf-de92-4fd9-af9a-8dbde57c5d60 |
| Jogador 2 | 3-2 | 46 | EQUIP_FROM_INVENTORY | UNKNOWN | 84.0 | 5 | 74 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 48 | EQUIP_FROM_INVENTORY | UNKNOWN | 84.0 | 5 | 85 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 49 | BUY | UNKNOWN | 84.0 | 5 | 85 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +2b23e695-35cf-41dd-8a1d-b99fca421777 / -— |
| Jogador 2 | 3-4 | 51 | SELL | UNKNOWN | 84.0 | 5 | 94 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -2b23e695-35cf-41dd-8a1d-b99fca421777 |
| Jogador 2 | 3-4 | 52 | BUY | UNKNOWN | 84.0 | 5 | 97 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +fe8191d8-bc21-499a-aff7-31c3ca9b2e64 / -— |
| Jogador 2 | 3-5 | 54 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 106 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 55 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 106 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 57 | SELL | UNKNOWN | 84.0 | 5 | 118 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -561fb9a8-e987-4935-b11c-6c6104ced65d |
| Jogador 2 | 3-6 | 58 | EQUIP_FROM_INVENTORY | UNKNOWN | 84.0 | 5 | 120 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 60 | EQUIP_FROM_INVENTORY | UNKNOWN | 73.0 | 5 | 130 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 62 | BUY | UNKNOWN | 73.0 | 5 | 140 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +48be5cb2-e7b3-41f8-b212-79e21249fa6a / -— |
| Jogador 2 | 4-1 | 63 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 137 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 65 | MOVE_BENCH | UNKNOWN | 62.0 | 6 | 148 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 66 | CRAFT_AND_EQUIP | UNKNOWN | 62.0 | 6 | 148 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 68 | CRAFT_AND_EQUIP | UNKNOWN | 62.0 | 6 | 159 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 69 | MOVE_BOARD | UNKNOWN | 62.0 | 6 | 159 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 71 | MOVE_BOARD | UNKNOWN | 62.0 | 6 | 171 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 72 | MOVE_BOARD | UNKNOWN | 62.0 | 6 | 171 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 74 | MOVE_BOARD | UNKNOWN | 62.0 | 6 | 182 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 75 | BUY | UNKNOWN | 62.0 | 6 | 182 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3a1de7b3-af72-4024-8105-588fa4ec946b / -— |
| Jogador 2 | 4-6 | 77 | SELL | UNKNOWN | 51.0 | 6 | 189 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3a1de7b3-af72-4024-8105-588fa4ec946b |
| Jogador 2 | 4-6 | 78 | BUY | UNKNOWN | 51.0 | 6 | 192 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +99182042-c4b9-4801-b66a-1f4432d301f3 / -— |
| Jogador 2 | 4-7 | 80 | SELL | UNKNOWN | 39.0 | 6 | 201 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -99182042-c4b9-4801-b66a-1f4432d301f3 |
| Jogador 2 | 5-1 | 82 | CRAFT_AND_EQUIP | UNKNOWN | 39.0 | 6 | 214 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 83 | CRAFT_AND_EQUIP | UNKNOWN | 39.0 | 6 | 214 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 85 | BUY | UNKNOWN | 39.0 | 6 | 225 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4688e6f1-26c5-402d-8d27-0f9bce3a9681 / -— |
| Jogador 2 | 5-2 | 86 | MOVE_BENCH | UNKNOWN | 39.0 | 6 | 222 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 88 | SELL | UNKNOWN | 39.0 | 6 | 234 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -48be5cb2-e7b3-41f8-b212-79e21249fa6a |
| Jogador 2 | 5-3 | 89 | BUY | UNKNOWN | 39.0 | 6 | 237 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +1512b230-15a6-405f-9b6b-4387a3091648 / -— |
| Jogador 2 | 5-4 | 91 | MOVE_BENCH | UNKNOWN | 39.0 | 6 | 245 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 92 | MOVE_BENCH | UNKNOWN | 39.0 | 6 | 245 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 94 | MOVE_BENCH | UNKNOWN | 39.0 | 6 | 256 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 95 | MOVE_BENCH | UNKNOWN | 39.0 | 6 | 256 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 97 | MOVE_BENCH | UNKNOWN | 23.0 | 6 | 266 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-7 | 99 | SELL | UNKNOWN | 9.0 | 6 | 277 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -31859418-d0b3-4ff0-b880-a727d7e6ec42 |
| Jogador 2 | 5-7 | 100 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 6 | 278 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 102 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 6 | 289 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 103 | BUY | UNKNOWN | 9.0 | 6 | 289 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +425a58b3-d906-4381-9afc-00f9852c9982 / -— |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +bdef75b2-081b-43df-9efb-fc0bc5ee2935 / -— |
| Jogador 3 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 12 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +405de1b8-45c1-4b7f-b044-f12b819507c3 / -— |
| Jogador 3 | 1-3 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 16 | SELL | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -bdef75b2-081b-43df-9efb-fc0bc5ee2935 |
| Jogador 3 | 1-4 | 17 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ab6084b0-65df-4a70-8591-687b320d98b6 / -— |
| Jogador 3 | 1-4 | 18 | SELL | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ab6084b0-65df-4a70-8591-687b320d98b6 |
| Jogador 3 | 2-1 | 20 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +c70251e8-af44-4466-808f-d49e9e5f57e9 / -— |
| Jogador 3 | 2-1 | 21 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 23 | BUY | UNKNOWN | 95.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +8a68772c-3f02-4f2e-882b-4fa69fbb6750 / -— |
| Jogador 3 | 2-2 | 24 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 8 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 26 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 14 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 27 | SELL | UNKNOWN | 95.0 | 4 | 14 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -405de1b8-45c1-4b7f-b044-f12b819507c3 |
| Jogador 3 | 2-3 | 28 | BUY | UNKNOWN | 95.0 | 4 | 16 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +29f10cb7-6575-47ca-b583-057992a08253 / -— |
| Jogador 3 | 2-4 | 30 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 21 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 32 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 29 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 33 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 29 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 34 | PASS | UNKNOWN | 95.0 | 4 | 29 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 36 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 36 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 37 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 5 | 36 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 38 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 5 | 36 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 40 | MOVE_BOARD | UNKNOWN | 90.0 | 5 | 45 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 42 | BUY | UNKNOWN | 90.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +8052731e-e34c-4de7-84b1-2b986cfeddaa / -— |
| Jogador 3 | 3-1 | 43 | MOVE_BENCH | UNKNOWN | 90.0 | 5 | 51 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 45 | CRAFT_AND_EQUIP | UNKNOWN | 80.0 | 5 | 61 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 46 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 61 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 48 | SELL | UNKNOWN | 80.0 | 5 | 72 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -36f58657-5835-4389-95e9-a7d26464c2aa |
| Jogador 3 | 3-3 | 49 | BUY | UNKNOWN | 80.0 | 5 | 73 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +409b32b9-5280-4d79-b5b2-871ed597ba56 / -— |
| Jogador 3 | 3-4 | 51 | SELL | UNKNOWN | 80.0 | 5 | 81 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -409b32b9-5280-4d79-b5b2-871ed597ba56 |
| Jogador 3 | 3-4 | 52 | BUY | UNKNOWN | 80.0 | 5 | 85 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e01be6cf-34fe-4057-aef3-c08c504794cf / -— |
| Jogador 3 | 3-5 | 54 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 94 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 55 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 94 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 57 | SELL | UNKNOWN | 69.0 | 5 | 104 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -8a68772c-3f02-4f2e-882b-4fa69fbb6750 |
| Jogador 3 | 3-6 | 58 | BUY | UNKNOWN | 69.0 | 5 | 107 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +8e1a5a7a-d27d-47c9-a197-b383c1c3da3b / -— |
| Jogador 3 | 3-7 | 60 | SELL | UNKNOWN | 58.0 | 5 | 116 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -8e1a5a7a-d27d-47c9-a197-b383c1c3da3b |
| Jogador 3 | 4-1 | 62 | CRAFT_AND_EQUIP | UNKNOWN | 58.0 | 5 | 129 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 63 | MOVE_BOARD | UNKNOWN | 58.0 | 5 | 129 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 65 | CRAFT_AND_EQUIP | UNKNOWN | 58.0 | 6 | 140 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 66 | MOVE_BOARD | UNKNOWN | 58.0 | 6 | 140 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 68 | MOVE_BOARD | UNKNOWN | 58.0 | 6 | 152 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 69 | MOVE_BOARD | UNKNOWN | 58.0 | 6 | 152 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 71 | MOVE_BOARD | UNKNOWN | 46.0 | 6 | 162 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 72 | MOVE_BOARD | UNKNOWN | 46.0 | 6 | 162 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 74 | BUY | UNKNOWN | 46.0 | 6 | 172 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +9d2d95f2-c079-43eb-a4cd-37b224a473a8 / -— |
| Jogador 3 | 4-5 | 75 | MOVE_BENCH | UNKNOWN | 46.0 | 6 | 169 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 77 | BUY | UNKNOWN | 46.0 | 6 | 180 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7e0d7932-1b83-4918-9292-6e60957e6022 / -— |
| Jogador 3 | 4-6 | 78 | MOVE_BENCH | UNKNOWN | 46.0 | 6 | 177 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 80 | MOVE_BENCH | UNKNOWN | 46.0 | 6 | 189 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 82 | MOVE_BENCH | UNKNOWN | 46.0 | 6 | 200 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 83 | MOVE_BENCH | UNKNOWN | 46.0 | 6 | 200 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 85 | SELL | UNKNOWN | 31.0 | 6 | 210 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -8052731e-e34c-4de7-84b1-2b986cfeddaa |
| Jogador 3 | 5-2 | 86 | CRAFT_AND_EQUIP | UNKNOWN | 31.0 | 6 | 213 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 31.0 | 6 | 223 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 89 | BUY | UNKNOWN | 31.0 | 6 | 223 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +eb418af1-c963-4da2-b052-86a153fc5ba1 / -— |
| Jogador 3 | 5-4 | 91 | SELL | UNKNOWN | 31.0 | 6 | 231 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -eb418af1-c963-4da2-b052-86a153fc5ba1 |
| Jogador 3 | 5-4 | 92 | BUY_XP | UNKNOWN | 31.0 | 6 | 234 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 94 | BUY_XP | UNKNOWN | 31.0 | 6 | 240 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 95 | BUY_XP | UNKNOWN | 31.0 | 6 | 236 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 97 | MOVE_BOARD | UNKNOWN | 31.0 | 6 | 244 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 99 | BUY | UNKNOWN | 31.0 | 7 | 256 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +85d35881-ba70-4310-8d5f-bae796309eed / -— |
| Jogador 3 | 5-7 | 100 | MOVE_BENCH | UNKNOWN | 31.0 | 7 | 253 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 102 | EQUIP_FROM_INVENTORY | UNKNOWN | 31.0 | 7 | 264 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 103 | BUY | UNKNOWN | 31.0 | 7 | 264 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c4ec99e0-d973-42e9-a20e-1a9e7f5bf89a / -— |
| Jogador 3 | 6-2 | 105 | SELL | UNKNOWN | 31.0 | 7 | 272 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c4ec99e0-d973-42e9-a20e-1a9e7f5bf89a |
| Jogador 3 | 6-2 | 106 | BUY | UNKNOWN | 31.0 | 7 | 276 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +87902519-e44a-4d4c-9956-ac5aedc9b0c6 / -— |
| Jogador 3 | 6-3 | 108 | MOVE_BENCH | UNKNOWN | 31.0 | 7 | 286 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 109 | MOVE_BENCH | UNKNOWN | 31.0 | 7 | 286 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +95829f2e-ad17-448d-a385-fdcf81872dc8 / -— |
| Jogador 4 | 1-2 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +75da0978-cc05-4bcc-aefd-fb265a4c80c3 / -— |
| Jogador 4 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 12 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +a19fc47b-fc81-49b2-bc25-d25d58b8deef / -— |
| Jogador 4 | 1-3 | 13 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -a19fc47b-fc81-49b2-bc25-d25d58b8deef |
| Jogador 4 | 1-3 | 14 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 16 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +df71e10d-846b-4b12-8eb4-53633834303f / -— |
| Jogador 4 | 1-4 | 17 | SELL | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -df71e10d-846b-4b12-8eb4-53633834303f |
| Jogador 4 | 1-4 | 18 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 20 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 21 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 23 | BUY | UNKNOWN | 100.0 | 4 | 16 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4e00fb2f-75c1-4580-bd09-cb73c31af01f / -— |
| Jogador 4 | 2-2 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 26 | BUY | UNKNOWN | 100.0 | 4 | 21 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +9db562a0-c8a9-4291-8623-b7b6afbf2606 / -— |
| Jogador 4 | 2-3 | 27 | SELL | UNKNOWN | 100.0 | 4 | 19 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -9db562a0-c8a9-4291-8623-b7b6afbf2606 |
| Jogador 4 | 2-3 | 28 | BUY | UNKNOWN | 100.0 | 4 | 21 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +e98ea24f-414b-4ccd-a19a-d98965ccc21c / -— |
| Jogador 4 | 2-4 | 30 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 29 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 32 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 37 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 33 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 37 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 34 | PASS | UNKNOWN | 100.0 | 4 | 37 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 36 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 47 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 47 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 38 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 47 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 40 | BUY | UNKNOWN | 100.0 | 5 | 59 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +5e247068-fe03-467e-9e7d-ab85ade7fdae / -— |
| Jogador 4 | 3-1 | 42 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 68 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 43 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 68 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 45 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 82 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 46 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 82 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 48 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 92 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 49 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 92 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 51 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 103 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 52 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 103 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 54 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 114 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 55 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 114 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 57 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 125 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 58 | MOVE_BENCH | UNKNOWN | 73.0 | 5 | 125 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 60 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 136 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 62 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 147 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 63 | MOVE_BENCH | UNKNOWN | 63.0 | 5 | 147 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 65 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 159 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 66 | CRAFT_AND_EQUIP | UNKNOWN | 52.0 | 6 | 159 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 68 | CRAFT_AND_EQUIP | UNKNOWN | 41.0 | 6 | 172 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 69 | CRAFT_AND_EQUIP | UNKNOWN | 41.0 | 6 | 172 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 71 | BUY | UNKNOWN | 30.0 | 6 | 185 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +ad19ac66-9f86-4c29-8ae7-7222164aece1 / -— |
| Jogador 4 | 4-4 | 72 | SELL | UNKNOWN | 30.0 | 6 | 183 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ad19ac66-9f86-4c29-8ae7-7222164aece1 |
| Jogador 4 | 4-5 | 74 | BUY | UNKNOWN | 30.0 | 6 | 198 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7643f027-a90f-4f3a-8b4c-7be4cba17f95 / -— |
| Jogador 4 | 4-5 | 75 | MOVE_BENCH | UNKNOWN | 30.0 | 6 | 195 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 77 | MOVE_BENCH | UNKNOWN | 17.0 | 6 | 208 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 78 | SELL | UNKNOWN | 17.0 | 6 | 208 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -95829f2e-ad17-448d-a385-fdcf81872dc8 |
| Jogador 4 | 4-7 | 80 | EQUIP_FROM_INVENTORY | UNKNOWN | 5.0 | 6 | 222 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 82 | EQUIP_FROM_INVENTORY | UNKNOWN | 5.0 | 6 | 235 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 83 | CRAFT_AND_EQUIP | UNKNOWN | 5.0 | 6 | 235 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +df7d3860-9b2e-45ed-b564-281d95e64e82 / -— |
| Jogador 5 | 1-2 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 10 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 12 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7098795b-11bf-4b73-837a-87f5d8aece4c / -— |
| Jogador 5 | 1-3 | 13 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -7098795b-11bf-4b73-837a-87f5d8aece4c |
| Jogador 5 | 1-3 | 14 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4a7ac9c5-c110-4566-80e5-25d9e6033799 / -— |
| Jogador 5 | 1-4 | 16 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4c71fb0c-00db-4e1e-8563-2ca901248b7f / -— |
| Jogador 5 | 1-4 | 17 | SELL | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -4c71fb0c-00db-4e1e-8563-2ca901248b7f |
| Jogador 5 | 1-4 | 18 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +1934c7ef-cc22-45b3-bed9-01aea61ffbdb / -— |
| Jogador 5 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 21 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 5 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 23 | BUY | UNKNOWN | 94.0 | 4 | 10 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +9bb3da58-fe6f-4298-8529-859cceb4857e / -— |
| Jogador 5 | 2-2 | 24 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 7 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 26 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 13 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 27 | SELL | UNKNOWN | 88.0 | 4 | 13 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -4a7ac9c5-c110-4566-80e5-25d9e6033799 |
| Jogador 5 | 2-3 | 28 | BUY | UNKNOWN | 88.0 | 4 | 15 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +0da2c93c-0c62-4fe0-94ff-688f086141e3 / -— |
| Jogador 5 | 2-4 | 30 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 21 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 32 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 29 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 33 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 29 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 34 | PASS | UNKNOWN | 82.0 | 4 | 29 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 36 | MOVE_BENCH | UNKNOWN | 76.0 | 5 | 37 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 37 | CRAFT_AND_EQUIP | UNKNOWN | 76.0 | 5 | 37 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 38 | PASS | UNKNOWN | 76.0 | 5 | 37 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 40 | REROLL | UNKNOWN | 76.0 | 5 | 46 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 42 | CRAFT_AND_EQUIP | UNKNOWN | 76.0 | 5 | 53 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 43 | MOVE_BOARD | UNKNOWN | 76.0 | 5 | 53 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 45 | BUY | UNKNOWN | 66.0 | 5 | 63 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +9204a42c-6310-4b08-9bc7-8a2e786b077a / -— |
| Jogador 5 | 3-2 | 46 | MOVE_BENCH | UNKNOWN | 66.0 | 5 | 59 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 48 | MOVE_BENCH | UNKNOWN | 66.0 | 5 | 70 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 49 | MOVE_BENCH | UNKNOWN | 66.0 | 5 | 70 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 51 | MOVE_BENCH | UNKNOWN | 55.0 | 5 | 80 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 52 | MOVE_BENCH | UNKNOWN | 55.0 | 5 | 80 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 54 | MOVE_BENCH | UNKNOWN | 55.0 | 5 | 90 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 55 | SELL | UNKNOWN | 55.0 | 5 | 90 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -9204a42c-6310-4b08-9bc7-8a2e786b077a |
| Jogador 5 | 3-6 | 57 | BUY | UNKNOWN | 44.0 | 5 | 105 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +171724e7-58bd-404f-820b-2bb32c5c193e / -— |
| Jogador 5 | 3-6 | 58 | MOVE_BENCH | UNKNOWN | 44.0 | 5 | 102 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 60 | MOVE_BENCH | UNKNOWN | 34.0 | 5 | 113 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 62 | MOVE_BENCH | UNKNOWN | 34.0 | 5 | 124 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 63 | MOVE_BENCH | UNKNOWN | 34.0 | 5 | 124 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 65 | MOVE_BENCH | UNKNOWN | 34.0 | 6 | 135 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 66 | CRAFT_AND_EQUIP | UNKNOWN | 34.0 | 6 | 135 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 68 | CRAFT_AND_EQUIP | UNKNOWN | 22.0 | 6 | 145 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 69 | BUY | UNKNOWN | 22.0 | 6 | 145 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +badbffc5-dd49-4cd8-8b4d-941ae020e6e3 / -— |
| Jogador 5 | 4-4 | 71 | MOVE_BENCH | UNKNOWN | 22.0 | 6 | 154 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 72 | MOVE_BENCH | UNKNOWN | 22.0 | 6 | 154 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 74 | MOVE_BENCH | UNKNOWN | 22.0 | 6 | 164 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 75 | SELL | UNKNOWN | 22.0 | 6 | 164 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -badbffc5-dd49-4cd8-8b4d-941ae020e6e3 |
| Jogador 5 | 4-6 | 77 | MOVE_BOARD | UNKNOWN | 22.0 | 6 | 178 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 78 | MOVE_BOARD | UNKNOWN | 22.0 | 6 | 178 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 80 | BUY | UNKNOWN | 9.0 | 6 | 188 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +aaebedb3-18bf-4ae6-948e-7b326b573f1c / -— |
| Jogador 5 | 5-1 | 82 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 195 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 83 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 195 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 85 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 206 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 86 | SELL | UNKNOWN | 9.0 | 6 | 206 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -aaebedb3-18bf-4ae6-948e-7b326b573f1c |
| Jogador 6 | 1-1 | 1 | SELL | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -698cc451-66f5-4a58-901b-20de596311c9 |
| Jogador 6 | 1-1 | 2 | BUY | UNKNOWN | 100.0 | 2 | 1 | 0 | 0.0 | —/— | BUY, PASS | True | True | 0.0 | 0.0 | 0.0 | +f89dac54-0abb-4bdb-98ed-62148673127c / -— |
| Jogador 6 | 1-1 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 5 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 / -— |
| Jogador 6 | 1-2 | 8 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 |
| Jogador 6 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c733a654-69b5-4b02-979e-21ef1dd5d04b / -— |
| Jogador 6 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 12 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 / -— |
| Jogador 6 | 1-3 | 13 | SELL | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 |
| Jogador 6 | 1-3 | 14 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f29b0444-8dd6-44a6-9a04-824febf737a0 / -— |
| Jogador 6 | 1-4 | 16 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c19cf6a8-c66e-4670-b0fc-fb83453f22e7 / -— |
| Jogador 6 | 1-4 | 17 | SELL | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c19cf6a8-c66e-4670-b0fc-fb83453f22e7 |
| Jogador 6 | 1-4 | 18 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +3ad41699-a484-4178-be10-d8f72dfd1f35 / -— |
| Jogador 6 | 2-1 | 20 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 21 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 23 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 24 | BUY | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +43da0d73-facd-488b-b856-94e9496a97f9 / -— |
| Jogador 6 | 2-3 | 26 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 16 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 28 | PASS | UNKNOWN | 95.0 | 4 | 16 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 30 | SELL | UNKNOWN | 95.0 | 4 | 23 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3ad41699-a484-4178-be10-d8f72dfd1f35 |
| Jogador 6 | 2-5 | 32 | BUY | UNKNOWN | 95.0 | 4 | 31 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +c7d30607-e33e-4e6e-902a-3fd37223a8de / -— |
| Jogador 6 | 2-5 | 33 | SELL | UNKNOWN | 95.0 | 4 | 29 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c7d30607-e33e-4e6e-902a-3fd37223a8de |
| Jogador 6 | 2-5 | 34 | BUY | UNKNOWN | 95.0 | 4 | 31 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0c6afd45-be8c-4f89-8fdc-938247537ab9 / -— |
| Jogador 6 | 2-6 | 36 | MOVE_BENCH | UNKNOWN | 95.0 | 5 | 40 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 37 | MOVE_BOARD | UNKNOWN | 95.0 | 5 | 40 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 38 | PASS | UNKNOWN | 95.0 | 5 | 40 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 40 | BUY | UNKNOWN | 89.0 | 5 | 49 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +9a2e6aa1-9428-40ac-8f98-e3d4995e6a7d / -— |
| Jogador 6 | 3-1 | 42 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 55 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 43 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 55 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 45 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 66 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 46 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 66 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 48 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 78 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 49 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 78 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 51 | SELL | UNKNOWN | 89.0 | 5 | 90 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c733a654-69b5-4b02-979e-21ef1dd5d04b |
| Jogador 6 | 3-4 | 52 | CRAFT_AND_EQUIP | UNKNOWN | 89.0 | 5 | 91 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 54 | EQUIP_FROM_INVENTORY | UNKNOWN | 89.0 | 5 | 102 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 55 | EQUIP_FROM_INVENTORY | UNKNOWN | 89.0 | 5 | 102 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 57 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 114 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 58 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 114 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 60 | BUY | UNKNOWN | 89.0 | 5 | 127 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +1cba4955-961e-4efd-a291-e0a70bf72841 / -— |
| Jogador 6 | 4-1 | 62 | SELL | UNKNOWN | 89.0 | 5 | 135 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -1cba4955-961e-4efd-a291-e0a70bf72841 |
| Jogador 6 | 4-1 | 63 | CRAFT_AND_EQUIP | UNKNOWN | 89.0 | 5 | 139 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 65 | BUY | UNKNOWN | 89.0 | 6 | 153 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +0803068a-0141-4e75-ab81-12bb13986025 / -— |
| Jogador 6 | 4-2 | 66 | SELL | UNKNOWN | 89.0 | 6 | 150 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0803068a-0141-4e75-ab81-12bb13986025 |
| Jogador 6 | 4-3 | 68 | BUY | UNKNOWN | 77.0 | 6 | 163 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +c7841e00-91da-410b-b00f-62f4bf32f666 / -— |
| Jogador 6 | 4-3 | 69 | SELL | UNKNOWN | 77.0 | 6 | 159 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -c7841e00-91da-410b-b00f-62f4bf32f666 |
| Jogador 6 | 4-4 | 71 | BUY | UNKNOWN | 65.0 | 6 | 174 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +1f7f2a48-1318-4fc6-87cc-03d557bf69ea / -— |
| Jogador 6 | 4-4 | 72 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 171 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 74 | CRAFT_AND_EQUIP | UNKNOWN | 65.0 | 6 | 182 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 75 | BUY | UNKNOWN | 65.0 | 6 | 182 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f99cdd31-4a55-4a5e-941a-2800b8afdd7a / -— |
| Jogador 6 | 4-6 | 77 | SELL | UNKNOWN | 65.0 | 6 | 191 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -f99cdd31-4a55-4a5e-941a-2800b8afdd7a |
| Jogador 6 | 4-6 | 78 | BUY | UNKNOWN | 65.0 | 6 | 193 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4aa5d560-d9d3-45f9-802a-bdbe95788762 / -— |
| Jogador 6 | 4-7 | 80 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 200 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 82 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 210 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 83 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 210 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 85 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 221 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 86 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 221 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 88 | MOVE_BENCH | UNKNOWN | 22.0 | 6 | 232 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 89 | MOVE_BENCH | UNKNOWN | 22.0 | 6 | 232 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 91 | SELL | UNKNOWN | 6.0 | 6 | 243 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -0c6afd45-be8c-4f89-8fdc-938247537ab9 |
| Jogador 6 | 5-4 | 92 | EQUIP_FROM_INVENTORY | UNKNOWN | 6.0 | 6 | 244 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 94 | CRAFT_AND_EQUIP | UNKNOWN | 6.0 | 6 | 255 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 95 | CRAFT_AND_EQUIP | UNKNOWN | 6.0 | 6 | 255 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 97 | EQUIP_FROM_INVENTORY | UNKNOWN | 6.0 | 6 | 266 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 99 | MOVE_BOARD | UNKNOWN | 6.0 | 6 | 277 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 100 | MOVE_BOARD | UNKNOWN | 6.0 | 6 | 277 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 102 | MOVE_BOARD | UNKNOWN | 6.0 | 6 | 288 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 103 | EQUIP_FROM_INVENTORY | UNKNOWN | 6.0 | 6 | 288 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b21d3fc8-71ce-4669-b0ba-931c6e11cb69 / -— |
| Jogador 7 | 1-2 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +00a1ebb3-acfd-44df-9190-4f51a47d48c7 / -— |
| Jogador 7 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 12 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +42edb83f-b613-45e2-95e2-d603ddf9d104 / -— |
| Jogador 7 | 1-3 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 16 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 18 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 21 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 23 | BUY | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +0cf5c315-d2f3-4854-a95b-07912b83ea81 / -— |
| Jogador 7 | 2-2 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 26 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 16 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 16 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 28 | PASS | UNKNOWN | 94.0 | 4 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 30 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 23 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 32 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 31 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 33 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 31 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 34 | PASS | UNKNOWN | 88.0 | 4 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 36 | MOVE_BENCH | UNKNOWN | 84.0 | 5 | 40 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 37 | CRAFT_AND_EQUIP | UNKNOWN | 84.0 | 5 | 40 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 38 | MOVE_BOARD | UNKNOWN | 84.0 | 5 | 40 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 40 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 50 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 42 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 61 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 43 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 61 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 45 | CRAFT_AND_EQUIP | UNKNOWN | 77.0 | 5 | 72 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 46 | MOVE_BOARD | UNKNOWN | 77.0 | 5 | 72 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 48 | MOVE_BOARD | UNKNOWN | 67.0 | 5 | 82 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 49 | MOVE_BOARD | UNKNOWN | 67.0 | 5 | 82 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 51 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 93 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 52 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 93 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 54 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 104 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 55 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 104 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 57 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 115 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 58 | BUY | UNKNOWN | 56.0 | 5 | 115 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b55260cd-3c6a-4cb8-99d0-b7c6471103ad / -— |
| Jogador 7 | 3-7 | 60 | MOVE_BENCH | UNKNOWN | 56.0 | 5 | 124 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 62 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 5 | 135 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 63 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 5 | 135 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 65 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 147 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 66 | BUY | UNKNOWN | 56.0 | 6 | 147 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +07cc291c-137e-4668-9caf-3a1fa8f09c3d / -— |
| Jogador 7 | 4-3 | 68 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 157 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 69 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 157 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 71 | SELL | UNKNOWN | 56.0 | 6 | 170 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -0cf5c315-d2f3-4854-a95b-07912b83ea81 |
| Jogador 7 | 4-4 | 72 | BUY | UNKNOWN | 56.0 | 6 | 173 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7b49fb38-6e0e-4a72-a2ce-0527827d36a6 / -— |
| Jogador 7 | 4-5 | 74 | REROLL | UNKNOWN | 56.0 | 6 | 182 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 75 | SELL | UNKNOWN | 56.0 | 6 | 180 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -7b49fb38-6e0e-4a72-a2ce-0527827d36a6 |
| Jogador 7 | 4-6 | 77 | BUY | UNKNOWN | 44.0 | 6 | 193 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +27146a6e-fcf0-46e2-b3fc-5e7b659a5d47 / -— |
| Jogador 7 | 4-6 | 78 | SELL | UNKNOWN | 44.0 | 6 | 190 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -27146a6e-fcf0-46e2-b3fc-5e7b659a5d47 |
| Jogador 7 | 4-7 | 80 | MOVE_BOARD | UNKNOWN | 44.0 | 6 | 204 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 82 | CRAFT_AND_EQUIP | UNKNOWN | 44.0 | 6 | 214 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 83 | CRAFT_AND_EQUIP | UNKNOWN | 44.0 | 6 | 214 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 85 | BUY | UNKNOWN | 44.0 | 6 | 226 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +af404167-469a-447e-b415-dcb52033ef9b / -— |
| Jogador 7 | 5-2 | 86 | SELL | UNKNOWN | 44.0 | 6 | 224 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -af404167-469a-447e-b415-dcb52033ef9b |
| Jogador 7 | 5-3 | 88 | MOVE_BOARD | UNKNOWN | 44.0 | 6 | 238 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 89 | MOVE_BOARD | UNKNOWN | 44.0 | 6 | 238 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 91 | MOVE_BOARD | UNKNOWN | 28.0 | 6 | 248 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 92 | BUY | UNKNOWN | 28.0 | 6 | 248 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +7de5aac5-85d7-4add-b5a7-1c89be9d7e40 / -— |
| Jogador 7 | 5-5 | 94 | MOVE_BENCH | UNKNOWN | 28.0 | 6 | 255 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 95 | MOVE_BENCH | UNKNOWN | 28.0 | 6 | 255 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 97 | MOVE_BENCH | UNKNOWN | 13.0 | 6 | 266 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 3 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +fddba3f3-87f3-4c97-a7b2-e5d1ef789709 / -— |
| Jogador 8 | 1-2 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 9 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +47feb452-27a0-43f6-983f-ea1674f17ab8 / -— |
| Jogador 8 | 1-2 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 12 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +dfc76a7d-9a2b-4b35-b341-60eefe095b71 / -— |
| Jogador 8 | 1-3 | 13 | SELL | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -dfc76a7d-9a2b-4b35-b341-60eefe095b71 |
| Jogador 8 | 1-3 | 14 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 16 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 17 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +65a4f434-f421-47ab-ae23-86ad8971518d / -— |
| Jogador 8 | 1-4 | 18 | SELL | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -65a4f434-f421-47ab-ae23-86ad8971518d |
| Jogador 8 | 2-1 | 20 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 21 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 9 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 23 | BUY | UNKNOWN | 94.0 | 4 | 14 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4b4cc4ba-04a0-4e04-88f2-e6913a342285 / -— |
| Jogador 8 | 2-2 | 24 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 11 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 26 | BUY | UNKNOWN | 94.0 | 4 | 18 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +b280845c-ba0a-4ef6-95ae-eae11f4882a1 / -— |
| Jogador 8 | 2-3 | 27 | SELL | UNKNOWN | 94.0 | 4 | 15 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -b280845c-ba0a-4ef6-95ae-eae11f4882a1 |
| Jogador 8 | 2-3 | 28 | BUY | UNKNOWN | 94.0 | 4 | 18 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +491eb6b6-54f4-4de8-bc63-d96c6c1d9cce / -— |
| Jogador 8 | 2-4 | 30 | SELL | UNKNOWN | 89.0 | 4 | 23 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -491eb6b6-54f4-4de8-bc63-d96c6c1d9cce |
| Jogador 8 | 2-5 | 32 | BUY | UNKNOWN | 89.0 | 4 | 31 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +2e656a3d-eed0-40bb-a831-443d972d6588 / -— |
| Jogador 8 | 2-5 | 33 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 28 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 34 | MOVE_BENCH | UNKNOWN | 89.0 | 4 | 28 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 36 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 36 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 37 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 36 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 38 | PASS | UNKNOWN | 89.0 | 5 | 36 | 3 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 40 | BUY | UNKNOWN | 89.0 | 5 | 46 | 4 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +57903c42-49ca-43e1-8f86-42429c189fb5 / -— |
| Jogador 8 | 3-1 | 42 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 53 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 43 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 53 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 45 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 65 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 46 | MOVE_BENCH | UNKNOWN | 89.0 | 5 | 65 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 48 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 75 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 49 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 75 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 51 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 86 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 52 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 86 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 54 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 96 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 55 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 96 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 57 | MOVE_BENCH | UNKNOWN | 70.0 | 5 | 106 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 58 | SELL | UNKNOWN | 70.0 | 5 | 106 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -2e656a3d-eed0-40bb-a831-443d972d6588 |
| Jogador 8 | 3-7 | 60 | BUY | UNKNOWN | 70.0 | 5 | 120 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +75d9034d-80ed-40d3-a330-44554cc2bb9e / -— |
| Jogador 8 | 4-1 | 62 | SELL | UNKNOWN | 70.0 | 5 | 128 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -75d9034d-80ed-40d3-a330-44554cc2bb9e |
| Jogador 8 | 4-1 | 63 | BUY | UNKNOWN | 70.0 | 5 | 130 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +301afc05-ad23-4ed2-a835-108235c399e0 / -— |
| Jogador 8 | 4-2 | 65 | SELL | UNKNOWN | 59.0 | 6 | 137 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -301afc05-ad23-4ed2-a835-108235c399e0 |
| Jogador 8 | 4-2 | 66 | BUY | UNKNOWN | 59.0 | 6 | 140 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +ba7f039a-929c-4537-9eb6-f1dc4563cca8 / -— |
| Jogador 8 | 4-3 | 68 | BUY | UNKNOWN | 47.0 | 6 | 147 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +94e3fa7e-029d-4de6-a1e4-9e67ce1b699e / -— |
| Jogador 8 | 4-3 | 69 | SELL | UNKNOWN | 47.0 | 6 | 144 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -94e3fa7e-029d-4de6-a1e4-9e67ce1b699e |
| Jogador 8 | 4-4 | 71 | BUY | UNKNOWN | 35.0 | 6 | 158 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +ddae48a6-5360-4660-9fa1-143ac35635ee / -— |
| Jogador 8 | 4-4 | 72 | CRAFT_AND_EQUIP | UNKNOWN | 35.0 | 6 | 155 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 74 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 166 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 75 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 166 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 77 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 177 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 78 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 177 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 80 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 188 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 82 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 198 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 83 | MOVE_BENCH | UNKNOWN | 24.0 | 6 | 198 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 85 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 208 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 86 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 208 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 72 | 46 | 32 | 1 | 0 | 0 | 0 | 0 | 340 | 30.0 |
- Jogador 1 — gasto por ação: BUY: 46g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 1 — gasto por estágio: stage 1: 4g, stage 2: 11g, stage 3: 12g, stage 4: 10g, stage 5: 5g, stage 6: 4g
| Jogador 2 | 71 | 36 | 20 | 0 | 0 | 0 | 0 | 0 | 286 | 28.0 |
- Jogador 2 — gasto por ação: BUY: 36g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 2 — gasto por estágio: stage 1: 6g, stage 2: 8g, stage 3: 5g, stage 4: 8g, stage 5: 6g, stage 6: 3g
| Jogador 3 | 73 | 56 | 25 | 1 | 3 | 0 | 0 | 0 | 286 | 34.0 |
- Jogador 3 — gasto por ação: BUY: 44g, BUY_XP: 12g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 3 — gasto por estágio: stage 1: 6g, stage 2: 8g, stage 3: 11g, stage 4: 6g, stage 5: 18g, stage 6: 7g
| Jogador 4 | 56 | 20 | 9 | 1 | 0 | 0 | 0 | 0 | 235 | 24.0 |
- Jogador 4 — gasto por ação: BUY: 20g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 6g, stage 2: 9g, stage 3: 0g, stage 4: 5g, stage 5: 0g
| Jogador 5 | 58 | 28 | 15 | 1 | 0 | 0 | 1 | 0 | 209 | 24.0 |
- Jogador 5 — gasto por ação: BUY: 26g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, REROLL: 2g, SELL: 0g
- Jogador 5 — gasto por estágio: stage 1: 10g, stage 2: 6g, stage 3: 7g, stage 4: 5g, stage 5: 0g
| Jogador 6 | 71 | 39 | 25 | 1 | 0 | 0 | 0 | 0 | 288 | 30.0 |
- Jogador 6 — gasto por ação: BUY: 39g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 6 — gasto por estágio: stage 1: 11g, stage 2: 9g, stage 3: 4g, stage 4: 15g, stage 5: 0g, stage 6: 0g
| Jogador 7 | 65 | 25 | 11 | 0 | 0 | 0 | 1 | 0 | 266 | 20.0 |
- Jogador 7 — gasto por ação: BUY: 23g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, REROLL: 2g, SELL: 0g
- Jogador 7 — gasto por estágio: stage 1: 4g, stage 2: 3g, stage 3: 3g, stage 4: 10g, stage 5: 5g
| Jogador 8 | 58 | 32 | 17 | 1 | 0 | 0 | 0 | 0 | 208 | 30.0 |
- Jogador 8 — gasto por ação: BUY: 32g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 8 — gasto por estágio: stage 1: 4g, stage 2: 13g, stage 3: 2g, stage 4: 13g, stage 5: 0g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 0 | 0 |
| Jogador 2 | 0 | 0 |
| Jogador 3 | 3 | 0 |
| Jogador 4 | 0 | 0 |
| Jogador 5 | 0 | 0 |
| Jogador 6 | 0 | 0 |
| Jogador 7 | 0 | 0 |
| Jogador 8 | 0 | 0 |

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 72 | 23 | 18 | 31 | 0.0044 | 0.0665 | 0.0028 | 0.3021 | 0.0017 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0149 (17 ações), CRAFT_AND_EQUIP: Δ -0.0081 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.0221 (21 ações), MOVE_BOARD: Δ -0.0068 (11 ações), PASS: Δ 0.0000 (3 ações), SELL: Δ 0.0200 (12 ações)
| Jogador 2 | 71 | 20 | 22 | 29 | 0.0063 | 0.1906 | -0.0006 | 0.4420 | 0.0069 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ -0.0145 (16 ações), CRAFT_AND_EQUIP: Δ 0.0112 (7 ações), EQUIP_FROM_INVENTORY: Δ -0.0006 (6 ações), MOVE_BENCH: Δ 0.0213 (25 ações), MOVE_BOARD: Δ -0.0422 (4 ações), PASS: Δ 0.0000 (3 ações), SELL: Δ 0.0240 (10 ações)
| Jogador 3 | 73 | 17 | 21 | 35 | 0.0063 | 0.1772 | 0.0010 | 0.3977 | 0.0053 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0050 (17 ações), BUY_XP: Δ 0.0000 (3 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.0153 (24 ações), MOVE_BOARD: Δ 0.0066 (9 ações), PASS: Δ 0.0000 (2 ações), SELL: Δ 0.0120 (10 ações)
| Jogador 4 | 56 | 23 | 17 | 16 | 0.0121 | 0.1391 | 0.0044 | 0.4444 | 0.0077 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0151 (10 ações), CRAFT_AND_EQUIP: Δ 0.0177 (6 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0149 (28 ações), MOVE_BOARD: Δ 0.0216 (3 ações), PASS: Δ 0.0000 (2 ações), SELL: Δ 0.0480 (5 ações)
| Jogador 5 | 58 | 16 | 18 | 24 | 0.0089 | 0.1775 | 0.0012 | 0.3721 | 0.0077 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0100 (11 ações), CRAFT_AND_EQUIP: Δ 0.0000 (5 ações), MOVE_BENCH: Δ 0.0184 (26 ações), MOVE_BOARD: Δ 0.0055 (5 ações), PASS: Δ 0.0000 (4 ações), REROLL: Δ 0.0000 (1 ações), SELL: Δ 0.0200 (6 ações)
| Jogador 6 | 71 | 19 | 14 | 38 | 0.0091 | -0.0366 | 0.0021 | 0.4887 | 0.0070 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0201 (17 ações), CRAFT_AND_EQUIP: Δ 0.0039 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0185 (5 ações), MOVE_BENCH: Δ 0.0361 (20 ações), MOVE_BOARD: Δ 0.0121 (7 ações), PASS: Δ 0.0000 (3 ações), SELL: Δ 0.0050 (12 ações)
| Jogador 7 | 65 | 20 | 17 | 28 | 0.0080 | 0.2410 | 0.0005 | 0.3330 | 0.0075 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0052 (10 ações), CRAFT_AND_EQUIP: Δ -0.0471 (7 ações), MOVE_BENCH: Δ 0.0330 (22 ações), MOVE_BOARD: Δ 0.0068 (17 ações), PASS: Δ 0.0000 (4 ações), REROLL: Δ 0.0000 (1 ações), SELL: Δ 0.0150 (4 ações)
| Jogador 8 | 58 | 17 | 19 | 22 | 0.0062 | 0.2493 | -0.0005 | 0.2910 | 0.0067 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0202 (14 ações), CRAFT_AND_EQUIP: Δ 0.0000 (3 ações), MOVE_BENCH: Δ 0.0180 (28 ações), MOVE_BOARD: Δ -0.0335 (3 ações), PASS: Δ 0.0000 (2 ações), SELL: Δ 0.0300 (8 ações)
- Jogador 1 — rounds avaliados: 35; correlação estrutural/combate: 0.271; posicional/combate: 0.153.
- Jogador 1 — combate positive: score estrutural prévio 0.198
  score posicional prévio 0.343
- Jogador 1 — combate negative: score estrutural prévio 0.068
  score posicional prévio 0.311
- Jogador 2 — rounds avaliados: 33; correlação estrutural/combate: 0.263; posicional/combate: -0.062.
- Jogador 2 — combate positive: score estrutural prévio 0.255
  score posicional prévio 0.480
- Jogador 2 — combate negative: score estrutural prévio 0.176
  score posicional prévio 0.493
- Jogador 3 — rounds avaliados: 35; correlação estrutural/combate: 0.037; posicional/combate: 0.072.
- Jogador 3 — combate positive: score estrutural prévio 0.191
  score posicional prévio 0.404
- Jogador 3 — combate negative: score estrutural prévio 0.186
  score posicional prévio 0.389
- Jogador 4 — rounds avaliados: 26; correlação estrutural/combate: -0.266; posicional/combate: 0.265.
- Jogador 4 — combate positive: score estrutural prévio 0.152
  score posicional prévio 0.480
- Jogador 4 — combate negative: score estrutural prévio 0.185
  score posicional prévio 0.443
- Jogador 5 — rounds avaliados: 27; correlação estrutural/combate: 0.224; posicional/combate: 0.140.
- Jogador 5 — combate positive: score estrutural prévio 0.227
  score posicional prévio 0.378
- Jogador 5 — combate negative: score estrutural prévio 0.187
  score posicional prévio 0.363
- Jogador 6 — rounds avaliados: 33; correlação estrutural/combate: -0.197; posicional/combate: 0.306.
- Jogador 6 — combate positive: score estrutural prévio -0.096
  score posicional prévio 0.540
- Jogador 6 — combate negative: score estrutural prévio 0.059
  score posicional prévio 0.484
- Jogador 7 — rounds avaliados: 31; correlação estrutural/combate: 0.206; posicional/combate: 0.171.
- Jogador 7 — combate positive: score estrutural prévio 0.295
  score posicional prévio 0.390
- Jogador 7 — combate negative: score estrutural prévio 0.234
  score posicional prévio 0.341
- Jogador 8 — rounds avaliados: 27; correlação estrutural/combate: -0.091; posicional/combate: 0.074.
- Jogador 8 — combate positive: score estrutural prévio 0.292
  score posicional prévio 0.303
- Jogador 8 — combate negative: score estrutural prévio 0.302
  score posicional prévio 0.293

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 106 | OK (106) | 8 | 0 | 0 | 0 | 8 | 1 |
- Jogador 1 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_GuinsoosRageblade, TFT_Item_IonicSpark, TFT_Item_JeweledGauntlet, TFT_Item_MadredsBloodrazor, TFT_Item_RedBuff, TFT_Item_Redemption, TFT_Item_TitansResolve; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 103 | OK (103) | 8 | 0 | 0 | 0 | 8 | 2 |
- Jogador 2 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_Bloodthirster, TFT_Item_Crownguard, TFT_Item_GargoyleStoneplate, TFT_Item_NightHarvester, TFT_Item_PowerGauntlet, TFT_Item_RapidFireCannon; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 3 | 108 | OK (108) | 6 | 2 | 0 | 0 | 8 | 1 |
- Jogador 3 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_FrozenHeart, TFT_Item_GuinsoosRageblade, TFT_Item_LastWhisper, TFT_Item_NightHarvester, TFT_Item_Redemption, TFT_Item_SpearOfShojin, TFT_Item_SpectralGauntlet; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 81 | OK (81) | 6 | 0 | 0 | 2 | 6 | 2 |
- Jogador 4 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_Redemption, TFT_Item_RunaansHurricane, TFT_Item_SpearOfShojin, TFT_Item_WarmogsArmor; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 6 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 84 | OK (84) | 5 | 0 | 0 | 4 | 5 | 0 |
- Jogador 5 — IDs equipados observados: TFT_Item_InfinityEdge, TFT_Item_IonicSpark, TFT_Item_Leviathan, TFT_Item_NightHarvester; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 5 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
| Jogador 6 | 103 | OK (103) | 7 | 0 | 1 | 0 | 7 | 3 |
- Jogador 6 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_Bloodthirster, TFT_Item_HextechGunblade, TFT_Item_NightHarvester, TFT_Item_RabadonsDeathcap, TFT_Item_Redemption, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 7 | 95 | OK (95) | 7 | 0 | 0 | 0 | 7 | 0 |
- Jogador 7 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_IonicSpark, TFT_Item_Quicksilver, TFT_Item_RedBuff, TFT_Item_TitansResolve, TFT_Item_WarmogsArmor; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 84 | OK (84) | 1 | 2 | 0 | 8 | 3 | 0 |
- Jogador 8 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_RabadonsDeathcap, TFT_Item_Redemption; eventos: COMPONENT_LOOT_GRANTED: 32.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.084 | 0.000 |
| Jogador 1 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.111 | 0.000 |
| Jogador 1 | 1-3 | 4 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 4 → 6 | 3 | 3 → 3 | 0.019 | 0.000 |
| Jogador 1 | 1-4 | 4 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 6 → 9 | 1 | 3 → 4 | 0.063 | 0.000 |
| Jogador 1 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 9 → 14 | 0 | 4 → 4 | 0.020 | -0.791 |
| Jogador 1 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 14 → 21 | 3 | 4 → 4 | 0.000 | -0.774 |
| Jogador 1 | 2-3 | 4 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 21 → 26 | 2 | 4 → 4 | -0.131 | -0.593 |
| Jogador 1 | 2-4 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 26 → 31 | 3 | 4 → 4 | 0.000 | 0.000 |
| Jogador 1 | 2-5 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 31 → 40 | 3 | 4 → 5 | 0.064 | -0.632 |
| Jogador 1 | 2-6 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 40 → 51 | 0 | 5 → 5 | 0.113 | -0.634 |
| Jogador 1 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 51 → 63 | 0 | 5 → 5 | -0.099 | 0.000 |
| Jogador 1 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 63 → 76 | 0 | 5 → 5 | 0.061 | -0.846 |
| Jogador 1 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 76 → 89 | 0 | 5 → 5 | 0.075 | -0.878 |
| Jogador 1 | 3-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 89 → 99 | 3 | 5 → 5 | -0.010 | -0.861 |
| Jogador 1 | 3-4 | 3 | 4.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 99 → 113 | 0 | 5 → 5 | -0.053 | 0.000 |
| Jogador 1 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 113 → 124 | 2 | 5 → 5 | 0.000 | 0.905 |
| Jogador 1 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 124 → 136 | 3 | 5 → 5 | 0.000 | 0.937 |
| Jogador 1 | 3-7 | 2 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 136 → 143 | 4 | 5 → 5 | 0.000 | 0.000 |
| Jogador 1 | 4-1 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 143 → 154 | 3 | 5 → 6 | -0.006 | -0.892 |
| Jogador 1 | 4-2 | 3 | 4.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 154 → 166 | 0 | 6 → 6 | 0.022 | 0.961 |
| Jogador 1 | 4-3 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 1 | 18% → 21% | 166 → 175 | 3 | 6 → 6 | 0.013 | 0.950 |
| Jogador 1 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 175 → 186 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 4-5 | 3 | 2.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 186 → 194 | 4 | 6 → 6 | 0.022 | 0.933 |
| Jogador 1 | 4-6 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 194 → 206 | 0 | 6 → 6 | -0.022 | 0.954 |
| Jogador 1 | 4-7 | 2 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 206 → 217 | 0 | 6 → 6 | 0.033 | 0.000 |
| Jogador 1 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 217 → 230 | 0 | 6 → 6 | -0.018 | 0.968 |
| Jogador 1 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 230 → 244 | 0 | 6 → 6 | -0.021 | 1.007 |
| Jogador 1 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 244 → 258 | 0 | 6 → 6 | 0.000 | 1.024 |
| Jogador 1 | 5-4 | 3 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 258 → 269 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 5-5 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 269 → 285 | 0 | 6 → 6 | -0.018 | 0.985 |
| Jogador 1 | 5-6 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 285 → 299 | 0 | 6 → 6 | 0.085 | 1.468 |
| Jogador 1 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 0 | 21% → 21% | 299 → 312 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 312 → 326 | 0 | 6 → 6 | 0.000 | 0.974 |
| Jogador 1 | 6-2 | 3 | -2.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 326 → 340 | 0 | 6 → 6 | -0.016 | -0.933 |
| Jogador 1 | 6-3 | 3 | -30.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 0% | 340 → 340 | 4 | 6 → 6 | -0.195 | -0.933 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 16, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 26 ações e piorou em 20.
- Jogador 1 — estado final: ouro 340, nível 6, vida 14.0, colocação 2.
| Jogador 2 | 1-1 | 6 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 2 | 2 → 3 | 0.073 | 0.000 |
| Jogador 2 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.005 | 0.000 |
| Jogador 2 | 1-3 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 3 | 2 | 3 → 3 | 0.018 | 0.000 |
| Jogador 2 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 7 | 0 | 3 → 4 | -0.024 | 0.000 |
| Jogador 2 | 2-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 13 | 0 | 4 → 4 | 0.042 | 0.879 |
| Jogador 2 | 2-2 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 19 | 2 | 4 → 4 | 0.016 | 0.821 |
| Jogador 2 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 28 | 0 | 4 → 4 | 0.019 | 0.628 |
| Jogador 2 | 2-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 28 → 36 | 0 | 4 → 4 | -0.038 | 0.000 |
| Jogador 2 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 36 → 46 | 0 | 4 → 5 | 0.026 | 0.672 |
| Jogador 2 | 2-6 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 18% | 46 → 55 | 3 | 5 → 5 | 0.037 | -0.595 |
| Jogador 2 | 2-7 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 55 → 62 | 3 | 5 → 5 | 0.000 | 0.000 |
| Jogador 2 | 3-1 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 62 → 73 | 0 | 5 → 5 | 0.013 | -0.894 |
| Jogador 2 | 3-2 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 73 → 85 | 0 | 5 → 5 | 0.000 | 0.905 |
| Jogador 2 | 3-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 85 → 94 | 3 | 5 → 5 | -0.020 | 0.905 |
| Jogador 2 | 3-4 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 94 → 106 | 2 | 5 → 5 | 0.020 | 0.000 |
| Jogador 2 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 106 → 118 | 0 | 5 → 5 | -0.031 | 0.937 |
| Jogador 2 | 3-6 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 118 → 130 | 0 | 5 → 5 | 0.000 | -0.925 |
| Jogador 2 | 3-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 130 → 140 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 2 | 4-1 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 140 → 148 | 3 | 5 → 6 | -0.018 | -0.892 |
| Jogador 2 | 4-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 21% | 148 → 159 | 0 | 6 → 6 | 0.032 | 0.961 |
| Jogador 2 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 159 → 171 | 0 | 6 → 6 | -0.043 | 0.978 |
| Jogador 2 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 171 → 182 | 0 | 6 → 6 | -0.010 | 0.000 |
| Jogador 2 | 4-5 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 182 → 189 | 3 | 6 → 6 | -0.023 | -0.875 |
| Jogador 2 | 4-6 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 189 → 201 | 2 | 6 → 6 | 0.000 | -0.888 |
| Jogador 2 | 4-7 | 2 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 201 → 214 | 0 | 6 → 6 | 0.030 | 0.000 |
| Jogador 2 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 214 → 225 | 0 | 6 → 6 | 0.010 | 0.985 |
| Jogador 2 | 5-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 225 → 234 | 3 | 6 → 6 | -0.011 | 0.962 |
| Jogador 2 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 234 → 245 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 5-4 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 245 → 256 | 0 | 6 → 6 | -0.068 | 0.000 |
| Jogador 2 | 5-5 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 256 → 266 | 0 | 6 → 6 | -0.005 | -0.917 |
| Jogador 2 | 5-6 | 2 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 266 → 277 | 0 | 6 → 6 | 0.007 | -1.391 |
| Jogador 2 | 5-7 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 277 → 289 | 0 | 6 → 6 | -0.001 | 0.000 |
| Jogador 2 | 6-1 | 3 | -28.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 0% | 289 → 286 | 3 | 6 → 6 | -0.158 | -0.917 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 16; mudanças de composição: 0; posicionamento melhorou em 22 ações e piorou em 24.
- Jogador 2 — estado final: ouro 286, nível 6, vida 9.0, colocação 4.
| Jogador 3 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 3 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.003 | 0.000 |
| Jogador 3 | 1-3 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 3 | 2 | 3 → 3 | 0.043 | 0.000 |
| Jogador 3 | 1-4 | 4 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 8 | 2 | 3 → 4 | 0.008 | 0.000 |
| Jogador 3 | 2-1 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 11 | 2 | 4 → 4 | -0.025 | -0.807 |
| Jogador 3 | 2-2 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 11 → 14 | 3 | 4 → 4 | 0.026 | 0.879 |
| Jogador 3 | 2-3 | 4 | -2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 14 → 21 | 3 | 4 → 4 | 0.001 | 0.659 |
| Jogador 3 | 2-4 | 2 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 21 → 29 | 0 | 4 → 4 | -0.010 | 0.000 |
| Jogador 3 | 2-5 | 4 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 29 → 36 | 0 | 4 → 5 | 0.009 | -0.580 |
| Jogador 3 | 2-6 | 4 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 14% → 18% | 36 → 45 | 0 | 5 → 5 | -0.013 | 0.634 |
| Jogador 3 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 45 → 54 | 0 | 5 → 5 | -0.006 | 0.000 |
| Jogador 3 | 3-1 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 54 → 61 | 3 | 5 → 5 | -0.038 | -0.878 |
| Jogador 3 | 3-2 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 61 → 72 | 0 | 5 → 5 | 0.055 | 0.937 |
| Jogador 3 | 3-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 72 → 81 | 4 | 5 → 5 | 0.003 | 0.967 |
| Jogador 3 | 3-4 | 3 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 81 → 94 | 2 | 5 → 5 | 0.000 | 0.000 |
| Jogador 3 | 3-5 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 94 → 104 | 0 | 5 → 5 | -0.005 | -0.908 |
| Jogador 3 | 3-6 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 104 → 116 | 2 | 5 → 5 | -0.020 | -0.925 |
| Jogador 3 | 3-7 | 2 | 0.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 116 → 129 | 0 | 5 → 5 | 0.030 | 0.000 |
| Jogador 3 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 129 → 140 | 0 | 5 → 6 | -0.006 | 0.950 |
| Jogador 3 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 140 → 152 | 0 | 6 → 6 | 0.037 | 0.933 |
| Jogador 3 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 152 → 162 | 0 | 6 → 6 | -0.037 | -0.905 |
| Jogador 3 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 162 → 172 | 0 | 6 → 6 | 0.004 | 0.000 |
| Jogador 3 | 4-5 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 172 → 180 | 3 | 6 → 6 | -0.009 | 0.971 |
| Jogador 3 | 4-6 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 180 → 189 | 3 | 6 → 6 | -0.001 | 0.971 |
| Jogador 3 | 4-7 | 2 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 189 → 200 | 0 | 6 → 6 | 0.052 | 0.000 |
| Jogador 3 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 200 → 210 | 0 | 6 → 6 | -0.041 | -0.917 |
| Jogador 3 | 5-2 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 210 → 223 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 5-3 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 223 → 231 | 3 | 6 → 6 | 0.004 | 0.991 |
| Jogador 3 | 5-4 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 231 → 240 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 240 → 244 | 8 | 6 → 6 | 0.000 | 0.974 |
| Jogador 3 | 5-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 244 → 256 | 0 | 6 → 7 | -0.017 | 1.453 |
| Jogador 3 | 5-7 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 25% | 256 → 264 | 3 | 7 → 7 | -0.012 | 0.000 |
| Jogador 3 | 6-1 | 3 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 25% → 25% | 264 → 272 | 4 | 7 → 7 | 0.001 | 0.999 |
| Jogador 3 | 6-2 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 1 | 25% → 25% | 272 → 286 | 3 | 7 → 7 | 0.000 | 0.999 |
| Jogador 3 | 6-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 286 → 287 | 0 | 7 → 7 | -0.017 | 0.995 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 16, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 20 ações e piorou em 24.
- Jogador 3 — estado final: ouro 287, nível 7, vida 31.0, colocação 1.
| Jogador 4 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.101 | 0.000 |
| Jogador 4 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.003 | 0.000 |
| Jogador 4 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 5 | 2 | 3 → 3 | 0.027 | 0.000 |
| Jogador 4 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 9 | 2 | 3 → 4 | 0.000 | 0.000 |
| Jogador 4 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 9 → 16 | 0 | 4 → 4 | 0.020 | 0.837 |
| Jogador 4 | 2-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 16 → 21 | 3 | 4 → 4 | 0.004 | 0.837 |
| Jogador 4 | 2-3 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 21 → 29 | 3 | 4 → 4 | 0.022 | 0.628 |
| Jogador 4 | 2-4 | 2 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 29 → 37 | 0 | 4 → 4 | -0.030 | 0.000 |
| Jogador 4 | 2-5 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 37 → 47 | 0 | 4 → 5 | 0.020 | 0.595 |
| Jogador 4 | 2-6 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 47 → 59 | 0 | 5 → 5 | -0.030 | 0.676 |
| Jogador 4 | 2-7 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 59 → 68 | 3 | 5 → 5 | 0.000 | 0.000 |
| Jogador 4 | 3-1 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 68 → 82 | 0 | 5 → 5 | 0.018 | 0.937 |
| Jogador 4 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 82 → 92 | 0 | 5 → 5 | -0.009 | -0.846 |
| Jogador 4 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 92 → 103 | 0 | 5 → 5 | 0.013 | -0.846 |
| Jogador 4 | 3-4 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 103 → 114 | 0 | 5 → 5 | -0.030 | 0.000 |
| Jogador 4 | 3-5 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 114 → 125 | 0 | 5 → 5 | 0.028 | -0.846 |
| Jogador 4 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 125 → 136 | 0 | 5 → 5 | -0.005 | -0.878 |
| Jogador 4 | 3-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 136 → 147 | 0 | 5 → 5 | 0.017 | 0.000 |
| Jogador 4 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 147 → 159 | 0 | 5 → 6 | -0.023 | -0.908 |
| Jogador 4 | 4-2 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 21% | 159 → 172 | 0 | 6 → 6 | -0.007 | -0.875 |
| Jogador 4 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 172 → 185 | 0 | 6 → 6 | 0.015 | -0.892 |
| Jogador 4 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 185 → 198 | 2 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 4-5 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 198 → 208 | 3 | 6 → 6 | -0.003 | -0.917 |
| Jogador 4 | 4-6 | 3 | 4.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 208 → 222 | 0 | 6 → 6 | 0.015 | -0.921 |
| Jogador 4 | 4-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 222 → 235 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 5-1 | 3 | -24.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 0% | 235 → 235 | 0 | 6 → 6 | -0.220 | -0.933 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 10; mudanças de composição: 0; posicionamento melhorou em 23 ações e piorou em 20.
- Jogador 4 — estado final: ouro 235, nível 6, vida 5.0, colocação 8.
| Jogador 5 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.096 | 0.000 |
| Jogador 5 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.026 | 0.000 |
| Jogador 5 | 1-3 | 4 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 4 | 3 → 3 | -0.013 | 0.000 |
| Jogador 5 | 1-4 | 4 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 4 | 3 → 4 | 0.004 | 0.000 |
| Jogador 5 | 2-1 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 10 | 0 | 4 → 4 | 0.030 | -0.827 |
| Jogador 5 | 2-2 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 13 | 3 | 4 → 4 | -0.009 | -0.827 |
| Jogador 5 | 2-3 | 4 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 21 | 1 | 4 → 4 | 0.008 | -0.620 |
| Jogador 5 | 2-4 | 2 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 21 → 29 | 0 | 4 → 4 | -0.031 | 0.000 |
| Jogador 5 | 2-5 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 29 → 37 | 0 | 4 → 5 | 0.015 | -0.632 |
| Jogador 5 | 2-6 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 37 → 46 | 0 | 5 → 5 | -0.001 | 0.689 |
| Jogador 5 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 46 → 53 | 2 | 5 → 5 | 0.000 | 0.000 |
| Jogador 5 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 53 → 63 | 0 | 5 → 5 | 0.000 | -0.878 |
| Jogador 5 | 3-2 | 3 | 6.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 63 → 70 | 4 | 5 → 5 | 0.057 | 0.905 |
| Jogador 5 | 3-3 | 3 | -6.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 70 → 80 | 0 | 5 → 5 | -0.086 | -0.908 |
| Jogador 5 | 3-4 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 80 → 90 | 0 | 5 → 5 | 0.089 | 0.000 |
| Jogador 5 | 3-5 | 3 | -4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 90 → 105 | 0 | 5 → 5 | -0.055 | -0.925 |
| Jogador 5 | 3-6 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 105 → 113 | 3 | 5 → 5 | -0.001 | -0.878 |
| Jogador 5 | 3-7 | 2 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 113 → 124 | 0 | 5 → 5 | 0.026 | 0.000 |
| Jogador 5 | 4-1 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 124 → 135 | 0 | 5 → 6 | -0.029 | 0.950 |
| Jogador 5 | 4-2 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 21% | 135 → 145 | 0 | 6 → 6 | 0.004 | -0.905 |
| Jogador 5 | 4-3 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 145 → 154 | 2 | 6 → 6 | 0.000 | 0.961 |
| Jogador 5 | 4-4 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 154 → 164 | 0 | 6 → 6 | 0.026 | 0.000 |
| Jogador 5 | 4-5 | 3 | -2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 164 → 178 | 0 | 6 → 6 | -0.016 | 0.945 |
| Jogador 5 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 178 → 188 | 0 | 6 → 6 | -0.022 | -0.917 |
| Jogador 5 | 4-7 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 188 → 195 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 5 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 195 → 206 | 0 | 6 → 6 | 0.028 | 0.962 |
| Jogador 5 | 5-2 | 3 | -24.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 0% | 206 → 209 | 0 | 6 → 6 | -0.202 | -0.911 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 11; mudanças de composição: 0; posicionamento melhorou em 18 ações e piorou em 22.
- Jogador 5 — estado final: ouro 209, nível 6, vida 9.0, colocação 7.
| Jogador 6 | 1-1 | 6 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 1 | 2 → 3 | 0.066 | 0.000 |
| Jogador 6 | 1-2 | 5 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 3 | 3 → 3 | -0.017 | 0.000 |
| Jogador 6 | 1-3 | 4 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 4 | 3 → 3 | -0.021 | 0.000 |
| Jogador 6 | 1-4 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 7 | 3 | 3 → 4 | 0.000 | 0.000 |
| Jogador 6 | 2-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 13 | 0 | 4 → 4 | -0.090 | 0.854 |
| Jogador 6 | 2-2 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 16 | 3 | 4 → 4 | -0.017 | -0.791 |
| Jogador 6 | 2-3 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 16 → 23 | 0 | 4 → 4 | 0.033 | 0.684 |
| Jogador 6 | 2-4 | 2 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 23 → 31 | 0 | 4 → 4 | 0.000 | 0.000 |
| Jogador 6 | 2-5 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 31 → 40 | 3 | 4 → 5 | 0.010 | 0.672 |
| Jogador 6 | 2-6 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 40 → 49 | 0 | 5 → 5 | 0.094 | -0.595 |
| Jogador 6 | 2-7 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 49 → 55 | 3 | 5 → 5 | -0.030 | 0.000 |
| Jogador 6 | 3-1 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 55 → 66 | 0 | 5 → 5 | 0.044 | 0.954 |
| Jogador 6 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 66 → 78 | 0 | 5 → 5 | -0.001 | 0.937 |
| Jogador 6 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 78 → 90 | 0 | 5 → 5 | 0.038 | 0.921 |
| Jogador 6 | 3-4 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 90 → 102 | 0 | 5 → 5 | 0.009 | 0.000 |
| Jogador 6 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 102 → 114 | 0 | 5 → 5 | 0.019 | 0.983 |
| Jogador 6 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 114 → 127 | 0 | 5 → 5 | -0.002 | 0.983 |
| Jogador 6 | 3-7 | 2 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 127 → 135 | 4 | 5 → 5 | 0.000 | 0.000 |
| Jogador 6 | 4-1 | 3 | 0.000 | -8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 135 → 153 | 0 | 5 → 6 | 0.005 | 0.950 |
| Jogador 6 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 153 → 163 | 3 | 6 → 6 | 0.000 | -0.905 |
| Jogador 6 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 163 → 174 | 4 | 6 → 6 | 0.000 | -0.921 |
| Jogador 6 | 4-4 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 174 → 182 | 3 | 6 → 6 | -0.010 | 0.000 |
| Jogador 6 | 4-5 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 182 → 191 | 2 | 6 → 6 | -0.037 | 0.950 |
| Jogador 6 | 4-6 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 191 → 200 | 3 | 6 → 6 | 0.000 | -0.900 |
| Jogador 6 | 4-7 | 2 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 200 → 210 | 0 | 6 → 6 | 0.001 | 0.000 |
| Jogador 6 | 5-1 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 210 → 221 | 0 | 6 → 6 | -0.001 | -0.911 |
| Jogador 6 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 221 → 232 | 0 | 6 → 6 | 0.000 | -0.950 |
| Jogador 6 | 5-3 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 232 → 243 | 0 | 6 → 6 | 0.001 | -0.967 |
| Jogador 6 | 5-4 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 243 → 255 | 0 | 6 → 6 | -0.003 | 0.000 |
| Jogador 6 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 255 → 266 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 5-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 266 → 277 | 0 | 6 → 6 | 0.061 | 0.000 |
| Jogador 6 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 277 → 288 | 0 | 6 → 6 | -0.013 | 0.000 |
| Jogador 6 | 6-1 | 3 | -30.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 0% | 288 → 288 | 0 | 6 → 6 | -0.221 | -0.933 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 17; mudanças de composição: 0; posicionamento melhorou em 22 ações e piorou em 17.
- Jogador 6 — estado final: ouro 288, nível 6, vida 6.0, colocação 3.
| Jogador 7 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.086 | 0.000 |
| Jogador 7 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | 0.001 | 0.000 |
| Jogador 7 | 1-3 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 3 | 2 | 3 → 3 | -0.024 | 0.000 |
| Jogador 7 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 7 | 0 | 3 → 4 | 0.006 | 0.000 |
| Jogador 7 | 2-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 13 | 0 | 4 → 4 | 0.065 | 0.896 |
| Jogador 7 | 2-2 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 16 | 3 | 4 → 4 | -0.009 | -0.827 |
| Jogador 7 | 2-3 | 4 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 16 → 23 | 0 | 4 → 4 | 0.007 | -0.645 |
| Jogador 7 | 2-4 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 23 → 31 | 0 | 4 → 4 | 0.004 | 0.000 |
| Jogador 7 | 2-5 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 31 → 40 | 0 | 4 → 5 | 0.013 | -0.565 |
| Jogador 7 | 2-6 | 4 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 14% → 18% | 40 → 50 | 0 | 5 → 5 | 0.028 | -0.646 |
| Jogador 7 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 50 → 61 | 0 | 5 → 5 | 0.008 | 0.000 |
| Jogador 7 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 61 → 72 | 0 | 5 → 5 | -0.001 | 0.905 |
| Jogador 7 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 72 → 82 | 0 | 5 → 5 | -0.009 | -0.878 |
| Jogador 7 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 82 → 93 | 0 | 5 → 5 | 0.009 | -0.892 |
| Jogador 7 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 93 → 104 | 0 | 5 → 5 | 0.033 | 0.000 |
| Jogador 7 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 104 → 115 | 0 | 5 → 5 | 0.001 | 0.967 |
| Jogador 7 | 3-6 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 115 → 124 | 3 | 5 → 5 | 0.000 | 0.983 |
| Jogador 7 | 3-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 124 → 135 | 0 | 5 → 5 | 0.033 | 0.000 |
| Jogador 7 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 135 → 147 | 0 | 5 → 6 | 0.004 | 0.967 |
| Jogador 7 | 4-2 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 21% | 147 → 157 | 2 | 6 → 6 | -0.004 | 0.961 |
| Jogador 7 | 4-3 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 157 → 170 | 0 | 6 → 6 | -0.010 | 0.978 |
| Jogador 7 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 170 → 182 | 3 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 4-5 | 3 | 0.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 182 → 193 | 2 | 6 → 6 | 0.000 | -0.888 |
| Jogador 7 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 193 → 204 | 3 | 6 → 6 | 0.000 | 0.978 |
| Jogador 7 | 4-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 204 → 214 | 0 | 6 → 6 | 0.014 | 0.000 |
| Jogador 7 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 214 → 226 | 0 | 6 → 6 | -0.110 | 1.002 |
| Jogador 7 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 226 → 238 | 2 | 6 → 6 | 0.000 | 1.002 |
| Jogador 7 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 238 → 248 | 0 | 6 → 6 | -0.010 | -0.933 |
| Jogador 7 | 5-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 248 → 255 | 3 | 6 → 6 | 0.034 | 0.000 |
| Jogador 7 | 5-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 255 → 266 | 0 | 6 → 6 | 0.010 | -0.933 |
| Jogador 7 | 5-6 | 2 | -22.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 0% | 266 → 266 | 0 | 6 → 6 | -0.296 | -1.375 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 10; mudanças de composição: 0; posicionamento melhorou em 23 ações e piorou em 18.
- Jogador 7 — estado final: ouro 266, nível 6, vida 13.0, colocação 5.
| Jogador 8 | 1-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.086 | 0.000 |
| Jogador 8 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | -0.004 | 0.000 |
| Jogador 8 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 2 → 5 | 1 | 3 → 3 | 0.000 | 0.000 |
| Jogador 8 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 9 | 1 | 3 → 4 | 0.021 | 0.000 |
| Jogador 8 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 9 → 14 | 0 | 4 → 4 | 0.000 | -0.843 |
| Jogador 8 | 2-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 14 → 18 | 3 | 4 → 4 | 0.037 | 0.879 |
| Jogador 8 | 2-3 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 18 → 23 | 4 | 4 → 4 | -0.015 | -0.593 |
| Jogador 8 | 2-4 | 2 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 23 → 31 | 0 | 4 → 4 | 0.030 | 0.000 |
| Jogador 8 | 2-5 | 4 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 31 → 36 | 3 | 4 → 5 | 0.007 | 0.616 |
| Jogador 8 | 2-6 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 36 → 46 | 0 | 5 → 5 | 0.022 | 0.634 |
| Jogador 8 | 2-7 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 46 → 53 | 3 | 5 → 5 | 0.000 | 0.000 |
| Jogador 8 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 53 → 65 | 0 | 5 → 5 | 0.000 | 0.937 |
| Jogador 8 | 3-2 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 65 → 75 | 0 | 5 → 5 | 0.005 | -0.846 |
| Jogador 8 | 3-3 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 75 → 86 | 0 | 5 → 5 | -0.040 | 0.950 |
| Jogador 8 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 86 → 96 | 0 | 5 → 5 | 0.035 | 0.000 |
| Jogador 8 | 3-5 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 96 → 106 | 0 | 5 → 5 | 0.005 | -0.878 |
| Jogador 8 | 3-6 | 3 | -4.000 | -2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 106 → 120 | 0 | 5 → 5 | -0.005 | 0.937 |
| Jogador 8 | 3-7 | 2 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 120 → 128 | 2 | 5 → 5 | 0.000 | 0.000 |
| Jogador 8 | 4-1 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 18% → 18% | 128 → 137 | 3 | 5 → 6 | -0.021 | -0.892 |
| Jogador 8 | 4-2 | 3 | 8.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 21% | 137 → 147 | 4 | 6 → 6 | 0.050 | -0.905 |
| Jogador 8 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 147 → 158 | 3 | 6 → 6 | -0.037 | -0.921 |
| Jogador 8 | 4-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 158 → 166 | 3 | 6 → 6 | 0.037 | 0.000 |
| Jogador 8 | 4-5 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 166 → 177 | 0 | 6 → 6 | 0.004 | -0.892 |
| Jogador 8 | 4-6 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 177 → 188 | 0 | 6 → 6 | -0.041 | 0.945 |
| Jogador 8 | 4-7 | 2 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 188 → 198 | 0 | 6 → 6 | 0.061 | 0.000 |
| Jogador 8 | 5-1 | 3 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 198 → 208 | 0 | 6 → 6 | -0.041 | -0.950 |
| Jogador 8 | 5-2 | 3 | -26.000 | -6.000 | 0 → 0 | 0 → 0 | 21% → 0% | 208 → 208 | 0 | 6 → 6 | -0.204 | -0.950 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 14; mudanças de composição: 0; posicionamento melhorou em 23 ações e piorou em 23.
- Jogador 8 — estado final: ouro 208, nível 6, vida 9.0, colocação 6.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 17 | 12 | 5 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 16 | 10 | 1 | 4 | 4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Jogador 3 | 17 | 10 | 1 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 10 | 5 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 5 | 11 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| Jogador 6 | 17 | 12 | 4 | 6 | 6 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| Jogador 7 | 10 | 4 | 2 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 14 | 8 | 4 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **1**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| MEDIUM | Jogador 1 | 1-3 | 13 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 2-2 | 24 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Diana) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 2-5 | 32 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 3-5 | 55 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yunara) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 3-6 | 58 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_CrimsonRaptor18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 4-1 | 62 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Nidalee18_AP) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 5-5 | 94 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Shen) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 1 | 6-3 | 109 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Nidalee18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 1 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 1-2 | 115 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-3 | 175 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-3 | 395 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-3 | 396 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 2-4 | 432 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-4 | 433 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 2-5 | 493 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-5 | 494 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 2-6 | 555 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-6 | 556 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 2-7 | 592 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-7 | 593 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-1 | 642 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-1 | 643 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-2 | 691 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-3 | 739 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-4 | 787 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-5 | 835 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-6 | 883 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-7 | 919 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-1 | 967 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-2 | 1015 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-3 | 1064 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-4 | 1114 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-5 | 1163 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-6 | 1212 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-7 | 1249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-1 | 1298 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-2 | 1348 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-3 | 1397 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-4 | 1448 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-5 | 1501 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-6 | 1541 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-7 | 1592 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-1 | 1645 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-2 | 1698 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-3 | 1750 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 6-3 | 1751 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 2 | 2-6 | 38 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 3-4 | 51 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 4-6 | 77 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Tristana) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 2 | 4-7 | 80 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_LeBlanc) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 2 | 1-1 | 81 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-4 | 1182 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-5 | 1234 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-6 | 1285 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-7 | 1324 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-1 | 1376 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-2 | 1426 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-3 | 1476 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-4 | 1528 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-5 | 1580 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-6 | 1620 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-7 | 1673 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-1 | 1725 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 6-1 | 1726 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 3 | 1-4 | 18 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 3 | 3-4 | 51 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sivir) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 3 | 3-7 | 60 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Kayle) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 3 | 5-4 | 91 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_MasterYi_AD) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 3 | 6-2 | 105 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Ahri) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 3 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 2-1 | 296 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-2 | 345 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-3 | 406 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-4 | 442 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-5 | 501 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-6 | 563 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-7 | 599 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-1 | 647 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-2 | 696 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 744 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-4 | 792 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 840 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 888 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-7 | 924 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 975 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-2 | 1027 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-4 | 1135 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-5 | 1185 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-6 | 1237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-7 | 1277 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-1 | 1327 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-2 | 1378 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-3 | 1430 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-4 | 1480 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-5 | 1529 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-6 | 1570 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-7 | 1621 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-1 | 1673 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-2 | 1725 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-3 | 1778 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| MEDIUM | Jogador 4 | 1-3 | 13 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 1-4 | 17 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Teemo) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 2-3 | 27 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_LeBlanc) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 4 | 4-4 | 72 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Yunara) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 4 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-3 | 188 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-4 | 248 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-1 | 298 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-2 | 346 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-3 | 406 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-4 | 442 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-5 | 501 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 5-1 | 1309 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-1 | 1310 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-2 | 127 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-3 | 408 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-4 | 444 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-5 | 507 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-6 | 567 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-7 | 603 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-1 | 654 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-2 | 702 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-2 | 703 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-3 | 751 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-5 | 847 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-6 | 896 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-7 | 932 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-1 | 980 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-2 | 1029 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-3 | 1079 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-4 | 1128 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-5 | 1177 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-6 | 1230 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-7 | 1267 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-1 | 1316 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-2 | 1366 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 5-2 | 1367 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 6 | 1-4 | 17 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Murkwolf18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 2-5 | 33 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 4-1 | 62 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Sentinel18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 4-2 | 66 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_MasterYi_AD) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 4-3 | 69 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Amumu18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 6 | 4-6 | 77 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Murkwolf18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 6 | 1-1 | 80 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-6 | 588 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-7 | 624 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-1 | 672 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-2 | 720 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-3 | 770 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-4 | 821 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-5 | 871 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-6 | 924 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 961 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 1011 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-2 | 1060 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-3 | 1109 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-4 | 1158 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-4 | 1159 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-5 | 1209 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-5 | 1210 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-6 | 1260 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-6 | 1261 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-7 | 1301 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-7 | 1302 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-1 | 1354 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-2 | 1408 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-2 | 1409 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-3 | 1461 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-3 | 1462 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-4 | 1515 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-4 | 1516 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-5 | 1568 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-5 | 1569 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-6 | 1608 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-6 | 1609 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-7 | 1663 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-7 | 1664 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-1 | 1716 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 6-1 | 1717 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 7 | 4-5 | 75 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Fiddlesticks18) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 4-6 | 78 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Rammus) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 5-2 | 86 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Kayle) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 7 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-3 | 188 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 1-4 | 247 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-1 | 296 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-2 | 346 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-3 | 407 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-4 | 443 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-2 | 696 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-3 | 744 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-4 | 796 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-5 | 846 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-6 | 895 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 931 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-1 | 981 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-2 | 1030 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-3 | 1083 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-4 | 1132 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-5 | 1181 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-6 | 1230 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-7 | 1269 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-1 | 1320 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-2 | 1370 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-3 | 1424 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-6 | 1567 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-6 | 1568 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 8 | 1-3 | 13 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Karma18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 1-4 | 18 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_RekSai) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 2-3 | 27 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 2-4 | 30 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Cinderling18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-1 | 62 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Murkwolf18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-2 | 65 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_CrimsonRaptor18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 8 | 4-3 | 69 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Diana) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 8 | 1-1 | 56 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-3 | 764 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-4 | 817 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-5 | 868 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-2 | 1397 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-2 | 1398 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- Alertas de posicionamento dependem de role/row nos dados; em tabuleiro achatado assume-se grade 4x7 com rows 0-1 na frontline, convenção a validar no Viewer.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
