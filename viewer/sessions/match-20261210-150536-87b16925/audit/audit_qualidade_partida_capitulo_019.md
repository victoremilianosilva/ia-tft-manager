<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **9**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3716**
- Achados: **270**
- CRITICAL: 0 | HIGH: 3 | MEDIUM: 0 | LOW: 267

## Metadados da sessão

- Match ID: 87b16925-fb40-4c35-8eb3-8004271b8e79
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: e19bfd97ae201bfde95281a30bfe18fc5fd9d4a201dfea94a364984c2de8fc2e
- Policy: TFTPolicy | Action dims: [9, 5, 9, 28, 28, 28]
- Observation carrier: ['agent', 1] (dimensão 1; papel: neutral_scalar_carrier)
- Carrier no Engine: [8, 1] | Carrier esperado pelo checkpoint: 1 (validação: matched)
- Semantic state: tft.ppo.semantic-native-state.v8 v8 | numeric ['agent', 7958] | champion_ids ['agent', 42] | trait_ids ['agent', 42, 10]
- Semantic item blocks: {'components': ['agent', 10], 'inventory': ['agent', 9, 17], 'recipes': ['agent', 100, 17], 'inventory_target_fit': ['agent', 9, 37], 'recipe_target_fit': ['agent', 100, 37], 'anvil_state': ['agent', 3], 'anvil_options': ['agent', 9, 11]}
- Entrada do semantic encoder: 3556 | Dimensões verificadas: True | Origem da validação: checkpoint_training_run_manifest
- Sidecars estruturados descobertos: 0

- Decisões analisadas enquanto os jogadores estavam vivos: **2891**
- Entradas posteriores à eliminação ignoradas: **825**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 266 | 6 | 1 | 0 | 3 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 229 | 6 | 0 | 0 | 0 | 0 | 0 | sim | 0 |
| Jogador 7 | 359 | 7 | 7 | 0 | 13 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings posicionamento |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 76 | 1 | 0 | 3 | 0 | 6 | 63 | -0.0000 | 0 | 36 |
- Jogador 1 — ações por estratégia: None::BUY: 1, None::BUY_XP: 3, None::ITEM: 3, None::MOVE_BENCH: 2, None::MOVE_BOARD: 61, None::PASS: 6
- Jogador 1 — recompensas por ação: BUY: média 0.0000 (n=1), BUY_XP: média 0.0000 (n=3), ITEM: média 0.0000 (n=3), MOVE_BENCH: média 0.0000 (n=2), MOVE_BOARD: média -0.0000 (n=61), PASS: média 0.0000 (n=6)
| Jogador 2 | 57 | 0 | 0 | 0 | 0 | 0 | 57 | -0.0005 | 0 | 38 |
- Jogador 2 — ações por estratégia: None::MOVE_BENCH: 1, None::MOVE_BOARD: 56
- Jogador 2 — recompensas por ação: MOVE_BENCH: média 0.0000 (n=1), MOVE_BOARD: média -0.0005 (n=56)
| Jogador 3 | 112 | 16 | 0 | 20 | 0 | 6 | 61 | 0.0005 | 0 | 32 |
- Jogador 3 — ações por estratégia: None::BUY: 16, None::BUY_XP: 20, None::ITEM: 9, None::MOVE_BENCH: 60, None::MOVE_BOARD: 1, None::PASS: 6
- Jogador 3 — recompensas por ação: BUY: média -0.0025 (n=16), BUY_XP: média -0.0010 (n=20), ITEM: média -0.0011 (n=9), MOVE_BENCH: média 0.0018 (n=60), MOVE_BOARD: média 0.0200 (n=1), PASS: média 0.0000 (n=6)
| Jogador 4 | 79 | 3 | 0 | 1 | 0 | 5 | 67 | -0.0003 | 0 | 26 |
- Jogador 4 — ações por estratégia: None::BUY: 3, None::BUY_XP: 1, None::ITEM: 3, None::MOVE_BENCH: 5, None::MOVE_BOARD: 62, None::PASS: 5
- Jogador 4 — recompensas por ação: BUY: média -0.0067 (n=3), BUY_XP: média 0.0000 (n=1), ITEM: média 0.0033 (n=3), MOVE_BENCH: média 0.0020 (n=5), MOVE_BOARD: média -0.0003 (n=62), PASS: média 0.0000 (n=5)
| Jogador 5 | 65 | 0 | 0 | 0 | 0 | 4 | 61 | 0.0003 | 0 | 27 |
- Jogador 5 — ações por estratégia: None::MOVE_BENCH: 1, None::MOVE_BOARD: 60, None::PASS: 4
- Jogador 5 — recompensas por ação: MOVE_BENCH: média 0.0100 (n=1), MOVE_BOARD: média 0.0002 (n=60), PASS: média 0.0000 (n=4)
| Jogador 6 | 65 | 0 | 0 | 0 | 0 | 1 | 64 | -0.0001 | 0 | 40 |
- Jogador 6 — ações por estratégia: None::MOVE_BENCH: 1, None::MOVE_BOARD: 63, None::PASS: 1
- Jogador 6 — recompensas por ação: MOVE_BENCH: média 0.0100 (n=1), MOVE_BOARD: média -0.0003 (n=63), PASS: média 0.0000 (n=1)
| Jogador 7 | 115 | 13 | 0 | 7 | 0 | 1 | 86 | -0.0002 | 0 | 41 |
- Jogador 7 — ações por estratégia: None::BUY: 13, None::BUY_XP: 7, None::ITEM: 8, None::MOVE_BENCH: 63, None::MOVE_BOARD: 23, None::PASS: 1
- Jogador 7 — recompensas por ação: BUY: média -0.0031 (n=13), BUY_XP: média 0.0000 (n=7), ITEM: média -0.0013 (n=8), MOVE_BENCH: média 0.0008 (n=63), MOVE_BOARD: média -0.0009 (n=23), PASS: média 0.0000 (n=1)
| Jogador 8 | 88 | 2 | 0 | 14 | 0 | 8 | 56 | 0.0002 | 0 | 27 |
- Jogador 8 — ações por estratégia: None::BUY: 2, None::BUY_XP: 14, None::ITEM: 7, None::MOVE_BENCH: 2, None::MOVE_BOARD: 54, None::OTHER: 1, None::PASS: 8
- Jogador 8 — recompensas por ação: BUY: média -0.0050 (n=2), BUY_XP: média 0.0000 (n=14), ITEM: média 0.0029 (n=7), MOVE_BENCH: média 0.0050 (n=2), MOVE_BOARD: média 0.0002 (n=54), OTHER: média -0.0100 (n=1), PASS: média 0.0000 (n=8)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | ? | 15:06:21 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 15:06:26 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 15:06:29 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 1 | 1-1 | 15:06:31 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 15:06:35 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 15:06:38 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 1-2 | 15:06:40 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 15:06:45 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0200 |  |
| Jogador 1 | 1-3 | 15:06:47 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 15:06:50 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 15:06:54 | MOVE Bench -> Board: Karma (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 15:06:56 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | -0.0200 |  |
| Jogador 1 | 1-4 | 15:06:59 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0200 |  |
| Jogador 1 | 2-1 | 15:07:04 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Karma (i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 15:07:06 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NeedlesslyLargeRod -> Karma (i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 15:07:08 | BUY XP | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 15:07:13 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 15:07:16 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 15 | 0 | — | — | -0.0300 |  |
| Jogador 1 | 2-2 | 15:07:19 | PASSOU TURNO | None | — | 15 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 15:07:23 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 23 | 1 | — | — | 0.0100 |  |
| Jogador 1 | 2-3 | 15:07:26 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 23 | 1 | — | — | 0.0200 |  |
| Jogador 1 | 2-4 | 15:07:32 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 31 | 2 | — | — | -0.0100 |  |
| Jogador 1 | 2-4 | 15:07:34 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 31 | 2 | — | — | -0.0100 |  |
| Jogador 1 | 2-4 | 15:07:36 | PASSOU TURNO | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 15:07:41 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | -0.0100 |  |
| Jogador 1 | 2-5 | 15:07:44 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 41 | 3 | — | — | 0.0200 |  |
| Jogador 1 | 2-6 | 15:07:49 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 15:07:51 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 50 | 4 | — | — | -0.0300 |  |
| Jogador 1 | 2-7 | 15:07:57 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 60 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 15:07:59 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 60 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 3-1 | 15:08:05 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 71 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 3-1 | 15:08:07 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_BFSword -> Ornn (i:2.0) | None | — | 71 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 15:08:10 | BUY XP | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 15:08:15 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 77 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-2 | 15:08:18 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 77 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-2 | 15:08:19 | PASSOU TURNO | None | — | 77 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 15:08:25 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 88 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 3-3 | 15:08:28 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 88 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-3 | 15:08:30 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 15:08:36 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 15:08:38 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 98 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 3-4 | 15:08:40 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 15:08:46 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 108 | 5 | — | — | -0.0300 |  |
| Jogador 1 | 3-5 | 15:08:48 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 108 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 3-6 | 15:08:53 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 119 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 3-6 | 15:08:56 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 119 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-7 | 15:09:01 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 129 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-7 | 15:09:04 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 129 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-7 | 15:09:06 | PASSOU TURNO | None | — | 129 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 15:09:12 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 141 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 4-1 | 15:09:14 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 141 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-2 | 15:09:20 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 151 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 4-2 | 15:09:22 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 151 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 4-3 | 15:09:28 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 162 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-3 | 15:09:31 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 162 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-4 | 15:09:36 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 173 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 4-4 | 15:09:39 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 173 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 4-5 | 15:09:44 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 184 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 4-5 | 15:09:46 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 184 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 15:09:48 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 184 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-6 | 15:09:53 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 194 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 4-6 | 15:09:56 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 194 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 4-7 | 15:10:01 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 204 | 5 | — | — | 0.0300 |  |
| Jogador 1 | 4-7 | 15:10:03 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 204 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 4-7 | 15:10:06 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 15:10:10 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 214 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 5-1 | 15:10:13 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 214 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 5-1 | 15:10:15 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 214 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 5-2 | 15:10:19 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 225 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 5-2 | 15:10:21 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 225 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 5-2 | 15:10:24 | PASSOU TURNO | None | — | 225 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 15:10:28 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 236 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 5-3 | 15:10:31 | MOVE Board -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 236 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 5-3 | 15:10:33 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 236 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 15:10:38 | MOVE Board -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 247 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 5-4 | 15:10:40 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 247 | 5 | — | — | 0.0200 |  |
| Jogador 2 | ? | 15:06:21 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 15:06:26 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-1 | 15:06:29 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 2 | 1-1 | 15:06:31 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-2 | 15:06:35 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 15:06:38 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | -0.0200 |  |
| Jogador 2 | 1-2 | 15:06:40 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-3 | 15:06:45 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 1-3 | 15:06:47 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-3 | 15:06:50 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 15:06:54 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 15:06:56 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-4 | 15:06:59 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 2-1 | 15:07:04 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0100 |  |
| Jogador 2 | 2-1 | 15:07:06 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 15:07:08 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 15:07:13 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 15:07:16 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 15:07:19 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 15:07:23 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | -0.0200 |  |
| Jogador 2 | 2-3 | 15:07:26 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | -0.0100 |  |
| Jogador 2 | 2-4 | 15:07:32 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0200 |  |
| Jogador 2 | 2-4 | 15:07:34 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 15:07:36 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | -0.0200 |  |
| Jogador 2 | 2-5 | 15:07:41 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0300 |  |
| Jogador 2 | 2-5 | 15:07:44 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 15:07:49 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 15:07:51 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | -0.0300 |  |
| Jogador 2 | 2-7 | 15:07:57 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 75 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 2-7 | 15:07:59 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 15:08:05 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 88 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-1 | 15:08:07 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 88 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-1 | 15:08:10 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 15:08:15 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 101 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-2 | 15:08:18 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 101 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 3-2 | 15:08:19 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 101 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-3 | 15:08:25 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 15:08:28 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 114 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-3 | 15:08:30 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 114 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-4 | 15:08:36 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 15:08:38 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 127 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-4 | 15:08:40 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 127 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-5 | 15:08:46 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 15:08:48 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 15:08:53 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 15:08:56 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 153 | 5 | — | — | -0.0200 |  |
| Jogador 2 | 3-7 | 15:09:01 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 166 | 5 | — | — | 0.0300 |  |
| Jogador 2 | 3-7 | 15:09:04 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 166 | 5 | — | — | -0.0200 |  |
| Jogador 2 | 3-7 | 15:09:06 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 166 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-1 | 15:09:12 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 179 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-1 | 15:09:14 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 179 | 5 | — | — | -0.0300 |  |
| Jogador 2 | 4-2 | 15:09:20 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 15:09:22 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 192 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 4-3 | 15:09:28 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 15:09:31 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 205 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-4 | 15:09:36 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 15:09:39 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | -0.0100 |  |
| Jogador 3 | ? | 15:06:21 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-1 | 15:06:26 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 3 | 1-1 | 15:06:29 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 15:06:31 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 1-2 | 15:06:35 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 15:06:38 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 15:06:40 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 15:06:45 | MOVE Bench -> Board: Karma (i:2.0) <-> Ornn (i:2.0) | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-3 | 15:06:47 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 15:06:50 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 15:06:54 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 15:06:59 | MOVE Bench -> Board: Grompe (i:4.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 15:07:04 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-1 | 15:07:06 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 15:07:08 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 15:07:13 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-2 | 15:07:16 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 15:07:19 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 15:07:23 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-3 | 15:07:26 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_BFSword -> Rammus (i:6.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 15:07:32 | MOVE Bench -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 15:07:34 | MOVE Bench -> Board: Karma (i:2.0) <-> Grompe (i:4.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 15:07:36 | PASSOU TURNO | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 15:07:41 | MOVE Bench -> Board: Grompe (i:4.0) <-> Vazio | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 15:07:44 | MOVE Bench -> Board: Diana (i:6.0) <-> Grompe (i:4.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 15:07:49 | MOVE Bench -> Board: Rengar (i:6.0) <-> Diana (i:6.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 15:07:51 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Rengar (i:6.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 15:07:57 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 3 | 2-7 | 15:07:59 | PASSOU TURNO | None | — | 38 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 15:08:05 | BUY XP | None | — | 46 | 3 | — | — | -0.0100 |  |
| Jogador 3 | 3-1 | 15:08:07 | BUY XP | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 15:08:10 | BUY XP | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 3 | 3-2 | 15:08:15 | PASSOU TURNO | None | — | 50 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 15:08:19 | MOVE Bench -> Board: Grompe (i:4.0) <-> Vazio | None | — | 50 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 15:08:25 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 15:08:28 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_BFSword -> Rammus (i:6.0) | None | — | 61 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 3-3 | 15:08:30 | BUY XP | None | — | 57 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 15:08:36 | MOVE Bench -> Board: Vi (i:6.0) <-> Rengar (i:6.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 15:08:38 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vi (i:6.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 15:08:40 | MOVE Bench -> Board: Vi (i:6.0) <-> Grompe (i:4.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 15:08:46 | MOVE Bench -> Board: Rengar (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 15:08:48 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Ornn (i:2.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 15:08:53 | BUY XP | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 15:08:56 | BUY XP | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 15:09:01 | BUY XP | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 15:09:04 | BUY XP | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 15:09:06 | BUY XP | None | — | 81 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 15:09:12 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_SparringGloves -> Rengar (i:6.0) | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 15:09:14 | BUY XP | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 15:09:20 | MOVE Bench -> Board: Ornn (i:2.0) <-> Fiddlesticks (i:6.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 15:09:22 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Karma (i:2.0) | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 15:09:28 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vi (i:6.0) | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 15:09:31 | MOVE Bench -> Board: Vi (i:6.0) <-> Rengar (i:6.0) | None | — | 113 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 15:09:36 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Rammus (i:6.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 15:09:39 | MOVE Bench -> Board: Rammus (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 124 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 15:09:44 | MOVE Bench -> Board: Rengar (i:6.0) <-> Caitlyn (i:4.0) | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 15:09:46 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Vi (i:6.0) | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 15:09:48 | MOVE Bench -> Board: Vi (i:6.0) <-> Rengar (i:6.0) | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 15:09:53 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vi (i:6.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 15:09:56 | MOVE Bench -> Board: Vi (i:6.0) <-> Caitlyn (i:4.0) | None | — | 151 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 4-7 | 15:10:01 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Rammus (i:6.0) | None | — | 164 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 4-7 | 15:10:03 | MOVE Bench -> Board: Rengar (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 15:10:06 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vi (i:6.0) | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 15:10:10 | MOVE Bench -> Board: Vi (i:6.0) <-> Rengar (i:6.0) | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 15:10:13 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vi (i:6.0) | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 15:10:15 | MOVE Bench -> Board: Vi (i:6.0) <-> Caitlyn (i:4.0) | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 15:10:19 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Rammus (i:6.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 15:10:21 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vi (i:6.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 15:10:24 | MOVE Bench -> Board: Vi (i:6.0) <-> Caitlyn (i:4.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 15:10:28 | MOVE Bench -> Board: Caitlyn (i:4.0) <-> Grompe (i:4.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 15:10:31 | MOVE Bench -> Board: Grompe (i:4.0) <-> Vi (i:6.0) | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 15:10:33 | PASSOU TURNO | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-4 | 15:10:38 | MOVE Bench -> Board: Vi (i:6.0) <-> Rammus (i:6.0) | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-4 | 15:10:40 | MOVE Bench -> Board: Rammus (i:6.0) <-> Grompe (i:4.0) | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 15:10:45 | MOVE Bench -> Board: Grompe (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 15:10:48 | MOVE Bench -> Board: Rengar (i:6.0) <-> Rammus (i:6.0) | None | — | 232 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-5 | 15:10:51 | MOVE Bench -> Board: Rammus (i:6.0) <-> Grompe (i:4.0) | None | — | 232 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-6 | 15:10:55 | MOVE Bench -> Board: Diana (i:6.0) <-> Rammus (i:6.0) | None | — | 246 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 15:10:57 | MOVE Bench -> Board: Rammus (i:6.0) <-> Rengar (i:6.0) | None | — | 246 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-6 | 15:10:59 | MOVE Bench -> Board: Rengar (i:6.0) <-> Diana (i:6.0) | None | — | 246 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 15:11:02 | EQUIP_FROM_INVENTORY: TFT_Item_GuinsoosRageblade -> Grompe (i:4.0) (banco slot 5) | None | — | 259 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 15:11:04 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_SparringGloves -> Caitlyn (i:4.0) | None | — | 259 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-7 | 15:11:07 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_ChainVest -> Caitlyn (i:4.0) | None | — | 259 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 6-1 | 15:11:11 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 269 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 15:11:14 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_ChainVest -> Caitlyn (i:4.0) | None | — | 269 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 15:11:15 | BUY XP | None | — | 265 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 15:11:18 | BUY XP | None | — | 275 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 15:11:20 | MOVE Bench -> Board: Karma (i:2.0) <-> Rengar (i:6.0) | None | — | 275 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 15:11:22 | BUY XP | None | — | 271 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 15:11:23 | BUY XP | None | — | 267 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-3 | 15:11:27 | MOVE Bench -> Board: Rengar (i:6.0) <-> Ornn (i:2.0) | None | — | 281 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 6-3 | 15:11:28 | MOVE Bench -> Board: Ornn (i:2.0) <-> Karma (i:2.0) | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-3 | 15:11:30 | MOVE Bench -> Board: Tristana (i:6.0) <-> Rammus (i:6.0) | None | — | 281 | 5 | — | — | 0.0200 |  |
| Jogador 3 | 6-3 | 15:11:31 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vi (i:6.0) | None | — | 281 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-4 | 15:11:35 | MOVE Bench -> Board: Vi (i:6.0) <-> Tristana (i:6.0) | None | — | 294 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 6-4 | 15:11:37 | MOVE Bench -> Board: Tristana (i:6.0) <-> Rammus (i:6.0) | None | — | 294 | 5 | — | — | 0.0200 |  |
| Jogador 3 | 6-4 | 15:11:39 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vi (i:6.0) | None | — | 294 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-4 | 15:11:41 | MOVE Bench -> Board: Vi (i:6.0) <-> Ornn (i:2.0) | None | — | 294 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-5 | 15:11:44 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rammus (i:6.0) | None | — | 308 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-5 | 15:11:46 | MOVE Bench -> Board: Karma (i:2.0) <-> Vi (i:6.0) | None | — | 308 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-5 | 15:11:48 | BUY XP | None | — | 304 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-5 | 15:11:49 | MOVE Bench -> Board: Rammus (i:6.0) <-> Vazio | None | — | 304 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 6-6 | 15:11:52 | COMPROU: Draven (Custo 5 \| i:10.0) | None | — | 313 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-6 | 15:11:54 | PASSOU TURNO | None | — | 313 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-7 | 15:11:59 | BUY XP | None | — | 322 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-7 | 15:12:01 | BUY XP | None | — | 318 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-7 | 15:12:03 | BUY XP | None | — | 314 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-7 | 15:12:04 | BUY XP | None | — | 310 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-1 | 15:12:07 | BUY XP | None | — | 320 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-1 | 15:12:09 | EQUIP_FROM_INVENTORY: TFT_Item_Deathblade -> Grompe (i:4.0) (banco slot 5) | None | — | 320 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-1 | 15:12:10 | MOVE Bench -> Board: Vi (i:6.0) <-> Karma (i:2.0) | None | — | 320 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 7-1 | 15:12:12 | MOVE Bench -> Board: Karma (i:2.0) <-> Rengar (i:6.0) | None | — | 320 | 5 | — | — | 0.0000 |  |
| Jogador 4 | ? | 15:06:21 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-1 | 15:06:26 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 4 | 1-1 | 15:06:29 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 4 | 1-1 | 15:06:31 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 15:06:35 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-2 | 15:06:38 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 15:06:40 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 15:06:45 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 15:06:47 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 15:06:50 | PASSOU TURNO | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 15:06:54 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Rakan (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 15:06:56 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Rakan (i:2.0) | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-4 | 15:06:59 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 2-1 | 15:07:04 | MOVE Bench -> Board: Grompe (i:4.0) <-> Vazio | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 15:07:06 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 15:07:08 | PASSOU TURNO | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 15:07:13 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 19 | 1 | — | — | -0.0100 |  |
| Jogador 4 | 2-2 | 15:07:16 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 15:07:19 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 15:07:23 | MOVE Bench -> Board: Camille (i:2.0) <-> LeBlanc (i:4.0) | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 15:07:26 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 15:07:32 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 15:07:34 | MOVE Board -> Board: Rakan (i:2.0) <-> LeBlanc (i:4.0) | None | — | 34 | 2 | — | — | -0.0200 |  |
| Jogador 4 | 2-4 | 15:07:36 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 34 | 2 | — | — | 0.0100 |  |
| Jogador 4 | 2-5 | 15:07:41 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Rakan (i:2.0) | None | — | 44 | 3 | — | — | 0.0100 |  |
| Jogador 4 | 2-5 | 15:07:44 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 15:07:49 | MOVE Board -> Board: Grompe (i:4.0) <-> LeBlanc (i:4.0) | None | — | 55 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 15:07:51 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 55 | 4 | — | — | -0.0100 |  |
| Jogador 4 | 2-7 | 15:07:57 | MOVE Board -> Board: Grompe (i:4.0) <-> LeBlanc (i:4.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 15:07:59 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 66 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 3-1 | 15:08:05 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Grompe (i:4.0) | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 15:08:07 | MOVE Board -> Board: Grompe (i:4.0) <-> Vazio | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 15:08:10 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 76 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 3-2 | 15:08:15 | MOVE Board -> Board: Grompe (i:4.0) <-> LeBlanc (i:4.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 15:08:18 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 15:08:19 | PASSOU TURNO | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 15:08:25 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Grompe (i:4.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 15:08:28 | MOVE Board -> Board: Grompe (i:4.0) <-> Rakan (i:2.0) | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 15:08:30 | PASSOU TURNO | None | — | 99 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 15:08:36 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 15:08:38 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_BFSword -> Rakan (i:2.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 15:08:40 | MOVE Board -> Board: Camille (i:2.0) <-> LeBlanc (i:4.0) | None | — | 110 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 15:08:46 | BUY XP | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 15:08:48 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Rakan (i:2.0) | None | — | 118 | 5 | — | — | -0.0200 |  |
| Jogador 4 | 3-6 | 15:08:53 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Camille (i:2.0) | None | — | 128 | 5 | — | — | 0.0200 |  |
| Jogador 4 | 3-6 | 15:08:56 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 128 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 15:09:01 | MOVE Board -> Board: Camille (i:2.0) <-> LeBlanc (i:4.0) | None | — | 138 | 5 | — | — | -0.0200 |  |
| Jogador 4 | 3-7 | 15:09:04 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 138 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 15:09:06 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Camille (i:2.0) | None | — | 138 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-1 | 15:09:12 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 149 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-1 | 15:09:14 | MOVE Board -> Board: Camille (i:2.0) <-> LeBlanc (i:4.0) | None | — | 149 | 5 | — | — | -0.0300 |  |
| Jogador 4 | 4-2 | 15:09:20 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 160 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-2 | 15:09:22 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Camille (i:2.0) | None | — | 160 | 5 | — | — | 0.0200 |  |
| Jogador 4 | 4-3 | 15:09:28 | MOVE Board -> Board: Camille (i:2.0) <-> Grompe (i:4.0) | None | — | 171 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-3 | 15:09:31 | MOVE Board -> Board: Grompe (i:4.0) <-> Vazio | None | — | 171 | 5 | — | — | -0.0200 |  |
| Jogador 4 | 4-4 | 15:09:36 | MOVE Board -> Board: Rakan (i:2.0) <-> LeBlanc (i:4.0) | None | — | 181 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 15:09:39 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Grompe (i:4.0) | None | — | 181 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 15:09:44 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Rakan (i:2.0) | None | — | 191 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-5 | 15:09:46 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 191 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 15:09:48 | MOVE Board -> Board: Rakan (i:2.0) <-> LeBlanc (i:4.0) | None | — | 191 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 4-6 | 15:09:53 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio | None | — | 202 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-6 | 15:09:56 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Rakan (i:2.0) | None | — | 202 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 15:10:01 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 212 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 15:10:03 | MOVE Board -> Board: Rakan (i:2.0) <-> LeBlanc (i:4.0) | None | — | 212 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 4-7 | 15:10:06 | MOVE Board -> Board: LeBlanc (i:4.0) <-> Camille (i:2.0) | None | — | 212 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 15:10:10 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 224 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 5-1 | 15:10:13 | MOVE Board -> Board: Rakan (i:2.0) <-> Camille (i:2.0) | None | — | 224 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 15:10:15 | PASSOU TURNO | None | — | 224 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 15:10:19 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 15:10:21 | MOVE Board -> Board: Camille (i:2.0) <-> Rakan (i:2.0) | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 15:10:24 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 235 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 5-3 | 15:10:28 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 245 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 15:10:31 | MOVE Board -> Board: Rakan (i:2.0) <-> Camille (i:2.0) | None | — | 245 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 15:10:33 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 245 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 5-4 | 15:10:38 | MOVE Board -> Board: Camille (i:2.0) <-> Rakan (i:2.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 15:10:40 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 15:10:45 | MOVE Board -> Board: Rakan (i:2.0) <-> Camille (i:2.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 15:10:48 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 15:10:51 | MOVE Board -> Board: Camille (i:2.0) <-> Rakan (i:2.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 5 | ? | 15:06:21 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 1-1 | 15:06:26 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 15:06:29 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 5 | 1-1 | 15:06:31 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 15:06:35 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 15:06:38 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | -0.0100 |  |
| Jogador 5 | 1-2 | 15:06:40 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 15:06:45 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0200 |  |
| Jogador 5 | 1-3 | 15:06:47 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 15:06:50 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 15:06:54 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | -0.0200 |  |
| Jogador 5 | 1-4 | 15:06:56 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0200 |  |
| Jogador 5 | 1-4 | 15:06:59 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | -0.0200 |  |
| Jogador 5 | 2-1 | 15:07:04 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 18 | 1 | — | — | 0.0200 |  |
| Jogador 5 | 2-1 | 15:07:06 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 15:07:08 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 18 | 1 | — | — | -0.0200 |  |
| Jogador 5 | 2-2 | 15:07:13 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 15:07:16 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0100 |  |
| Jogador 5 | 2-2 | 15:07:19 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | -0.0100 |  |
| Jogador 5 | 2-3 | 15:07:23 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0100 |  |
| Jogador 5 | 2-3 | 15:07:26 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0200 |  |
| Jogador 5 | 2-4 | 15:07:32 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | -0.0200 |  |
| Jogador 5 | 2-4 | 15:07:34 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0200 |  |
| Jogador 5 | 2-4 | 15:07:36 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | -0.0200 |  |
| Jogador 5 | 2-5 | 15:07:41 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0200 |  |
| Jogador 5 | 2-5 | 15:07:44 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 15:07:49 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 61 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 2-6 | 15:07:51 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 61 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 2-7 | 15:07:57 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 71 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 15:07:59 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 71 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 15:08:05 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 82 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-1 | 15:08:07 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 82 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 3-1 | 15:08:10 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 15:08:15 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 15:08:18 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 15:08:19 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 93 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-3 | 15:08:25 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 104 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-3 | 15:08:28 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 104 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 3-3 | 15:08:30 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 15:08:36 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 115 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-4 | 15:08:38 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 15:08:40 | PASSOU TURNO | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 15:08:46 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-5 | 15:08:48 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-6 | 15:08:53 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 136 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-6 | 15:08:56 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 136 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 3-7 | 15:09:01 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 146 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-7 | 15:09:04 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 15:09:06 | PASSOU TURNO | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 15:09:12 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 157 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 15:09:14 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 157 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-2 | 15:09:20 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 168 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 15:09:22 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 168 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 15:09:28 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 15:09:31 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 178 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 4-4 | 15:09:36 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 188 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-4 | 15:09:39 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 188 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 15:09:44 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 15:09:46 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 199 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 4-5 | 15:09:48 | PASSOU TURNO | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-6 | 15:09:53 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 210 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 4-6 | 15:09:56 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 210 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-7 | 15:10:01 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 15:10:03 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 15:10:06 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 221 | 5 | — | — | -0.0200 |  |
| Jogador 6 | ? | 15:06:21 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-1 | 15:06:26 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 15:06:29 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 6 | 1-1 | 15:06:31 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 15:06:35 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-2 | 15:06:38 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 15:06:40 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | -0.0200 |  |
| Jogador 6 | 1-3 | 15:06:45 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-3 | 15:06:47 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 1-3 | 15:06:50 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-4 | 15:06:54 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 15:06:56 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 15:06:59 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 2-1 | 15:07:04 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 2-1 | 15:07:06 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0100 |  |
| Jogador 6 | 2-1 | 15:07:08 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 15:07:13 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 15:07:16 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 15:07:19 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 15:07:23 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 15:07:26 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 15:07:32 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | -0.0200 |  |
| Jogador 6 | 2-4 | 15:07:34 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0100 |  |
| Jogador 6 | 2-4 | 15:07:36 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0100 |  |
| Jogador 6 | 2-5 | 15:07:41 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | -0.0200 |  |
| Jogador 6 | 2-5 | 15:07:44 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0100 |  |
| Jogador 6 | 2-6 | 15:07:49 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 2-6 | 15:07:51 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 15:07:57 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 75 | 5 | — | — | -0.0300 |  |
| Jogador 6 | 2-7 | 15:07:59 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 75 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 3-1 | 15:08:05 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 15:08:07 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 86 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 3-1 | 15:08:10 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 86 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-2 | 15:08:15 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 15:08:18 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 15:08:19 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 15:08:25 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 107 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-3 | 15:08:28 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 107 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 3-3 | 15:08:30 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 107 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-4 | 15:08:36 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 118 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-4 | 15:08:38 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 15:08:40 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 118 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 15:08:46 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 129 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 15:08:48 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 129 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 15:08:53 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 15:08:56 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 3-7 | 15:09:01 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 151 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 3-7 | 15:09:04 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 151 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 3-7 | 15:09:06 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 151 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-1 | 15:09:12 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 163 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-1 | 15:09:14 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 163 | 5 | — | — | -0.0300 |  |
| Jogador 6 | 4-2 | 15:09:20 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 176 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 15:09:22 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 176 | 5 | — | — | 0.0300 |  |
| Jogador 6 | 4-3 | 15:09:28 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 187 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-3 | 15:09:31 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 187 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 15:09:36 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 197 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-4 | 15:09:39 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 15:09:44 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 207 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-5 | 15:09:46 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 207 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-5 | 15:09:48 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 15:09:53 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-6 | 15:09:56 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 4-7 | 15:10:01 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 229 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-7 | 15:10:03 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 229 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-7 | 15:10:06 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 229 | 5 | — | — | 0.0000 |  |
| Jogador 7 | ? | 15:06:21 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0200 |  |
| Jogador 7 | 1-1 | 15:06:26 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-1 | 15:06:29 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 7 | 1-1 | 15:06:31 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 15:06:35 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-2 | 15:06:38 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 15:06:40 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 15:06:45 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 15:06:47 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 15:06:50 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | -0.0200 |  |
| Jogador 7 | 1-4 | 15:06:54 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0200 |  |
| Jogador 7 | 1-4 | 15:06:56 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Akali (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 15:06:59 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_ChainVest -> Akali (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 15:07:04 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 15:07:06 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 14 | 1 | — | — | -0.0200 |  |
| Jogador 7 | 2-1 | 15:07:08 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 14 | 1 | — | — | 0.0200 |  |
| Jogador 7 | 2-2 | 15:07:13 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 15:07:16 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 20 | 1 | — | — | -0.0300 |  |
| Jogador 7 | 2-2 | 15:07:19 | BUY XP | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 15:07:23 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 23 | 1 | — | — | 0.0300 |  |
| Jogador 7 | 2-3 | 15:07:26 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 23 | 1 | — | — | -0.0200 |  |
| Jogador 7 | 2-4 | 15:07:32 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 30 | 2 | — | — | -0.0100 |  |
| Jogador 7 | 2-4 | 15:07:34 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 15:07:36 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 30 | 2 | — | — | 0.0100 |  |
| Jogador 7 | 2-5 | 15:07:41 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 38 | 3 | — | — | 0.0200 |  |
| Jogador 7 | 2-5 | 15:07:44 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 38 | 3 | — | — | -0.0300 |  |
| Jogador 7 | 2-6 | 15:07:49 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 15:07:51 | BUY XP | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 15:07:57 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Akali (i:2.0) | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 15:07:59 | BUY XP | None | — | 48 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 15:08:05 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 15:08:07 | MOVE Bench -> Board: Vi (i:6.0) <-> Vazio | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 15:08:10 | MOVE Board -> Board: Vi (i:6.0) <-> Vazio | None | — | 54 | 4 | — | — | 0.0100 |  |
| Jogador 7 | 3-2 | 15:08:15 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 15:08:18 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 60 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 15:08:19 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vazio | None | — | 60 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 15:08:25 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 69 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 15:08:28 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 15:08:30 | MOVE Bench -> Board: Diana (i:6.0) <-> Vazio | None | — | 66 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 3-4 | 15:08:36 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 74 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 15:08:38 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 15:08:40 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vazio | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 15:08:46 | MOVE Bench -> Board: Grompe (i:4.0) <-> Vazio | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 15:08:48 | MOVE Bench -> Board: Kayle (i:4.0) <-> Grompe (i:4.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 15:08:53 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 93 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 3-6 | 15:08:56 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 91 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 3-7 | 15:09:01 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_NeedlesslyLargeRod -> Kayle (i:4.0) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 15:09:04 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_GiantsBelt -> Kayle (i:4.0) | None | — | 102 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 15:09:06 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 100 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 15:09:12 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 111 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 15:09:14 | MOVE Bench -> Board: Grompe (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 111 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-2 | 15:09:20 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Kayle (i:4.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 15:09:22 | MOVE Bench -> Board: Kayle (i:4.0) <-> Grompe (i:4.0) | None | — | 125 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 4-3 | 15:09:28 | MOVE Bench -> Board: Rammus (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 15:09:31 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 139 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 15:09:36 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Rammus (i:6.0) | None | — | 152 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-4 | 15:09:39 | BUY XP | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 15:09:44 | BUY XP | None | — | 158 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 15:09:46 | BUY XP | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 15:09:48 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vazio | None | — | 154 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 15:09:53 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 163 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 4-6 | 15:09:56 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 160 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 4-7 | 15:10:01 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_ChainVest -> Rammus (i:6.0) | None | — | 173 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 4-7 | 15:10:03 | MOVE Bench -> Board: Grompe (i:4.0) <-> Kayle (i:4.0) | None | — | 173 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-7 | 15:10:06 | MOVE Bench -> Board: Kayle (i:4.0) <-> Sejuani (i:4.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 15:10:10 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Grompe (i:4.0) | None | — | 187 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 15:10:13 | MOVE Bench -> Board: Grompe (i:4.0) <-> Kayle (i:4.0) | None | — | 187 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 15:10:15 | MOVE Bench -> Board: Kayle (i:4.0) <-> Akali (i:2.0) | None | — | 187 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 15:10:19 | MOVE Bench -> Board: Sivir (i:8.0) <-> Fiddlesticks (i:6.0) | None | — | 201 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 15:10:21 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Kayle (i:4.0) | None | — | 201 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 15:10:24 | MOVE Bench -> Board: Kayle (i:4.0) <-> Sivir (i:8.0) | None | — | 201 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 15:10:28 | MOVE Bench -> Board: Sivir (i:8.0) <-> Fiddlesticks (i:6.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 15:10:31 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Kayle (i:4.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 15:10:33 | MOVE Bench -> Board: Kayle (i:4.0) <-> Grompe (i:4.0) | None | — | 214 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 15:10:38 | MOVE Bench -> Board: Grompe (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 227 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-4 | 15:10:40 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sivir (i:8.0) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 15:10:45 | MOVE Bench -> Board: Sivir (i:8.0) <-> Grompe (i:4.0) | None | — | 241 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 5-5 | 15:10:48 | MOVE Bench -> Board: Grompe (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 241 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-5 | 15:10:51 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sivir (i:8.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 15:10:55 | MOVE Bench -> Board: Sivir (i:8.0) <-> Kayle (i:4.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 15:10:57 | MOVE Bench -> Board: Kayle (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 15:10:59 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Grompe (i:4.0) | None | — | 255 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 5-7 | 15:11:02 | EQUIP_FROM_INVENTORY: TFT_Item_StatikkShiv -> Kog'Maw (i:6.0) (banco slot 2) | None | — | 268 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 15:11:04 | MOVE Bench -> Board: Grompe (i:4.0) <-> Kayle (i:4.0) | None | — | 268 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-7 | 15:11:07 | MOVE Bench -> Board: Kayle (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 268 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 15:11:11 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Grompe (i:4.0) | None | — | 282 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 6-1 | 15:11:14 | MOVE Bench -> Board: Grompe (i:4.0) <-> Sejuani (i:4.0) | None | — | 282 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-1 | 15:11:15 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 282 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 15:11:18 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Kayle (i:4.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 15:11:20 | MOVE Bench -> Board: Kayle (i:4.0) <-> Sejuani (i:4.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 15:11:22 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 15:11:23 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Kayle (i:4.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 15:11:27 | MOVE Bench -> Board: Kayle (i:4.0) <-> Sivir (i:8.0) | None | — | 305 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 15:11:28 | MOVE Bench -> Board: Sivir (i:8.0) <-> Fiddlesticks (i:6.0) | None | — | 305 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 15:11:30 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sejuani (i:4.0) | None | — | 305 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 15:11:31 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Sivir (i:8.0) | None | — | 305 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-4 | 15:11:35 | MOVE Bench -> Board: Sivir (i:8.0) <-> Fiddlesticks (i:6.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-4 | 15:11:37 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sejuani (i:4.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-4 | 15:11:39 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Kayle (i:4.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-4 | 15:11:41 | PASSOU TURNO | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 15:11:44 | MOVE Bench -> Board: Kayle (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 15:11:46 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sivir (i:8.0) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 15:11:48 | MOVE Bench -> Board: Sivir (i:8.0) <-> Kayle (i:4.0) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 15:11:49 | MOVE Bench -> Board: Kayle (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 15:11:52 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Sivir (i:8.0) | None | — | 337 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 15:11:54 | MOVE Bench -> Board: Sivir (i:8.0) <-> Fiddlesticks (i:6.0) | None | — | 337 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 15:11:56 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 337 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 15:11:59 | EQUIP_FROM_INVENTORY: TFT_Item_ArchangelsStaff -> Kog'Maw (i:6.0) (banco slot 2) | None | — | 348 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 15:12:01 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Kayle (i:4.0) | None | — | 348 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 15:12:03 | MOVE Bench -> Board: Kayle (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 348 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 15:12:04 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 348 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 15:12:07 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Kayle (i:4.0) | None | — | 359 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 15:12:09 | MOVE Bench -> Board: Kayle (i:4.0) <-> Sejuani (i:4.0) | None | — | 359 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 15:12:10 | MOVE Bench -> Board: Sejuani (i:4.0) <-> Fiddlesticks (i:6.0) | None | — | 359 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 15:12:12 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Fiddlesticks (i:6.0) | None | — | 359 | 5 | — | — | 0.0000 |  |
| Jogador 8 | ? | 15:06:21 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-1 | 15:06:26 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 15:06:29 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 8 | 1-1 | 15:06:31 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 15:06:35 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 15:06:38 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 1-2 | 15:06:40 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 15:06:45 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-3 | 15:06:47 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 15:06:50 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 15:06:54 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | -0.0200 |  |
| Jogador 8 | 1-4 | 15:06:56 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0200 |  |
| Jogador 8 | 1-4 | 15:06:59 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | -0.0200 |  |
| Jogador 8 | 2-1 | 15:07:04 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0200 |  |
| Jogador 8 | 2-1 | 15:07:06 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 15:07:08 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Rakan (i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 15:07:13 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Rakan (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 15:07:16 | BUY XP | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 15:07:19 | BUY XP | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 15:07:23 | BUY XP | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 15:07:26 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 15:07:32 | BUY XP | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 15:07:34 | BUY XP | None | — | 12 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 15:07:36 | BUY XP | None | — | 8 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 15:07:41 | BUY XP | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 15:07:44 | BUY XP | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 15:07:49 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 2-6 | 15:07:51 | MOVE Bench -> Board: Vi (i:6.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 15:07:57 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_RecurveBow -> Rakan (i:2.0) | None | — | 14 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 2-7 | 15:07:59 | COMPROU: Lillia (Custo 4 \| i:8.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 15:08:05 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 15:08:07 | MOVE Board -> Board: Lillia (i:8.0) <-> Vazio | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 15:08:10 | BUY XP | None | — | 10 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 15:08:15 | MOVE Board -> Board: Rakan (i:2.0) <-> Lillia (i:8.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 15:08:18 | MOVE Board -> Board: Lillia (i:8.0) <-> Vazio | None | — | 18 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 3-2 | 15:08:19 | PASSOU TURNO | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 15:08:25 | MOVE Board -> Board: Rakan (i:2.0) <-> Lillia (i:8.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 15:08:28 | MOVE Board -> Board: Lillia (i:8.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 15:08:30 | MOVE Board -> Board: Lillia (i:8.0) <-> Rakan (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 15:08:36 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 31 | 2 | — | — | -0.0100 |  |
| Jogador 8 | 3-4 | 15:08:38 | MOVE Board -> Board: Rakan (i:2.0) <-> Lillia (i:8.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 15:08:40 | PASSOU TURNO | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 15:08:46 | MOVE Board -> Board: Lillia (i:8.0) <-> Vazio | None | — | 40 | 3 | — | — | 0.0100 |  |
| Jogador 8 | 3-5 | 15:08:48 | MOVE Board -> Board: Lillia (i:8.0) <-> Rakan (i:2.0) | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 15:08:53 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 15:08:56 | MOVE Board -> Board: Vi (i:6.0) <-> Lillia (i:8.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 15:09:01 | MOVE Board -> Board: Lillia (i:8.0) <-> Vazio | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 15:09:04 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_BFSword -> Lillia (i:8.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 15:09:06 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NeedlesslyLargeRod -> Lillia (i:8.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 15:09:12 | BUY XP | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 15:09:14 | BUY XP | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 15:09:20 | MOVE Board -> Board: Vi (i:6.0) <-> Lillia (i:8.0) | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 15:09:22 | MOVE Board -> Board: Vi (i:6.0) <-> Vazio | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 15:09:28 | MOVE Board -> Board: Vi (i:6.0) <-> Lillia (i:8.0) | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 15:09:31 | MOVE Board -> Board: Lillia (i:8.0) <-> Vazio | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 15:09:36 | MOVE Board -> Board: Lillia (i:8.0) <-> Vi (i:6.0) | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 15:09:39 | MOVE Board -> Board: Vi (i:6.0) <-> Vazio | None | — | 98 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 4-5 | 15:09:44 | MOVE Board -> Board: Vi (i:6.0) <-> Lillia (i:8.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 15:09:46 | MOVE Board -> Board: Lillia (i:8.0) <-> Vazio | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 15:09:48 | PASSOU TURNO | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 15:09:53 | MOVE Board -> Board: Lillia (i:8.0) <-> Vi (i:6.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 15:09:56 | MOVE Board -> Board: Vi (i:6.0) <-> Rakan (i:2.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 15:10:01 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 132 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 4-7 | 15:10:03 | MOVE Board -> Board: Lillia (i:8.0) <-> Rakan (i:2.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 15:10:06 | PASSOU TURNO | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 15:10:10 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Lillia (i:8.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 15:10:13 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Vi (i:6.0) | None | — | 142 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 5-1 | 15:10:15 | BUY XP | None | — | 138 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 15:10:19 | MOVE Board -> Board: Vi (i:6.0) <-> Lillia (i:8.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 15:10:21 | MOVE Board -> Board: Vi (i:6.0) <-> Rakan (i:2.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 15:10:24 | PASSOU TURNO | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 15:10:28 | MOVE Board -> Board: Lillia (i:8.0) <-> Vazio | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 15:10:31 | MOVE Board -> Board: Lillia (i:8.0) <-> Vi (i:6.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 15:10:33 | MOVE Board -> Board: Vi (i:6.0) <-> Rakan (i:2.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-4 | 15:10:38 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 170 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 5-4 | 15:10:40 | MOVE Board -> Board: Rakan (i:2.0) <-> Lillia (i:8.0) | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 15:10:45 | MOVE Board -> Board: Lillia (i:8.0) <-> Vi (i:6.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 15:10:48 | MOVE Board -> Board: Vi (i:6.0) <-> Vazio | None | — | 182 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 5-5 | 15:10:51 | MOVE Board -> Board: Vi (i:6.0) <-> Rakan (i:2.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-6 | 15:10:55 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 192 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 5-6 | 15:10:57 | MOVE Board -> Board: Rakan (i:2.0) <-> Lillia (i:8.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-6 | 15:10:59 | PASSOU TURNO | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-7 | 15:11:02 | EQUIP_FROM_INVENTORY: DA_18_EmblemHunter -> Vi (i:6.0) (tabuleiro slot 23) | None | — | 202 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 5-7 | 15:11:04 | MOVE Board -> Board: Lillia (i:8.0) <-> Vi (i:6.0) | None | — | 202 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-7 | 15:11:07 | MOVE Board -> Board: Vi (i:6.0) <-> Vazio | None | — | 202 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 6-1 | 15:11:11 | MOVE Board -> Board: Vi (i:6.0) <-> Lillia (i:8.0) | None | — | 213 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-1 | 15:11:14 | MOVE Board -> Board: Lillia (i:8.0) <-> Rakan (i:2.0) | None | — | 213 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-1 | 15:11:15 | PASSOU TURNO | None | — | 213 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings de posição |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 30 | 30 | 150 | 30 | 21 | 76 | 0 | 36 |
| Jogador 2 | 23 | 23 | 115 | 23 | 19 | 57 | 0 | 38 |
| Jogador 3 | 41 | 41 | 205 | 41 | 33 | 112 | 0 | 32 |
| Jogador 4 | 31 | 31 | 155 | 31 | 21 | 79 | 0 | 26 |
| Jogador 5 | 26 | 26 | 130 | 26 | 22 | 65 | 0 | 27 |
| Jogador 6 | 26 | 26 | 130 | 26 | 22 | 65 | 0 | 40 |
| Jogador 7 | 41 | 41 | 205 | 41 | 33 | 115 | 0 | 41 |
| Jogador 8 | 34 | 34 | 170 | 34 | 20 | 88 | 0 | 27 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 76 | 76 | 76 | 0 | 73 | 0 | 76 | 76 | 76 | 1/0 |
| Jogador 2 | 57 | 57 | 57 | 0 | 57 | 0 | 57 | 57 | 57 | 0/0 |
| Jogador 3 | 112 | 112 | 112 | 0 | 103 | 0 | 112 | 112 | 112 | 16/0 |
| Jogador 4 | 79 | 79 | 79 | 0 | 76 | 0 | 79 | 79 | 79 | 3/0 |
| Jogador 5 | 65 | 65 | 65 | 0 | 65 | 0 | 65 | 65 | 65 | 0/0 |
| Jogador 6 | 65 | 65 | 65 | 0 | 65 | 0 | 65 | 65 | 65 | 0/0 |
| Jogador 7 | 115 | 115 | 115 | 0 | 107 | 0 | 115 | 115 | 115 | 13/0 |
| Jogador 8 | 88 | 88 | 88 | 0 | 80 | 0 | 88 | 88 | 88 | 2/0 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.004188814666122198 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.001483524451032281 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.001245761988684535 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -9.596646850695834e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.014754509553313255 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 9 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.016021842136979103 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 12 | BUY_XP | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 13 | BUY | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +f712c9f5-96de-4ff5-93b8-5cad16b3cb05 / -— |
| Jogador 1 | 2-1 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0038144756108522415 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 16 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.017488129436969757 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 17 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01645898073911667 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 19 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 12 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0006878380663692951 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 20 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 12 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.00134855427313596 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 21 | BUY_XP | UNKNOWN | 100.0 | 4 | 12 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 23 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 15 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0011097476817667484 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 24 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 15 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.027450142428278923 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 25 | PASS | UNKNOWN | 100.0 | 5 | 15 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 27 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 23 | 2 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.01088167168200016 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 28 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 23 | 2 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.01912270300090313 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 30 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 31 | 3 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.005164694041013718 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 31 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 31 | 3 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.008988885208964348 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 32 | PASS | UNKNOWN | 100.0 | 5 | 31 | 3 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 34 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 41 | 4 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006673221942037344 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 35 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 41 | 4 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.020002366974949837 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 37 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 50 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0009623075020499527 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 38 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 50 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02695910446345806 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 40 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 60 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.001615371205843985 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 41 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 60 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.011467291042208672 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 43 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 71 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.009012009017169476 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 44 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 5 | 71 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.00045310863060876727 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 45 | BUY_XP | UNKNOWN | 94.0 | 5 | 71 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 47 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 77 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009901481680572033 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 48 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 77 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.011430153623223305 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 49 | PASS | UNKNOWN | 83.0 | 6 | 77 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 51 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 88 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.02284334786236286 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 52 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 88 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006094310898333788 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 53 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 88 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0003076914290431887 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 55 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 98 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.00260738143697381 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 56 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 98 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.015617758966982365 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 57 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 98 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0025042870547622442 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 59 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 108 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.028554951772093773 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 60 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 108 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.01313520036637783 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 62 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 119 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.017145833000540733 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 63 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 119 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.005826909560710192 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 65 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 129 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.009015336632728577 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 66 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 129 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.01180252805352211 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 67 | PASS | UNKNOWN | 75.0 | 6 | 129 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 69 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 141 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.022363102063536644 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 70 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 141 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007101503200829029 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 72 | MOVE_BOARD | UNKNOWN | 65.0 | 6 | 151 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.014996386133134365 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 73 | MOVE_BOARD | UNKNOWN | 65.0 | 6 | 151 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.016536783427000046 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 75 | MOVE_BOARD | UNKNOWN | 54.0 | 6 | 162 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.011930976063013077 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 76 | MOVE_BOARD | UNKNOWN | 54.0 | 6 | 162 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007313552312552929 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 78 | MOVE_BOARD | UNKNOWN | 54.0 | 6 | 173 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.006306744180619717 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 79 | MOVE_BOARD | UNKNOWN | 54.0 | 6 | 173 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.011832216754555702 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 81 | MOVE_BOARD | UNKNOWN | 54.0 | 6 | 184 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02223723940551281 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 82 | MOVE_BOARD | UNKNOWN | 54.0 | 6 | 184 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.002332872711122036 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 83 | MOVE_BOARD | UNKNOWN | 54.0 | 6 | 184 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.011795436963438988 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 85 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 194 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.015627263113856316 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 86 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 194 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0189377274364233 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 88 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 204 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.028791319578886032 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 89 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 204 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.008595496416091919 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 90 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 204 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0018890461651608348 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 92 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 214 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.00886499509215355 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 93 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 214 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.018514489755034447 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 94 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 214 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02419671043753624 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 96 | MOVE_BOARD | UNKNOWN | 23.0 | 6 | 225 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.01220433134585619 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 97 | MOVE_BOARD | UNKNOWN | 23.0 | 6 | 225 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.009366846643388271 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 98 | PASS | UNKNOWN | 23.0 | 6 | 225 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 100 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 236 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.012260807678103447 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 101 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 236 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02320883981883526 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 102 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 236 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009978018933907151 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 104 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 247 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.023078568279743195 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 105 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 247 | 5 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01604931242763996 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.0012451701331883669 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.014976277947425842 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.024574046954512596 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.014580348506569862 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.003375543048605323 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.015834210440516472 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.009847299195826054 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006916275713592768 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006916275713592768 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.004350464791059494 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 15 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.001713540288619697 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 16 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007384725380688906 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 17 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.012232295237481594 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 19 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0075556994415819645 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 20 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009607239626348019 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 21 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004242593422532082 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 23 | MOVE_BOARD | UNKNOWN | 93.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0049019865691661835 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 24 | MOVE_BOARD | UNKNOWN | 93.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.001968707423657179 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 25 | MOVE_BOARD | UNKNOWN | 93.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 27 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.015830088406801224 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 28 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.006075350102037191 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 30 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.020265115424990654 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 31 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.001439244719222188 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 32 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.020980296656489372 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 34 | MOVE_BOARD | UNKNOWN | 86.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.027266334742307663 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 35 | MOVE_BOARD | UNKNOWN | 86.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.004438366275280714 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 37 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002669207053259015 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 38 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.02561880648136139 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 40 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01585543341934681 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 41 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.003675332060083747 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 43 | MOVE_BOARD | UNKNOWN | 72.0 | 5 | 88 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.014079464599490166 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 44 | MOVE_BOARD | UNKNOWN | 72.0 | 5 | 88 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007528824731707573 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 45 | MOVE_BOARD | UNKNOWN | 72.0 | 5 | 88 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 47 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 101 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.010716171935200691 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 48 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 101 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.021102149039506912 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 49 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 101 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.007697751745581627 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 51 | MOVE_BOARD | UNKNOWN | 53.0 | 5 | 114 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0017864416586235166 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 52 | MOVE_BOARD | UNKNOWN | 53.0 | 5 | 114 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.006879738532006741 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 53 | MOVE_BOARD | UNKNOWN | 53.0 | 5 | 114 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007875914685428143 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 55 | MOVE_BOARD | UNKNOWN | 53.0 | 5 | 127 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0010016030864790082 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 56 | MOVE_BOARD | UNKNOWN | 53.0 | 5 | 127 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.009511626325547695 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 57 | MOVE_BOARD | UNKNOWN | 53.0 | 5 | 127 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.005110225640237331 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 59 | MOVE_BOARD | UNKNOWN | 44.0 | 5 | 140 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0030609769746661186 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 60 | MOVE_BOARD | UNKNOWN | 44.0 | 5 | 140 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 62 | MOVE_BOARD | UNKNOWN | 32.0 | 5 | 153 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0015612138668075204 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 63 | MOVE_BOARD | UNKNOWN | 32.0 | 5 | 153 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021102149039506912 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 65 | MOVE_BOARD | UNKNOWN | 32.0 | 5 | 166 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.027274103835225105 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 66 | MOVE_BOARD | UNKNOWN | 32.0 | 5 | 166 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.02106175385415554 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 67 | MOVE_BOARD | UNKNOWN | 32.0 | 5 | 166 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.014042685739696026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 69 | MOVE_BOARD | UNKNOWN | 19.0 | 6 | 179 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.005318420473486185 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 70 | MOVE_BOARD | UNKNOWN | 19.0 | 6 | 179 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.027690263465046883 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 72 | MOVE_BOARD | UNKNOWN | 11.0 | 6 | 192 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 73 | MOVE_BOARD | UNKNOWN | 11.0 | 6 | 192 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.016491025686264038 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 75 | MOVE_BOARD | UNKNOWN | 3.0 | 6 | 205 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0038252021186053753 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 76 | MOVE_BOARD | UNKNOWN | 3.0 | 6 | 205 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0068902201019227505 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 78 | MOVE_BOARD | UNKNOWN | 3.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 79 | MOVE_BOARD | UNKNOWN | 3.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.007834888994693756 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.007674001157283783 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.019875317811965942 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.005503854248672724 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +405de1b8-45c1-4b7f-b044-f12b819507c3 / -— |
| Jogador 3 | 1-3 | 8 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +fd9018f2-7b88-4993-97ec-9bca7448b017 / -— |
| Jogador 3 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0010772329987958074 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005893409717828035 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 12 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +ab6084b0-65df-4a70-8591-687b320d98b6 / -— |
| Jogador 3 | 1-4 | 13 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +1ae45649-74e3-49be-bdb6-0d9f38e396ab / -— |
| Jogador 3 | 2-1 | 15 | PASS | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 17 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001997069688513875 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 19 | BUY | UNKNOWN | 100.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.009999999776482582 | 0.0 | 0.0 | +8a68772c-3f02-4f2e-882b-4fa69fbb6750 / -— |
| Jogador 3 | 2-2 | 20 | BUY | UNKNOWN | 100.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +1ced81e2-6b0b-4414-85f0-a630c56c0fe0 / -— |
| Jogador 3 | 2-2 | 21 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +e5a28bd6-35ef-4cb0-801c-68c64d65b8eb / -— |
| Jogador 3 | 2-3 | 23 | BUY | UNKNOWN | 100.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.013215127401053905 | 0.0 | 0.0 | +29f10cb7-6575-47ca-b583-057992a08253 / -— |
| Jogador 3 | 2-3 | 24 | BUY | UNKNOWN | 100.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +475e5206-4f54-4bbb-9db9-99d1895f0887 / -— |
| Jogador 3 | 2-3 | 25 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +41db1132-4e1c-48eb-8a9b-1b2c74cb22ce / -— |
| Jogador 3 | 2-4 | 27 | BUY | UNKNOWN | 100.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.013215127401053905 | 0.0 | 0.0 | +4c8a9a18-68d8-4672-a96d-bb09816257dc / -— |
| Jogador 3 | 2-4 | 28 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 12.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0004177027440164238 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 30 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 12.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -5.3494470193982124e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 31 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 12.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002856676874216646 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 32 | PASS | UNKNOWN | 100.0 | 4 | 13 | 1 | 10.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 34 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 21 | 2 | 10.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.003621039679273963 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 35 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 21 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002273981226608157 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 38 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 5 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0024416993837803602 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 40 | BUY | UNKNOWN | 100.0 | 5 | 41 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.013215127401053905 | 0.0 | 0.0 | +c3f8419e-a450-4247-bb65-8de8dba1c8ee / -— |
| Jogador 3 | 3-1 | 41 | PASS | UNKNOWN | 100.0 | 5 | 38 | 3 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 43 | BUY_XP | UNKNOWN | 100.0 | 5 | 50 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007097078021615744 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 44 | BUY_XP | UNKNOWN | 100.0 | 5 | 46 | 4 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002902921987697482 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 45 | BUY_XP | UNKNOWN | 100.0 | 5 | 42 | 4 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007097078021615744 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 47 | PASS | UNKNOWN | 100.0 | 6 | 50 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 49 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 50 | 5 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001434516510926187 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 51 | BUY | UNKNOWN | 100.0 | 6 | 64 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +f5c14a50-b095-4a36-995f-2a8514e46f1c / -— |
| Jogador 3 | 3-4 | 52 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 6 | 61 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.005653110332787037 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 53 | BUY_XP | UNKNOWN | 100.0 | 6 | 61 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0016269084298983216 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 55 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 70 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 56 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 70 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 1.5387447547254851e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 57 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 70 | 5 | 20.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0048635476268827915 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 59 | MOVE_BENCH | UNKNOWN | 90.0 | 6 | 80 | 5 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -1.5387447547254851e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 60 | MOVE_BENCH | UNKNOWN | 90.0 | 6 | 80 | 5 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0004920989158563316 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 62 | BUY_XP | UNKNOWN | 90.0 | 6 | 91 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0016914423322305083 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 63 | BUY_XP | UNKNOWN | 90.0 | 6 | 87 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0016914423322305083 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 65 | BUY_XP | UNKNOWN | 90.0 | 6 | 93 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017598578706383705 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 66 | BUY_XP | UNKNOWN | 90.0 | 6 | 89 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017598578706383705 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 67 | BUY_XP | UNKNOWN | 90.0 | 6 | 85 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017598578706383705 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 69 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 7 | 93 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0018443348817527294 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 70 | BUY_XP | UNKNOWN | 90.0 | 7 | 93 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 72 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 101 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0005083792493678629 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 73 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 101 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0029754291754215956 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 75 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 113 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001999920466914773 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 76 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 113 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 78 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 124 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0004985129926353693 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 79 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 124 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -6.474916744991788e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 81 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 137 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0024990017991513014 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 82 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 137 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0019778853747993708 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 83 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 137 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 85 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 151 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 4.3073569599982875e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 86 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 151 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005977613851428032 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 88 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 164 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005355930887162685 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 89 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 164 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -2.2525621545810282e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 90 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 164 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 2.2525621545810282e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 92 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 178 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 93 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 178 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019997749477624893 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 94 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 178 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0013557057827711105 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 96 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 192 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0005964506417512894 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 97 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 192 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019997749477624893 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 98 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 192 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004596675746142864 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-4 | 100 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 206 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -1.6467525654206838e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-4 | 101 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 206 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.002596511272713542 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-4 | 102 | PASS | UNKNOWN | 90.0 | 7 | 206 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 104 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 219 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002000225242227316 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 105 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 219 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0025962861254811287 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 107 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 232 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018662936054170132 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 108 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 232 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006000447552651167 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 109 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 232 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010132812894880772 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 111 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 246 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 4.4762728634850646e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 112 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 246 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0059995525516569614 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 113 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 246 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 115 | EQUIP_FROM_INVENTORY | UNKNOWN | 90.0 | 7 | 259 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.0020869423169642687 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 116 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 7 | 259 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.007399833761155605 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 117 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 7 | 259 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0066195325925946236 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-2 | 119 | BUY | UNKNOWN | 90.0 | 7 | 272 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +c5520bc4-3123-40f3-b275-83fa8cb06309 / -— |
| Jogador 3 | 6-2 | 120 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 7 | 269 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.004924900829792023 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-2 | 121 | BUY_XP | UNKNOWN | 90.0 | 7 | 269 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011761521454900503 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 123 | BUY_XP | UNKNOWN | 90.0 | 7 | 279 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011761521454900503 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 124 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 275 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004020872060209513 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 125 | BUY_XP | UNKNOWN | 90.0 | 7 | 275 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011761521454900503 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 126 | BUY_XP | UNKNOWN | 90.0 | 7 | 271 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011761521454900503 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-4 | 128 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 281 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006521935574710369 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-4 | 129 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 281 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004541854374110699 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-4 | 130 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 281 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.018541917204856873 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-4 | 131 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 281 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 133 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 294 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.012541917152702808 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 134 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 294 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01837768219411373 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 135 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 294 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 136 | MOVE_BENCH | UNKNOWN | 90.0 | 7 | 294 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0005526195745915174 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-6 | 138 | MOVE_BENCH | UNKNOWN | 90.0 | 8 | 308 | 5 | 34.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011966368183493614 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-6 | 139 | MOVE_BENCH | UNKNOWN | 90.0 | 8 | 308 | 5 | 30.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0026370908599346876 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-6 | 140 | BUY_XP | UNKNOWN | 90.0 | 8 | 308 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-6 | 141 | MOVE_BENCH | UNKNOWN | 90.0 | 8 | 304 | 5 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005718011409044266 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 143 | BUY | UNKNOWN | 90.0 | 8 | 318 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +8c4772c9-83f1-4021-b83f-a9ff1773bea0 / -— |
| Jogador 3 | 6-7 | 144 | PASS | UNKNOWN | 90.0 | 8 | 313 | 5 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-1 | 147 | BUY_XP | UNKNOWN | 90.0 | 8 | 326 | 5 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.001004377263598144 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-1 | 148 | BUY_XP | UNKNOWN | 90.0 | 8 | 322 | 5 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.001004377263598144 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-1 | 149 | BUY_XP | UNKNOWN | 90.0 | 8 | 318 | 5 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.001004377263598144 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-1 | 150 | BUY_XP | UNKNOWN | 90.0 | 8 | 314 | 5 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.001004377263598144 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-2 | 152 | BUY_XP | UNKNOWN | 90.0 | 8 | 324 | 5 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.001004377263598144 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-2 | 153 | EQUIP_FROM_INVENTORY | UNKNOWN | 90.0 | 8 | 320 | 5 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.0012458466226235032 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-2 | 154 | MOVE_BENCH | UNKNOWN | 90.0 | 8 | 320 | 5 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009091359097510576 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-2 | 155 | MOVE_BENCH | UNKNOWN | 90.0 | 8 | 320 | 5 | 36.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009900471195578575 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.012106158770620823 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.015539771877229214 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0034358473494648933 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.014754509553313255 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 9.596646850695834e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.001202064799144864 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.002636241028085351 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 13 | PASS | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 15 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0026395628228783607 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 16 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.00613505719229579 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 17 | BUY | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +c05579e6-aa73-434f-8a91-c58d68a81ced / -— |
| Jogador 4 | 2-2 | 19 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 14 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0035727915819734335 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 20 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 14 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0020543185528367758 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 21 | PASS | UNKNOWN | 96.0 | 4 | 14 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 23 | BUY | UNKNOWN | 96.0 | 4 | 21 | 2 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +9db562a0-c8a9-4291-8623-b7b6afbf2606 / -— |
| Jogador 4 | 2-3 | 24 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 19 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0034771976061165333 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 25 | BUY | UNKNOWN | 96.0 | 4 | 19 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +095246b2-70a1-44ff-9f62-3752ad86693a / -— |
| Jogador 4 | 2-4 | 27 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 26 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0006785271689295769 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 28 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0041548460721969604 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 30 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 34 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0014196473639458418 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 31 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 34 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.01861058548092842 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 32 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 34 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006982892751693726 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 34 | MOVE_BOARD | UNKNOWN | 96.0 | 5 | 44 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.014880058355629444 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 35 | MOVE_BOARD | UNKNOWN | 96.0 | 5 | 44 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.002373479539528489 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 37 | MOVE_BOARD | UNKNOWN | 96.0 | 5 | 55 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 38 | MOVE_BOARD | UNKNOWN | 96.0 | 5 | 55 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009023302234709263 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 40 | MOVE_BOARD | UNKNOWN | 96.0 | 5 | 66 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 41 | MOVE_BOARD | UNKNOWN | 96.0 | 5 | 66 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0059504639357328415 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 43 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 76 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 44 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 76 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0009745071292854846 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 45 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 76 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.014342643320560455 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 47 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 87 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 48 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 87 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0018700540531426668 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 49 | PASS | UNKNOWN | 87.0 | 5 | 87 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 51 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 99 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 52 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 99 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.004642618354409933 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 53 | PASS | UNKNOWN | 87.0 | 5 | 99 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 55 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 110 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0026907692663371563 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 56 | CRAFT_AND_EQUIP | UNKNOWN | 87.0 | 5 | 110 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.004081384278833866 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 57 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 110 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0003406124305911362 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 59 | BUY_XP | UNKNOWN | 87.0 | 5 | 122 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 60 | MOVE_BOARD | UNKNOWN | 87.0 | 5 | 118 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.01890568807721138 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 62 | MOVE_BOARD | UNKNOWN | 79.0 | 6 | 128 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.019359059631824493 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 63 | MOVE_BOARD | UNKNOWN | 79.0 | 6 | 128 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0020820966456085443 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 65 | MOVE_BOARD | UNKNOWN | 79.0 | 6 | 138 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.015506749041378498 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 66 | MOVE_BOARD | UNKNOWN | 79.0 | 6 | 138 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.003665497526526451 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 67 | MOVE_BOARD | UNKNOWN | 79.0 | 6 | 138 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.005957544315606356 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 69 | MOVE_BOARD | UNKNOWN | 66.0 | 6 | 149 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.010316694155335426 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 70 | MOVE_BOARD | UNKNOWN | 66.0 | 6 | 149 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0251544788479805 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 72 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 160 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.005675867199897766 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 73 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 160 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.018565554171800613 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 75 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 171 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.011973470449447632 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 76 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 171 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.017644884064793587 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 78 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 181 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.00024889406631700695 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 79 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 181 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 81 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 191 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.011470815166831017 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 82 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 191 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0034698827657848597 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 83 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 191 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.006570789031684399 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 85 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 202 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0063810269348323345 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 86 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 202 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.00011612514936132357 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 88 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 212 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004581639543175697 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 89 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 212 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.012844509445130825 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 90 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 212 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.00038155660149641335 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 92 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 224 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.006763202138245106 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 93 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 224 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0007649903418496251 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 94 | PASS | UNKNOWN | 41.0 | 6 | 224 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 96 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 235 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0030646093655377626 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 97 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 235 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0008178312564268708 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 98 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 235 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.00608406076207757 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 100 | MOVE_BOARD | UNKNOWN | 24.0 | 6 | 245 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0028392085805535316 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 101 | MOVE_BOARD | UNKNOWN | 24.0 | 6 | 245 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0007186630391515791 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 102 | MOVE_BOARD | UNKNOWN | 24.0 | 6 | 245 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007336191833019257 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 104 | MOVE_BOARD | UNKNOWN | 24.0 | 6 | 255 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.00010062120418297127 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 105 | MOVE_BOARD | UNKNOWN | 24.0 | 6 | 255 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0005028016166761518 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 107 | MOVE_BOARD | UNKNOWN | 11.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.00021516373089980334 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 108 | MOVE_BOARD | UNKNOWN | 11.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0036222112830728292 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 109 | MOVE_BOARD | UNKNOWN | 11.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0014095182996243238 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.009552636183798313 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.001483524451032281 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.001245761988684535 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -9.596646850695834e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.014754509553313255 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 9 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.016021842136979103 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.002636241028085351 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 15 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.015525887720286846 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 16 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.016887400299310684 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 17 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021880092099308968 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 19 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.019166642799973488 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 20 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004189048893749714 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 21 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.01820407621562481 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 23 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.003621554933488369 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 24 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.006645111367106438 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 25 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.005090175662189722 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 27 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.005090175662189722 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 28 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01643253117799759 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 30 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.022828364744782448 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 31 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.020480334758758545 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 32 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021975504234433174 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 34 | MOVE_BOARD | UNKNOWN | 91.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02073366567492485 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 35 | MOVE_BOARD | UNKNOWN | 91.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0016318712150678039 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 37 | MOVE_BOARD | UNKNOWN | 88.0 | 5 | 61 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.016138223931193352 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 38 | MOVE_BOARD | UNKNOWN | 88.0 | 5 | 61 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01772342063486576 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 40 | MOVE_BOARD | UNKNOWN | 88.0 | 5 | 71 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.001252004294656217 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 41 | MOVE_BOARD | UNKNOWN | 88.0 | 5 | 71 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.00010449681576574221 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 43 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 82 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.016146104782819748 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 44 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 82 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01741819642484188 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 45 | MOVE_BOARD | UNKNOWN | 79.0 | 5 | 82 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.002870450261980295 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 47 | MOVE_BOARD | UNKNOWN | 69.0 | 5 | 93 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 48 | MOVE_BOARD | UNKNOWN | 69.0 | 5 | 93 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0014576606918126345 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 49 | MOVE_BOARD | UNKNOWN | 69.0 | 5 | 93 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.01759139820933342 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 51 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 104 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.005404433701187372 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 52 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 104 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01996084675192833 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 53 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 104 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.00436708377674222 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 55 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 115 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.018960395827889442 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 56 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 115 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0037755202502012253 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 57 | PASS | UNKNOWN | 57.0 | 5 | 115 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 59 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.006926995236426592 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 60 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.005306380335241556 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 62 | MOVE_BOARD | UNKNOWN | 49.0 | 5 | 136 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.005306380335241556 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 63 | MOVE_BOARD | UNKNOWN | 49.0 | 5 | 136 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01711832359433174 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 65 | MOVE_BOARD | UNKNOWN | 49.0 | 5 | 146 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.02469431795179844 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 66 | MOVE_BOARD | UNKNOWN | 49.0 | 5 | 146 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0016988534480333328 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 67 | PASS | UNKNOWN | 49.0 | 5 | 146 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 69 | MOVE_BOARD | UNKNOWN | 39.0 | 6 | 157 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.003390850964933634 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 70 | MOVE_BOARD | UNKNOWN | 39.0 | 6 | 157 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02055205963551998 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 72 | MOVE_BOARD | UNKNOWN | 39.0 | 6 | 168 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.001411842880770564 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 73 | MOVE_BOARD | UNKNOWN | 39.0 | 6 | 168 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.001303100842051208 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 75 | MOVE_BOARD | UNKNOWN | 25.0 | 6 | 178 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0014710617251694202 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 76 | MOVE_BOARD | UNKNOWN | 25.0 | 6 | 178 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.018113793805241585 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 78 | MOVE_BOARD | UNKNOWN | 25.0 | 6 | 188 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.016792912036180496 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 79 | MOVE_BOARD | UNKNOWN | 25.0 | 6 | 188 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0016258832765743136 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 81 | MOVE_BOARD | UNKNOWN | 12.0 | 6 | 199 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 82 | MOVE_BOARD | UNKNOWN | 12.0 | 6 | 199 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.016823142766952515 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 83 | PASS | UNKNOWN | 12.0 | 6 | 199 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 85 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 210 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.005624566227197647 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 86 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 210 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02367457002401352 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 88 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 221 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0031935516744852066 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 89 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 221 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004723070189356804 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 90 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 221 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.020466221496462822 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.010115304961800575 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0016958995256572962 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.024574046954512596 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 5 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.014580348506569862 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.003375543048605323 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.015834210440516472 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.009847299195826054 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006916275713592768 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006916275713592768 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 15 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004543558228760958 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 16 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.001713540288619697 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 17 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007384725380688906 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 19 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.012232295237481594 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 20 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0075556994415819645 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 21 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009607239626348019 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 23 | MOVE_BOARD | UNKNOWN | 90.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004242593422532082 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 24 | MOVE_BOARD | UNKNOWN | 90.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0029361124616116285 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 25 | MOVE_BOARD | UNKNOWN | 90.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.001968707423657179 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 27 | MOVE_BOARD | UNKNOWN | 87.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0034651863388717175 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 28 | MOVE_BOARD | UNKNOWN | 87.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0014975005760788918 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 30 | MOVE_BOARD | UNKNOWN | 87.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021696772426366806 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 31 | MOVE_BOARD | UNKNOWN | 87.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.006075350102037191 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 32 | MOVE_BOARD | UNKNOWN | 87.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.012954184785485268 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 34 | MOVE_BOARD | UNKNOWN | 83.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.020980296656489372 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 35 | MOVE_BOARD | UNKNOWN | 83.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.010404220782220364 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 37 | MOVE_BOARD | UNKNOWN | 80.0 | 5 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01563122496008873 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 38 | MOVE_BOARD | UNKNOWN | 80.0 | 5 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0017712573753669858 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 40 | MOVE_BOARD | UNKNOWN | 80.0 | 5 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.028364598751068115 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 41 | MOVE_BOARD | UNKNOWN | 80.0 | 5 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01585543341934681 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 43 | MOVE_BOARD | UNKNOWN | 80.0 | 5 | 86 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.003675332060083747 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 44 | MOVE_BOARD | UNKNOWN | 80.0 | 5 | 86 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.017214855179190636 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 45 | MOVE_BOARD | UNKNOWN | 80.0 | 5 | 86 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.010716171935200691 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 47 | MOVE_BOARD | UNKNOWN | 72.0 | 5 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 48 | MOVE_BOARD | UNKNOWN | 72.0 | 5 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004736618138849735 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 49 | MOVE_BOARD | UNKNOWN | 72.0 | 5 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0017864416586235166 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 51 | MOVE_BOARD | UNKNOWN | 64.0 | 5 | 107 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.010458250530064106 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 52 | MOVE_BOARD | UNKNOWN | 64.0 | 5 | 107 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.018011005595326424 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 53 | MOVE_BOARD | UNKNOWN | 64.0 | 5 | 107 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.012747276574373245 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 55 | MOVE_BOARD | UNKNOWN | 64.0 | 5 | 118 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007875914685428143 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 56 | MOVE_BOARD | UNKNOWN | 64.0 | 5 | 118 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0010016030864790082 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 57 | MOVE_BOARD | UNKNOWN | 64.0 | 5 | 118 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004422898404300213 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 59 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 129 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0030609769746661186 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 60 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 129 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002052459167316556 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 62 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 140 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.003612515516579151 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 63 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 140 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021102149039506912 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 65 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 151 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02347734197974205 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 66 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 151 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.017151784151792526 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 67 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 151 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.014042685739696026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 69 | MOVE_BOARD | UNKNOWN | 36.0 | 6 | 163 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.005318420473486185 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 70 | MOVE_BOARD | UNKNOWN | 36.0 | 6 | 163 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.027690263465046883 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 72 | MOVE_BOARD | UNKNOWN | 23.0 | 6 | 176 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 73 | MOVE_BOARD | UNKNOWN | 23.0 | 6 | 176 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02945546992123127 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 75 | MOVE_BOARD | UNKNOWN | 23.0 | 6 | 187 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.013626343570649624 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 76 | MOVE_BOARD | UNKNOWN | 23.0 | 6 | 187 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0038252021186053753 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 78 | MOVE_BOARD | UNKNOWN | 23.0 | 6 | 197 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0068902201019227505 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 79 | MOVE_BOARD | UNKNOWN | 23.0 | 6 | 197 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 81 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 207 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.007834888994693756 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 82 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 207 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.012715420685708523 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 83 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 207 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0018593411659821868 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 85 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.008010625839233398 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 86 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021936099976301193 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 88 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 229 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.00928283017128706 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 89 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 229 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.008515850640833378 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 90 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 229 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.001083360519260168 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.015435609966516495 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.012211303226649761 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0034358473494648933 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.014754509553313255 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0012980162864550948 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.002636241028085351 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.001434630947187543 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.001434630947187543 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.019693808630108833 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 15 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.021880092099308968 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 16 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0008612947422079742 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 17 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.004560887813568115 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 19 | BUY_XP | UNKNOWN | 100.0 | 4 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 20 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 14 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.019716205075383186 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 21 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 14 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.01654006540775299 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 23 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 20 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.004793598782271147 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 24 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 20 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.026942742988467216 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 25 | BUY_XP | UNKNOWN | 94.0 | 4 | 20 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 27 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 23 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.02756372280418873 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 28 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 23 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02180568315088749 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 30 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 30 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006126255262643099 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 31 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 30 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002073629992082715 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 32 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 30 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.007911639288067818 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 34 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 38 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.015755390748381615 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 35 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 38 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02726886048913002 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 37 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 47 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0041582705453038216 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 38 | BUY_XP | UNKNOWN | 89.0 | 5 | 47 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 40 | CRAFT_AND_EQUIP | UNKNOWN | 89.0 | 5 | 52 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.004544748459011316 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 41 | BUY_XP | UNKNOWN | 89.0 | 5 | 52 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 43 | BUY | UNKNOWN | 82.0 | 6 | 57 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +daa7f698-2fa2-43d7-ae73-ec616b006db4 / -— |
| Jogador 7 | 3-2 | 44 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 54 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003369094105437398 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 45 | MOVE_BOARD | UNKNOWN | 82.0 | 6 | 54 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.013979495503008366 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 47 | BUY | UNKNOWN | 82.0 | 6 | 65 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +f116ca4e-dbe8-457e-83a5-958525aa384a / -— |
| Jogador 7 | 3-3 | 48 | BUY | UNKNOWN | 82.0 | 6 | 62 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +4d03897d-0113-4a29-a864-75305c142d97 / -— |
| Jogador 7 | 3-3 | 49 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 60 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0035839900374412537 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 51 | BUY | UNKNOWN | 82.0 | 6 | 72 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +86c1ac55-598e-426a-86ea-64249f82b085 / -— |
| Jogador 7 | 3-4 | 52 | BUY | UNKNOWN | 82.0 | 6 | 69 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +cfe17b3a-c9b6-4e09-9ba1-23e762a72569 / -— |
| Jogador 7 | 3-4 | 53 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 66 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008019532077014446 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 55 | BUY | UNKNOWN | 82.0 | 6 | 77 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0032151273917406797 | 0.0 | 0.0 | +f2fa6abf-e020-4aaf-ac0e-35e7642e9d2e / -— |
| Jogador 7 | 3-5 | 56 | BUY | UNKNOWN | 82.0 | 6 | 74 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +f546078f-fc3e-44a9-9b8f-25c46a043168 / -— |
| Jogador 7 | 3-5 | 57 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 72 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0019231487531214952 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 59 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 84 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003679438726976514 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 60 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 84 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 62 | BUY | UNKNOWN | 82.0 | 6 | 96 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008700616657733917 | 0.0 | 0.0 | +06fb62e5-6766-4156-bf7d-0da443a9b20c / -— |
| Jogador 7 | 3-7 | 63 | BUY | UNKNOWN | 82.0 | 6 | 93 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007615941576659679 | 0.0 | 0.0 | +1cba4955-961e-4efd-a291-e0a70bf72841 / -— |
| Jogador 7 | 4-1 | 65 | CRAFT_AND_EQUIP | UNKNOWN | 82.0 | 6 | 102 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0016924774972721934 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 66 | CRAFT_AND_EQUIP | UNKNOWN | 82.0 | 6 | 102 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.00226417719386518 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 67 | BUY | UNKNOWN | 82.0 | 6 | 102 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +97d52b06-365b-44ad-b4f9-63e0f9503c8a / -— |
| Jogador 7 | 4-2 | 69 | BUY | UNKNOWN | 82.0 | 6 | 113 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +0803068a-0141-4e75-ab81-12bb13986025 / -— |
| Jogador 7 | 4-2 | 70 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 111 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.010706446133553982 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 72 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 125 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014978892868384719 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 73 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 125 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.010209823958575726 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 75 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 139 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0006994496798142791 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 76 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 139 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 78 | MOVE_BENCH | UNKNOWN | 82.0 | 6 | 152 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00576599407941103 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 79 | BUY_XP | UNKNOWN | 82.0 | 6 | 152 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017598578706383705 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 81 | BUY_XP | UNKNOWN | 82.0 | 6 | 162 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017598578706383705 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 82 | BUY_XP | UNKNOWN | 82.0 | 6 | 158 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017598578706383705 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 83 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 154 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001684615621343255 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 85 | BUY | UNKNOWN | 82.0 | 7 | 167 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008700616657733917 | 0.0 | 0.0 | +57d86f23-f167-472f-9878-21dcddc0a5f7 / -— |
| Jogador 7 | 4-7 | 86 | BUY | UNKNOWN | 82.0 | 7 | 163 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008700616657733917 | 0.0 | 0.0 | +d80c845d-24bc-4053-a60d-5d0122839b0c / -— |
| Jogador 7 | 5-1 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 82.0 | 7 | 173 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.005527951754629612 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 89 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 173 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010088176466524601 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 90 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 173 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 92 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 187 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004088176414370537 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 93 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 187 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004308698698878288 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 94 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 187 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00024598249001428485 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 96 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 201 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0009927048813551664 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 97 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 201 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015019286656752229 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 98 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 201 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0004946578410454094 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 100 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 214 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0009927048813551664 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 101 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 214 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015019286656752229 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 102 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 214 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0023170190397650003 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 104 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 227 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014481132850050926 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 105 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 227 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0010593000333756208 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 107 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 241 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.011436954140663147 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 108 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 241 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01432555727660656 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 109 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 241 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0010593000333756208 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 111 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 255 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005290053086355329 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 112 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 255 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0025303245056420565 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 113 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 255 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010325556620955467 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 115 | EQUIP_FROM_INVENTORY | UNKNOWN | 82.0 | 7 | 268 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.00019442185293883085 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 116 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 268 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01440543681383133 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 117 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 268 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0025503362994641066 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 119 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 282 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010946933180093765 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 120 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 282 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010521366260945797 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 121 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 282 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005462234257720411 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 123 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 295 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014537766110152006 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 124 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 295 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 125 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 295 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005462234257720411 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 126 | MOVE_BENCH | UNKNOWN | 82.0 | 7 | 295 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014537766110152006 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 128 | MOVE_BENCH | UNKNOWN | 65.0 | 7 | 305 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0005443761474452913 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 129 | MOVE_BENCH | UNKNOWN | 65.0 | 7 | 305 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010905670933425426 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 130 | MOVE_BENCH | UNKNOWN | 65.0 | 7 | 305 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0005462234257720411 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 131 | MOVE_BENCH | UNKNOWN | 65.0 | 7 | 305 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005455623846501112 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 133 | MOVE_BENCH | UNKNOWN | 65.0 | 7 | 315 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010905670933425426 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 134 | MOVE_BENCH | UNKNOWN | 65.0 | 7 | 315 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0005462234257720411 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 135 | MOVE_BENCH | UNKNOWN | 65.0 | 7 | 315 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 136 | PASS | UNKNOWN | 65.0 | 7 | 315 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 138 | MOVE_BENCH | UNKNOWN | 46.0 | 7 | 326 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0025462235789746046 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 139 | MOVE_BENCH | UNKNOWN | 46.0 | 7 | 326 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0010905670933425426 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 140 | MOVE_BENCH | UNKNOWN | 46.0 | 7 | 326 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005443761474452913 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 141 | MOVE_BENCH | UNKNOWN | 46.0 | 7 | 326 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0025462235789746046 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 143 | MOVE_BENCH | UNKNOWN | 28.0 | 7 | 337 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0010905670933425426 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 144 | MOVE_BENCH | UNKNOWN | 28.0 | 7 | 337 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010905670933425426 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 145 | MOVE_BENCH | UNKNOWN | 28.0 | 7 | 337 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 147 | EQUIP_FROM_INVENTORY | UNKNOWN | 28.0 | 7 | 348 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -9.178010077448562e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 148 | MOVE_BENCH | UNKNOWN | 28.0 | 7 | 348 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00143391452729702 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 149 | MOVE_BENCH | UNKNOWN | 28.0 | 7 | 348 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0025660856626927853 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 150 | MOVE_BENCH | UNKNOWN | 28.0 | 7 | 348 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 152 | MOVE_BENCH | UNKNOWN | 4.0 | 7 | 359 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00143391452729702 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 153 | MOVE_BENCH | UNKNOWN | 4.0 | 7 | 359 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 154 | MOVE_BENCH | UNKNOWN | 4.0 | 7 | 359 | 5 | 40.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005660856259055436 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 155 | MOVE_BENCH | UNKNOWN | 4.0 | 7 | 359 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.012106158770620823 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.001483524451032281 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.001245761988684535 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -9.596646850695834e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.014754509553313255 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 9 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.01344237755984068 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 12 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002636241028085351 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.002636241028085351 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 15 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.015525887720286846 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 16 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.016887400299310684 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 17 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021880092099308968 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 19 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.019166642799973488 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 20 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004189048893749714 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 21 | CRAFT_AND_EQUIP | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0004177027440164238 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 23 | CRAFT_AND_EQUIP | UNKNOWN | 97.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0016639127861708403 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 24 | BUY_XP | UNKNOWN | 97.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 25 | BUY_XP | UNKNOWN | 97.0 | 4 | 20 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 27 | BUY_XP | UNKNOWN | 92.0 | 5 | 22 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 28 | BUY_XP | UNKNOWN | 92.0 | 5 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 30 | BUY_XP | UNKNOWN | 92.0 | 5 | 20 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 31 | BUY_XP | UNKNOWN | 92.0 | 5 | 16 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 32 | BUY_XP | UNKNOWN | 92.0 | 6 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 34 | BUY_XP | UNKNOWN | 87.0 | 6 | 14 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 35 | BUY_XP | UNKNOWN | 87.0 | 6 | 10 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 37 | BUY | UNKNOWN | 87.0 | 6 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.013215127401053905 | 0.0 | 0.0 | +57903c42-49ca-43e1-8f86-42429c189fb5 / -— |
| Jogador 8 | 2-7 | 38 | MOVE_BENCH | UNKNOWN | 87.0 | 6 | 9 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004316767677664757 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 40 | CRAFT_AND_EQUIP | UNKNOWN | 87.0 | 6 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.006011498160660267 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 41 | BUY | UNKNOWN | 87.0 | 6 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +4d995451-2e5c-43c2-93f0-22e074e35ab2 / -— |
| Jogador 8 | 3-2 | 43 | BUY_XP | UNKNOWN | 87.0 | 6 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 44 | MOVE_BOARD | UNKNOWN | 87.0 | 6 | 14 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.004461055155843496 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 45 | BUY_XP | UNKNOWN | 87.0 | 6 | 14 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 47 | MOVE_BOARD | UNKNOWN | 87.0 | 6 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 48 | MOVE_BOARD | UNKNOWN | 87.0 | 6 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.007142398040741682 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 49 | PASS | UNKNOWN | 87.0 | 6 | 18 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 51 | MOVE_BOARD | UNKNOWN | 78.0 | 6 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 52 | MOVE_BOARD | UNKNOWN | 78.0 | 6 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0033652782440185547 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 53 | MOVE_BOARD | UNKNOWN | 78.0 | 6 | 24 | 2 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 55 | MOVE_BOARD | UNKNOWN | 78.0 | 7 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.013060822151601315 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 56 | MOVE_BOARD | UNKNOWN | 78.0 | 7 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 57 | PASS | UNKNOWN | 78.0 | 7 | 31 | 3 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 59 | MOVE_BOARD | UNKNOWN | 78.0 | 7 | 40 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.010386426001787186 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 60 | MOVE_BOARD | UNKNOWN | 78.0 | 7 | 40 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 62 | MOVE_BOARD | UNKNOWN | 78.0 | 7 | 51 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0006469517247751355 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 63 | MOVE_BOARD | UNKNOWN | 78.0 | 7 | 51 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 65 | MOVE_BOARD | UNKNOWN | 78.0 | 7 | 62 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0024284650571644306 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 66 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 7 | 62 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.002234050305560231 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 67 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 7 | 62 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0017840471118688583 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 69 | BUY_XP | UNKNOWN | 78.0 | 7 | 74 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 70 | BUY_XP | UNKNOWN | 78.0 | 7 | 70 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 72 | MOVE_BOARD | UNKNOWN | 78.0 | 7 | 78 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 73 | MOVE_BOARD | UNKNOWN | 78.0 | 7 | 78 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0036612243857234716 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 75 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 88 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 76 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 88 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.004766876343637705 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 78 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 98 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 79 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 98 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.011373846791684628 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 81 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 109 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 82 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 109 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0023759817704558372 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 83 | PASS | UNKNOWN | 65.0 | 7 | 109 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 85 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 121 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 86 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 121 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 88 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 132 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.008231889456510544 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 89 | MOVE_BOARD | UNKNOWN | 65.0 | 7 | 132 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 90 | PASS | UNKNOWN | 65.0 | 7 | 132 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 92 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 7 | 142 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0016804233891889453 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 93 | CRAFT_AND_EQUIP | UNKNOWN | 50.0 | 7 | 142 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.009368340484797955 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 94 | BUY_XP | UNKNOWN | 50.0 | 7 | 142 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 96 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 149 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 97 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 149 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 98 | PASS | UNKNOWN | 35.0 | 7 | 149 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 100 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 160 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0025293994694948196 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 101 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 160 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 102 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 160 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 104 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 170 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.005049835424870253 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 105 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 170 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 107 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 182 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 108 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 182 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.005049835424870253 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 109 | MOVE_BOARD | UNKNOWN | 35.0 | 7 | 182 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-7 | 111 | MOVE_BOARD | UNKNOWN | 19.0 | 7 | 192 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.005049835424870253 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-7 | 112 | MOVE_BOARD | UNKNOWN | 19.0 | 7 | 192 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-7 | 113 | PASS | UNKNOWN | 19.0 | 7 | 192 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 115 | EQUIP_FROM_INVENTORY | UNKNOWN | 19.0 | 7 | 202 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.007063016295433044 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 116 | MOVE_BOARD | UNKNOWN | 19.0 | 7 | 202 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 117 | MOVE_BOARD | UNKNOWN | 19.0 | 7 | 202 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.012420215643942356 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-2 | 119 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 213 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-2 | 120 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 213 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-2 | 121 | PASS | UNKNOWN | 2.0 | 7 | 213 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 76 | 13 | 0 | 1 | 1 | 2 | 0 | 0 | 247 | 4.0 |
- Jogador 1 — gasto por ação: BUY: 1g, BUY_XP: 12g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 1 — gasto por estágio: stage 1: 5g, stage 2: 4g, stage 3: 4g, stage 4: 0g, stage 5: 0g
| Jogador 2 | 57 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 218 | 2.0 |
- Jogador 2 — gasto por ação: MOVE_BENCH: 0g, MOVE_BOARD: 0g
- Jogador 2 — gasto por estágio: stage 1: 0g, stage 2: 0g, stage 3: 0g, stage 4: 0g
| Jogador 3 | 112 | 118 | 0 | 6 | 20 | 0 | 0 | 0 | 320 | 32.0 |
- Jogador 3 — gasto por ação: BUY: 38g, BUY_XP: 80g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 3 — gasto por estágio: stage 1: 7g, stage 2: 17g, stage 3: 30g, stage 4: 16g, stage 5: 0g, stage 6: 28g, stage 7: 20g
| Jogador 4 | 79 | 9 | 0 | 2 | 1 | 0 | 0 | 0 | 266 | 12.0 |
- Jogador 4 — gasto por ação: BUY: 5g, BUY_XP: 4g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 4 — gasto por estágio: stage 1: 0g, stage 2: 5g, stage 3: 4g, stage 4: 0g, stage 5: 0g
| Jogador 5 | 65 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 221 | 2.0 |
- Jogador 5 — gasto por ação: MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 5 — gasto por estágio: stage 1: 0g, stage 2: 0g, stage 3: 0g, stage 4: 0g, stage 5: 0g
| Jogador 6 | 65 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 229 | 2.0 |
- Jogador 6 — gasto por ação: MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 6 — gasto por estágio: stage 1: 0g, stage 2: 0g, stage 3: 0g, stage 4: 0g, stage 5: 0g
| Jogador 7 | 115 | 63 | 0 | 2 | 4 | 2 | 0 | 0 | 359 | 38.0 |
- Jogador 7 — gasto por ação: BUY: 35g, BUY_XP: 28g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 7 — gasto por estágio: stage 1: 0g, stage 2: 12g, stage 3: 28g, stage 4: 23g, stage 5: 0g, stage 6: 0g, stage 7: 0g
| Jogador 8 | 88 | 63 | 0 | 6 | 12 | 2 | 0 | 0 | 213 | 16.0 |
- Jogador 8 — gasto por ação: BUY: 7g, BUY_XP: 56g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 8 — gasto por estágio: stage 1: 0g, stage 2: 39g, stage 3: 12g, stage 4: 8g, stage 5: 4g, stage 6: 0g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 3 | 1 |
- Jogador 1 · 5-3 · step 98: PASS com 225g, HP 23, nível 6/8 (UNKNOWN).
| Jogador 2 | 0 | 0 |
| Jogador 3 | 20 | 0 |
| Jogador 4 | 1 | 0 |
| Jogador 5 | 0 | 1 |
- Jogador 5 · 4-6 · step 83: PASS com 199g, HP 12, nível 6/8 (UNKNOWN).
| Jogador 6 | 0 | 0 |
| Jogador 7 | 7 | 0 |
| Jogador 8 | 14 | 3 |
- Jogador 8 · 5-3 · step 98: PASS com 149g, HP 35, nível 7/8 (UNKNOWN).
- Jogador 8 · 5-7 · step 113: PASS com 192g, HP 19, nível 7/8 (UNKNOWN).
- Jogador 8 · 6-2 · step 121: PASS com 213g, HP 2, nível 7/8 (UNKNOWN).

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 76 | 27 | 37 | 12 | 0.0004 | -0.2797 | -0.0028 | 0.3360 | 0.0032 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0600 (1 ações), BUY_XP: Δ 0.0000 (3 ações), CRAFT_AND_EQUIP: Δ 0.0000 (3 ações), MOVE_BENCH: Δ -0.0229 (2 ações), MOVE_BOARD: Δ 0.0023 (61 ações), PASS: Δ 0.0000 (6 ações)
| Jogador 2 | 57 | 26 | 26 | 5 | -0.0105 | -0.6975 | -0.0135 | 0.4022 | 0.0029 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: MOVE_BENCH: Δ -0.3883 (1 ações), MOVE_BOARD: Δ -0.0038 (56 ações)
| Jogador 3 | 112 | 27 | 40 | 45 | 0.0025 | 0.0112 | 0.0008 | 0.2671 | 0.0017 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0218 (16 ações), BUY_XP: Δ 0.0000 (20 ações), CRAFT_AND_EQUIP: Δ -0.0935 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0116 (60 ações), MOVE_BOARD: Δ 0.5867 (1 ações), PASS: Δ 0.0000 (6 ações)
| Jogador 4 | 79 | 34 | 28 | 17 | 0.0016 | -0.3636 | -0.0034 | 0.4173 | 0.0050 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0200 (3 ações), BUY_XP: Δ 0.0000 (1 ações), CRAFT_AND_EQUIP: Δ 0.0602 (3 ações), MOVE_BENCH: Δ -0.0832 (5 ações), MOVE_BOARD: Δ 0.0068 (62 ações), PASS: Δ 0.0000 (5 ações)
| Jogador 5 | 65 | 28 | 30 | 7 | -0.0014 | -0.1180 | -0.0035 | 0.2504 | 0.0021 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: MOVE_BENCH: Δ -0.1027 (1 ações), MOVE_BOARD: Δ 0.0002 (60 ações), PASS: Δ 0.0000 (4 ações)
| Jogador 6 | 65 | 35 | 26 | 4 | -0.0031 | -0.7072 | -0.0094 | 0.3953 | 0.0064 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: MOVE_BENCH: Δ 0.2196 (1 ações), MOVE_BOARD: Δ -0.0067 (63 ações), PASS: Δ 0.0000 (1 ações)
| Jogador 7 | 115 | 41 | 46 | 28 | 0.0025 | -0.1038 | 0.0004 | 0.2461 | 0.0021 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0138 (13 ações), BUY_XP: Δ -0.0048 (7 ações), CRAFT_AND_EQUIP: Δ -0.0067 (6 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0074 (63 ações), MOVE_BOARD: Δ 0.0032 (23 ações), PASS: Δ 0.0000 (1 ações)
| Jogador 8 | 88 | 23 | 18 | 47 | 0.0082 | 0.0780 | 0.0011 | 0.4208 | 0.0072 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ 0.0580 (2 ações), BUY_XP: Δ -0.0187 (14 ações), CRAFT_AND_EQUIP: Δ 0.0298 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0060 (1 ações), MOVE_BENCH: Δ -0.0736 (2 ações), MOVE_BOARD: Δ 0.0125 (54 ações), PASS: Δ 0.0159 (8 ações)
- Jogador 1 — rounds avaliados: 30; correlação estrutural/combate: -0.526; posicional/combate: -0.223.
- Jogador 1 — combate positive: score estrutural prévio -0.418
  score posicional prévio 0.285
- Jogador 1 — combate negative: score estrutural prévio -0.175
  score posicional prévio 0.381
- Jogador 2 — rounds avaliados: 23; correlação estrutural/combate: -0.016; posicional/combate: -0.402.
- Jogador 2 — combate positive: sem amostra estrutural prévia
- Jogador 2 — combate negative: score estrutural prévio -0.701
  score posicional prévio 0.396
- Jogador 3 — rounds avaliados: 41; correlação estrutural/combate: 0.053; posicional/combate: 0.164.
- Jogador 3 — combate positive: score estrutural prévio 0.038
  score posicional prévio 0.271
- Jogador 3 — combate negative: score estrutural prévio 0.179
  score posicional prévio 0.229
- Jogador 4 — rounds avaliados: 31; correlação estrutural/combate: 0.291; posicional/combate: 0.441.
- Jogador 4 — combate positive: score estrutural prévio -0.366
  score posicional prévio 0.487
- Jogador 4 — combate negative: score estrutural prévio -0.507
  score posicional prévio 0.328
- Jogador 5 — rounds avaliados: 26; correlação estrutural/combate: -0.064; posicional/combate: 0.028.
- Jogador 5 — combate positive: score estrutural prévio -0.185
  score posicional prévio 0.125
- Jogador 5 — combate negative: score estrutural prévio -0.130
  score posicional prévio 0.205
- Jogador 6 — rounds avaliados: 26; correlação estrutural/combate: -0.117; posicional/combate: 0.041.
- Jogador 6 — combate positive: score estrutural prévio -0.684
  score posicional prévio 0.597
- Jogador 6 — combate negative: score estrutural prévio -0.685
  score posicional prévio 0.437
- Jogador 7 — rounds avaliados: 41; correlação estrutural/combate: -0.166; posicional/combate: -0.044.
- Jogador 7 — combate positive: score estrutural prévio -0.122
  score posicional prévio 0.234
- Jogador 7 — combate negative: score estrutural prévio -0.030
  score posicional prévio 0.265
- Jogador 8 — rounds avaliados: 34; correlação estrutural/combate: 0.127; posicional/combate: -0.025.
- Jogador 8 — combate positive: score estrutural prévio 0.113
  score posicional prévio 0.443
- Jogador 8 — combate negative: score estrutural prévio 0.063
  score posicional prévio 0.450

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 105 | OK (105) | 3 | 0 | 0 | 8 | 3 | 0 |
- Jogador 1 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_InfinityEdge, TFT_Item_Morellonomicon; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 79 | OK (79) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 2 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 2 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 3 | 153 | OK (153) | 5 | 4 | 0 | 0 | 9 | 1 |
- Jogador 3 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_Deathblade, TFT_Item_FrozenHeart, TFT_Item_GuinsoosRageblade, TFT_Item_LastWhisper, TFT_Item_Quicksilver, TFT_Item_RedBuff, TFT_Item_Redemption, TFT_Item_SpearOfShojin; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 109 | OK (109) | 3 | 0 | 0 | 8 | 3 | 0 |
- Jogador 4 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_InfinityEdge, TFT_Item_Leviathan; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 90 | OK (90) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 5 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
- Jogador 5 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 6 | 90 | OK (90) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 6 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 6 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 7 | 155 | OK (155) | 2 | 6 | 0 | 2 | 8 | 1 |
- Jogador 7 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_IonicSpark, TFT_Item_Leviathan, TFT_Item_Quicksilver, TFT_Item_RedBuff, TFT_Item_StatikkShiv, TFT_Item_TitansResolve; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 6 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
| Jogador 8 | 121 | OK (121) | 8 | 0 | 0 | 0 | 8 | 1 |
- Jogador 8 — IDs equipados observados: DA_18_EmblemHunter, TFT_Item_Bloodthirster, TFT_Item_InfinityEdge, TFT_Item_IonicSpark, TFT_Item_LastWhisper, TFT_Item_Morellonomicon, TFT_Item_Redemption; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.054 | 0.000 |
| Jogador 1 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.126 | 0.000 |
| Jogador 1 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | -0.112 | 0.000 |
| Jogador 1 | 1-4 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 6 | 5 | 3 → 4 | 0.107 | 0.000 |
| Jogador 1 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 6 → 12 | 0 | 4 → 4 | 0.005 | 0.607 |
| Jogador 1 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 12 → 15 | 4 | 4 → 5 | 0.000 | 0.620 |
| Jogador 1 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 15 → 23 | 0 | 5 → 5 | -0.225 | 0.620 |
| Jogador 1 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 23 → 31 | 0 | 5 → 5 | 0.304 | 0.000 |
| Jogador 1 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 31 → 41 | 0 | 5 → 5 | -0.108 | 0.620 |
| Jogador 1 | 2-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 41 → 50 | 0 | 5 → 5 | 0.136 | -0.860 |
| Jogador 1 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 50 → 60 | 0 | 5 → 5 | -0.287 | 0.000 |
| Jogador 1 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 60 → 71 | 0 | 5 → 5 | 0.126 | 0.885 |
| Jogador 1 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 71 → 77 | 4 | 5 → 6 | 0.064 | -0.719 |
| Jogador 1 | 3-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 77 → 88 | 0 | 6 → 6 | -0.154 | 0.691 |
| Jogador 1 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 88 → 98 | 0 | 6 → 6 | 0.122 | 0.000 |
| Jogador 1 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 98 → 108 | 0 | 6 → 6 | 0.081 | -0.622 |
| Jogador 1 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 108 → 119 | 0 | 6 → 6 | -0.160 | 0.921 |
| Jogador 1 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 119 → 129 | 0 | 6 → 6 | 0.109 | 0.000 |
| Jogador 1 | 4-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 129 → 141 | 0 | 6 → 6 | -0.147 | 0.704 |
| Jogador 1 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 141 → 151 | 0 | 6 → 6 | 0.268 | -0.911 |
| Jogador 1 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 151 → 162 | 0 | 6 → 6 | -0.285 | -0.942 |
| Jogador 1 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 162 → 173 | 0 | 6 → 6 | 0.178 | 0.000 |
| Jogador 1 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 173 → 184 | 0 | 6 → 6 | -0.169 | 0.939 |
| Jogador 1 | 4-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 184 → 194 | 0 | 6 → 6 | 0.217 | -0.746 |
| Jogador 1 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 194 → 204 | 0 | 6 → 6 | -0.312 | 0.000 |
| Jogador 1 | 5-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 204 → 214 | 0 | 6 → 6 | 0.152 | 0.000 |
| Jogador 1 | 5-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 214 → 225 | 0 | 6 → 6 | 0.093 | -0.750 |
| Jogador 1 | 5-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 225 → 236 | 0 | 6 → 6 | -0.137 | -0.700 |
| Jogador 1 | 5-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 236 → 247 | 0 | 6 → 6 | 0.068 | 0.000 |
| Jogador 1 | 5-5 | 3 | -4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 0% | 247 → 247 | 0 | 6 → 6 | -0.077 | -1.000 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 1; mudanças de composição: 0; posicionamento melhorou em 27 ações e piorou em 38.
- Jogador 1 — estado final: ouro 247, nível 6, vida 10.0, colocação 5.
| Jogador 2 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.204 | 0.000 |
| Jogador 2 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.035 | 0.000 |
| Jogador 2 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | -0.021 | 0.000 |
| Jogador 2 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | 0.029 | 0.000 |
| Jogador 2 | 2-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 17 | 0 | 4 → 4 | -0.049 | -0.562 |
| Jogador 2 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 24 | 0 | 4 → 4 | 0.084 | -0.590 |
| Jogador 2 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 32 | 0 | 4 → 4 | 0.028 | -0.590 |
| Jogador 2 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 32 → 41 | 0 | 4 → 4 | -0.248 | 0.000 |
| Jogador 2 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 41 → 51 | 0 | 4 → 5 | -0.020 | -0.562 |
| Jogador 2 | 2-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 51 → 63 | 0 | 5 → 5 | 0.258 | -0.895 |
| Jogador 2 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 63 → 75 | 0 | 5 → 5 | -0.258 | 0.000 |
| Jogador 2 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 75 → 88 | 0 | 5 → 5 | 0.202 | -0.829 |
| Jogador 2 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 88 → 101 | 0 | 5 → 5 | -0.049 | -0.672 |
| Jogador 2 | 3-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 101 → 114 | 0 | 5 → 5 | 0.021 | -0.696 |
| Jogador 2 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 114 → 127 | 0 | 5 → 5 | 0.021 | 0.000 |
| Jogador 2 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 127 → 140 | 0 | 5 → 5 | 0.028 | -0.672 |
| Jogador 2 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 140 → 153 | 0 | 5 → 5 | 0.037 | -0.971 |
| Jogador 2 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 153 → 166 | 0 | 5 → 5 | -0.248 | 0.000 |
| Jogador 2 | 4-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 166 → 179 | 0 | 5 → 6 | 0.153 | -0.737 |
| Jogador 2 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 179 → 192 | 0 | 6 → 6 | -0.230 | -0.846 |
| Jogador 2 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 192 → 205 | 0 | 6 → 6 | 0.165 | -0.846 |
| Jogador 2 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 205 → 218 | 0 | 6 → 6 | -0.028 | 0.000 |
| Jogador 2 | 4-5 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 218 → 218 | 0 | 6 → 6 | 0.137 | -0.879 |
- Jogador 2 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 27 ações e piorou em 30.
- Jogador 2 — estado final: ouro 218, nível 6, vida 3.0, colocação 8.
| Jogador 3 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.113 | 0.000 |
| Jogador 3 | 1-2 | 4 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | 0.099 | 0.000 |
| Jogador 3 | 1-3 | 4 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 3 | 3 | 3 → 3 | 0.019 | 0.000 |
| Jogador 3 | 1-4 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 4 | 3 | 3 → 4 | 0.053 | 0.000 |
| Jogador 3 | 2-1 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 4 → 10 | 0 | 4 → 4 | -0.002 | 0.912 |
| Jogador 3 | 2-2 | 4 | 0.000 | 14.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 10 | 7 | 4 → 4 | -0.030 | 0.684 |
| Jogador 3 | 2-3 | 4 | 0.000 | 14.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 10 | 7 | 4 → 4 | -0.030 | 0.684 |
| Jogador 3 | 2-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 14% → 14% | 10 → 13 | 3 | 4 → 4 | -0.020 | 0.000 |
| Jogador 3 | 2-5 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 21 | 0 | 4 → 5 | -0.020 | 0.641 |
| Jogador 3 | 2-6 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 14% → 18% | 21 → 31 | 0 | 5 → 5 | 0.123 | 0.951 |
| Jogador 3 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 31 → 41 | 0 | 5 → 5 | -0.089 | 0.000 |
| Jogador 3 | 3-1 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 41 → 50 | 3 | 5 → 5 | 0.000 | 0.905 |
| Jogador 3 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 50 → 50 | 12 | 5 → 6 | 0.000 | 0.763 |
| Jogador 3 | 3-3 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 50 → 64 | 0 | 6 → 6 | -0.002 | 1.028 |
| Jogador 3 | 3-4 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 64 → 70 | 7 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 3-5 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 21% | 70 → 80 | 0 | 6 → 6 | 0.061 | -0.658 |
| Jogador 3 | 3-6 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 80 → 91 | 0 | 6 → 6 | 0.004 | 1.028 |
| Jogador 3 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 91 → 93 | 8 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 4-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 93 → 93 | 12 | 6 → 7 | 0.004 | 0.778 |
| Jogador 3 | 4-2 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 25% | 93 → 101 | 4 | 7 → 7 | 0.017 | 1.037 |
| Jogador 3 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 101 → 113 | 0 | 7 → 7 | -0.030 | 1.045 |
| Jogador 3 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 113 → 124 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 3 | 4-5 | 3 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 25% → 25% | 124 → 137 | 0 | 7 → 7 | -0.020 | 1.011 |
| Jogador 3 | 4-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 137 → 151 | 0 | 7 → 7 | -0.010 | 0.784 |
| Jogador 3 | 4-7 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 25% → 25% | 151 → 164 | 0 | 7 → 7 | 0.033 | 0.000 |
| Jogador 3 | 5-1 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 25% → 25% | 164 → 178 | 0 | 7 → 7 | -0.010 | 0.796 |
| Jogador 3 | 5-2 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 25% → 25% | 178 → 192 | 0 | 7 → 7 | 0.010 | 0.796 |
| Jogador 3 | 5-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 192 → 206 | 0 | 7 → 7 | 0.000 | 0.796 |
| Jogador 3 | 5-4 | 4 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 25% → 25% | 206 → 219 | 0 | 7 → 7 | -0.046 | 0.000 |
| Jogador 3 | 5-5 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 25% → 25% | 219 → 232 | 0 | 7 → 7 | 0.062 | 0.000 |
| Jogador 3 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 232 → 246 | 0 | 7 → 7 | -0.000 | 0.780 |
| Jogador 3 | 5-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 246 → 259 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 3 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 259 → 272 | 0 | 7 → 7 | -0.115 | 0.000 |
| Jogador 3 | 6-2 | 4 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 25% → 25% | 272 → 279 | 7 | 7 → 7 | -0.015 | 0.799 |
| Jogador 3 | 6-3 | 5 | -4.000 | 4.000 | 0 → 0 | 0 → 0 | 25% → 25% | 279 → 281 | 12 | 7 → 7 | 0.067 | 0.607 |
| Jogador 3 | 6-4 | 5 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 25% → 25% | 281 → 294 | 0 | 7 → 7 | 0.020 | 0.000 |
| Jogador 3 | 6-5 | 5 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 25% → 25% | 294 → 308 | 0 | 7 → 8 | 0.030 | 0.631 |
| Jogador 3 | 6-6 | 5 | -2.000 | 2.000 | 0 → 0 | 0 → 0 | 25% → 29% | 308 → 318 | 4 | 8 → 8 | -0.026 | 0.619 |
| Jogador 3 | 6-7 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 29% → 29% | 318 → 326 | 5 | 8 → 8 | 0.000 | 0.000 |
| Jogador 3 | 7-1 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 326 → 324 | 16 | 8 → 8 | 0.000 | 0.627 |
| Jogador 3 | 7-2 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 324 → 321 | 4 | 8 → 8 | 0.019 | 0.637 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 16; mudanças de composição: 0; posicionamento melhorou em 32 ações e piorou em 40.
- Jogador 3 — estado final: ouro 321, nível 8, vida 90.0, colocação 1.
| Jogador 4 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.050 | 0.000 |
| Jogador 4 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.014 | 0.000 |
| Jogador 4 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | 0.122 | 0.000 |
| Jogador 4 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | -0.025 | 0.000 |
| Jogador 4 | 2-1 | 4 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 14 | 2 | 4 → 4 | 0.030 | -0.578 |
| Jogador 4 | 2-2 | 4 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 4% → 7% | 14 → 21 | 0 | 4 → 4 | -0.020 | 0.620 |
| Jogador 4 | 2-3 | 4 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 21 → 26 | 3 | 4 → 4 | -0.023 | 0.641 |
| Jogador 4 | 2-4 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 26 → 34 | 0 | 4 → 4 | -0.060 | 0.000 |
| Jogador 4 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 34 → 44 | 0 | 4 → 5 | -0.084 | 0.653 |
| Jogador 4 | 2-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 44 → 55 | 0 | 5 → 5 | 0.137 | 0.912 |
| Jogador 4 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 55 → 66 | 0 | 5 → 5 | -0.102 | 0.000 |
| Jogador 4 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 66 → 76 | 0 | 5 → 5 | -0.065 | -0.846 |
| Jogador 4 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 76 → 87 | 0 | 5 → 5 | 0.124 | 0.740 |
| Jogador 4 | 3-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 87 → 99 | 0 | 5 → 5 | -0.015 | 0.740 |
| Jogador 4 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 99 → 110 | 0 | 5 → 5 | -0.036 | 0.000 |
| Jogador 4 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 110 → 122 | 0 | 5 → 5 | -0.020 | 0.666 |
| Jogador 4 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 122 → 128 | 4 | 5 → 6 | -0.212 | -0.846 |
| Jogador 4 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 128 → 138 | 0 | 6 → 6 | 0.242 | 0.000 |
| Jogador 4 | 4-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 138 → 149 | 0 | 6 → 6 | -0.045 | -0.725 |
| Jogador 4 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 149 → 160 | 0 | 6 → 6 | -0.167 | -0.983 |
| Jogador 4 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 160 → 171 | 0 | 6 → 6 | 0.256 | 1.000 |
| Jogador 4 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 171 → 181 | 0 | 6 → 6 | -0.056 | 0.000 |
| Jogador 4 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 181 → 191 | 0 | 6 → 6 | 0.002 | -0.955 |
| Jogador 4 | 4-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 191 → 202 | 0 | 6 → 6 | 0.061 | 0.750 |
| Jogador 4 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 202 → 212 | 0 | 6 → 6 | 0.063 | 0.000 |
| Jogador 4 | 5-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 212 → 224 | 0 | 6 → 6 | -0.058 | 0.771 |
| Jogador 4 | 5-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 224 → 235 | 0 | 6 → 6 | -0.055 | 0.000 |
| Jogador 4 | 5-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 235 → 245 | 0 | 6 → 6 | -0.018 | -0.750 |
| Jogador 4 | 5-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 245 → 255 | 0 | 6 → 6 | 0.042 | 0.000 |
| Jogador 4 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 255 → 266 | 0 | 6 → 6 | -0.006 | -0.933 |
| Jogador 4 | 5-6 | 4 | -12.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 0% | 266 → 266 | 0 | 6 → 6 | 0.005 | -0.750 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 3; mudanças de composição: 0; posicionamento melhorou em 34 ações e piorou em 29.
- Jogador 4 — estado final: ouro 266, nível 6, vida 11.0, colocação 4.
| Jogador 5 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.051 | 0.000 |
| Jogador 5 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.126 | 0.000 |
| Jogador 5 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | -0.112 | 0.000 |
| Jogador 5 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | 0.097 | 0.000 |
| Jogador 5 | 2-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 18 | 0 | 4 → 4 | -0.142 | 0.585 |
| Jogador 5 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 18 → 24 | 0 | 4 → 4 | 0.035 | -0.562 |
| Jogador 5 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 32 | 0 | 4 → 4 | -0.014 | -0.645 |
| Jogador 5 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 32 → 41 | 0 | 4 → 4 | 0.209 | 0.000 |
| Jogador 5 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 41 → 51 | 0 | 4 → 5 | -0.178 | 0.585 |
| Jogador 5 | 2-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 51 → 61 | 0 | 5 → 5 | 0.176 | -0.749 |
| Jogador 5 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 61 → 71 | 0 | 5 → 5 | 0.020 | 0.000 |
| Jogador 5 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 71 → 82 | 0 | 5 → 5 | 0.014 | -0.896 |
| Jogador 5 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 82 → 93 | 0 | 5 → 5 | -0.015 | -0.696 |
| Jogador 5 | 3-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 93 → 104 | 0 | 5 → 5 | -0.108 | -0.729 |
| Jogador 5 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 104 → 115 | 0 | 5 → 5 | 0.128 | 0.000 |
| Jogador 5 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 115 → 126 | 0 | 5 → 5 | -0.153 | 0.664 |
| Jogador 5 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 126 → 136 | 0 | 5 → 5 | 0.014 | -0.863 |
| Jogador 5 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 136 → 146 | 0 | 5 → 5 | 0.209 | 0.000 |
| Jogador 5 | 4-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 146 → 157 | 0 | 5 → 6 | -0.178 | -0.683 |
| Jogador 5 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 157 → 168 | 0 | 6 → 6 | 0.209 | 0.905 |
| Jogador 5 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 168 → 178 | 0 | 6 → 6 | -0.006 | -0.994 |
| Jogador 5 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 178 → 188 | 0 | 6 → 6 | -0.144 | 0.000 |
| Jogador 5 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 188 → 199 | 0 | 6 → 6 | 0.130 | -0.983 |
| Jogador 5 | 4-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 199 → 210 | 0 | 6 → 6 | -0.108 | -0.683 |
| Jogador 5 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 210 → 221 | 0 | 6 → 6 | 0.157 | 0.000 |
| Jogador 5 | 5-1 | 4 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 221 → 221 | 0 | 6 → 6 | -0.096 | -0.750 |
- Jogador 5 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 29 ações e piorou em 30.
- Jogador 5 — estado final: ouro 221, nível 6, vida 2.0, colocação 7.
| Jogador 6 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.100 | 0.000 |
| Jogador 6 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.242 | 0.000 |
| Jogador 6 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | 0.015 | 0.000 |
| Jogador 6 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | 0.084 | 0.000 |
| Jogador 6 | 2-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 17 | 0 | 4 → 4 | 0.083 | -0.645 |
| Jogador 6 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 24 | 0 | 4 → 4 | -0.049 | -0.590 |
| Jogador 6 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 32 | 0 | 4 → 4 | 0.084 | -0.562 |
| Jogador 6 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 32 → 41 | 0 | 4 → 4 | -0.028 | 0.000 |
| Jogador 6 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 41 → 51 | 0 | 4 → 5 | -0.033 | -0.590 |
| Jogador 6 | 2-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 51 → 63 | 0 | 5 → 5 | -0.112 | -0.749 |
| Jogador 6 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 63 → 75 | 0 | 5 → 5 | 0.205 | 0.000 |
| Jogador 6 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 75 → 86 | 0 | 5 → 5 | -0.157 | 0.885 |
| Jogador 6 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 86 → 96 | 0 | 5 → 5 | -0.021 | -0.647 |
| Jogador 6 | 3-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 96 → 107 | 0 | 5 → 5 | 0.021 | -0.647 |
| Jogador 6 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 107 → 118 | 0 | 5 → 5 | -0.035 | 0.000 |
| Jogador 6 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 118 → 129 | 0 | 5 → 5 | 0.084 | -0.621 |
| Jogador 6 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 129 → 140 | 0 | 5 → 5 | 0.065 | -0.971 |
| Jogador 6 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 140 → 151 | 0 | 5 → 5 | -0.276 | 0.000 |
| Jogador 6 | 4-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 151 → 163 | 0 | 5 → 6 | 0.153 | -0.659 |
| Jogador 6 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 163 → 176 | 0 | 6 → 6 | -0.230 | -0.983 |
| Jogador 6 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 176 → 187 | 0 | 6 → 6 | 0.323 | 0.905 |
| Jogador 6 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 187 → 197 | 0 | 6 → 6 | -0.120 | 0.000 |
| Jogador 6 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 197 → 207 | 0 | 6 → 6 | -0.065 | -0.911 |
| Jogador 6 | 4-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 207 → 218 | 0 | 6 → 6 | 0.021 | -0.706 |
| Jogador 6 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 218 → 229 | 0 | 6 → 6 | -0.146 | 0.000 |
| Jogador 6 | 5-1 | 4 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 229 → 229 | 0 | 6 → 6 | 0.193 | -0.733 |
- Jogador 6 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 36 ações e piorou em 30.
- Jogador 6 — estado final: ouro 229, nível 6, vida 2.0, colocação 6.
| Jogador 7 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.002 | 0.000 |
| Jogador 7 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.010 | 0.000 |
| Jogador 7 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | 0.097 | 0.000 |
| Jogador 7 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | -0.142 | 0.000 |
| Jogador 7 | 2-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 18 | 0 | 4 → 4 | 0.201 | 0.585 |
| Jogador 7 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 18 → 20 | 4 | 4 → 4 | -0.028 | -0.645 |
| Jogador 7 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 20 → 23 | 4 | 4 → 5 | -0.160 | 0.585 |
| Jogador 7 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 23 → 30 | 0 | 5 → 5 | 0.056 | 0.000 |
| Jogador 7 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 30 → 38 | 0 | 5 → 5 | 0.028 | -0.618 |
| Jogador 7 | 2-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 38 → 47 | 0 | 5 → 5 | -0.111 | 0.780 |
| Jogador 7 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 47 → 52 | 4 | 5 → 5 | 0.037 | 0.000 |
| Jogador 7 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 52 → 57 | 4 | 5 → 6 | 0.000 | -0.829 |
| Jogador 7 | 3-2 | 4 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 57 → 65 | 3 | 6 → 6 | 0.110 | 0.691 |
| Jogador 7 | 3-3 | 4 | 6.000 | 4.000 | 0 → 0 | 0 → 0 | 7% → 11% | 65 → 72 | 5 | 6 → 6 | -0.031 | 0.692 |
| Jogador 7 | 3-4 | 4 | 6.000 | 6.000 | 0 → 0 | 0 → 0 | 11% → 14% | 72 → 77 | 6 | 6 → 6 | -0.049 | 0.000 |
| Jogador 7 | 3-5 | 4 | 6.000 | 4.000 | 0 → 0 | 0 → 1 | 14% → 18% | 77 → 84 | 5 | 6 → 6 | -0.034 | 0.703 |
| Jogador 7 | 3-6 | 3 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 21% | 84 → 96 | 0 | 6 → 6 | 0.075 | 1.028 |
| Jogador 7 | 3-7 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 2 | 21% → 21% | 96 → 102 | 5 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 4-1 | 4 | 0.000 | 4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 102 → 113 | 2 | 6 → 6 | -0.059 | 0.765 |
| Jogador 7 | 4-2 | 3 | -2.000 | 6.000 | 0 → 0 | 2 → 2 | 21% → 21% | 113 → 125 | 2 | 6 → 6 | 0.141 | 1.037 |
| Jogador 7 | 4-3 | 3 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 125 → 139 | 0 | 6 → 6 | -0.141 | 1.021 |
| Jogador 7 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 139 → 152 | 0 | 6 → 6 | 0.017 | 0.000 |
| Jogador 7 | 4-5 | 3 | -2.000 | 2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 152 → 162 | 4 | 6 → 6 | -0.002 | 1.037 |
| Jogador 7 | 4-6 | 4 | 6.000 | -6.000 | 0 → 0 | 2 → 2 | 21% → 25% | 162 → 167 | 8 | 6 → 7 | -0.010 | 0.000 |
| Jogador 7 | 4-7 | 3 | 0.000 | 14.000 | 0 → 0 | 2 → 2 | 25% → 25% | 167 → 173 | 7 | 7 → 7 | 0.000 | 0.000 |
| Jogador 7 | 5-1 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 173 → 187 | 0 | 7 → 7 | 0.099 | 0.764 |
| Jogador 7 | 5-2 | 4 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 25% → 25% | 187 → 201 | 0 | 7 → 7 | -0.042 | 0.764 |
| Jogador 7 | 5-3 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 201 → 214 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 7 | 5-4 | 4 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 25% → 25% | 214 → 227 | 0 | 7 → 7 | -0.054 | 0.000 |
| Jogador 7 | 5-5 | 3 | -4.000 | 4.000 | 0 → 0 | 2 → 2 | 25% → 25% | 227 → 241 | 0 | 7 → 7 | 0.135 | 1.062 |
| Jogador 7 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 241 → 255 | 0 | 7 → 7 | -0.001 | 0.796 |
| Jogador 7 | 5-7 | 4 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 25% → 25% | 255 → 268 | 0 | 7 → 7 | -0.100 | 0.000 |
| Jogador 7 | 6-1 | 4 | -2.000 | 2.000 | 0 → 0 | 2 → 2 | 25% → 25% | 268 → 282 | 0 | 7 → 7 | 0.115 | 0.759 |
| Jogador 7 | 6-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 282 → 295 | 0 | 7 → 7 | -0.011 | 0.000 |
| Jogador 7 | 6-3 | 5 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 25% → 25% | 295 → 305 | 0 | 7 → 7 | -0.004 | -0.570 |
| Jogador 7 | 6-4 | 5 | -4.000 | 4.000 | 0 → 0 | 2 → 2 | 25% → 25% | 305 → 315 | 0 | 7 → 7 | -0.008 | 0.000 |
| Jogador 7 | 6-5 | 5 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 25% → 25% | 315 → 326 | 0 | 7 → 7 | 0.008 | -0.590 |
| Jogador 7 | 6-6 | 5 | -2.000 | 2.000 | 0 → 0 | 2 → 2 | 25% → 25% | 326 → 337 | 0 | 7 → 7 | 0.004 | -0.580 |
| Jogador 7 | 6-7 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 337 → 348 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 7 | 7-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 348 → 359 | 0 | 7 → 7 | 0.000 | -0.580 |
| Jogador 7 | 7-2 | 5 | -38.000 | -34.000 | 0 → 0 | 2 → 0 | 25% → 0% | 359 → 359 | 0 | 7 → 7 | -0.058 | -0.590 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 11, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 41 ações e piorou em 47.
- Jogador 7 — estado final: ouro 359, nível 7, vida 4.0, colocação 2.
| Jogador 8 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.050 | 0.000 |
| Jogador 8 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.126 | 0.000 |
| Jogador 8 | 1-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | -0.112 | 0.000 |
| Jogador 8 | 1-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | 0.097 | 0.000 |
| Jogador 8 | 2-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 17 | 0 | 4 → 4 | -0.142 | -0.562 |
| Jogador 8 | 2-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 24 | 0 | 4 → 4 | 0.163 | 0.585 |
| Jogador 8 | 2-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 22 | 8 | 4 → 5 | 0.052 | -0.605 |
| Jogador 8 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 22 → 20 | 8 | 5 → 5 | 0.000 | 0.000 |
| Jogador 8 | 2-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 20 → 14 | 12 | 5 → 6 | 0.000 | -0.605 |
| Jogador 8 | 2-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 14 → 12 | 8 | 6 → 6 | 0.000 | 0.780 |
| Jogador 8 | 2-7 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 12 → 14 | 3 | 6 → 6 | 0.023 | 0.000 |
| Jogador 8 | 3-1 | 3 | 8.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 14 → 18 | 4 | 6 → 6 | -0.020 | 0.955 |
| Jogador 8 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 18 → 18 | 8 | 6 → 6 | 0.036 | 0.717 |
| Jogador 8 | 3-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 18 → 24 | 0 | 6 → 6 | -0.052 | -0.647 |
| Jogador 8 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 24 → 31 | 0 | 6 → 7 | 0.028 | 0.000 |
| Jogador 8 | 3-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 31 → 40 | 0 | 7 → 7 | -0.120 | 0.717 |
| Jogador 8 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 40 → 51 | 0 | 7 → 7 | 0.093 | 0.905 |
| Jogador 8 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 51 → 62 | 0 | 7 → 7 | 0.006 | 0.000 |
| Jogador 8 | 4-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 62 → 74 | 0 | 7 → 7 | 0.022 | 0.728 |
| Jogador 8 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 74 → 78 | 8 | 7 → 7 | -0.042 | 0.971 |
| Jogador 8 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 78 → 88 | 0 | 7 → 7 | 0.028 | -0.967 |
| Jogador 8 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 88 → 98 | 0 | 7 → 7 | -0.044 | 0.000 |
| Jogador 8 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 98 → 109 | 0 | 7 → 7 | 0.103 | 0.971 |
| Jogador 8 | 4-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 109 → 121 | 0 | 7 → 7 | 0.013 | 0.728 |
| Jogador 8 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 121 → 132 | 0 | 7 → 7 | -0.042 | 0.000 |
| Jogador 8 | 5-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 132 → 142 | 0 | 7 → 7 | -0.014 | -0.725 |
| Jogador 8 | 5-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 142 → 149 | 4 | 7 → 7 | -0.034 | -0.725 |
| Jogador 8 | 5-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 149 → 160 | 0 | 7 → 7 | 0.000 | 0.740 |
| Jogador 8 | 5-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 160 → 170 | 0 | 7 → 7 | 0.011 | 0.000 |
| Jogador 8 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 170 → 182 | 0 | 7 → 7 | -0.044 | 0.987 |
| Jogador 8 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 182 → 192 | 0 | 7 → 7 | 0.033 | -0.738 |
| Jogador 8 | 5-7 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 192 → 202 | 0 | 7 → 7 | -0.031 | 0.000 |
| Jogador 8 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 202 → 213 | 0 | 7 → 7 | 0.079 | -0.712 |
| Jogador 8 | 6-2 | 4 | -16.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 0% | 213 → 213 | 0 | 7 → 7 | -0.174 | -0.750 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 2; mudanças de composição: 0; posicionamento melhorou em 24 ações e piorou em 20.
- Jogador 8 — estado final: ouro 213, nível 7, vida 2.0, colocação 3.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **0**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


## Ciclo de vida de compras, unidades e custo de oportunidade

| Jogador | Compras executadas | Compras inconclusivas/falhas | Vendas executadas | Rollbacks explícitos | Transições de unidade | Anomalias |
|---|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 1 | 0 | 0 | 0 | 83 | 0 |
- Jogador 1 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (4, step 12): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — BUY (4, step 13): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (5, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (5, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (5, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (6, step 21): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (7, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (7, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (8, step 27): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (8, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (9, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (9, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (10, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (10, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (11, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (11, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (12, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (12, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (13, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (13, step 45): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (14, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (14, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (15, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (15, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (15, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (16, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (16, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (16, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (17, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (17, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (18, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (18, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (19, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (19, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (20, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (20, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (21, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (21, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (22, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (22, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (23, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (23, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (24, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (24, step 82): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (24, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (25, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (25, step 86): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (26, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (26, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (26, step 90): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (27, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (27, step 93): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (27, step 94): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (28, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (28, step 97): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (29, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (29, step 101): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (29, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (30, step 104): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (30, step 105): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 2 | 0 | 0 | 0 | 0 | 57 | 0 |
- Jogador 2 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (3, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (4, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (4, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (5, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (5, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (5, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (6, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (6, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (6, step 21): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (7, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (7, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (7, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 27): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (9, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (9, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (9, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (10, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (10, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (11, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (11, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (12, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (12, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (13, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (13, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (13, step 45): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (14, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (14, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (14, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (15, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (15, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (15, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (16, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (16, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (16, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (17, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (17, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (18, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (18, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (19, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (19, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (19, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (20, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (20, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (21, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (21, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (22, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (22, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (23, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (23, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 3 | 16 | 0 | 0 | 0 | 130 | 0 |
- Jogador 3 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (3, step 8): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (3, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (4, step 12): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (4, step 13): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (5, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (6, step 19): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (6, step 20): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (6, step 21): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (7, step 23): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (7, step 24): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (7, step 25): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (8, step 27): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (9, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (9, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (10, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (10, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (11, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (12, step 40): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (13, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (13, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (13, step 45): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (14, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (15, step 51): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (15, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (16, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (16, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (16, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (17, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (17, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (18, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (18, step 63): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (19, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (19, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (19, step 67): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (20, step 70): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (21, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (21, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (22, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (22, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (23, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (23, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (24, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (24, step 82): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (24, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (25, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (25, step 86): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (26, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (26, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (26, step 90): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (27, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (27, step 93): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (27, step 94): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (28, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (28, step 97): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (28, step 98): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (29, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (29, step 101): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (30, step 104): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (30, step 105): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (31, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (31, step 108): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (31, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (32, step 111): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (32, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (32, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (34, step 119): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (34, step 121): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (35, step 123): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (35, step 124): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (35, step 125): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (35, step 126): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (36, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (36, step 129): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (36, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (36, step 131): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (37, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (37, step 134): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (37, step 135): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (37, step 136): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (38, step 138): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (38, step 139): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (38, step 140): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (38, step 141): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (39, step 143): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (40, step 147): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (40, step 148): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (40, step 149): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (40, step 150): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (41, step 152): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (41, step 154): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (41, step 155): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 4 | 3 | 0 | 0 | 0 | 100 | 0 |
- Jogador 4 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (3, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (4, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (5, step 17): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (6, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (6, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (7, step 23): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (7, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (7, step 25): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (8, step 27): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (8, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (9, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (9, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (9, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (10, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (10, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (11, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (11, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (12, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (12, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (13, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (13, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (13, step 45): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (14, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (14, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (15, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (15, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (16, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (16, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (17, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (17, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (18, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (18, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (19, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (19, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (19, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (20, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (20, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (21, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (21, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (22, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (22, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (23, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (23, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (24, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (24, step 82): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (24, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (25, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (25, step 86): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (26, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (26, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (26, step 90): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (27, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (27, step 93): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (28, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (28, step 97): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (28, step 98): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (29, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (29, step 101): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (29, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (30, step 104): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (30, step 105): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (31, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (31, step 108): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (31, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 5 | 0 | 0 | 0 | 0 | 61 | 0 |
- Jogador 5 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (4, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (4, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (5, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (5, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (5, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (6, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (6, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (6, step 21): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (7, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (7, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (7, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (8, step 27): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (8, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (9, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (9, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (9, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (10, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (10, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (11, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (11, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (12, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (12, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (13, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (13, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (13, step 45): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (14, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (14, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (14, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (15, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (15, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (15, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (16, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (16, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (17, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (17, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (18, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (18, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (19, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (19, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (20, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (20, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (21, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (21, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (22, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (22, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (23, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (23, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (24, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (24, step 82): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (25, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (25, step 86): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (26, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (26, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (26, step 90): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 6 | 0 | 0 | 0 | 0 | 64 | 0 |
- Jogador 6 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (3, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (4, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (4, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (5, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (5, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (5, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (6, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (6, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (6, step 21): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (7, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (7, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (7, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (8, step 27): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (8, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (9, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (9, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (9, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (10, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (10, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (11, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (11, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (12, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (12, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (13, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (13, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (13, step 45): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (14, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (14, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (14, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (15, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (15, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (15, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (16, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (16, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (16, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (17, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (17, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (18, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (18, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (19, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (19, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (19, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (20, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (20, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (21, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (21, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (22, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (22, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (23, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (23, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (24, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (24, step 82): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (24, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (25, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (25, step 86): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (26, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (26, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (26, step 90): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 7 | 13 | 0 | 0 | 0 | 155 | 0 |
- Jogador 7 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (3, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (4, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (4, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (5, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (6, step 19): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (6, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (6, step 21): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (7, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (7, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (7, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (8, step 27): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (8, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (9, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (9, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (9, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (10, step 34): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (10, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (11, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (11, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (12, step 41): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY (13, step 43): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (13, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (13, step 45): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (14, step 47): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (14, step 48): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (14, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (15, step 51): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (15, step 52): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (15, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (16, step 55): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (16, step 56): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (16, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (17, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (17, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (18, step 62): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (18, step 63): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (19, step 67): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (20, step 69): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (20, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (21, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (21, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (22, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (22, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (23, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (23, step 79): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (24, step 81): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (24, step 82): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-32.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (24, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (25, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (25, step 86): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (26, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (26, step 90): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (27, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (27, step 93): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (27, step 94): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (28, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (28, step 97): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (28, step 98): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (29, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (29, step 101): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (29, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (30, step 104): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (30, step 105): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (31, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (31, step 108): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (31, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (32, step 111): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (32, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (32, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (33, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (33, step 117): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (34, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (34, step 120): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (34, step 121): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (35, step 123): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (35, step 124): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (35, step 125): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (35, step 126): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (36, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (36, step 129): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (36, step 130): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (36, step 131): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (37, step 133): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (37, step 134): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (37, step 135): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (38, step 138): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (38, step 139): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (38, step 140): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (38, step 141): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (39, step 143): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (39, step 144): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (39, step 145): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (40, step 148): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (40, step 149): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (40, step 150): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (41, step 152): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (41, step 153): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (41, step 154): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (41, step 155): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 8 | 2 | 0 | 0 | 0 | 82 | 0 |
- Jogador 8 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 12): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (5, step 15): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (5, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (5, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (6, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (6, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (7, step 24): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (7, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (8, step 27): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (8, step 28): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (9, step 30): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (9, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (9, step 32): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (10, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (10, step 35): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (11, step 37): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (11, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (12, step 41): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (13, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (13, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (13, step 45): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (14, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (14, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (15, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (15, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (15, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (16, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (16, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (17, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (17, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (18, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (18, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (19, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 70): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (21, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (21, step 73): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (22, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (22, step 76): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (23, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (23, step 79): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (24, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (24, step 82): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (25, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (25, step 86): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (26, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (26, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (27, step 94): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (28, step 96): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (28, step 97): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (29, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (29, step 101): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (29, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (30, step 104): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (30, step 105): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (31, step 107): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (31, step 108): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (31, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (32, step 111): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (32, step 112): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (33, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (33, step 117): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (34, step 119): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (34, step 120): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.

Custos realizados vêm de deltas observados. Custo potencial só deve ser estimado quando alternativas e premissas estiverem registradas; ausência de evidência permanece indisponível, não zero.
Identidade UUID é a referência forte. Fallback por campeão/estrela/local/slot é explicitamente fraco e não prova continuidade entre movimentos ou compactação.
Falha e rollback só são separados quando há evento explícito de rollback; sem isso o status permanece agrupado ou inconclusivo.


## Loops, indecisão e comportamento estratégico

| Jogador | Ações analisadas | Alertas | Sem mudança | Estado recorrente | Buy/sell/rebuy | Reroll sem progresso | XP/reroll | Pivots sem ganho | Pivot sem evidência nova | Troca de unidade | Plano inviável persistente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 73 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 1 · round 1** — ações: MOVE=1.
- **Jogador 1 · round 10** — ações: MOVE=2.
- **Jogador 1 · round 11** — ações: MOVE=2.
- **Jogador 1 · round 12** — ações: MOVE=2.
- **Jogador 1 · round 13** — ações: BUY_XP=1, MOVE=1.
- **Jogador 1 · round 14** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 15** — ações: MOVE=3.
- **Jogador 1 · round 16** — ações: MOVE=3.
- **Jogador 1 · round 17** — ações: MOVE=2.
- **Jogador 1 · round 18** — ações: MOVE=2.
- **Jogador 1 · round 19** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 2** — ações: MOVE=3.
- **Jogador 1 · round 20** — ações: MOVE=2.
- **Jogador 1 · round 21** — ações: MOVE=2.
- **Jogador 1 · round 22** — ações: MOVE=2.
- **Jogador 1 · round 23** — ações: MOVE=2.
- **Jogador 1 · round 24** — ações: MOVE=3.
- **Jogador 1 · round 25** — ações: MOVE=2.
- **Jogador 1 · round 26** — ações: MOVE=3.
- **Jogador 1 · round 27** — ações: MOVE=3.
- **Jogador 1 · round 28** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 29** — ações: MOVE=3.
- **Jogador 1 · round 3** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 30** — ações: MOVE=2.
- **Jogador 1 · round 4** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 1 · round 5** — ações: MOVE=3.
- **Jogador 1 · round 6** — ações: BUY_XP=1.
- **Jogador 1 · round 7** — ações: HOLD=1, MOVE=2.
- **Jogador 1 · round 8** — ações: MOVE=2.
- **Jogador 1 · round 9** — ações: HOLD=1, MOVE=2.
| Jogador 2 | 57 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 2 · round 1** — ações: MOVE=1.
- **Jogador 2 · round 10** — ações: MOVE=2.
- **Jogador 2 · round 11** — ações: MOVE=2.
- **Jogador 2 · round 12** — ações: MOVE=2.
- **Jogador 2 · round 13** — ações: MOVE=3.
- **Jogador 2 · round 14** — ações: MOVE=3.
- **Jogador 2 · round 15** — ações: MOVE=3.
- **Jogador 2 · round 16** — ações: MOVE=3.
- **Jogador 2 · round 17** — ações: MOVE=2.
- **Jogador 2 · round 18** — ações: MOVE=2.
- **Jogador 2 · round 19** — ações: MOVE=3.
- **Jogador 2 · round 2** — ações: MOVE=3.
- **Jogador 2 · round 20** — ações: MOVE=2.
- **Jogador 2 · round 21** — ações: MOVE=2.
- **Jogador 2 · round 22** — ações: MOVE=2.
- **Jogador 2 · round 23** — ações: MOVE=2.
- **Jogador 2 · round 3** — ações: MOVE=3.
- **Jogador 2 · round 4** — ações: MOVE=3.
- **Jogador 2 · round 5** — ações: MOVE=3.
- **Jogador 2 · round 6** — ações: MOVE=3.
- **Jogador 2 · round 7** — ações: MOVE=3.
- **Jogador 2 · round 8** — ações: MOVE=2.
- **Jogador 2 · round 9** — ações: MOVE=3.
| Jogador 3 | 103 | 89 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 89 | 0 |
- **Jogador 3 · round 1** — ações: MOVE=1.
- **Jogador 3 · round 10** — ações: MOVE=2.
- **Jogador 3 · round 11** — ações: MOVE=1.
- **Jogador 3 · round 12** — ações: BUY=1, HOLD=1.
- **Jogador 3 · round 13** — ações: BUY_XP=3.
- **Jogador 3 · round 14** — ações: HOLD=1, MOVE=1.
- **Jogador 3 · round 15** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 16** — ações: MOVE=3.
- **Jogador 3 · round 17** — ações: MOVE=2.
- **Jogador 3 · round 18** — ações: BUY_XP=2.
- **Jogador 3 · round 19** — ações: BUY_XP=3.
- **Jogador 3 · round 2** — ações: BUY=1, MOVE=2.
- **Jogador 3 · round 20** — ações: BUY_XP=1.
- **Jogador 3 · round 21** — ações: MOVE=2.
- **Jogador 3 · round 22** — ações: MOVE=2.
- **Jogador 3 · round 23** — ações: MOVE=2.
- **Jogador 3 · round 24** — ações: MOVE=3.
- **Jogador 3 · round 25** — ações: MOVE=2.
- **Jogador 3 · round 26** — ações: MOVE=3.
- **Jogador 3 · round 27** — ações: MOVE=3.
- **Jogador 3 · round 28** — ações: MOVE=3.
- **Jogador 3 · round 29** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 3** — ações: BUY=2, MOVE=1.
- **Jogador 3 · round 30** — ações: MOVE=2.
- **Jogador 3 · round 31** — ações: MOVE=3.
- **Jogador 3 · round 32** — ações: MOVE=3.
- **Jogador 3 · round 34** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 35** — ações: BUY_XP=3, MOVE=1.
- **Jogador 3 · round 36** — ações: MOVE=4.
- **Jogador 3 · round 37** — ações: MOVE=4.
- **Jogador 3 · round 38** — ações: BUY_XP=1, MOVE=3.
- **Jogador 3 · round 39** — ações: BUY=1, HOLD=1.
- **Jogador 3 · round 4** — ações: BUY=2, MOVE=1.
- **Jogador 3 · round 40** — ações: BUY_XP=4.
- **Jogador 3 · round 41** — ações: BUY_XP=1, MOVE=2.
- **Jogador 3 · round 5** — ações: HOLD=1, MOVE=1.
- **Jogador 3 · round 6** — ações: BUY=3.
- **Jogador 3 · round 7** — ações: BUY=3.
- **Jogador 3 · round 8** — ações: BUY=1.
- **Jogador 3 · round 9** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 5 MOVE, step 11 MOVE, step 30 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 30 MOVE, step 31 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 17 MOVE, step 31 MOVE, step 34 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 34 MOVE, step 35 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 34 MOVE, step 35 MOVE, step 49 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 49 MOVE, step 57 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 55 MOVE, step 56 MOVE, step 57 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 55 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 30 MOVE, step 60 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 59 MOVE, step 60 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 59 MOVE, step 60 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 30 MOVE, step 60 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 60 MOVE, step 72 MOVE, step 73 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 30 MOVE, step 31 MOVE, step 73 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 57 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 55 MOVE, step 59 MOVE, step 76 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 75 MOVE, step 76 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 72 MOVE, step 73 MOVE, step 79 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 75 MOVE, step 78 MOVE, step 79 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 59 MOVE, step 76 MOVE, step 81 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 78 MOVE, step 81 MOVE, step 82 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 75 MOVE, step 76 MOVE, step 82 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 76 MOVE, step 81 MOVE, step 83 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 76 MOVE, step 82 MOVE, step 83 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 73 MOVE, step 79 MOVE, step 85 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 82 MOVE, step 83 MOVE, step 85 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 81 MOVE, step 82 MOVE, step 86 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 83 MOVE, step 85 MOVE, step 86 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 82 MOVE, step 86 MOVE, step 88 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 78 MOVE, step 79 MOVE, step 88 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 79 MOVE, step 85 MOVE, step 89 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 81 MOVE, step 83 MOVE, step 89 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 85 MOVE, step 89 MOVE, step 90 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 85 MOVE, step 86 MOVE, step 90 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 83 MOVE, step 89 MOVE, step 92 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 86 MOVE, step 90 MOVE, step 92 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 79 MOVE, step 88 MOVE, step 93 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 90 MOVE, step 92 MOVE, step 93 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 86 MOVE, step 88 MOVE, step 94 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 92 MOVE, step 93 MOVE, step 94 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 88 MOVE, step 94 MOVE, step 96 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 88 MOVE, step 93 MOVE, step 96 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 93 MOVE, step 96 MOVE, step 97 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 93 MOVE, step 94 MOVE, step 97 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 94 MOVE, step 96 MOVE, step 98 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 94 MOVE, step 97 MOVE, step 98 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 96 MOVE, step 98 MOVE, step 100 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 97 MOVE, step 98 MOVE, step 101 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 96 MOVE, step 97 MOVE, step 104 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 98 MOVE, step 101 MOVE, step 104 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 100 MOVE, step 101 MOVE, step 105 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 97 MOVE, step 104 MOVE, step 105 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 89 MOVE, step 90 MOVE, step 107 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 101 MOVE, step 105 MOVE, step 107 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 89 MOVE, step 92 MOVE, step 108 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 104 MOVE, step 105 MOVE, step 108 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 105 MOVE, step 107 MOVE, step 109 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 105 MOVE, step 108 MOVE, step 109 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 35 MOVE, step 37 MOVE, step 111 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 108 MOVE, step 109 MOVE, step 111 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 92 MOVE, step 108 MOVE, step 112 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 109 MOVE, step 111 MOVE, step 112 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 37 MOVE, step 111 MOVE, step 113 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 108 MOVE, step 112 MOVE, step 113 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 112 MOVE, step 113 MOVE, step 124 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 31 MOVE, step 73 MOVE, step 124 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 60 MOVE, step 72 MOVE, step 128 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 113 MOVE, step 124 MOVE, step 128 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 72 MOVE, step 128 MOVE, step 129 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 73 MOVE, step 124 MOVE, step 129 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 111 MOVE, step 112 MOVE, step 130 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 112 MOVE, step 130 MOVE, step 131 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 101 MOVE, step 104 MOVE, step 131 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 104 MOVE, step 131 MOVE, step 133 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 130 MOVE, step 133 MOVE, step 134 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 130 MOVE, step 131 MOVE, step 134 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 131 MOVE, step 134 MOVE, step 135 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 131 MOVE, step 133 MOVE, step 135 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 128 MOVE, step 129 MOVE, step 136 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 133 MOVE, step 135 MOVE, step 136 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 129 MOVE, step 136 MOVE, step 138 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 134 MOVE, step 135 MOVE, step 138 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 124 MOVE, step 129 MOVE, step 139 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 135 MOVE, step 136 MOVE, step 139 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 135 MOVE, step 138 MOVE, step 141 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 129 MOVE, step 139 MOVE, step 154 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 136 MOVE, step 139 MOVE, step 154 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 124 MOVE, step 128 MOVE, step 155 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 139 MOVE, step 154 MOVE, step 155 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 4 | 76 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
- **Jogador 4 · round 1** — ações: MOVE=1.
- **Jogador 4 · round 10** — ações: MOVE=2.
- **Jogador 4 · round 11** — ações: MOVE=2.
- **Jogador 4 · round 12** — ações: MOVE=2.
- **Jogador 4 · round 13** — ações: MOVE=3.
- **Jogador 4 · round 14** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 15** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 16** — ações: MOVE=2.
- **Jogador 4 · round 17** — ações: BUY_XP=1, MOVE=1.
- **Jogador 4 · round 18** — ações: MOVE=2.
- **Jogador 4 · round 19** — ações: MOVE=3.
- **Jogador 4 · round 2** — ações: MOVE=3.
- **Jogador 4 · round 20** — ações: MOVE=2.
- **Jogador 4 · round 21** — ações: MOVE=2.
- **Jogador 4 · round 22** — ações: MOVE=2.
- **Jogador 4 · round 23** — ações: MOVE=2.
- **Jogador 4 · round 24** — ações: MOVE=3.
- **Jogador 4 · round 25** — ações: MOVE=2.
- **Jogador 4 · round 26** — ações: MOVE=3.
- **Jogador 4 · round 27** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 28** — ações: MOVE=3.
- **Jogador 4 · round 29** — ações: MOVE=3.
- **Jogador 4 · round 3** — ações: MOVE=3.
- **Jogador 4 · round 30** — ações: MOVE=2.
- **Jogador 4 · round 31** — ações: MOVE=3.
- **Jogador 4 · round 4** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 5** — ações: BUY=1.
- **Jogador 4 · round 6** — ações: HOLD=1, MOVE=2.
- **Jogador 4 · round 7** — ações: BUY=2, MOVE=1.
- **Jogador 4 · round 8** — ações: MOVE=2.
- **Jogador 4 · round 9** — ações: MOVE=3.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 24 MOVE, step 27 MOVE, step 28 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 5 | 65 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 5 · round 1** — ações: MOVE=1.
- **Jogador 5 · round 10** — ações: MOVE=2.
- **Jogador 5 · round 11** — ações: MOVE=2.
- **Jogador 5 · round 12** — ações: MOVE=2.
- **Jogador 5 · round 13** — ações: MOVE=3.
- **Jogador 5 · round 14** — ações: MOVE=3.
- **Jogador 5 · round 15** — ações: MOVE=3.
- **Jogador 5 · round 16** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 17** — ações: MOVE=2.
- **Jogador 5 · round 18** — ações: MOVE=2.
- **Jogador 5 · round 19** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 2** — ações: MOVE=3.
- **Jogador 5 · round 20** — ações: MOVE=2.
- **Jogador 5 · round 21** — ações: MOVE=2.
- **Jogador 5 · round 22** — ações: MOVE=2.
- **Jogador 5 · round 23** — ações: MOVE=2.
- **Jogador 5 · round 24** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 25** — ações: MOVE=2.
- **Jogador 5 · round 26** — ações: MOVE=3.
- **Jogador 5 · round 3** — ações: HOLD=1, MOVE=2.
- **Jogador 5 · round 4** — ações: MOVE=3.
- **Jogador 5 · round 5** — ações: MOVE=3.
- **Jogador 5 · round 6** — ações: MOVE=3.
- **Jogador 5 · round 7** — ações: MOVE=3.
- **Jogador 5 · round 8** — ações: MOVE=2.
- **Jogador 5 · round 9** — ações: MOVE=3.
| Jogador 6 | 65 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 6 · round 1** — ações: MOVE=1.
- **Jogador 6 · round 10** — ações: MOVE=2.
- **Jogador 6 · round 11** — ações: MOVE=2.
- **Jogador 6 · round 12** — ações: MOVE=2.
- **Jogador 6 · round 13** — ações: MOVE=3.
- **Jogador 6 · round 14** — ações: MOVE=3.
- **Jogador 6 · round 15** — ações: MOVE=3.
- **Jogador 6 · round 16** — ações: MOVE=3.
- **Jogador 6 · round 17** — ações: MOVE=2.
- **Jogador 6 · round 18** — ações: MOVE=2.
- **Jogador 6 · round 19** — ações: MOVE=3.
- **Jogador 6 · round 2** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 20** — ações: MOVE=2.
- **Jogador 6 · round 21** — ações: MOVE=2.
- **Jogador 6 · round 22** — ações: MOVE=2.
- **Jogador 6 · round 23** — ações: MOVE=2.
- **Jogador 6 · round 24** — ações: MOVE=3.
- **Jogador 6 · round 25** — ações: MOVE=2.
- **Jogador 6 · round 26** — ações: MOVE=3.
- **Jogador 6 · round 3** — ações: MOVE=3.
- **Jogador 6 · round 4** — ações: MOVE=3.
- **Jogador 6 · round 5** — ações: MOVE=3.
- **Jogador 6 · round 6** — ações: MOVE=3.
- **Jogador 6 · round 7** — ações: MOVE=3.
- **Jogador 6 · round 8** — ações: MOVE=2.
- **Jogador 6 · round 9** — ações: MOVE=3.
| Jogador 7 | 107 | 99 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99 | 0 |
- **Jogador 7 · round 1** — ações: MOVE=1.
- **Jogador 7 · round 10** — ações: MOVE=2.
- **Jogador 7 · round 11** — ações: BUY_XP=1, MOVE=1.
- **Jogador 7 · round 12** — ações: BUY_XP=1.
- **Jogador 7 · round 13** — ações: BUY=1, MOVE=2.
- **Jogador 7 · round 14** — ações: BUY=2, MOVE=1.
- **Jogador 7 · round 15** — ações: BUY=2, MOVE=1.
- **Jogador 7 · round 16** — ações: BUY=2, MOVE=1.
- **Jogador 7 · round 17** — ações: MOVE=2.
- **Jogador 7 · round 18** — ações: BUY=2.
- **Jogador 7 · round 19** — ações: BUY=1.
- **Jogador 7 · round 2** — ações: MOVE=3.
- **Jogador 7 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 21** — ações: MOVE=2.
- **Jogador 7 · round 22** — ações: MOVE=2.
- **Jogador 7 · round 23** — ações: BUY_XP=1, MOVE=1.
- **Jogador 7 · round 24** — ações: BUY_XP=2, MOVE=1.
- **Jogador 7 · round 25** — ações: BUY=2.
- **Jogador 7 · round 26** — ações: MOVE=2.
- **Jogador 7 · round 27** — ações: MOVE=3.
- **Jogador 7 · round 28** — ações: MOVE=3.
- **Jogador 7 · round 29** — ações: MOVE=3.
- **Jogador 7 · round 3** — ações: MOVE=3.
- **Jogador 7 · round 30** — ações: MOVE=2.
- **Jogador 7 · round 31** — ações: MOVE=3.
- **Jogador 7 · round 32** — ações: MOVE=3.
- **Jogador 7 · round 33** — ações: MOVE=2.
- **Jogador 7 · round 34** — ações: MOVE=3.
- **Jogador 7 · round 35** — ações: MOVE=4.
- **Jogador 7 · round 36** — ações: MOVE=4.
- **Jogador 7 · round 37** — ações: HOLD=1, MOVE=3.
- **Jogador 7 · round 38** — ações: MOVE=4.
- **Jogador 7 · round 39** — ações: MOVE=3.
- **Jogador 7 · round 4** — ações: MOVE=3.
- **Jogador 7 · round 40** — ações: MOVE=3.
- **Jogador 7 · round 41** — ações: MOVE=4.
- **Jogador 7 · round 5** — ações: MOVE=1.
- **Jogador 7 · round 6** — ações: BUY_XP=1, MOVE=2.
- **Jogador 7 · round 7** — ações: BUY_XP=1, MOVE=2.
- **Jogador 7 · round 8** — ações: MOVE=2.
- **Jogador 7 · round 9** — ações: MOVE=3.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 49 MOVE, step 70 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 60 MOVE, step 72 MOVE, step 73 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 70 MOVE, step 72 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 72 MOVE, step 75 MOVE, step 76 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 76 MOVE, step 83 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 70 MOVE, step 73 MOVE, step 89 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 72 MOVE, step 73 MOVE, step 89 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 73 MOVE, step 89 MOVE, step 90 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 73 MOVE, step 89 MOVE, step 92 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 78 MOVE, step 90 MOVE, step 92 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 89 MOVE, step 92 MOVE, step 93 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 89 MOVE, step 90 MOVE, step 93 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 90 MOVE, step 93 MOVE, step 94 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 75 MOVE, step 76 MOVE, step 96 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 76 MOVE, step 96 MOVE, step 97 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 93 MOVE, step 94 MOVE, step 97 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 94 MOVE, step 97 MOVE, step 98 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 96 MOVE, step 97 MOVE, step 100 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 96 MOVE, step 98 MOVE, step 100 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 97 MOVE, step 100 MOVE, step 101 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 97 MOVE, step 98 MOVE, step 101 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 92 MOVE, step 93 MOVE, step 102 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 98 MOVE, step 101 MOVE, step 102 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 93 MOVE, step 102 MOVE, step 104 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 100 MOVE, step 101 MOVE, step 104 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 101 MOVE, step 104 MOVE, step 105 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 98 MOVE, step 100 MOVE, step 105 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 102 MOVE, step 104 MOVE, step 107 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 100 MOVE, step 105 MOVE, step 107 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 104 MOVE, step 107 MOVE, step 108 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 104 MOVE, step 105 MOVE, step 108 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 105 MOVE, step 108 MOVE, step 109 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 105 MOVE, step 107 MOVE, step 109 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 107 MOVE, step 109 MOVE, step 111 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 101 MOVE, step 102 MOVE, step 111 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 108 MOVE, step 109 MOVE, step 112 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 102 MOVE, step 111 MOVE, step 112 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 107 MOVE, step 108 MOVE, step 113 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 109 MOVE, step 112 MOVE, step 113 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 108 MOVE, step 113 MOVE, step 116 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 111 MOVE, step 112 MOVE, step 116 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 112 MOVE, step 113 MOVE, step 117 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 112 MOVE, step 116 MOVE, step 117 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 113 MOVE, step 116 MOVE, step 119 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 113 MOVE, step 117 MOVE, step 119 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 116 MOVE, step 119 MOVE, step 120 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 90 MOVE, step 92 MOVE, step 120 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 117 MOVE, step 119 MOVE, step 121 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 92 MOVE, step 120 MOVE, step 121 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 119 MOVE, step 121 MOVE, step 123 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 116 MOVE, step 117 MOVE, step 123 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 120 MOVE, step 121 MOVE, step 124 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 117 MOVE, step 123 MOVE, step 124 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 121 MOVE, step 123 MOVE, step 125 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 121 MOVE, step 124 MOVE, step 125 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 123 MOVE, step 125 MOVE, step 126 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 123 MOVE, step 124 MOVE, step 126 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 109 MOVE, step 111 MOVE, step 128 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 124 MOVE, step 126 MOVE, step 128 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 125 MOVE, step 126 MOVE, step 129 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 111 MOVE, step 128 MOVE, step 129 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 126 MOVE, step 129 MOVE, step 130 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 124 MOVE, step 125 MOVE, step 130 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 128 MOVE, step 129 MOVE, step 131 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 125 MOVE, step 130 MOVE, step 131 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 129 MOVE, step 130 MOVE, step 133 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 129 MOVE, step 131 MOVE, step 133 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 130 MOVE, step 133 MOVE, step 134 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 130 MOVE, step 131 MOVE, step 134 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 131 MOVE, step 134 MOVE, step 135 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 126 MOVE, step 128 MOVE, step 135 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 133 MOVE, step 134 MOVE, step 138 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 128 MOVE, step 135 MOVE, step 138 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 134 MOVE, step 138 MOVE, step 139 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 131 MOVE, step 133 MOVE, step 139 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 133 MOVE, step 139 MOVE, step 140 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 135 MOVE, step 138 MOVE, step 140 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 138 MOVE, step 139 MOVE, step 141 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 138 MOVE, step 140 MOVE, step 141 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 139 MOVE, step 141 MOVE, step 143 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 139 MOVE, step 140 MOVE, step 143 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 140 MOVE, step 143 MOVE, step 144 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 76 MOVE, step 83 MOVE, step 144 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 141 MOVE, step 143 MOVE, step 145 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 83 MOVE, step 144 MOVE, step 145 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 143 MOVE, step 145 MOVE, step 148 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 140 MOVE, step 141 MOVE, step 148 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 144 MOVE, step 145 MOVE, step 149 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 141 MOVE, step 148 MOVE, step 149 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 145 MOVE, step 148 MOVE, step 150 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 145 MOVE, step 149 MOVE, step 150 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 148 MOVE, step 150 MOVE, step 152 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 148 MOVE, step 149 MOVE, step 152 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 134 MOVE, step 135 MOVE, step 153 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 149 MOVE, step 152 MOVE, step 153 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 150 MOVE, step 152 MOVE, step 154 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 135 MOVE, step 153 MOVE, step 154 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 152 MOVE, step 154 MOVE, step 155 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 7 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 149 MOVE, step 150 MOVE, step 155 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 8 | 80 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 8 · round 1** — ações: MOVE=1.
- **Jogador 8 · round 10** — ações: BUY_XP=2.
- **Jogador 8 · round 11** — ações: BUY=1, MOVE=1.
- **Jogador 8 · round 12** — ações: BUY=1.
- **Jogador 8 · round 13** — ações: BUY_XP=2, MOVE=1.
- **Jogador 8 · round 14** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 15** — ações: MOVE=3.
- **Jogador 8 · round 16** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 17** — ações: MOVE=2.
- **Jogador 8 · round 18** — ações: MOVE=2.
- **Jogador 8 · round 19** — ações: MOVE=1.
- **Jogador 8 · round 2** — ações: MOVE=3.
- **Jogador 8 · round 20** — ações: BUY_XP=2.
- **Jogador 8 · round 21** — ações: MOVE=2.
- **Jogador 8 · round 22** — ações: MOVE=2.
- **Jogador 8 · round 23** — ações: MOVE=2.
- **Jogador 8 · round 24** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 25** — ações: MOVE=2.
- **Jogador 8 · round 26** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 27** — ações: BUY_XP=1.
- **Jogador 8 · round 28** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 29** — ações: MOVE=3.
- **Jogador 8 · round 3** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 30** — ações: MOVE=2.
- **Jogador 8 · round 31** — ações: MOVE=3.
- **Jogador 8 · round 32** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 33** — ações: MOVE=2.
- **Jogador 8 · round 34** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 4** — ações: MOVE=3.
- **Jogador 8 · round 5** — ações: MOVE=3.
- **Jogador 8 · round 6** — ações: MOVE=2.
- **Jogador 8 · round 7** — ações: BUY_XP=2.
- **Jogador 8 · round 8** — ações: BUY_XP=2.
- **Jogador 8 · round 9** — ações: BUY_XP=3.

Alertas de ciclo e pivot são hipóteses, não vereditos: a ausência de ganho mensurável não prova que a ação foi ruim. Cada evidência preserva referências para decisão, Evaluator, Planner/Controller, máscara e recompensas quando esses dados existem.
Máscaras, recomendações e rewards são contexto de auditoria; esta análise não altera ações, política ou recompensa PPO. Campos ausentes permanecem indisponíveis.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| LOW | Jogador 1 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 1-3 | 152 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-4 | 211 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 2-3 | 393 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 2-5 | 506 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-7 | 608 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-1 | 658 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-1 | 659 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-2 | 721 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-2 | 722 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-3 | 786 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-4 | 853 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-4 | 854 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-6 | 974 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-6 | 975 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-7 | 1028 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-7 | 1029 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 4-1 | 1093 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-2 | 1146 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-2 | 1147 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 4-3 | 1200 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-4 | 1253 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-4 | 1254 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 4-5 | 1307 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-6 | 1374 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-6 | 1375 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 4-7 | 1428 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-1 | 1495 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-1 | 1496 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 5-2 | 1563 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-2 | 1564 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 5-3 | 1628 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-3 | 1629 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 5-5 | 1750 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 5-5 | 1751 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-1 | 34 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-2 | 94 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-2 | 95 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-3 | 155 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-3 | 156 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-4 | 216 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-1 | 276 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-1 | 277 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-2 | 337 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-3 | 397 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-4 | 445 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-4 | 446 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-5 | 506 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-5 | 507 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-6 | 555 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-7 | 603 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-7 | 604 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-1 | 652 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 3-2 | 712 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-2 | 713 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-3 | 773 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-3 | 774 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-4 | 834 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-4 | 835 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-5 | 895 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 3-6 | 943 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 3-7 | 991 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-7 | 992 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-1 | 1052 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-2 | 1100 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-2 | 1101 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-3 | 1149 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-3 | 1150 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-4 | 1198 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-4 | 1199 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-5 | 1248 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-5 | 1249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 2-7 | 587 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-1 | 636 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-2 | 694 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 742 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-4 | 804 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 867 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 918 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-7 | 965 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 1023 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-2 | 1072 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-3 | 1121 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-4 | 1174 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-5 | 1227 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-6 | 1292 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-7 | 1341 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-1 | 1406 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-2 | 1471 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-3 | 1536 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-4 | 1596 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-5 | 1649 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-6 | 1714 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-7 | 1781 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-1 | 1845 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-2 | 1908 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-3 | 1982 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-4 | 2063 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-5 | 2142 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-6 | 2220 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-7 | 2270 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-1 | 2341 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-2 | 2418 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 1-3 | 153 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-4 | 212 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-1 | 274 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-5 | 505 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-7 | 605 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-1 | 653 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-3 | 772 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-4 | 833 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-5 | 896 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-6 | 945 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-7 | 993 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-1 | 1053 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-2 | 1101 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-3 | 1149 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-4 | 1197 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-5 | 1247 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-6 | 1313 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-1 | 1427 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-2 | 1488 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-3 | 1552 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-4 | 1614 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-5 | 1666 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-6 | 1731 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-6 | 1732 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| HIGH | Jogador 4 | 2-7 | 629 | TEXT_MOVE_OSCILLATION | Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados. |
| LOW | Jogador 5 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-3 | 152 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 1-4 | 212 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-1 | 272 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-2 | 332 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-3 | 392 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-4 | 440 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-5 | 500 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-6 | 548 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-7 | 596 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-1 | 644 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-2 | 704 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-3 | 764 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 3-4 | 824 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-5 | 883 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 3-6 | 931 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 3-7 | 979 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-1 | 1038 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-2 | 1086 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-3 | 1134 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-4 | 1182 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-5 | 1230 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-6 | 1289 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-7 | 1337 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 5-1 | 1398 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 5-1 | 1399 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 1-2 | 92 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-3 | 153 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-3 | 154 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-4 | 214 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-4 | 215 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-1 | 275 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-2 | 335 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-3 | 395 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-4 | 443 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-5 | 503 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-6 | 551 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-6 | 552 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-7 | 600 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-1 | 648 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-1 | 649 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-2 | 709 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-2 | 710 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-3 | 770 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-3 | 771 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-4 | 831 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-4 | 832 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-5 | 892 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-6 | 940 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-7 | 988 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 989 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-1 | 1049 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-2 | 1097 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-2 | 1098 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-3 | 1146 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-4 | 1194 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-5 | 1242 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-5 | 1243 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-6 | 1303 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-6 | 1304 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-7 | 1352 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-7 | 1353 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 5-1 | 1414 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 5-1 | 1415 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-3 | 153 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-4 | 213 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-1 | 275 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-2 | 338 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-3 | 401 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-4 | 453 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-5 | 519 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-6 | 571 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-7 | 620 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-1 | 668 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-3 | 788 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-4 | 849 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-5 | 909 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-6 | 957 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 1006 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-1 | 1068 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-2 | 1117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-3 | 1170 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-4 | 1219 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-5 | 1267 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-6 | 1326 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-7 | 1375 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-1 | 1441 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-2 | 1507 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-3 | 1573 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-4 | 1639 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-5 | 1689 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-6 | 1751 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-7 | 1817 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-1 | 1884 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-2 | 1947 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-3 | 2028 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-4 | 2105 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-5 | 2181 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-6 | 2262 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-7 | 2325 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 7-1 | 2405 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 7-2 | 2485 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 7-2 | 2486 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 1-3 | 152 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-4 | 212 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-1 | 272 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 2-2 | 333 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-3 | 392 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-4 | 438 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-5 | 495 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-6 | 541 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-1 | 638 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-3 | 757 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-4 | 821 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-5 | 884 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-5 | 885 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 3-6 | 935 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 3-7 | 985 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-3 | 1145 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-4 | 1198 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-5 | 1249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 4-7 | 1366 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-4 | 1625 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-5 | 1679 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 5-7 | 1812 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 6-1 | 1879 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 6-2 | 1945 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 6-2 | 1946 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| HIGH | Jogador 8 | 3-3 | 769 | TEXT_MOVE_OSCILLATION | Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados. |
| HIGH | Jogador 8 | 3-3 | 783 | TEXT_MOVE_OSCILLATION | Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados. |

## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- Alertas de posicionamento dependem de role/row nos dados; em tabuleiro achatado assume-se grade 4x7 com rows 0-1 na frontline, convenção a validar no Viewer.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
