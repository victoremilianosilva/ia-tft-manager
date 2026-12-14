<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **9**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3712**
- Achados: **252**
- CRITICAL: 0 | HIGH: 0 | MEDIUM: 2 | LOW: 250

### Reconciliação dos avisos de posicionamento

- Avisos nos logs completos: **424**
- Avisos dentro do trecho de ações ativas auditado: **250**
- Avisos fora do limite de ações ativas: **174**

Os achados TEXT_POSITION_WARNING consideram o trecho ativo delimitado pelas ações registradas no SQLite. Avisos posteriores continuam contabilizados como evidência textual, mas não são tratados como decisões da política.

## Metadados da sessão

- Match ID: 3b8c9e52-92ae-45a8-b2a4-02c9474e405b
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: 45fee2793a3f8b11bd747591cfd0791fad5592f6d96780e4d04d75d680126d11
- Policy: TFTPolicy | Action dims: [9, 5, 9, 28, 28, 28]
- Observation carrier: ['agent', 1] (dimensão 1; papel: neutral_scalar_carrier)
- Carrier no Engine: [8, 1] | Carrier esperado pelo checkpoint: 1 (validação: matched)
- Semantic state: tft.ppo.semantic-native-state.v9 v9 | numeric ['agent', 7960] | champion_ids ['agent', 42] | trait_ids ['agent', 42, 10]
- Semantic item blocks: {'components': ['agent', 10], 'inventory': ['agent', 9, 17], 'recipes': ['agent', 100, 17], 'inventory_target_fit': ['agent', 9, 37], 'recipe_target_fit': ['agent', 100, 37], 'anvil_state': ['agent', 3], 'anvil_options': ['agent', 9, 11]}
- Entrada do semantic encoder: 3559 | Dimensões verificadas: True | Origem da validação: checkpoint_training_run_manifest
- Sidecars estruturados descobertos: 0

- Decisões analisadas enquanto os jogadores estavam vivos: **2771**
- Entradas posteriores à eliminação ignoradas: **941**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 1 | 10 | 47 | 0 | 31 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 25 | 7 | 10 | 6 | 2 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 7 | 2 | 9 | 38 | 0 | 9 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings ativos/total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 98 | 26 | 12 | 45 | 0 | 0 | 6 | -0.0002 | 0 | 28/30 |
- Jogador 1 — ações por estratégia: None::BUY: 26, None::BUY_XP: 45, None::ITEM: 9, None::MOVE_BENCH: 5, None::MOVE_BOARD: 1, None::SELL: 12
- Jogador 1 — recompensas por ação: BUY: média 0.0008 (n=26), BUY_XP: média -0.0016 (n=45), ITEM: média 0.0000 (n=9), MOVE_BENCH: média 0.0060 (n=5), MOVE_BOARD: média 0.0000 (n=1), SELL: média 0.0000 (n=12)
| Jogador 2 | 40 | 2 | 0 | 5 | 21 | 1 | 11 | 0.0005 | 0 | 39/81 |
- Jogador 2 — ações por estratégia: None::BUY: 2, None::BUY_XP: 5, None::MOVE_BENCH: 2, None::MOVE_BOARD: 9, None::PASS: 1, None::REROLL: 21
- Jogador 2 — recompensas por ação: BUY: média 0.0050 (n=2), BUY_XP: média 0.0000 (n=5), MOVE_BENCH: média 0.0100 (n=2), MOVE_BOARD: média -0.0022 (n=9), PASS: média 0.0000 (n=1), REROLL: média 0.0005 (n=21)
| Jogador 3 | 102 | 21 | 9 | 49 | 0 | 0 | 5 | -0.0002 | 0 | 35/35 |
- Jogador 3 — ações por estratégia: None::BUY: 21, None::BUY_XP: 49, None::ITEM: 18, None::MOVE_BENCH: 5, None::SELL: 9
- Jogador 3 — recompensas por ação: BUY: média 0.0029 (n=21), BUY_XP: média -0.0027 (n=49), ITEM: média 0.0006 (n=18), MOVE_BENCH: média 0.0040 (n=5), SELL: média 0.0022 (n=9)
| Jogador 4 | 102 | 31 | 10 | 47 | 0 | 0 | 5 | 0.0009 | 0 | 30/30 |
- Jogador 4 — ações por estratégia: None::BUY: 31, None::BUY_XP: 47, None::ITEM: 9, None::MOVE_BENCH: 5, None::SELL: 10
- Jogador 4 — recompensas por ação: BUY: média 0.0045 (n=31), BUY_XP: média -0.0015 (n=47), ITEM: média -0.0011 (n=9), MOVE_BENCH: média 0.0040 (n=5), SELL: média 0.0010 (n=10)
| Jogador 5 | 60 | 12 | 2 | 29 | 0 | 0 | 8 | 0.0007 | 0 | 25/53 |
- Jogador 5 — ações por estratégia: None::BUY: 12, None::BUY_XP: 29, None::ITEM: 9, None::MOVE_BENCH: 2, None::MOVE_BOARD: 6, None::SELL: 2
- Jogador 5 — recompensas por ação: BUY: média 0.0033 (n=12), BUY_XP: média -0.0010 (n=29), ITEM: média 0.0022 (n=9), MOVE_BENCH: média 0.0100 (n=2), MOVE_BOARD: média 0.0000 (n=6), SELL: média -0.0050 (n=2)
| Jogador 6 | 40 | 2 | 0 | 10 | 18 | 1 | 7 | 0.0000 | 0 | 37/79 |
- Jogador 6 — ações por estratégia: None::BUY: 2, None::BUY_XP: 10, None::ITEM: 2, None::MOVE_BOARD: 7, None::PASS: 1, None::REROLL: 18
- Jogador 6 — recompensas por ação: BUY: média -0.0050 (n=2), BUY_XP: média 0.0000 (n=10), ITEM: média 0.0050 (n=2), MOVE_BOARD: média -0.0014 (n=7), PASS: média 0.0000 (n=1), REROLL: média 0.0006 (n=18)
| Jogador 7 | 70 | 9 | 1 | 38 | 0 | 0 | 13 | 0.0010 | 0 | 34/54 |
- Jogador 7 — ações por estratégia: None::BUY: 9, None::BUY_XP: 38, None::ITEM: 9, None::MOVE_BENCH: 5, None::MOVE_BOARD: 8, None::SELL: 1
- Jogador 7 — recompensas por ação: BUY: média 0.0056 (n=9), BUY_XP: média -0.0013 (n=38), ITEM: média 0.0056 (n=9), MOVE_BENCH: média 0.0000 (n=5), MOVE_BOARD: média 0.0025 (n=8), SELL: média 0.0000 (n=1)
| Jogador 8 | 43 | 2 | 0 | 24 | 0 | 0 | 13 | 0.0002 | 0 | 22/62 |
- Jogador 8 — ações por estratégia: None::BUY: 2, None::BUY_XP: 24, None::ITEM: 4, None::MOVE_BENCH: 1, None::MOVE_BOARD: 12
- Jogador 8 — recompensas por ação: BUY: média 0.0050 (n=2), BUY_XP: média -0.0013 (n=24), ITEM: média 0.0025 (n=4), MOVE_BENCH: média -0.0100 (n=1), MOVE_BOARD: média 0.0025 (n=12)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | 1-1 | 13:44:09 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 13:44:11 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 13:44:14 | COMPROU: Akali (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 13:44:18 | MOVE Bench -> Board: Akali (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 2 | 0 | — | — | 0.0300 |  |
| Jogador 1 | 1-2 | 13:44:21 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 13:44:26 | BUY XP | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-3 | 13:44:29 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 13:44:34 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Akali (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 13:44:37 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_TearOfTheGoddess -> Akali (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 13:44:42 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 13:44:44 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 13:44:49 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 13:44:52 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 13:44:58 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 2-3 | 13:45:00 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 13:45:05 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 13:45:08 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 13:45:13 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 13:45:16 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 13:45:18 | MOVE Bench -> Board: Krugue (i:6.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 13:45:24 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 13:45:27 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 13:45:32 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_BFSword -> Krugue (i:6.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 13:45:35 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 13:45:40 | COMPROU: Ezreal (Custo 4 \| i:8.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 13:45:43 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 13:45:49 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 13:45:51 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 13:45:57 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 13:46:00 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 13:46:05 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 13:46:08 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 13:46:13 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 13:46:16 | COMPROU: Xayah (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 13:46:21 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 13:46:24 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 13:46:30 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_BFSword -> Hecarim (i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 13:46:32 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NegatronCloak -> Hecarim (i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 13:46:38 | BUY XP | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-1 | 13:46:41 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 13:46:46 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-2 | 13:46:48 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 13:46:51 | VENDEU: Xayah (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 13:46:56 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-3 | 13:46:58 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 13:47:00 | VENDEU: Kayle (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 13:47:04 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-4 | 13:47:07 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 13:47:10 | MOVE Bench -> Board: Ezreal (i:8.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 13:47:15 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 13:47:17 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 13:47:20 | VENDEU: Teemo (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 13:47:26 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 13:47:29 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 13:47:33 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_ChainVest -> Hecarim (i:6.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 13:47:35 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NeedlesslyLargeRod -> Krugue (i:6.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 13:47:37 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 13:47:43 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 13:47:45 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 13:47:47 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 13:47:52 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 13:47:54 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 13:47:56 | VENDEU: Rengar (i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 13:48:01 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 5-3 | 13:48:04 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 13:48:10 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 13:48:13 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 13:48:20 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 13:48:22 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 13:48:24 | VENDEU: Grompe (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 13:48:28 | COMPROU: Lux (Custo 5 \| i:10.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 13:48:30 | COMPROU: Aphelios (Custo 4 \| i:8.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 13:48:32 | VENDEU: Vi (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 13:48:38 | EQUIP_FROM_INVENTORY: TFT_Item_TitansResolve -> Krugue (i:6.0) (tabuleiro slot 23) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 13:48:40 | COMPROU: Nidalee (Custo 4 \| i:8.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 13:48:41 | COMPROU: Nidalee (Custo 4 \| i:8.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 6-1 | 13:48:46 | COMPROU: Lux (Solar) (Custo 5 \| i:10.0) | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 6-1 | 13:48:49 | COMPROU: Akali (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 6-2 | 13:48:54 | COMPROU: Lux (Florescer) (Custo 5 \| i:10.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 13:48:56 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 13:48:57 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-2 | 13:49:00 | VENDEU: Akali (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-3 | 13:49:04 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-3 | 13:49:07 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-3 | 13:49:08 | VENDEU: Rek'Sai (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-4 | 13:49:12 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-4 | 13:49:14 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 6-4 | 13:49:16 | VENDEU: Teemo (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-5 | 13:49:20 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-5 | 13:49:22 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-5 | 13:49:24 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-6 | 13:49:28 | BUY XP | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 6-6 | 13:49:29 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-6 | 13:49:31 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-6 | 13:49:33 | VENDEU: Master Yi (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-7 | 13:49:37 | EQUIP_FROM_INVENTORY: TFT_Item_JeweledGauntlet -> Aphelios (i:8.0) (banco slot 1) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 6-7 | 13:49:39 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 6-7 | 13:49:40 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 13:44:09 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 1-1 | 13:44:11 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 1-1 | 13:44:14 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 13:44:18 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 13:44:21 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-3 | 13:44:26 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 13:44:29 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 1-4 | 13:44:34 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 13:44:37 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 2-1 | 13:44:42 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 13:44:44 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 13:44:49 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 13:44:52 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 2-3 | 13:44:58 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0200 |  |
| Jogador 2 | 2-3 | 13:45:00 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | -0.0200 |  |
| Jogador 2 | 2-4 | 13:45:05 | REROLL | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 13:45:08 | REROLL | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 13:45:13 | REROLL | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 13:45:16 | REROLL | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 13:45:18 | REROLL | None | — | 11 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 13:45:24 | REROLL | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 13:45:27 | REROLL | None | — | 15 | 1 | — | — | 0.0100 |  |
| Jogador 2 | 2-7 | 13:45:32 | REROLL | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 13:45:35 | REROLL | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 13:45:40 | REROLL | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 13:45:43 | REROLL | None | — | 24 | 1 | — | — | 0.0100 |  |
| Jogador 2 | 3-2 | 13:45:49 | REROLL | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 13:45:51 | REROLL | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 13:45:57 | REROLL | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 13:46:00 | REROLL | None | — | 37 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 3-4 | 13:46:05 | REROLL | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 13:46:08 | REROLL | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 13:46:13 | REROLL | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 13:46:16 | REROLL | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 13:46:21 | REROLL | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 13:46:24 | REROLL | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 13:46:30 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 71 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 13:46:32 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Vazio | None | — | 71 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-1 | 13:46:38 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 81 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-1 | 13:46:41 | MOVE Bench -> Board: Cassiopeia (i:6.0) <-> Kha'Zix (i:6.0) | None | — | 81 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 1-1 | 13:44:09 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-1 | 13:44:11 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0200 |  |
| Jogador 3 | 1-1 | 13:44:14 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-2 | 13:44:18 | COMPROU: Akali (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 13:44:21 | MOVE Bench -> Board: Akali (i:2.0) <-> Ornn (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 13:44:26 | BUY XP | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-3 | 13:44:29 | MOVE Bench -> Board: Ornn (i:2.0) <-> Akali (i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 13:44:34 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_BFSword -> Akali (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 13:44:37 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Akali (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 13:44:42 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-1 | 13:44:44 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 13:44:49 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 13:44:52 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 13:44:58 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 13:45:00 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 13:45:05 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 13:45:08 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 2-5 | 13:45:13 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 13:45:16 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 13:45:18 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 13:45:24 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 13:45:27 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 13:45:32 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_BFSword -> Akali (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 13:45:35 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 13:45:40 | BUY XP | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 3-1 | 13:45:43 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 13:45:49 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 3-2 | 13:45:51 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 13:45:57 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 13:46:00 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 13:46:05 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 13:46:08 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 13:46:13 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 13:46:16 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 3-6 | 13:46:21 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 13:46:24 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 3-7 | 13:46:30 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_ChainVest -> LeBlanc (i:4.0) | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 3-7 | 13:46:32 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_TearOfTheGoddess -> LeBlanc (i:4.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 13:46:38 | BUY XP | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 13:46:41 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 4-2 | 13:46:46 | COMPROU: Ezreal (Custo 4 \| i:8.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 13:46:48 | COMPROU: Sett (Custo 4 \| i:8.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 13:46:51 | COMPROU: Rubrivira (Custo 4 \| i:8.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 13:46:56 | COMPROU: Amumu (Custo 4 \| i:8.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 13:46:58 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 13:47:00 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 13:47:04 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 13:47:07 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 13:47:10 | VENDEU: LeBlanc (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 13:47:15 | EQUIP_FROM_INVENTORY: TFT_Item_TitansResolve -> Aronguejo (i:4.0) (tabuleiro slot 27) | None | — | 11 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 4-5 | 13:47:17 | EQUIP_FROM_INVENTORY: TFT_Item_Redemption -> Aronguejo (i:4.0) (tabuleiro slot 27) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 13:47:20 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 4-6 | 13:47:26 | BUY XP | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 13:47:29 | BUY XP | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 4-7 | 13:47:33 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_ChainVest -> Aronguejo (i:4.0) | None | — | 16 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 13:47:35 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Leona (i:2.0) | None | — | 16 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 13:47:37 | BUY XP | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 13:47:43 | BUY XP | None | — | 17 | 1 | — | — | -0.0100 |  |
| Jogador 3 | 5-1 | 13:47:45 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 13:47:47 | BUY XP | None | — | 9 | 1 | — | — | -0.0100 |  |
| Jogador 3 | 5-2 | 13:47:52 | BUY XP | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 13:47:54 | BUY XP | None | — | 11 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 13:47:56 | BUY XP | None | — | 7 | 1 | — | — | -0.0100 |  |
| Jogador 3 | 5-3 | 13:48:01 | BUY XP | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 13:48:04 | BUY XP | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 5-4 | 13:48:10 | BUY XP | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 5-4 | 13:48:13 | BUY XP | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 5-5 | 13:48:20 | BUY XP | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 13:48:22 | BUY XP | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 5-5 | 13:48:24 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 13:48:28 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 5-6 | 13:48:30 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 13:48:32 | VENDEU: Ezreal (i:8.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 13:48:38 | EQUIP_FROM_INVENTORY: TFT_Item_GuinsoosRageblade -> Leona (i:2.0) (banco slot 5) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 13:48:40 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 5-7 | 13:48:41 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 13:48:46 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 13:48:49 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 13:48:54 | VENDEU: Leona (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 13:48:56 | EQUIP_FROM_INVENTORY: TFT_Item_AdaptiveHelm -> Amumu (i:8.0) (banco slot 4) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 13:48:57 | EQUIP_FROM_INVENTORY: TFT_Item_GuinsoosRageblade -> Amumu (i:8.0) (banco slot 4) | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 6-2 | 13:49:00 | VENDEU: Vi (i:6.0) | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 6-3 | 13:49:04 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 6-3 | 13:49:07 | VENDEU: Amumu (i:8.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 6-3 | 13:49:08 | EQUIP_FROM_INVENTORY: TFT_Item_AdaptiveHelm -> Ornn (i:2.0) (tabuleiro slot 5) | None | — | 18 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 6-4 | 13:49:12 | EQUIP_FROM_INVENTORY: TFT_Item_GuinsoosRageblade -> Ornn (i:2.0) (tabuleiro slot 5) | None | — | 25 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 6-4 | 13:49:14 | COMPROU: Ahri (Custo 4 \| i:8.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 6-4 | 13:49:16 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 19 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 6-5 | 13:49:20 | VENDEU: Sett (i:8.0) | None | — | 30 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 6-5 | 13:49:22 | VENDEU: Aronguejo (i:8.0) | None | — | 35 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 6-5 | 13:49:24 | MOVE Bench -> Board: Rubrivira (i:8.0) <-> Vazio | None | — | 35 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 6-6 | 13:49:28 | EQUIP_FROM_INVENTORY: TFT_Item_TitansResolve -> Rubrivira (i:8.0) (tabuleiro slot 27) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 6-6 | 13:49:29 | EQUIP_FROM_INVENTORY: TFT_Item_Redemption -> Rubrivira (i:8.0) (tabuleiro slot 27) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 6-6 | 13:49:31 | EQUIP_FROM_INVENTORY: TFT_Item_NightHarvester -> Rubrivira (i:8.0) (tabuleiro slot 27) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 6-6 | 13:49:33 | COMPROU: Ahri (Custo 4 \| i:8.0) | None | — | 40 | 3 | — | — | 0.0100 |  |
| Jogador 3 | 6-7 | 13:49:37 | EQUIP_FROM_INVENTORY: TFT_Item_Deathblade -> Elise (i:4.0) (tabuleiro slot 26) | None | — | 50 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 6-7 | 13:49:39 | COMPROU: Gnar (Custo 5 \| i:10.0) | None | — | 45 | 4 | — | — | -0.0100 |  |
| Jogador 3 | 6-7 | 13:49:40 | COMPROU: Lux (Congregação das Bruxas) (Custo 5 \| i:10.0) | None | — | 40 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 7-1 | 13:49:45 | COMPROU: Gnar (Custo 5 \| i:10.0) | None | — | 45 | 4 | — | — | -0.0100 |  |
| Jogador 3 | 7-1 | 13:49:47 | COMPROU: Rubrivira (Custo 4 \| i:8.0) | None | — | 41 | 4 | — | — | 0.0100 |  |
| Jogador 3 | 7-1 | 13:49:48 | VENDEU: Ahri (i:8.0) | None | — | 45 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 7-1 | 13:49:50 | VENDEU: Rubrivira (i:8.0) | None | — | 49 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 13:44:09 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-1 | 13:44:11 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0200 |  |
| Jogador 4 | 1-1 | 13:44:14 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 13:44:18 | MOVE Bench -> Board: Camille (i:2.0) <-> Yorick (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 13:44:21 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 13:44:26 | BUY XP | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-3 | 13:44:29 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-4 | 13:44:34 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_GiantsBelt -> Camille (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 13:44:37 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Camille (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 13:44:42 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 2-1 | 13:44:44 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 13:44:49 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 13:44:52 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 13:44:58 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 13:45:00 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 13:45:05 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 13:45:08 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 13:45:13 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 13:45:16 | COMPROU: Rakan (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 2-5 | 13:45:18 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 13:45:24 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 13:45:27 | COMPROU: Rakan (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0200 |  |
| Jogador 4 | 2-7 | 13:45:32 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_BFSword -> Yunara (i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 13:45:35 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 13:45:40 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 13:45:43 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 13:45:49 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 13:45:51 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 3-3 | 13:45:57 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 3-3 | 13:46:00 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 13:46:05 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 4 | 0 | — | — | 0.0200 |  |
| Jogador 4 | 3-4 | 13:46:08 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 3-5 | 13:46:13 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 13:46:16 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 13:46:21 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 13:46:24 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 3-7 | 13:46:30 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_BFSword -> Yunara (i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 13:46:32 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Yunara (i:4.0) | None | — | 6 | 0 | — | — | -0.0200 |  |
| Jogador 4 | 4-1 | 13:46:38 | BUY XP | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 13:46:41 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 4-2 | 13:46:46 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 4-2 | 13:46:48 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 13:46:51 | VENDEU: Vi (i:12.0) | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 4-3 | 13:46:56 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 13:46:58 | BUY XP | None | — | 10 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 13:47:00 | BUY XP | None | — | 6 | 1 | — | — | -0.0100 |  |
| Jogador 4 | 4-4 | 13:47:04 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 4-4 | 13:47:07 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 13:47:10 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 13:47:15 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 13:47:17 | VENDEU: Tristana (i:6.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 13:47:20 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 13:47:26 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 13:47:29 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 4-7 | 13:47:33 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Camille (i:2.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 13:47:35 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_TearOfTheGoddess -> Vi (i:6.0) | None | — | 6 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 4-7 | 13:47:37 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 13:47:43 | COMPROU: Rubrivira (Custo 4 \| i:8.0) | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 5-1 | 13:47:45 | COMPROU: Sett (Custo 4 \| i:8.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 13:47:47 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 13:47:52 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 13:47:54 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 13:47:56 | VENDEU: Master Yi (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 13:48:01 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 5-3 | 13:48:04 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 13:48:10 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 5-4 | 13:48:13 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 13:48:20 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 13:48:22 | VENDEU: Elise (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 13:48:24 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 13:48:28 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 13:48:30 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 5-6 | 13:48:32 | VENDEU: Sejuani (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 13:48:38 | EQUIP_FROM_INVENTORY: TFT_Item_Quicksilver -> Rubrivira (i:8.0) (tabuleiro slot 27) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 13:48:40 | COMPROU: Rakan (Custo 1 \| i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 13:48:41 | COMPROU: Nidalee (Custo 4 \| i:8.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 13:48:46 | COMPROU: Lux (Custo 5 \| i:10.0) | None | — | 5 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 6-1 | 13:48:49 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 6-2 | 13:48:54 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 6-2 | 13:48:56 | COMPROU: Zyra (Custo 4 \| i:8.0) | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 6-2 | 13:48:57 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0200 |  |
| Jogador 4 | 6-2 | 13:49:00 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 13:49:04 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 13:49:07 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 13:49:08 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 13:49:12 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 13:49:14 | VENDEU: Aronguejo (i:8.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 13:49:16 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 13:49:20 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 13:49:22 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 13:49:24 | VENDEU: Rubrivirim (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-6 | 13:49:28 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-6 | 13:49:29 | VENDEU: Kha'Zix (i:6.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-6 | 13:49:31 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-6 | 13:49:33 | VENDEU: Teemo (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-7 | 13:49:37 | EQUIP_FROM_INVENTORY: TFT_Item_PowerGauntlet -> Rubrivira (i:8.0) (tabuleiro slot 27) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 6-7 | 13:49:39 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 6-7 | 13:49:40 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 7-1 | 13:49:45 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 7-1 | 13:49:47 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 7-1 | 13:49:48 | VENDEU: Kha'Zix (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 7-1 | 13:49:50 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 13:44:09 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 13:44:11 | VENDEU: Elise (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 13:44:14 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 1-2 | 13:44:18 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0200 |  |
| Jogador 5 | 1-2 | 13:44:21 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 13:44:26 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 13:44:29 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 13:44:34 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_BFSword -> Rek'Sai (i:2.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 1-4 | 13:44:37 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_GiantsBelt -> Rek'Sai (i:2.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 2-1 | 13:44:42 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 5 | 2-1 | 13:44:44 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 13:44:49 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 13:44:52 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 13:44:58 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 13:45:00 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Yorick (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 13:45:05 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 13:45:08 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 13:45:13 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 13:45:16 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 2-5 | 13:45:18 | MOVE Bench -> Board: Elise (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 13:45:24 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 13:45:27 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 2-7 | 13:45:32 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_ChainVest -> Elise (i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 13:45:35 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 3-1 | 13:45:40 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 5 | 3-1 | 13:45:43 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 13:45:49 | COMPROU: Azir (Custo 3 \| i:6.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 13:45:51 | COMPROU: Ahri (Custo 4 \| i:8.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 13:45:57 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 13:46:00 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 13:46:05 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 13:46:08 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 3-5 | 13:46:13 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 13:46:16 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 13:46:21 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 13:46:24 | VENDEU: Rek'Sai (i:4.0) | None | — | 4 | 0 | — | — | -0.0100 |  |
| Jogador 5 | 3-7 | 13:46:30 | EQUIP_FROM_INVENTORY: TFT_Item_InfinityEdge -> Elise (i:4.0) (tabuleiro slot 23) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 13:46:32 | EQUIP_FROM_INVENTORY: TFT_Item_Leviathan -> Elise (i:4.0) (tabuleiro slot 23) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 13:46:38 | BUY XP | None | — | 12 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 13:46:41 | BUY XP | None | — | 8 | 1 | — | — | -0.0100 |  |
| Jogador 5 | 4-2 | 13:46:46 | BUY XP | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 13:46:48 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 5 | 4-2 | 13:46:51 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 13:46:56 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 13:46:58 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 13:47:00 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Ahri (i:8.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 13:47:04 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 13:47:07 | MOVE Board -> Board: Ahri (i:8.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 13:47:10 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Yorick (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 13:47:15 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 13:47:17 | MOVE Board -> Board: Azir (i:6.0) <-> Vazio | None | — | 3 | 0 | — | — | -0.0100 |  |
| Jogador 5 | 4-5 | 13:47:20 | MOVE Board -> Board: Azir (i:6.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-6 | 13:47:26 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-6 | 13:47:29 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 13:47:33 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_ChainVest -> Yorick (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 13:47:35 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_GiantsBelt -> Yorick (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 13:47:37 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 13:47:43 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 13:47:45 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 13:47:47 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-1 | 13:44:09 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-1 | 13:44:11 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 1-1 | 13:44:14 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 13:44:18 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 13:44:21 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-3 | 13:44:26 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 1-3 | 13:44:29 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-4 | 13:44:34 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 13:44:37 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Cascalho (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 13:44:42 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 13:44:44 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 13:44:49 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 13:44:52 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_TearOfTheGoddess -> Cascalho (i:2.0) | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 2-3 | 13:44:58 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 13:45:00 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 13:45:05 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 13:45:08 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 2-5 | 13:45:13 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 13:45:16 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 13:45:18 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 13:45:24 | REROLL | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 13:45:27 | REROLL | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 2-7 | 13:45:32 | REROLL | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 13:45:35 | REROLL | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 13:45:40 | REROLL | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 13:45:43 | REROLL | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 13:45:49 | REROLL | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 13:45:51 | REROLL | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 13:45:57 | REROLL | None | — | 13 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 3-3 | 13:46:00 | REROLL | None | — | 11 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 3-4 | 13:46:05 | REROLL | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 13:46:08 | REROLL | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 13:46:13 | REROLL | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 13:46:16 | REROLL | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 13:46:21 | REROLL | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 13:46:24 | REROLL | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 13:46:30 | REROLL | None | — | 26 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 13:46:32 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 23 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 13:46:38 | REROLL | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 13:46:41 | COMPROU: Gnar (Custo 5 \| i:10.0) | None | — | 25 | 2 | — | — | -0.0100 |  |
| Jogador 7 | 1-1 | 13:44:09 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-1 | 13:44:11 | MOVE Bench -> Board: Varus (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 1-1 | 13:44:14 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-2 | 13:44:18 | MOVE Board -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-2 | 13:44:21 | COMPROU: Akali (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-3 | 13:44:26 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 13:44:29 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 13:44:34 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_ChainVest -> Akali (i:2.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-4 | 13:44:37 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Akali (i:2.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-1 | 13:44:42 | BUY XP | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 13:44:44 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 13:44:49 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 13:44:52 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-3 | 13:44:58 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 13:45:00 | MOVE Board -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-4 | 13:45:05 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 13:45:08 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 13:45:13 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 13:45:16 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-5 | 13:45:18 | MOVE Bench -> Board: Shen (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 13:45:24 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 13:45:27 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 13:45:32 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NeedlesslyLargeRod -> Shen (i:4.0) | None | — | 6 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-7 | 13:45:35 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 13:45:40 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 13:45:43 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 13:45:49 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 13:45:51 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 13:45:57 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 3-3 | 13:46:00 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 13:46:05 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 3-4 | 13:46:08 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 13:46:13 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 13:46:16 | MOVE Board -> Board: Shen (i:4.0) <-> Akali (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 13:46:21 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 13:46:24 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 13:46:30 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_ChainVest -> Shen (i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 13:46:32 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NegatronCloak -> Shen (i:4.0) | None | — | 6 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 4-1 | 13:46:38 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 4-1 | 13:46:41 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 13:46:46 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 13:46:48 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 13:46:51 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 4-3 | 13:46:56 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 13:46:58 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 13:47:00 | MOVE Bench -> Board: Yunara (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 13:47:04 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 13:47:07 | MOVE Board -> Board: Akali (i:2.0) <-> Shen (i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 13:47:10 | MOVE Board -> Board: Shen (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 4-5 | 13:47:15 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 13:47:17 | COMPROU: Hecarim (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 13:47:20 | MOVE Bench -> Board: Hecarim (i:6.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 13:47:26 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 13:47:29 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 13:47:33 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_ChainVest -> Shen (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 13:47:35 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_TearOfTheGoddess -> Shen (i:4.0) | None | — | 5 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 4-7 | 13:47:37 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 13:47:43 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 13:47:45 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 13:47:47 | VENDEU: Kobuko (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 13:47:52 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 13:47:54 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 5-2 | 13:47:56 | MOVE Bench -> Board: Shen (i:8.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 5-3 | 13:48:01 | EQUIP_FROM_INVENTORY: TFT_Item_TitansResolve -> Akali (i:2.0) (tabuleiro slot 5) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 13:48:04 | EQUIP_FROM_INVENTORY: TFT_Item_SpectralGauntlet -> Yunara (i:4.0) (tabuleiro slot 24) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 13:48:10 | BUY XP | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 5-4 | 13:48:13 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 13:48:20 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 5-5 | 13:48:22 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 13:48:24 | MOVE Board -> Board: Yunara (i:4.0) <-> Akali (i:2.0) | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 1-1 | 13:44:09 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-1 | 13:44:11 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 1-1 | 13:44:14 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 13:44:18 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-2 | 13:44:21 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-3 | 13:44:26 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 13:44:29 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 13:44:34 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Veigar (i:2.0) | None | — | 6 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-4 | 13:44:37 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_TearOfTheGoddess -> Veigar (i:2.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 13:44:42 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 2-1 | 13:44:44 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 13:44:49 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 13:44:52 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 13:44:58 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 13:45:00 | MOVE Board -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 3 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 2-4 | 13:45:05 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 13:45:08 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 13:45:13 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 13:45:16 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0200 |  |
| Jogador 8 | 2-5 | 13:45:18 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 13:45:24 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 13:45:27 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 13:45:32 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 13:45:35 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_RecurveBow -> Rakan (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 13:45:40 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 13:45:43 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 13:45:49 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 13:45:51 | MOVE Board -> Board: Grompe (i:4.0) <-> Vazio | None | — | 3 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 3-3 | 13:45:57 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 13:46:00 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 13:46:05 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 13:46:08 | MOVE Board -> Board: Grompe (i:4.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 3-5 | 13:46:13 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 13:46:16 | MOVE Board -> Board: Rakan (i:2.0) <-> Grompe (i:4.0) | None | — | 3 | 0 | — | — | -0.0200 |  |
| Jogador 8 | 3-6 | 13:46:21 | MOVE Board -> Board: Grompe (i:4.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 3-6 | 13:46:24 | MOVE Board -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 8 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 3-7 | 13:46:30 | BUY XP | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 3-7 | 13:46:32 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 13:46:38 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 4-1 | 13:46:41 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 13:46:46 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 13:46:48 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 13:46:51 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_BFSword -> Grompe (i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings ativos/totais |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 40 | 40 | 200 | 40 | 18 | 98 | 0 | 28/30 |
| Jogador 2 | 20 | 41 | 205 | 20 | 16 | 40 | 0 | 39/81 |
| Jogador 3 | 41 | 41 | 205 | 41 | 21 | 102 | 0 | 35/35 |
| Jogador 4 | 41 | 41 | 205 | 41 | 18 | 102 | 0 | 30/30 |
| Jogador 5 | 27 | 27 | 135 | 27 | 17 | 60 | 0 | 25/53 |
| Jogador 6 | 20 | 38 | 190 | 20 | 12 | 40 | 0 | 37/79 |
| Jogador 7 | 31 | 31 | 155 | 31 | 17 | 70 | 0 | 34/54 |
| Jogador 8 | 21 | 21 | 105 | 21 | 11 | 43 | 0 | 22/62 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 98 | 98 | 98 | 0 | 89 | 0 | 98 | 98 | 98 | 26/12 |
| Jogador 2 | 40 | 40 | 40 | 0 | 40 | 0 | 40 | 40 | 40 | 2/0 |
| Jogador 3 | 102 | 102 | 102 | 0 | 84 | 0 | 102 | 102 | 102 | 21/11 |
| Jogador 4 | 102 | 102 | 102 | 0 | 93 | 0 | 102 | 102 | 102 | 31/18 |
| Jogador 5 | 60 | 60 | 60 | 0 | 51 | 0 | 60 | 60 | 60 | 12/6 |
| Jogador 6 | 40 | 40 | 40 | 0 | 38 | 0 | 40 | 40 | 40 | 2/0 |
| Jogador 7 | 70 | 70 | 70 | 0 | 61 | 0 | 70 | 70 | 70 | 9/3 |
| Jogador 8 | 43 | 43 | 43 | 0 | 39 | 0 | 43 | 43 | 43 | 2/0 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb / -— |
| Jogador 1 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0032534156925976276 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +2718f555-b782-4fea-a68f-31395ad34232 / -— |
| Jogador 1 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.025969672948122025 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 7 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0002246611111331731 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 9 | BUY_XP | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006693654228001833 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 4 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +6465b229-8025-4e7d-94de-1cd49fa76167 / -— |
| Jogador 1 | 2-1 | 12 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0010916494065895677 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 13 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.004714650567620993 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 15 | BUY_XP | UNKNOWN | 94.0 | 4 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 16 | BUY_XP | UNKNOWN | 94.0 | 5 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 18 | BUY_XP | UNKNOWN | 94.0 | 5 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 19 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0034736618399620056 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 21 | BUY_XP | UNKNOWN | 94.0 | 5 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 22 | BUY_XP | UNKNOWN | 94.0 | 5 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 24 | BUY_XP | UNKNOWN | 94.0 | 6 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 25 | BUY_XP | UNKNOWN | 94.0 | 6 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 27 | BUY_XP | UNKNOWN | 94.0 | 6 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 28 | BUY | UNKNOWN | 94.0 | 6 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +924e5b6b-e429-4c01-9241-bd06cb88464d / -— |
| Jogador 1 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 94.0 | 6 | 0 | 0 | 8.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00017281384498346597 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 31 | BUY | UNKNOWN | 87.0 | 6 | 5 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a2f987f8-01d6-4463-9ab4-f96c9b6f067b / -— |
| Jogador 1 | 2-7 | 32 | BUY | UNKNOWN | 87.0 | 6 | 3 | 0 | 14.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +dc83202b-476c-4438-90aa-a615b764b7e4 / -— |
| Jogador 1 | 3-1 | 34 | CRAFT_AND_EQUIP | UNKNOWN | 87.0 | 6 | 6 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0017823204398155212 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 35 | BUY | UNKNOWN | 87.0 | 6 | 6 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +f0f7bd0a-19e6-44d8-a0e2-e4e4dc2b9e68 / -— |
| Jogador 1 | 3-2 | 37 | BUY | UNKNOWN | 77.0 | 6 | 9 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +952adeb2-fe24-47af-9748-5131b91dcc06 / -— |
| Jogador 1 | 3-2 | 38 | BUY | UNKNOWN | 77.0 | 6 | 5 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +31c30451-3999-47b1-8bcf-77e137137b2a / -— |
| Jogador 1 | 3-3 | 40 | BUY | UNKNOWN | 77.0 | 6 | 8 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c5a8f36d-74b1-4944-a3db-bfb601a89b59 / -— |
| Jogador 1 | 3-3 | 41 | BUY | UNKNOWN | 77.0 | 6 | 5 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b5cec20a-0619-4060-9f1b-e72942ac34dd / -— |
| Jogador 1 | 3-4 | 43 | BUY_XP | UNKNOWN | 77.0 | 6 | 9 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017800724599510431 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 44 | BUY_XP | UNKNOWN | 77.0 | 6 | 5 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017800724599510431 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 46 | BUY_XP | UNKNOWN | 77.0 | 7 | 7 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 47 | BUY | UNKNOWN | 77.0 | 7 | 3 | 0 | 18.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1d7ccf69-9aaa-4f0c-81ed-a94ef995d915 / -— |
| Jogador 1 | 3-6 | 49 | BUY_XP | UNKNOWN | 65.0 | 7 | 5 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001251831534318626 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 50 | BUY | UNKNOWN | 65.0 | 7 | 1 | 0 | 24.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ef54ddfd-f436-4813-9585-cb652488ffa3 / -— |
| Jogador 1 | 3-7 | 52 | BUY_XP | UNKNOWN | 65.0 | 7 | 6 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012205454986542463 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 53 | BUY | UNKNOWN | 65.0 | 7 | 2 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +7dfeef88-7e1d-43b8-b012-017278ec61dc / -— |
| Jogador 1 | 4-1 | 55 | CRAFT_AND_EQUIP | UNKNOWN | 65.0 | 7 | 5 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.004250143654644489 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 56 | CRAFT_AND_EQUIP | UNKNOWN | 65.0 | 7 | 5 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.004866673611104488 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 58 | BUY_XP | UNKNOWN | 65.0 | 7 | 12 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008740721270442009 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 59 | BUY_XP | UNKNOWN | 65.0 | 7 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012592789717018604 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 61 | BUY_XP | UNKNOWN | 65.0 | 7 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008751573041081429 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 62 | BUY_XP | UNKNOWN | 65.0 | 7 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012484267354011536 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 63 | SELL | UNKNOWN | 65.0 | 7 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ef54ddfd-f436-4813-9585-cb652488ffa3 |
| Jogador 1 | 4-4 | 65 | BUY_XP | UNKNOWN | 65.0 | 7 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008762426674365997 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 66 | BUY_XP | UNKNOWN | 65.0 | 7 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012375732185319066 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 67 | SELL | UNKNOWN | 65.0 | 7 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -dc83202b-476c-4438-90aa-a615b764b7e4 |
| Jogador 1 | 4-5 | 69 | BUY_XP | UNKNOWN | 65.0 | 7 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008762426674365997 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 70 | BUY_XP | UNKNOWN | 65.0 | 7 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011288082459941506 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 71 | MOVE_BENCH | UNKNOWN | 65.0 | 8 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001868687686510384 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 73 | BUY_XP | UNKNOWN | 53.0 | 8 | 8 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011273700511083007 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 74 | BUY_XP | UNKNOWN | 53.0 | 8 | 4 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011273700511083007 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 75 | SELL | UNKNOWN | 53.0 | 8 | 0 | 0 | 32.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -7dfeef88-7e1d-43b8-b012-017278ec61dc |
| Jogador 1 | 4-7 | 77 | BUY_XP | UNKNOWN | 41.0 | 8 | 8 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001198936952278018 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 78 | BUY_XP | UNKNOWN | 41.0 | 8 | 4 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001198936952278018 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 41.0 | 8 | 6 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0015665726969018579 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 41.0 | 8 | 6 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.003178543644025922 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 82 | BUY_XP | UNKNOWN | 41.0 | 8 | 6 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012457417324185371 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 84 | BUY_XP | UNKNOWN | 24.0 | 8 | 8 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013432158157229424 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 85 | BUY_XP | UNKNOWN | 24.0 | 8 | 4 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013432158157229424 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 86 | SELL | UNKNOWN | 24.0 | 8 | 0 | 0 | 32.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -31c30451-3999-47b1-8bcf-77e137137b2a |
| Jogador 1 | 5-3 | 88 | BUY_XP | UNKNOWN | 24.0 | 8 | 9 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013432158157229424 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 89 | BUY_XP | UNKNOWN | 24.0 | 8 | 5 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013432158157229424 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 90 | SELL | UNKNOWN | 24.0 | 8 | 1 | 0 | 32.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -c5a8f36d-74b1-4944-a3db-bfb601a89b59 |
| Jogador 1 | 5-4 | 92 | BUY_XP | UNKNOWN | 7.0 | 8 | 10 | 1 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008601135574281216 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 93 | BUY_XP | UNKNOWN | 7.0 | 8 | 6 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001398864551447332 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 95 | BUY_XP | UNKNOWN | 7.0 | 8 | 8 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001398864551447332 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 96 | BUY_XP | UNKNOWN | 7.0 | 8 | 4 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001398864551447332 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 98 | BUY_XP | UNKNOWN | 7.0 | 9 | 6 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001357131521217525 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 99 | BUY | UNKNOWN | 7.0 | 9 | 2 | 0 | 38.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ffd44f6f-388e-4792-ae4f-77f2faa3e95f / -— |
| Jogador 1 | 5-6 | 100 | SELL | UNKNOWN | 7.0 | 9 | 0 | 0 | 38.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -ffd44f6f-388e-4792-ae4f-77f2faa3e95f |
| Jogador 1 | 5-7 | 102 | BUY | UNKNOWN | 7.0 | 9 | 9 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +80241b75-9eb3-4b89-a754-8df65ec59786 / -— |
| Jogador 1 | 5-7 | 103 | BUY | UNKNOWN | 7.0 | 9 | 4 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6875f839-cf68-443f-9776-887087b375d3 / -— |
| Jogador 1 | 5-7 | 104 | SELL | UNKNOWN | 7.0 | 9 | 0 | 0 | 38.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -1d7ccf69-9aaa-4f0c-81ed-a94ef995d915 |
| Jogador 1 | 6-1 | 106 | EQUIP_FROM_INVENTORY | UNKNOWN | 7.0 | 9 | 9 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.003704114118590951 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-1 | 107 | BUY | UNKNOWN | 7.0 | 9 | 9 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b5e5c8e4-7fb5-4b4b-b284-f0794e78eadc / -— |
| Jogador 1 | 6-1 | 108 | BUY | UNKNOWN | 7.0 | 9 | 5 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +ee093d10-ed4b-4e0e-8e0a-37247f9aa517 / -— |
| Jogador 1 | 6-2 | 110 | BUY | UNKNOWN | 7.0 | 9 | 7 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006408726796507835 | 0.0 | 0.0 | +533790d1-aca6-417d-b163-b0bda70d1500 / -— |
| Jogador 1 | 6-2 | 111 | BUY | UNKNOWN | 7.0 | 9 | 2 | 0 | 38.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +0366f83c-b9d4-47c2-aa5e-4dc1021bd201 / -— |
| Jogador 1 | 6-3 | 113 | BUY | UNKNOWN | 7.0 | 9 | 8 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +60290b49-92fb-48d4-a657-26afd1f3f662 / -— |
| Jogador 1 | 6-3 | 114 | BUY | UNKNOWN | 7.0 | 9 | 3 | 0 | 38.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c90020e9-0dbe-415a-8745-059dc5d8163f / -— |
| Jogador 1 | 6-3 | 115 | BUY | UNKNOWN | 7.0 | 9 | 1 | 0 | 38.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +23191bf1-a03a-47ab-aa04-1a5b6d86b445 / -— |
| Jogador 1 | 6-3 | 116 | SELL | UNKNOWN | 7.0 | 9 | 0 | 0 | 38.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0010000000474974513 | 0.0 | 0.0 | +— / -0366f83c-b9d4-47c2-aa5e-4dc1021bd201 |
| Jogador 1 | 6-4 | 118 | BUY_XP | UNKNOWN | 7.0 | 9 | 7 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013888051034882665 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-4 | 119 | BUY | UNKNOWN | 7.0 | 9 | 3 | 0 | 38.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1505b8ee-8c59-40ae-b774-fdce1230b8ef / -— |
| Jogador 1 | 6-4 | 120 | SELL | UNKNOWN | 7.0 | 9 | 0 | 0 | 38.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -23191bf1-a03a-47ab-aa04-1a5b6d86b445 |
| Jogador 1 | 6-5 | 122 | BUY_XP | UNKNOWN | 7.0 | 9 | 7 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013888051034882665 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-5 | 123 | BUY | UNKNOWN | 7.0 | 9 | 3 | 0 | 38.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +c339a5f7-66d9-4d5f-b331-4bac23a83a4a / -— |
| Jogador 1 | 6-5 | 124 | SELL | UNKNOWN | 7.0 | 9 | 0 | 0 | 38.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -c90020e9-0dbe-415a-8745-059dc5d8163f |
| Jogador 1 | 6-6 | 126 | BUY_XP | UNKNOWN | 7.0 | 9 | 9 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013791818637400866 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-6 | 127 | BUY_XP | UNKNOWN | 7.0 | 9 | 5 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013791818637400866 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-6 | 128 | SELL | UNKNOWN | 7.0 | 9 | 1 | 0 | 38.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -1505b8ee-8c59-40ae-b774-fdce1230b8ef |
| Jogador 1 | 6-7 | 130 | BUY_XP | UNKNOWN | 7.0 | 9 | 12 | 1 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008630442433059216 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-7 | 131 | BUY_XP | UNKNOWN | 7.0 | 9 | 8 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013695574598386884 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-7 | 132 | BUY_XP | UNKNOWN | 7.0 | 9 | 4 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013695574598386884 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 6-7 | 133 | SELL | UNKNOWN | 7.0 | 9 | 0 | 0 | 38.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -c339a5f7-66d9-4d5f-b331-4bac23a83a4a |
| Jogador 1 | 7-1 | 135 | EQUIP_FROM_INVENTORY | UNKNOWN | 7.0 | 9 | 10 | 1 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.004132376983761787 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 7-1 | 136 | BUY_XP | UNKNOWN | 7.0 | 9 | 10 | 1 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008580933324992657 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 7-1 | 137 | BUY_XP | UNKNOWN | 7.0 | 9 | 6 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014190671499818563 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.005437225103378296 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.011232942342758179 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 6 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.009610015898942947 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002560095163062215 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 10 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.012140242382884026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 12 | BUY_XP | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007222618442028761 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 15 | BUY_XP | UNKNOWN | 95.0 | 5 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 16 | BUY_XP | UNKNOWN | 95.0 | 5 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 18 | BUY_XP | UNKNOWN | 89.0 | 5 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 19 | MOVE_BOARD | UNKNOWN | 89.0 | 5 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.012439919635653496 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 21 | MOVE_BOARD | UNKNOWN | 83.0 | 5 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.023107612505555153 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 22 | MOVE_BOARD | UNKNOWN | 83.0 | 5 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021027881652116776 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 24 | REROLL | UNKNOWN | 83.0 | 5 | 14 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 25 | REROLL | UNKNOWN | 83.0 | 5 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 27 | REROLL | UNKNOWN | 77.0 | 6 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 28 | REROLL | UNKNOWN | 77.0 | 6 | 15 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 29 | REROLL | UNKNOWN | 77.0 | 6 | 13 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 31 | REROLL | UNKNOWN | 69.0 | 6 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 32 | REROLL | UNKNOWN | 69.0 | 6 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.010664321482181549 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 34 | REROLL | UNKNOWN | 69.0 | 6 | 23 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 35 | REROLL | UNKNOWN | 69.0 | 6 | 21 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 37 | REROLL | UNKNOWN | 62.0 | 6 | 28 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 38 | REROLL | UNKNOWN | 62.0 | 6 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.011258182115852833 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 40 | REROLL | UNKNOWN | 53.0 | 6 | 34 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 41 | REROLL | UNKNOWN | 53.0 | 6 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 43 | REROLL | UNKNOWN | 40.0 | 6 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.001972242956981063 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 44 | REROLL | UNKNOWN | 40.0 | 6 | 39 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.011972242966294289 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 46 | REROLL | UNKNOWN | 40.0 | 6 | 48 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 47 | REROLL | UNKNOWN | 40.0 | 6 | 46 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 49 | REROLL | UNKNOWN | 31.0 | 6 | 56 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 50 | REROLL | UNKNOWN | 31.0 | 6 | 54 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 52 | REROLL | UNKNOWN | 19.0 | 6 | 65 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 53 | REROLL | UNKNOWN | 19.0 | 6 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 55 | BUY | UNKNOWN | 19.0 | 6 | 74 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +31ea6d79-501d-4f2a-821d-7058334be82f / -— |
| Jogador 2 | 4-1 | 56 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 71 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01193692535161972 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 58 | BUY | UNKNOWN | 5.0 | 6 | 84 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +b0c1aba5-b1bd-48df-abec-19efa8e49d6d / -— |
| Jogador 2 | 4-2 | 59 | MOVE_BENCH | UNKNOWN | 5.0 | 6 | 81 | 5 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005331738386303186 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.015229777432978153 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +a2b0aea9-c490-401d-ac4e-d2165a3edb8b / -— |
| Jogador 3 | 1-3 | 6 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004818472545593977 | 0.0 | 0.0 | +5f61fad0-e2c4-4bef-add4-0eab1d93b4df / -— |
| Jogador 3 | 1-3 | 7 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.001285431208088994 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 9 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006693654228001833 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 12 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0008638654835522175 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 13 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0028949372936040163 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 15 | BUY_XP | UNKNOWN | 100.0 | 4 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 16 | BUY_XP | UNKNOWN | 100.0 | 5 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 18 | BUY_XP | UNKNOWN | 100.0 | 5 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 19 | BUY_XP | UNKNOWN | 100.0 | 5 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 21 | BUY_XP | UNKNOWN | 100.0 | 5 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 22 | BUY_XP | UNKNOWN | 100.0 | 6 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 24 | BUY_XP | UNKNOWN | 100.0 | 6 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 25 | BUY | UNKNOWN | 100.0 | 6 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +03a4a455-ebf6-4587-8ab3-acd2b1038822 / -— |
| Jogador 3 | 2-6 | 27 | BUY_XP | UNKNOWN | 100.0 | 6 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 28 | BUY | UNKNOWN | 100.0 | 6 | 3 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +53312511-4e10-4904-82c0-8a8e69c039cd / -— |
| Jogador 3 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 1 | 0 | 12.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00021261895017232746 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 31 | BUY_XP | UNKNOWN | 100.0 | 6 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0015609946567565203 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 32 | BUY_XP | UNKNOWN | 100.0 | 6 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0015609946567565203 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 34 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 6 | 8 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.003782320534810424 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 35 | BUY_XP | UNKNOWN | 100.0 | 6 | 8 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 37 | BUY_XP | UNKNOWN | 100.0 | 6 | 13 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.008661899715662003 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 38 | BUY_XP | UNKNOWN | 100.0 | 7 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 40 | BUY_XP | UNKNOWN | 89.0 | 7 | 10 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 41 | BUY_XP | UNKNOWN | 89.0 | 7 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 43 | BUY_XP | UNKNOWN | 78.0 | 7 | 8 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 44 | BUY_XP | UNKNOWN | 78.0 | 7 | 4 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 46 | BUY_XP | UNKNOWN | 78.0 | 7 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 47 | BUY | UNKNOWN | 78.0 | 7 | 2 | 0 | 16.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +5637ca02-9946-4d1a-9679-e5c316ef566b / -— |
| Jogador 3 | 3-6 | 49 | BUY_XP | UNKNOWN | 78.0 | 7 | 6 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.001152722747065127 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 50 | BUY | UNKNOWN | 78.0 | 7 | 2 | 0 | 20.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.005015104543417692 | 0.0 | 0.0 | +dfeacd3b-22c2-4ca5-a90e-c87b79d58ce7 / -— |
| Jogador 3 | 3-7 | 52 | BUY_XP | UNKNOWN | 78.0 | 7 | 7 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011422841344028711 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 53 | BUY | UNKNOWN | 78.0 | 7 | 3 | 0 | 20.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +29a44465-8a09-49e7-abfc-a27e987543f1 / -— |
| Jogador 3 | 4-1 | 55 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 7 | 7 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0056079355999827385 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 56 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 7 | 7 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0034114625304937363 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 58 | BUY_XP | UNKNOWN | 78.0 | 7 | 14 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011778558837249875 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 59 | BUY_XP | UNKNOWN | 78.0 | 7 | 10 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008822144009172916 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 61 | BUY | UNKNOWN | 78.0 | 8 | 13 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004172170534729958 | 0.0 | 0.0 | +5754c4b4-0a7d-49e5-93e4-b144c3090a41 / -— |
| Jogador 3 | 4-3 | 62 | BUY | UNKNOWN | 78.0 | 8 | 9 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +91966802-adc2-46d2-9e7e-194283bca85c / -— |
| Jogador 3 | 4-3 | 63 | BUY | UNKNOWN | 78.0 | 8 | 5 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ecf369a7-649e-45fe-ad90-8f29e1714fe6 / -— |
| Jogador 3 | 4-4 | 65 | BUY | UNKNOWN | 78.0 | 8 | 9 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +678a6f43-ca48-46c9-8c5b-6790493f4841 / -— |
| Jogador 3 | 4-4 | 66 | BUY_XP | UNKNOWN | 78.0 | 8 | 5 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000952715752646327 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 67 | BUY | UNKNOWN | 78.0 | 8 | 1 | 0 | 24.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +89ef75a2-6ac2-4c6c-b2b8-492aec985a01 / -— |
| Jogador 3 | 4-5 | 69 | BUY_XP | UNKNOWN | 78.0 | 8 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000952715752646327 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 70 | BUY | UNKNOWN | 78.0 | 8 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +6c338d19-b3d3-49a7-b61e-4732249ee457 / -— |
| Jogador 3 | 4-5 | 71 | SELL | UNKNOWN | 78.0 | 8 | 0 | 0 | 24.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -29a44465-8a09-49e7-abfc-a27e987543f1 |
| Jogador 3 | 4-6 | 73 | EQUIP_FROM_INVENTORY | UNKNOWN | 78.0 | 8 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.005348712671548128 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 74 | EQUIP_FROM_INVENTORY | UNKNOWN | 78.0 | 8 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.004779919981956482 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 75 | BUY_XP | UNKNOWN | 78.0 | 8 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009047283791005611 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 77 | BUY_XP | UNKNOWN | 78.0 | 8 | 16 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000952715752646327 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 78 | BUY_XP | UNKNOWN | 78.0 | 8 | 12 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009047283791005611 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 8 | 16 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0017960641998797655 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 78.0 | 8 | 16 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0029634302482008934 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 82 | BUY_XP | UNKNOWN | 78.0 | 8 | 16 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009899706346914172 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 84 | BUY_XP | UNKNOWN | 78.0 | 8 | 21 | 2 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009010029025375843 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 85 | BUY_XP | UNKNOWN | 78.0 | 8 | 17 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009899706346914172 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 86 | BUY_XP | UNKNOWN | 78.0 | 8 | 13 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009010029025375843 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 88 | BUY_XP | UNKNOWN | 78.0 | 8 | 19 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009899706346914172 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 89 | BUY_XP | UNKNOWN | 78.0 | 8 | 15 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009899706346914172 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 90 | BUY_XP | UNKNOWN | 78.0 | 8 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009010029025375843 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-4 | 92 | BUY_XP | UNKNOWN | 78.0 | 8 | 16 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009899706346914172 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-4 | 93 | BUY_XP | UNKNOWN | 78.0 | 9 | 12 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 95 | BUY_XP | UNKNOWN | 78.0 | 9 | 16 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 96 | BUY_XP | UNKNOWN | 78.0 | 9 | 12 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 98 | BUY_XP | UNKNOWN | 78.0 | 9 | 17 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 99 | BUY_XP | UNKNOWN | 78.0 | 9 | 13 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 100 | BUY_XP | UNKNOWN | 78.0 | 9 | 9 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 102 | BUY_XP | UNKNOWN | 63.0 | 9 | 10 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 103 | BUY_XP | UNKNOWN | 63.0 | 9 | 6 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 104 | SELL | UNKNOWN | 63.0 | 9 | 2 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -5754c4b4-0a7d-49e5-93e4-b144c3090a41 |
| Jogador 3 | 6-1 | 106 | EQUIP_FROM_INVENTORY | UNKNOWN | 63.0 | 9 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.0024275570176541805 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 107 | BUY_XP | UNKNOWN | 63.0 | 9 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 108 | BUY_XP | UNKNOWN | 63.0 | 9 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-2 | 110 | BUY_XP | UNKNOWN | 45.0 | 9 | 9 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-2 | 111 | BUY_XP | UNKNOWN | 45.0 | 9 | 5 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 113 | SELL | UNKNOWN | 27.0 | 9 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -89ef75a2-6ac2-4c6c-b2b8-492aec985a01 |
| Jogador 3 | 6-3 | 114 | EQUIP_FROM_INVENTORY | UNKNOWN | 27.0 | 9 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0030703996308147907 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 115 | EQUIP_FROM_INVENTORY | UNKNOWN | 27.0 | 9 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.006820554379373789 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 116 | SELL | UNKNOWN | 27.0 | 9 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009999999776482582 | 0.0 | 0.0 | +— / -6c338d19-b3d3-49a7-b61e-4732249ee457 |
| Jogador 3 | 6-4 | 118 | BUY_XP | UNKNOWN | 9.0 | 9 | 18 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-4 | 119 | SELL | UNKNOWN | 9.0 | 10 | 14 | 1 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -678a6f43-ca48-46c9-8c5b-6790493f4841 |
| Jogador 3 | 6-4 | 120 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 10 | 18 | 1 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.00929497741162777 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 122 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 10 | 25 | 2 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.006139019038528204 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 123 | BUY | UNKNOWN | 9.0 | 10 | 25 | 2 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.002872787183150649 | 0.0 | 0.0 | +beed40ed-5b69-45eb-a675-b18cf2c9eb69 / -— |
| Jogador 3 | 6-5 | 124 | BUY | UNKNOWN | 9.0 | 10 | 21 | 2 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005084099248051643 | 0.0 | 0.0 | +586ccfc6-ee5a-4ca1-98c2-31dec4273deb / -53312511-4e10-4904-82c0-8a8e69c039cd,dfeacd3b-22c2-4ca5-a90e-c87b79d58ce7 |
| Jogador 3 | 6-6 | 126 | SELL | UNKNOWN | 9.0 | 10 | 26 | 2 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009999999776482582 | 0.0 | 0.0 | +— / -91966802-adc2-46d2-9e7e-194283bca85c |
| Jogador 3 | 6-6 | 127 | SELL | UNKNOWN | 9.0 | 10 | 30 | 3 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0044999998062849045 | 0.0 | 0.0 | +— / -586ccfc6-ee5a-4ca1-98c2-31dec4273deb |
| Jogador 3 | 6-6 | 128 | MOVE_BENCH | UNKNOWN | 9.0 | 10 | 35 | 3 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0003027231723535806 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 130 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 10 | 44 | 4 | 32.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.003704114118590951 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 131 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 10 | 44 | 4 | 32.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.0031093487050384283 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 132 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 10 | 44 | 4 | 32.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.003862766083329916 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 133 | BUY | UNKNOWN | 9.0 | 10 | 44 | 4 | 32.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.007615941576659679 | 0.0 | 0.0 | +50d7d851-387f-449e-8456-45a445f89cb7 / -— |
| Jogador 3 | 7-1 | 135 | EQUIP_FROM_INVENTORY | UNKNOWN | 9.0 | 10 | 50 | 5 | 32.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.004097473807632923 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-1 | 136 | BUY | UNKNOWN | 9.0 | 10 | 50 | 5 | 32.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.010923237539827824 | 0.0 | 0.0 | +3acea3a8-5fa8-441c-85bc-59b2c30e9730 / -— |
| Jogador 3 | 7-1 | 137 | BUY | UNKNOWN | 9.0 | 10 | 45 | 4 | 32.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +08479bff-e795-4e51-9f0b-2a84ec36f6a2 / -— |
| Jogador 3 | 7-2 | 139 | BUY | UNKNOWN | 9.0 | 10 | 50 | 5 | 32.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006636244710534811 | 0.0 | 0.0 | +4bb25db6-fab7-4bf2-89e8-1a43cc6eb6a6 / -— |
| Jogador 3 | 7-2 | 140 | BUY | UNKNOWN | 9.0 | 10 | 45 | 4 | 32.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008318928070366383 | 0.0 | 0.0 | +211c1bdd-99b2-49de-a695-c94ac02c40bc / -— |
| Jogador 3 | 7-2 | 141 | SELL | UNKNOWN | 9.0 | 10 | 41 | 4 | 32.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0024999999441206455 | 0.0 | 0.0 | +— / -50d7d851-387f-449e-8456-45a445f89cb7 |
| Jogador 3 | 7-2 | 142 | SELL | UNKNOWN | 9.0 | 10 | 45 | 4 | 32.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.003000000026077032 | 0.0 | 0.0 | +— / -211c1bdd-99b2-49de-a695-c94ac02c40bc |
| Jogador 4 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +9e7d1da0-5190-4348-81b4-3a3f2129a8e5 / -— |
| Jogador 4 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.015626659616827965 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +95829f2e-ad17-448d-a385-fdcf81872dc8 / -— |
| Jogador 4 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0004065586836077273 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 7 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00025072184507735074 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 9 | BUY_XP | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006693654228001833 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 4 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.007615941576659679 | 0.0 | 0.0 | +b29f76e2-456d-4abf-b9a2-a4a80b577187 / -— |
| Jogador 4 | 2-1 | 12 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.003368436126038432 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 13 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.004639563150703907 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 15 | BUY_XP | UNKNOWN | 100.0 | 4 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 16 | BUY_XP | UNKNOWN | 100.0 | 5 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 18 | BUY_XP | UNKNOWN | 100.0 | 5 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 19 | BUY_XP | UNKNOWN | 100.0 | 5 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 21 | BUY_XP | UNKNOWN | 100.0 | 5 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 22 | BUY_XP | UNKNOWN | 100.0 | 6 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 24 | BUY_XP | UNKNOWN | 100.0 | 6 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 25 | BUY | UNKNOWN | 100.0 | 6 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c42b5c69-faa4-4147-bbb7-072c772c0f80 / -— |
| Jogador 4 | 2-6 | 27 | BUY_XP | UNKNOWN | 93.0 | 6 | 5 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 28 | BUY | UNKNOWN | 93.0 | 6 | 1 | 0 | 12.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +fee4e511-e40e-4114-a8b6-c2de73117e82 / -— |
| Jogador 4 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 93.0 | 6 | 0 | 0 | 12.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003790831658989191 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 31 | BUY_XP | UNKNOWN | 93.0 | 6 | 6 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0015997266164049506 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 32 | BUY | UNKNOWN | 93.0 | 6 | 2 | 0 | 14.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.017695242539048195 | 0.0 | 0.0 | +d7649b2a-9868-4fa7-975d-3e4727c8554d / -9614eae9-6f31-48db-a3be-9b4b2c5034c8,fee4e511-e40e-4114-a8b6-c2de73117e82 |
| Jogador 4 | 3-1 | 34 | CRAFT_AND_EQUIP | UNKNOWN | 93.0 | 6 | 6 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0036019657272845507 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 35 | BUY_XP | UNKNOWN | 93.0 | 6 | 6 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 37 | BUY_XP | UNKNOWN | 81.0 | 6 | 7 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 38 | BUY | UNKNOWN | 81.0 | 6 | 3 | 0 | 14.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.002872787183150649 | 0.0 | 0.0 | +0450963e-c7e2-4ff5-a2f5-09e65fa63527 / -— |
| Jogador 4 | 3-3 | 40 | BUY_XP | UNKNOWN | 81.0 | 7 | 7 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 41 | BUY | UNKNOWN | 81.0 | 7 | 3 | 0 | 18.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +ba3c4e40-b686-40b3-bc40-004a8667f853 / -— |
| Jogador 4 | 3-4 | 43 | BUY | UNKNOWN | 81.0 | 7 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +68d2cec6-d29b-4173-a696-ac20ccb1f079 / -— |
| Jogador 4 | 3-4 | 44 | BUY | UNKNOWN | 81.0 | 7 | 4 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +7306c9be-466e-498c-819e-274ff070c72b / -— |
| Jogador 4 | 3-5 | 46 | BUY | UNKNOWN | 81.0 | 7 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019471274688839912 | 0.0 | 0.0 | +6b05a3b6-1a7b-4d8a-b9a7-da29ba14c968 / -68d2cec6-d29b-4173-a696-ac20ccb1f079,ba3c4e40-b686-40b3-bc40-004a8667f853 |
| Jogador 4 | 3-5 | 47 | BUY | UNKNOWN | 81.0 | 7 | 4 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +f6de9b7d-1373-459e-b34a-7b878d1a1268 / -— |
| Jogador 4 | 3-6 | 49 | BUY_XP | UNKNOWN | 81.0 | 7 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011161830043420196 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 50 | BUY_XP | UNKNOWN | 81.0 | 7 | 4 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011161830043420196 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 52 | BUY_XP | UNKNOWN | 81.0 | 7 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011057405499741435 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 53 | BUY | UNKNOWN | 81.0 | 7 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.014960329048335552 | 0.0 | 0.0 | +e4764e13-e26d-4358-980a-c7c625e26726 / -7306c9be-466e-498c-819e-274ff070c72b,f6de9b7d-1373-459e-b34a-7b878d1a1268 |
| Jogador 4 | 4-1 | 55 | CRAFT_AND_EQUIP | UNKNOWN | 81.0 | 7 | 6 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0004933690652251244 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 56 | CRAFT_AND_EQUIP | UNKNOWN | 81.0 | 7 | 6 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.01503724604845047 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 58 | BUY_XP | UNKNOWN | 81.0 | 7 | 14 | 1 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011398341739550233 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 59 | BUY_XP | UNKNOWN | 81.0 | 7 | 10 | 1 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008860166184604168 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 61 | BUY_XP | UNKNOWN | 69.0 | 7 | 11 | 1 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008719020523130894 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 62 | BUY_XP | UNKNOWN | 69.0 | 7 | 7 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012809793697670102 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 63 | SELL | UNKNOWN | 69.0 | 7 | 3 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0062500000931322575 | 0.0 | 0.0 | +— / -6b05a3b6-1a7b-4d8a-b9a7-da29ba14c968 |
| Jogador 4 | 4-4 | 65 | BUY_XP | UNKNOWN | 69.0 | 7 | 18 | 1 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0012484267354011536 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 66 | BUY_XP | UNKNOWN | 69.0 | 7 | 14 | 1 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0012484267354011536 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 67 | BUY_XP | UNKNOWN | 69.0 | 8 | 10 | 1 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 69 | BUY_XP | UNKNOWN | 69.0 | 8 | 11 | 1 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 70 | BUY_XP | UNKNOWN | 69.0 | 8 | 7 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 71 | BUY | UNKNOWN | 69.0 | 8 | 3 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1c5a9322-14c8-4df9-937b-842dcaa1f372 / -— |
| Jogador 4 | 4-6 | 73 | BUY_XP | UNKNOWN | 69.0 | 8 | 5 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 74 | SELL | UNKNOWN | 69.0 | 8 | 1 | 0 | 30.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -1c5a9322-14c8-4df9-937b-842dcaa1f372 |
| Jogador 4 | 4-6 | 75 | BUY_XP | UNKNOWN | 69.0 | 8 | 4 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 77 | BUY_XP | UNKNOWN | 69.0 | 8 | 7 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 78 | BUY | UNKNOWN | 69.0 | 8 | 3 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +dcb61be2-9a58-49bc-9f11-2f5fce42e7ea / -— |
| Jogador 4 | 5-1 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 69.0 | 8 | 6 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0018636099994182587 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 69.0 | 8 | 6 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.00777310598641634 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 82 | BUY | UNKNOWN | 69.0 | 8 | 6 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.00290844589471817 | 0.0 | 0.0 | +9c07608c-00e1-40f1-9671-6d8bc584a6c9 / -— |
| Jogador 4 | 5-2 | 84 | BUY | UNKNOWN | 69.0 | 8 | 10 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0077081099152565 | 0.0 | 0.0 | +27079fe2-8808-47b7-8b10-9fb2834bb6ed / -— |
| Jogador 4 | 5-2 | 85 | BUY | UNKNOWN | 69.0 | 8 | 6 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8068dc77-9528-4a1d-b4dc-5ac216e8684f / -— |
| Jogador 4 | 5-2 | 86 | BUY | UNKNOWN | 69.0 | 8 | 2 | 0 | 36.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3c46b699-2b56-48d0-820c-b523c5153b9f / -— |
| Jogador 4 | 5-3 | 88 | BUY_XP | UNKNOWN | 69.0 | 8 | 7 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0010411759139969945 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 89 | BUY | UNKNOWN | 69.0 | 8 | 3 | 0 | 36.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8538e488-6f36-433a-b261-73626f24bb07 / -— |
| Jogador 4 | 5-3 | 90 | SELL | UNKNOWN | 69.0 | 8 | 0 | 0 | 36.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -9c07608c-00e1-40f1-9671-6d8bc584a6c9 |
| Jogador 4 | 5-4 | 92 | BUY_XP | UNKNOWN | 69.0 | 8 | 11 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008968132548034191 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 93 | BUY_XP | UNKNOWN | 69.0 | 8 | 7 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0010318676941096783 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 95 | BUY_XP | UNKNOWN | 69.0 | 8 | 10 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008968132548034191 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 96 | BUY_XP | UNKNOWN | 69.0 | 8 | 6 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0010318676941096783 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 98 | BUY_XP | UNKNOWN | 53.0 | 8 | 7 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001171404030174017 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 99 | SELL | UNKNOWN | 53.0 | 8 | 3 | 0 | 36.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3c46b699-2b56-48d0-820c-b523c5153b9f |
| Jogador 4 | 5-6 | 100 | BUY_XP | UNKNOWN | 53.0 | 8 | 5 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001171404030174017 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 102 | BUY_XP | UNKNOWN | 53.0 | 9 | 7 | 0 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 103 | BUY | UNKNOWN | 53.0 | 9 | 3 | 0 | 36.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +910b14c4-57bc-44ce-b925-30a6d92a7651 / -— |
| Jogador 4 | 5-7 | 104 | SELL | UNKNOWN | 53.0 | 9 | 1 | 0 | 36.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -910b14c4-57bc-44ce-b925-30a6d92a7651 |
| Jogador 4 | 6-1 | 106 | EQUIP_FROM_INVENTORY | UNKNOWN | 53.0 | 9 | 8 | 0 | 44.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0014805197715759277 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 107 | BUY | UNKNOWN | 53.0 | 9 | 8 | 0 | 44.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0019868656527251005 | 0.0 | 0.0 | +389bcf7d-1a3c-4360-8bcf-a98cacecbaea / -— |
| Jogador 4 | 6-1 | 108 | BUY | UNKNOWN | 53.0 | 9 | 7 | 0 | 44.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +edd9f925-ac58-4285-a53c-ca70b782c682 / -— |
| Jogador 4 | 6-2 | 110 | BUY | UNKNOWN | 53.0 | 9 | 10 | 1 | 44.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.010923237539827824 | 0.0 | 0.0 | +e32f79ba-6ddd-4e40-8150-666105cb09b7 / -— |
| Jogador 4 | 6-2 | 111 | BUY | UNKNOWN | 53.0 | 9 | 5 | 0 | 44.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +95113577-160e-425d-a355-0f82356246fc / -— |
| Jogador 4 | 6-3 | 113 | BUY | UNKNOWN | 53.0 | 9 | 8 | 0 | 44.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.007615941576659679 | 0.0 | 0.0 | +bdee88f4-e5b5-48fb-9ae5-1fd155982995 / -— |
| Jogador 4 | 6-3 | 114 | BUY | UNKNOWN | 53.0 | 9 | 6 | 0 | 44.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006408726796507835 | 0.0 | 0.0 | +29c2eb81-6c39-41ff-96eb-a3b28d6e4b99 / -— |
| Jogador 4 | 6-3 | 115 | BUY | UNKNOWN | 53.0 | 9 | 2 | 0 | 44.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01978195272386074 | 0.0 | 0.0 | +db79d601-4b72-43c1-a8e3-4755c3442aa0 / -0450963e-c7e2-4ff5-a2f5-09e65fa63527,bdee88f4-e5b5-48fb-9ae5-1fd155982995 |
| Jogador 4 | 6-3 | 116 | MOVE_BENCH | UNKNOWN | 53.0 | 9 | 0 | 0 | 40.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0018919894937425852 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-4 | 118 | BUY_XP | UNKNOWN | 53.0 | 9 | 7 | 0 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001167194452136755 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-4 | 119 | BUY | UNKNOWN | 53.0 | 9 | 3 | 0 | 42.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1932532c-8c2d-45c1-bdcc-77fc7d6bb4a8 / -— |
| Jogador 4 | 6-4 | 120 | BUY | UNKNOWN | 53.0 | 9 | 1 | 0 | 42.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +61c89fb9-3f6f-4386-a3b9-5e4fc71ee9c3 / -— |
| Jogador 4 | 6-5 | 122 | BUY_XP | UNKNOWN | 53.0 | 9 | 6 | 0 | 42.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001167194452136755 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 123 | SELL | UNKNOWN | 53.0 | 9 | 2 | 0 | 42.0 | —/— | REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.002749999985098839 | 0.0 | 0.0 | +— / -db79d601-4b72-43c1-a8e3-4755c3442aa0 |
| Jogador 4 | 6-5 | 124 | BUY_XP | UNKNOWN | 53.0 | 9 | 7 | 0 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001167194452136755 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 126 | BUY_XP | UNKNOWN | 36.0 | 9 | 8 | 0 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001297338749282062 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 127 | BUY_XP | UNKNOWN | 36.0 | 9 | 4 | 0 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001297338749282062 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 128 | SELL | UNKNOWN | 36.0 | 9 | 0 | 0 | 42.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -61c89fb9-3f6f-4386-a3b9-5e4fc71ee9c3 |
| Jogador 4 | 6-7 | 130 | BUY_XP | UNKNOWN | 19.0 | 9 | 7 | 0 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00139842729549855 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-7 | 131 | SELL | UNKNOWN | 19.0 | 9 | 3 | 0 | 42.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0020000000949949026 | 0.0 | 0.0 | +— / -8538e488-6f36-433a-b261-73626f24bb07 |
| Jogador 4 | 6-7 | 132 | BUY_XP | UNKNOWN | 19.0 | 9 | 6 | 0 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00139842729549855 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-7 | 133 | SELL | UNKNOWN | 19.0 | 9 | 2 | 0 | 42.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -1932532c-8c2d-45c1-bdcc-77fc7d6bb4a8 |
| Jogador 4 | 7-1 | 135 | EQUIP_FROM_INVENTORY | UNKNOWN | 19.0 | 9 | 10 | 1 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.00010032625868916512 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 7-1 | 136 | BUY_XP | UNKNOWN | 19.0 | 9 | 10 | 1 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008551032282412052 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 7-1 | 137 | BUY_XP | UNKNOWN | 19.0 | 9 | 6 | 0 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014489677269011736 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 7-2 | 139 | BUY_XP | UNKNOWN | 19.0 | 9 | 8 | 0 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013991269515827298 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 7-2 | 140 | BUY_XP | UNKNOWN | 19.0 | 9 | 4 | 0 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000701091717928648 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 7-2 | 141 | SELL | UNKNOWN | 19.0 | 10 | 0 | 0 | 42.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -95113577-160e-425d-a355-0f82356246fc |
| Jogador 4 | 7-2 | 142 | BUY | UNKNOWN | 19.0 | 10 | 3 | 0 | 42.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +517873a4-be8f-4704-bf0b-23a4dc39806c / -— |
| Jogador 5 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +df7d3860-9b2e-45ed-b564-281d95e64e82 / -— |
| Jogador 5 | 1-2 | 3 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -df7d3860-9b2e-45ed-b564-281d95e64e82 |
| Jogador 5 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +02c39b42-90d5-4e01-9380-460b6c1cb993 / -— |
| Jogador 5 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.017743365839123726 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +7098795b-11bf-4b73-837a-87f5d8aece4c / -— |
| Jogador 5 | 1-4 | 9 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 10 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 8.0 | —/— | MOVE_BOARD, PASS | True | True | 0.001975100487470627 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 12 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.007208349648863077 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 13 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.008209952153265476 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 15 | BUY_XP | UNKNOWN | 100.0 | 4 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 16 | BUY_XP | UNKNOWN | 100.0 | 5 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 18 | BUY_XP | UNKNOWN | 100.0 | 5 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 19 | BUY_XP | UNKNOWN | 100.0 | 5 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 21 | BUY_XP | UNKNOWN | 95.0 | 5 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 22 | MOVE_BOARD | UNKNOWN | 95.0 | 6 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0009346316801384091 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 24 | BUY_XP | UNKNOWN | 95.0 | 6 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 25 | BUY | UNKNOWN | 95.0 | 6 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +2e4ab22c-62d7-425c-9528-2e1315655c24 / -— |
| Jogador 5 | 2-6 | 27 | BUY_XP | UNKNOWN | 95.0 | 6 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 28 | BUY | UNKNOWN | 95.0 | 6 | 3 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.008233434520661831 | 0.0 | 0.0 | +a9f7f52e-6619-4669-9b8a-390b99fd73d8 / -— |
| Jogador 5 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 95.0 | 6 | 1 | 0 | 12.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0007217106758616865 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 31 | BUY_XP | UNKNOWN | 88.0 | 6 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 32 | BUY | UNKNOWN | 88.0 | 6 | 2 | 0 | 16.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.007615941576659679 | 0.0 | 0.0 | +e8c696ca-2d5c-4eb0-a8f4-55decc1e21f5 / -— |
| Jogador 5 | 3-1 | 34 | CRAFT_AND_EQUIP | UNKNOWN | 88.0 | 6 | 6 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0017039282247424126 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 35 | BUY | UNKNOWN | 88.0 | 6 | 6 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0084913931787014 | 0.0 | 0.0 | +9204a42c-6310-4b08-9bc7-8a2e786b077a / -— |
| Jogador 5 | 3-2 | 37 | BUY | UNKNOWN | 88.0 | 6 | 10 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.005093968939036131 | 0.0 | 0.0 | +8edef2b0-f5b3-4c01-ba2b-851be248676e / -7098795b-11bf-4b73-837a-87f5d8aece4c,9204a42c-6310-4b08-9bc7-8a2e786b077a |
| Jogador 5 | 3-2 | 38 | BUY | UNKNOWN | 88.0 | 6 | 8 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c02b6467-3a23-4da6-bca3-06ae415a9998 / -— |
| Jogador 5 | 3-3 | 40 | BUY | UNKNOWN | 77.0 | 6 | 10 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004172170534729958 | 0.0 | 0.0 | +506f7312-07d8-4165-bd67-f7a69cf9a19c / -— |
| Jogador 5 | 3-3 | 41 | BUY | UNKNOWN | 77.0 | 6 | 7 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +5b95b64a-b46a-4827-8613-307c8dadc072 / -— |
| Jogador 5 | 3-4 | 43 | BUY_XP | UNKNOWN | 77.0 | 6 | 9 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017961737466976047 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 44 | BUY_XP | UNKNOWN | 77.0 | 6 | 5 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017961737466976047 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 46 | BUY_XP | UNKNOWN | 77.0 | 7 | 6 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 47 | BUY | UNKNOWN | 77.0 | 7 | 2 | 0 | 20.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.012774115428328514 | 0.0 | 0.0 | +a8a8381a-f3a8-45ec-9106-293d73fca0c8 / -02c39b42-90d5-4e01-9380-460b6c1cb993,e8c696ca-2d5c-4eb0-a8f4-55decc1e21f5 |
| Jogador 5 | 3-6 | 49 | BUY_XP | UNKNOWN | 77.0 | 7 | 8 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 50 | BUY_XP | UNKNOWN | 77.0 | 7 | 4 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 52 | BUY_XP | UNKNOWN | 66.0 | 7 | 5 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 53 | SELL | UNKNOWN | 66.0 | 7 | 1 | 0 | 30.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.005625000223517418 | 0.0 | 0.0 | +— / -a8a8381a-f3a8-45ec-9106-293d73fca0c8 |
| Jogador 5 | 4-1 | 55 | EQUIP_FROM_INVENTORY | UNKNOWN | 66.0 | 7 | 9 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.0019256535451859236 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 56 | EQUIP_FROM_INVENTORY | UNKNOWN | 66.0 | 7 | 9 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.0014036227948963642 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 58 | BUY_XP | UNKNOWN | 66.0 | 7 | 16 | 1 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 59 | BUY_XP | UNKNOWN | 66.0 | 7 | 12 | 1 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 61 | BUY_XP | UNKNOWN | 66.0 | 7 | 15 | 1 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0012538530863821507 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 62 | BUY_XP | UNKNOWN | 66.0 | 7 | 11 | 1 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.008746147155761719 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 63 | BUY_XP | UNKNOWN | 66.0 | 7 | 7 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0012538530863821507 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 65 | BUY_XP | UNKNOWN | 53.0 | 7 | 8 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 66 | BUY_XP | UNKNOWN | 53.0 | 7 | 4 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 67 | CRAFT_AND_EQUIP | UNKNOWN | 53.0 | 8 | 0 | 0 | 38.0 | —/— | MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0035091659519821405 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 69 | BUY_XP | UNKNOWN | 53.0 | 8 | 5 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 70 | MOVE_BOARD | UNKNOWN | 53.0 | 8 | 1 | 0 | 38.0 | —/— | BUY, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.004849674645811319 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 71 | CRAFT_AND_EQUIP | UNKNOWN | 53.0 | 8 | 1 | 0 | 38.0 | —/— | BUY, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0014402337837964296 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 73 | BUY_XP | UNKNOWN | 40.0 | 8 | 7 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 74 | MOVE_BOARD | UNKNOWN | 40.0 | 8 | 3 | 0 | 38.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.005846701562404633 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 75 | MOVE_BOARD | UNKNOWN | 40.0 | 8 | 3 | 0 | 38.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0021849204786121845 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 77 | BUY_XP | UNKNOWN | 25.0 | 8 | 9 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 78 | BUY_XP | UNKNOWN | 25.0 | 8 | 5 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 25.0 | 8 | 7 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0035279516596347094 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 25.0 | 8 | 7 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0019218355882912874 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 82 | BUY_XP | UNKNOWN | 25.0 | 8 | 7 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 84 | BUY_XP | UNKNOWN | 8.0 | 8 | 9 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 85 | BUY_XP | UNKNOWN | 8.0 | 8 | 5 | 0 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 86 | MOVE_BOARD | UNKNOWN | 8.0 | 8 | 1 | 0 | 38.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.011658563278615475 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.004519640933722258 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.012140242382884026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 4 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 6 | BUY_XP | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.011232942342758179 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.011232942342758179 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 10 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.009610015898942947 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 12 | BUY_XP | UNKNOWN | 100.0 | 4 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 13 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.004537669010460377 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 15 | BUY_XP | UNKNOWN | 94.0 | 5 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 16 | BUY_XP | UNKNOWN | 94.0 | 5 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 18 | BUY_XP | UNKNOWN | 88.0 | 5 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 19 | CRAFT_AND_EQUIP | UNKNOWN | 88.0 | 5 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.006873705890029669 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 21 | BUY_XP | UNKNOWN | 81.0 | 5 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 22 | BUY_XP | UNKNOWN | 81.0 | 6 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 24 | BUY_XP | UNKNOWN | 81.0 | 6 | 6 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 25 | MOVE_BOARD | UNKNOWN | 81.0 | 6 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0070567866787314415 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 27 | BUY_XP | UNKNOWN | 75.0 | 6 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 28 | BUY_XP | UNKNOWN | 75.0 | 6 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 29 | MOVE_BOARD | UNKNOWN | 75.0 | 6 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0042330240830779076 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 31 | REROLL | UNKNOWN | 72.0 | 6 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 32 | REROLL | UNKNOWN | 72.0 | 6 | 5 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.010529184713959694 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 34 | REROLL | UNKNOWN | 72.0 | 6 | 10 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 35 | REROLL | UNKNOWN | 72.0 | 6 | 8 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 37 | REROLL | UNKNOWN | 72.0 | 6 | 12 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 38 | REROLL | UNKNOWN | 72.0 | 6 | 10 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 40 | REROLL | UNKNOWN | 60.0 | 6 | 13 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 41 | REROLL | UNKNOWN | 60.0 | 6 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 43 | REROLL | UNKNOWN | 48.0 | 6 | 15 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.011291692964732647 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 44 | REROLL | UNKNOWN | 48.0 | 6 | 13 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.011291692964732647 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 46 | REROLL | UNKNOWN | 48.0 | 6 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 47 | REROLL | UNKNOWN | 48.0 | 6 | 16 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 49 | REROLL | UNKNOWN | 37.0 | 6 | 21 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 50 | REROLL | UNKNOWN | 37.0 | 6 | 19 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 52 | REROLL | UNKNOWN | 24.0 | 7 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 53 | REROLL | UNKNOWN | 24.0 | 7 | 22 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 55 | REROLL | UNKNOWN | 24.0 | 7 | 28 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 56 | BUY | UNKNOWN | 24.0 | 7 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +023f01af-91d0-4e07-8229-2b7cded83151 / -— |
| Jogador 6 | 4-2 | 58 | REROLL | UNKNOWN | 10.0 | 7 | 32 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 59 | BUY | UNKNOWN | 10.0 | 7 | 30 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +bcd06176-e1d7-43fb-abd4-b6faea8c7927 / -— |
| Jogador 7 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +47ec6577-cbf2-4275-b185-c19256223441 / -— |
| Jogador 7 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0071664550341665745 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.014348101802170277 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.009274582378566265 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +96fb1ff5-06a8-439b-af2b-8700d7be8524 / -— |
| Jogador 7 | 1-4 | 9 | BUY_XP | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 4 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d4c65b41-a22a-4d60-8a70-547d539e4903 / -— |
| Jogador 7 | 2-1 | 12 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.010729560628533363 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 13 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.007493999786674976 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 15 | BUY_XP | UNKNOWN | 100.0 | 4 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.004611569922417402 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 16 | BUY_XP | UNKNOWN | 100.0 | 5 | 6 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 18 | BUY_XP | UNKNOWN | 95.0 | 5 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 19 | BUY | UNKNOWN | 95.0 | 5 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +3394d5fc-ee48-4a08-8669-05984c804b53 / -— |
| Jogador 7 | 2-4 | 21 | BUY_XP | UNKNOWN | 95.0 | 5 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 22 | MOVE_BOARD | UNKNOWN | 95.0 | 5 | 3 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.007469343487173319 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 24 | BUY_XP | UNKNOWN | 95.0 | 5 | 8 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002210030099377036 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 25 | BUY_XP | UNKNOWN | 95.0 | 6 | 4 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 27 | BUY_XP | UNKNOWN | 95.0 | 6 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 28 | BUY | UNKNOWN | 95.0 | 6 | 3 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +b3f8c1ae-0292-46d8-bb32-06b85a46353d / -— |
| Jogador 7 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 95.0 | 6 | 1 | 0 | 12.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00030766474083065987 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 31 | BUY_XP | UNKNOWN | 95.0 | 6 | 8 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 32 | BUY_XP | UNKNOWN | 95.0 | 6 | 4 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 34 | CRAFT_AND_EQUIP | UNKNOWN | 95.0 | 6 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.005040974356234074 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 35 | BUY_XP | UNKNOWN | 95.0 | 6 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 37 | BUY_XP | UNKNOWN | 95.0 | 6 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 38 | BUY_XP | UNKNOWN | 95.0 | 6 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 40 | BUY_XP | UNKNOWN | 95.0 | 7 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 41 | BUY_XP | UNKNOWN | 95.0 | 7 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 43 | BUY_XP | UNKNOWN | 95.0 | 7 | 10 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 44 | BUY_XP | UNKNOWN | 95.0 | 7 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 46 | BUY_XP | UNKNOWN | 95.0 | 7 | 10 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 47 | BUY_XP | UNKNOWN | 95.0 | 7 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 49 | BUY_XP | UNKNOWN | 83.0 | 7 | 7 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 50 | MOVE_BOARD | UNKNOWN | 83.0 | 7 | 3 | 0 | 16.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0008872844045981765 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 52 | BUY_XP | UNKNOWN | 83.0 | 7 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 53 | BUY_XP | UNKNOWN | 83.0 | 7 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 55 | CRAFT_AND_EQUIP | UNKNOWN | 83.0 | 7 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.004765188787132502 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 56 | CRAFT_AND_EQUIP | UNKNOWN | 83.0 | 7 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.007885443046689034 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 58 | BUY_XP | UNKNOWN | 72.0 | 7 | 11 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 59 | BUY_XP | UNKNOWN | 72.0 | 8 | 7 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 61 | BUY_XP | UNKNOWN | 72.0 | 8 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 62 | BUY_XP | UNKNOWN | 72.0 | 8 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 63 | MOVE_BOARD | UNKNOWN | 72.0 | 8 | 1 | 0 | 16.0 | —/— | MOVE_BOARD, PASS | True | True | 0.006731237750500441 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 65 | BUY_XP | UNKNOWN | 61.0 | 8 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 66 | BUY | UNKNOWN | 61.0 | 8 | 2 | 0 | 16.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +99857cfa-b422-4167-bb01-d9fd94a55d88 / -— |
| Jogador 7 | 4-4 | 67 | MOVE_BENCH | UNKNOWN | 61.0 | 8 | 0 | 0 | 16.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009532893309369683 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 69 | BUY_XP | UNKNOWN | 61.0 | 8 | 5 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 70 | MOVE_BOARD | UNKNOWN | 61.0 | 8 | 1 | 0 | 20.0 | —/— | MOVE_BOARD, PASS | True | True | 0.00029297920991666615 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 71 | MOVE_BOARD | UNKNOWN | 61.0 | 8 | 1 | 0 | 20.0 | —/— | MOVE_BOARD, PASS | True | True | -0.00917773600667715 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 73 | BUY_XP | UNKNOWN | 61.0 | 8 | 7 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 74 | BUY | UNKNOWN | 61.0 | 8 | 3 | 0 | 20.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +7f9f3188-2482-4518-9fd2-34f0ea1527a9 / -— |
| Jogador 7 | 4-6 | 75 | MOVE_BENCH | UNKNOWN | 61.0 | 8 | 0 | 0 | 20.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002145963255316019 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 77 | BUY_XP | UNKNOWN | 61.0 | 8 | 5 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 78 | BUY | UNKNOWN | 61.0 | 8 | 1 | 0 | 26.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +95a2e19e-619f-4497-ba52-e9bbf06b364f / -— |
| Jogador 7 | 5-1 | 80 | CRAFT_AND_EQUIP | UNKNOWN | 61.0 | 8 | 5 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.004869522992521524 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 61.0 | 8 | 5 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.005537500139325857 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 82 | BUY_XP | UNKNOWN | 61.0 | 8 | 5 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011063109850510955 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 84 | BUY_XP | UNKNOWN | 61.0 | 8 | 8 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0010970084695145488 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 85 | BUY_XP | UNKNOWN | 61.0 | 8 | 4 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0010970084695145488 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 86 | SELL | UNKNOWN | 61.0 | 8 | 0 | 0 | 26.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -95a2e19e-619f-4497-ba52-e9bbf06b364f |
| Jogador 7 | 5-3 | 88 | BUY_XP | UNKNOWN | 47.0 | 8 | 6 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0011992875952273607 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 89 | BUY | UNKNOWN | 47.0 | 8 | 2 | 0 | 26.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.010256958194077015 | 0.0 | 0.0 | +56332309-e8e8-464a-904f-e9253912cd2f / -3394d5fc-ee48-4a08-8669-05984c804b53,b3f8c1ae-0292-46d8-bb32-06b85a46353d |
| Jogador 7 | 5-3 | 90 | MOVE_BENCH | UNKNOWN | 47.0 | 8 | 0 | 0 | 18.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.008389517664909363 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 92 | EQUIP_FROM_INVENTORY | UNKNOWN | 30.0 | 8 | 6 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | 0.004869522992521524 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 93 | EQUIP_FROM_INVENTORY | UNKNOWN | 30.0 | 8 | 6 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.004515128210186958 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 95 | BUY_XP | UNKNOWN | 30.0 | 8 | 12 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 96 | BUY_XP | UNKNOWN | 30.0 | 9 | 8 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 98 | BUY_XP | UNKNOWN | 13.0 | 9 | 10 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 99 | BUY_XP | UNKNOWN | 13.0 | 9 | 6 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 100 | MOVE_BOARD | UNKNOWN | 13.0 | 9 | 2 | 0 | 26.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.014391392469406128 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 2 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +64afe66e-d5a9-466c-a4ff-9d32c9f153ce / -— |
| Jogador 8 | 1-2 | 3 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0071664550341665745 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0014938311651349068 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.011911362409591675 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 7 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.010412925854325294 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 9 | BUY_XP | UNKNOWN | 100.0 | 3 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 10 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0012990030227229 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 12 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.007345436606556177 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 13 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.003156940219923854 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 15 | BUY_XP | UNKNOWN | 94.0 | 4 | 11 | 1 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 16 | BUY_XP | UNKNOWN | 94.0 | 5 | 7 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 18 | BUY_XP | UNKNOWN | 89.0 | 5 | 9 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 19 | BUY_XP | UNKNOWN | 89.0 | 5 | 5 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 21 | BUY_XP | UNKNOWN | 83.0 | 5 | 7 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 22 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.012428853660821915 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 24 | BUY_XP | UNKNOWN | 83.0 | 6 | 9 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 25 | BUY_XP | UNKNOWN | 83.0 | 6 | 5 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 27 | BUY_XP | UNKNOWN | 76.0 | 6 | 7 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 28 | MOVE_BOARD | UNKNOWN | 76.0 | 6 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.020881975069642067 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 29 | MOVE_BOARD | UNKNOWN | 76.0 | 6 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 31 | BUY_XP | UNKNOWN | 76.0 | 6 | 9 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 32 | BUY_XP | UNKNOWN | 76.0 | 6 | 5 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 34 | BUY_XP | UNKNOWN | 76.0 | 6 | 6 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 35 | CRAFT_AND_EQUIP | UNKNOWN | 76.0 | 6 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.000643206003587693 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 37 | BUY_XP | UNKNOWN | 64.0 | 6 | 7 | 0 | 4.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 38 | BUY | UNKNOWN | 64.0 | 7 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +46fc5f36-cf3e-422e-89f3-9501ec9d7d12 / -— |
| Jogador 8 | 3-3 | 40 | BUY_XP | UNKNOWN | 64.0 | 7 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 41 | MOVE_BOARD | UNKNOWN | 64.0 | 7 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.01010588463395834 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 43 | BUY_XP | UNKNOWN | 52.0 | 7 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 44 | BUY_XP | UNKNOWN | 52.0 | 7 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 46 | BUY_XP | UNKNOWN | 52.0 | 7 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 47 | MOVE_BOARD | UNKNOWN | 52.0 | 7 | 1 | 0 | 8.0 | —/— | MOVE_BOARD, PASS | True | True | 0.008097652345895767 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 49 | BUY_XP | UNKNOWN | 52.0 | 7 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 50 | MOVE_BOARD | UNKNOWN | 52.0 | 7 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.02453143708407879 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 52 | MOVE_BOARD | UNKNOWN | 39.0 | 7 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006637221667915583 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 53 | MOVE_BOARD | UNKNOWN | 39.0 | 7 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.013230784796178341 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 55 | BUY_XP | UNKNOWN | 39.0 | 7 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 56 | BUY_XP | UNKNOWN | 39.0 | 7 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 58 | BUY_XP | UNKNOWN | 25.0 | 7 | 11 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 59 | BUY_XP | UNKNOWN | 25.0 | 7 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 61 | BUY_XP | UNKNOWN | 11.0 | 7 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 62 | BUY_XP | UNKNOWN | 11.0 | 8 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 63 | CRAFT_AND_EQUIP | UNKNOWN | 11.0 | 8 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0008192875538952649 | 0.0 | 0.0 | +— / -— |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 98 | 251 | 26 | 8 | 40 | 4 | 0 | 0 | 2 | 38.0 |
- Jogador 1 — gasto por ação: BUY: 71g, BUY_XP: 180g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, SELL: 0g
- Jogador 1 — gasto por estágio: stage 1: 7g, stage 2: 39g, stage 3: 42g, stage 4: 48g, stage 5: 51g, stage 6: 56g, stage 7: 8g
| Jogador 2 | 40 | 68 | 0 | 2 | 4 | 1 | 21 | 0 | 81 | 8.0 |
- Jogador 2 — gasto por ação: BUY: 6g, BUY_XP: 20g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, REROLL: 42g
- Jogador 2 — gasto por estágio: stage 1: 4g, stage 2: 30g, stage 3: 28g, stage 4: 6g
| Jogador 3 | 102 | 258 | 31 | 18 | 42 | 7 | 0 | 0 | 49 | 32.0 |
- Jogador 3 — gasto por ação: BUY: 62g, BUY_XP: 196g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, SELL: 0g
- Jogador 3 — gasto por estágio: stage 1: 7g, stage 2: 44g, stage 3: 46g, stage 4: 48g, stage 5: 64g, stage 6: 30g, stage 7: 19g
| Jogador 4 | 102 | 266 | 32 | 10 | 41 | 6 | 0 | 0 | 0 | 42.0 |
- Jogador 4 — gasto por ação: BUY: 78g, BUY_XP: 188g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 7g, stage 2: 40g, stage 3: 44g, stage 4: 54g, stage 5: 50g, stage 6: 52g, stage 7: 19g
| Jogador 5 | 60 | 141 | 5 | 5 | 25 | 4 | 0 | 0 | 1 | 38.0 |
- Jogador 5 — gasto por ação: BUY: 25g, BUY_XP: 116g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, SELL: 0g
- Jogador 5 — gasto por estágio: stage 1: 9g, stage 2: 37g, stage 3: 39g, stage 4: 44g, stage 5: 12g
| Jogador 6 | 40 | 84 | 0 | 5 | 8 | 2 | 18 | 0 | 25 | 8.0 |
- Jogador 6 — gasto por ação: BUY: 8g, BUY_XP: 40g, CRAFT_AND_EQUIP: 0g, MOVE_BOARD: 0g, PASS: 0g, REROLL: 36g
- Jogador 6 — gasto por estágio: stage 1: 4g, stage 2: 40g, stage 3: 28g, stage 4: 12g
| Jogador 7 | 70 | 167 | 1 | 6 | 32 | 6 | 0 | 0 | 2 | 26.0 |
- Jogador 7 — gasto por ação: BUY: 15g, BUY_XP: 152g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, SELL: 0g
- Jogador 7 — gasto por estágio: stage 1: 7g, stage 2: 40g, stage 3: 48g, stage 4: 38g, stage 5: 34g
| Jogador 8 | 43 | 99 | 0 | 3 | 19 | 5 | 0 | 0 | 1 | 8.0 |
- Jogador 8 — gasto por ação: BUY: 3g, BUY_XP: 96g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g
- Jogador 8 — gasto por estágio: stage 1: 5g, stage 2: 40g, stage 3: 30g, stage 4: 24g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 45 | 0 |
| Jogador 2 | 5 | 8 |
- Jogador 2 · 3-4 · step 43: REROLL com 41g, HP 40, nível 6/8 (UNKNOWN).
- Jogador 2 · 3-4 · step 44: REROLL com 39g, HP 40, nível 6/8 (UNKNOWN).
- Jogador 2 · 3-5 · step 46: REROLL com 48g, HP 40, nível 6/8 (UNKNOWN).
- Jogador 2 · 3-5 · step 47: REROLL com 46g, HP 40, nível 6/8 (UNKNOWN).
- Jogador 2 · 3-6 · step 49: REROLL com 56g, HP 31, nível 6/8 (UNKNOWN).
- Jogador 2 · 3-6 · step 50: REROLL com 54g, HP 31, nível 6/8 (UNKNOWN).
- Jogador 2 · 3-7 · step 52: REROLL com 65g, HP 19, nível 6/8 (UNKNOWN).
- Jogador 2 · 3-7 · step 53: REROLL com 63g, HP 19, nível 6/8 (UNKNOWN).
| Jogador 3 | 49 | 0 |
| Jogador 4 | 47 | 0 |
| Jogador 5 | 29 | 0 |
| Jogador 6 | 10 | 6 |
- Jogador 6 · 3-6 · step 49: REROLL com 21g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 6 · 3-6 · step 50: REROLL com 19g, HP 37, nível 6/8 (UNKNOWN).
- Jogador 6 · 3-7 · step 52: REROLL com 24g, HP 24, nível 7/8 (UNKNOWN).
- Jogador 6 · 3-7 · step 53: REROLL com 22g, HP 24, nível 7/8 (UNKNOWN).
- Jogador 6 · 4-1 · step 55: REROLL com 28g, HP 24, nível 7/8 (UNKNOWN).
- Jogador 6 · 4-2 · step 58: REROLL com 32g, HP 10, nível 7/8 (UNKNOWN).
| Jogador 7 | 38 | 0 |
| Jogador 8 | 24 | 0 |

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 98 | 5 | 3 | 90 | 0.0055 | 0.0781 | 0.0028 | 0.2664 | 0.0027 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0023 (26 ações), BUY_XP: Δ 0.0000 (45 ações), CRAFT_AND_EQUIP: Δ 0.0037 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0962 (5 ações), MOVE_BOARD: Δ 0.0922 (1 ações), SELL: Δ 0.0000 (12 ações)
| Jogador 2 | 40 | 7 | 6 | 27 | -0.0141 | -1.0132 | -0.0082 | 0.1565 | -0.0058 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ -0.0300 (2 ações), BUY_XP: Δ 0.0008 (5 ações), MOVE_BENCH: Δ 0.1989 (2 ações), MOVE_BOARD: Δ -0.1006 (9 ações), PASS: Δ 0.0000 (1 ações), REROLL: Δ 0.0000 (21 ações)
| Jogador 3 | 102 | 8 | 7 | 87 | 0.0018 | 0.0110 | -0.0005 | 0.1320 | 0.0023 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0194 (21 ações), BUY_XP: Δ 0.0014 (49 ações), CRAFT_AND_EQUIP: Δ 0.0010 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0002 (11 ações), MOVE_BENCH: Δ 0.0911 (5 ações), SELL: Δ 0.0067 (9 ações)
| Jogador 4 | 102 | 13 | 12 | 77 | -0.0009 | 0.2441 | -0.0039 | 0.1988 | 0.0030 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0252 (31 ações), BUY_XP: Δ 0.0015 (47 ações), CRAFT_AND_EQUIP: Δ -0.0331 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.1108 (5 ações), SELL: Δ 0.0300 (10 ações)
| Jogador 5 | 60 | 12 | 10 | 38 | -0.0013 | 0.0052 | -0.0062 | 0.4013 | 0.0049 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0675 (12 ações), BUY_XP: Δ 0.0019 (29 ações), CRAFT_AND_EQUIP: Δ 0.0065 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.2286 (2 ações), MOVE_BOARD: Δ 0.0092 (6 ações), SELL: Δ 0.0600 (2 ações)
| Jogador 6 | 40 | 5 | 5 | 30 | -0.0096 | -0.9287 | -0.0013 | 0.3013 | -0.0083 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0300 (2 ações), BUY_XP: Δ 0.0008 (10 ações), CRAFT_AND_EQUIP: Δ 0.0000 (2 ações), MOVE_BOARD: Δ -0.0472 (7 ações), PASS: Δ 0.0000 (1 ações), REROLL: Δ 0.0000 (18 ações)
| Jogador 7 | 70 | 14 | 7 | 49 | 0.0077 | -0.0295 | 0.0002 | 0.4670 | 0.0075 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0284 (9 ações), BUY_XP: Δ 0.0059 (38 ações), CRAFT_AND_EQUIP: Δ 0.0037 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ -0.0444 (5 ações), MOVE_BOARD: Δ 0.0956 (8 ações), SELL: Δ 0.0000 (1 ações)
| Jogador 8 | 43 | 13 | 5 | 25 | 0.0136 | -0.2113 | 0.0055 | 0.3737 | 0.0081 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0300 (2 ações), BUY_XP: Δ 0.0050 (24 ações), CRAFT_AND_EQUIP: Δ 0.0000 (4 ações), MOVE_BENCH: Δ -0.5096 (1 ações), MOVE_BOARD: Δ 0.0861 (12 ações)
- Jogador 1 — rounds avaliados: 40; correlação estrutural/combate: 0.053; posicional/combate: 0.060.
- Jogador 1 — combate positive: score estrutural prévio 0.082
  score posicional prévio 0.282
- Jogador 1 — combate negative: score estrutural prévio 0.071
  score posicional prévio 0.281
- Jogador 2 — rounds avaliados: 20; correlação estrutural/combate: 0.183; posicional/combate: -0.028.
- Jogador 2 — combate positive: sem amostra estrutural prévia
- Jogador 2 — combate negative: score estrutural prévio -1.013
  score posicional prévio 0.134
- Jogador 3 — rounds avaliados: 41; correlação estrutural/combate: -0.107; posicional/combate: 0.077.
- Jogador 3 — combate positive: score estrutural prévio 0.003
  score posicional prévio 0.136
- Jogador 3 — combate negative: score estrutural prévio 0.033
  score posicional prévio 0.127
- Jogador 4 — rounds avaliados: 41; correlação estrutural/combate: 0.202; posicional/combate: 0.064.
- Jogador 4 — combate positive: score estrutural prévio 0.251
  score posicional prévio 0.210
- Jogador 4 — combate negative: score estrutural prévio 0.189
  score posicional prévio 0.200
- Jogador 5 — rounds avaliados: 27; correlação estrutural/combate: 0.128; posicional/combate: 0.046.
- Jogador 5 — combate positive: score estrutural prévio 0.025
  score posicional prévio 0.445
- Jogador 5 — combate negative: score estrutural prévio -0.012
  score posicional prévio 0.420
- Jogador 6 — rounds avaliados: 20; correlação estrutural/combate: 0.316; posicional/combate: -0.213.
- Jogador 6 — combate positive: score estrutural prévio -0.918
  score posicional prévio 0.278
- Jogador 6 — combate negative: score estrutural prévio -0.952
  score posicional prévio 0.313
- Jogador 7 — rounds avaliados: 31; correlação estrutural/combate: -0.119; posicional/combate: 0.035.
- Jogador 7 — combate positive: score estrutural prévio -0.053
  score posicional prévio 0.478
- Jogador 7 — combate negative: score estrutural prévio 0.022
  score posicional prévio 0.478
- Jogador 8 — rounds avaliados: 21; correlação estrutural/combate: 0.301; posicional/combate: 0.087.
- Jogador 8 — combate positive: score estrutural prévio 0.088
  score posicional prévio 0.466
- Jogador 8 — combate negative: score estrutural prévio -0.249
  score posicional prévio 0.379

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 137 | OK (137) | 8 | 1 | 0 | 0 | 9 | 1 |
- Jogador 1 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_InfinityEdge, TFT_Item_JeweledGauntlet, TFT_Item_MadredsBloodrazor, TFT_Item_RabadonsDeathcap, TFT_Item_RedBuff, TFT_Item_RunaansHurricane, TFT_Item_SpectralGauntlet, TFT_Item_TitansResolve; eventos: COMPONENT_LOOT_GRANTED: 29.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 59 | OK (59) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 2 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 2 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 3 | 142 | OK (142) | 9 | 0 | 0 | 0 | 9 | 3 |
- Jogador 3 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_Deathblade, TFT_Item_GuinsoosRageblade, TFT_Item_InfinityEdge, TFT_Item_NightHarvester, TFT_Item_Redemption, TFT_Item_SteraksGage, TFT_Item_TitansResolve; eventos: COMPONENT_LOOT_GRANTED: 29.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 143 | OK (143) | 9 | 0 | 0 | 0 | 9 | 1 |
- Jogador 4 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_BlueBuff, TFT_Item_InfinityEdge, TFT_Item_JeweledGauntlet, TFT_Item_Leviathan, TFT_Item_PowerGauntlet, TFT_Item_Quicksilver, TFT_Item_SpectralGauntlet, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 29.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 86 | OK (86) | 7 | 0 | 0 | 0 | 7 | 2 |
- Jogador 5 — IDs equipados observados: TFT_Item_Crownguard, TFT_Item_InfinityEdge, TFT_Item_IonicSpark, TFT_Item_Leviathan, TFT_Item_Morellonomicon, TFT_Item_Quicksilver, TFT_Item_TitansResolve; eventos: COMPONENT_LOOT_GRANTED: 29.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
| Jogador 6 | 59 | OK (59) | 2 | 0 | 0 | 7 | 2 | 0 |
- Jogador 6 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 2 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 7 | 100 | OK (100) | 7 | 0 | 0 | 0 | 7 | 2 |
- Jogador 7 — IDs equipados observados: TFT_Item_NightHarvester, TFT_Item_RabadonsDeathcap, TFT_Item_Redemption, TFT_Item_SpectralGauntlet, TFT_Item_TitansResolve; eventos: COMPONENT_LOOT_GRANTED: 29.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 63 | OK (63) | 4 | 0 | 0 | 3 | 4 | 0 |
- Jogador 8 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_InfinityEdge, TFT_Item_LastWhisper, TFT_Item_Redemption; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 4 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.234 | 0.000 |
| Jogador 1 | 1-2 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.071 | 0.000 |
| Jogador 1 | 1-3 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 5 | 0 | 3 → 3 | 0.234 | 0.000 |
| Jogador 1 | 1-4 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 1 | 11% → 14% | 5 → 4 | 5 | 3 → 4 | -0.020 | 0.000 |
| Jogador 1 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 4 → 9 | 0 | 4 → 4 | 0.009 | -0.827 |
| Jogador 1 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 9 → 7 | 8 | 4 → 5 | 0.000 | 0.912 |
| Jogador 1 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 7 → 10 | 4 | 5 → 5 | 0.031 | 0.912 |
| Jogador 1 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 10 → 8 | 8 | 5 → 6 | 0.000 | 0.000 |
| Jogador 1 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 8 → 7 | 8 | 6 → 6 | 0.000 | 0.912 |
| Jogador 1 | 2-6 | 4 | 6.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 18% | 7 → 5 | 7 | 6 → 6 | -0.001 | -0.634 |
| Jogador 1 | 2-7 | 3 | 4.000 | 4.000 | 0 → 0 | 1 → 1 | 18% → 21% | 5 → 6 | 4 | 6 → 6 | 0.036 | 0.000 |
| Jogador 1 | 3-1 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 21% → 21% | 6 → 9 | 3 | 6 → 6 | 0.000 | -0.878 |
| Jogador 1 | 3-2 | 3 | 0.000 | 14.000 | 0 → 0 | 1 → 1 | 21% → 21% | 9 → 8 | 7 | 6 → 6 | 0.000 | 0.950 |
| Jogador 1 | 3-3 | 3 | 0.000 | 12.000 | 0 → 0 | 1 → 1 | 21% → 21% | 8 → 9 | 6 | 6 → 6 | 0.000 | 1.028 |
| Jogador 1 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 9 → 7 | 8 | 6 → 7 | 0.000 | 0.000 |
| Jogador 1 | 3-5 | 3 | 6.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 25% | 7 → 5 | 7 | 7 → 7 | 0.019 | -0.921 |
| Jogador 1 | 3-6 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 5 → 6 | 5 | 7 → 7 | 0.000 | 0.983 |
| Jogador 1 | 3-7 | 3 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 25% → 25% | 6 → 5 | 6 | 7 → 7 | 0.000 | 0.000 |
| Jogador 1 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 5 → 12 | 0 | 7 → 7 | 0.000 | 1.045 |
| Jogador 1 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 12 → 11 | 8 | 7 → 7 | 0.000 | 1.045 |
| Jogador 1 | 4-3 | 4 | 0.000 | -2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 11 → 11 | 8 | 7 → 7 | 0.000 | 0.740 |
| Jogador 1 | 4-4 | 4 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 25% → 25% | 11 → 11 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 1 | 4-5 | 4 | 8.000 | -8.000 | 0 → 0 | 1 → 1 | 25% → 29% | 11 → 8 | 8 | 7 → 8 | 0.001 | -0.679 |
| Jogador 1 | 4-6 | 4 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 29% → 29% | 8 → 8 | 8 | 8 → 8 | 0.000 | -0.679 |
| Jogador 1 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 8 → 6 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 1 | 5-1 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 6 → 8 | 4 | 8 → 8 | 0.000 | -0.725 |
| Jogador 1 | 5-2 | 4 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 29% → 29% | 8 → 9 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 1 | 5-3 | 4 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 29% → 29% | 9 → 10 | 8 | 8 → 8 | 0.000 | -0.725 |
| Jogador 1 | 5-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 10 → 8 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 1 | 5-5 | 3 | 6.000 | -6.000 | 0 → 0 | 1 → 1 | 29% → 32% | 8 → 6 | 8 | 8 → 9 | 0.007 | 1.024 |
| Jogador 1 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 32% → 32% | 6 → 9 | 6 | 9 → 9 | 0.000 | 0.726 |
| Jogador 1 | 5-7 | 4 | 0.000 | 12.000 | 0 → 0 | 1 → 1 | 32% → 32% | 9 → 9 | 9 | 9 → 9 | 0.000 | 0.000 |
| Jogador 1 | 6-1 | 4 | 0.000 | 16.000 | 0 → 0 | 1 → 2 | 32% → 32% | 9 → 7 | 8 | 9 → 9 | 0.000 | 0.000 |
| Jogador 1 | 6-2 | 3 | 0.000 | 12.000 | 0 → 0 | 2 → 3 | 32% → 32% | 7 → 8 | 6 | 9 → 9 | 0.000 | 1.049 |
| Jogador 1 | 6-3 | 5 | 0.000 | 14.000 | 0 → 0 | 3 → 2 | 32% → 32% | 8 → 7 | 8 | 9 → 9 | 0.000 | 0.000 |
| Jogador 1 | 6-4 | 4 | 0.000 | 4.000 | 0 → 0 | 2 → 2 | 32% → 32% | 7 → 7 | 7 | 9 → 9 | 0.000 | 0.000 |
| Jogador 1 | 6-5 | 4 | 0.000 | 2.000 | 0 → 0 | 2 → 3 | 32% → 32% | 7 → 9 | 7 | 9 → 9 | 0.000 | 0.759 |
| Jogador 1 | 6-6 | 4 | 0.000 | -6.000 | 0 → 0 | 3 → 3 | 32% → 32% | 9 → 12 | 8 | 9 → 9 | 0.000 | 0.759 |
| Jogador 1 | 6-7 | 5 | 0.000 | -6.000 | 0 → 0 | 3 → 2 | 32% → 32% | 12 → 10 | 12 | 9 → 9 | 0.000 | 0.000 |
| Jogador 1 | 7-1 | 4 | -38.000 | -54.000 | 0 → 0 | 2 → 0 | 32% → 0% | 10 → 2 | 8 | 9 → 9 | -0.108 | -0.688 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 22, PAIR_POTENTIAL: 4; mudanças de composição: 0; posicionamento melhorou em 8 ações e piorou em 6.
- Jogador 1 — estado final: ouro 2, nível 9, vida 7.0, colocação 3.
| Jogador 2 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.093 | 0.000 |
| Jogador 2 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.205 | 0.000 |
| Jogador 2 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 3 | 4 | 3 → 4 | 0.119 | 0.000 |
| Jogador 2 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 3 → 7 | 0 | 4 → 4 | -0.118 | 0.000 |
| Jogador 2 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 8 | 4 | 4 → 5 | 0.092 | -0.824 |
| Jogador 2 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 8 → 6 | 8 | 5 → 5 | 0.000 | -0.860 |
| Jogador 2 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 6 → 8 | 4 | 5 → 5 | -0.138 | -0.860 |
| Jogador 2 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 8 → 14 | 0 | 5 → 5 | 0.019 | 0.000 |
| Jogador 2 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 14 → 17 | 4 | 5 → 6 | 0.001 | -0.860 |
| Jogador 2 | 2-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 19 | 6 | 6 → 6 | 0.000 | -0.684 |
| Jogador 2 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 19 → 23 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 23 → 28 | 4 | 6 → 6 | 0.000 | -0.829 |
| Jogador 2 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 28 → 34 | 4 | 6 → 6 | 0.000 | -0.896 |
| Jogador 2 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 34 → 41 | 4 | 6 → 6 | 0.000 | -0.983 |
| Jogador 2 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 41 → 48 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 48 → 56 | 4 | 6 → 6 | 0.000 | -0.896 |
| Jogador 2 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 56 → 65 | 4 | 6 → 6 | 0.000 | -0.971 |
| Jogador 2 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 65 → 74 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 2 | 4-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 74 → 84 | 3 | 6 → 6 | 0.107 | -0.994 |
| Jogador 2 | 4-2 | 3 | -8.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 0% | 84 → 81 | 3 | 6 → 6 | 0.222 | -0.994 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 2; mudanças de composição: 0; posicionamento melhorou em 10 ações e piorou em 7.
- Jogador 2 — estado final: ouro 81, nível 6, vida 5.0, colocação 8.
| Jogador 3 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.226 | 0.000 |
| Jogador 3 | 1-2 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 1 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.121 | 0.000 |
| Jogador 3 | 1-3 | 3 | 2.000 | 0.000 | 0 → 0 | 1 → 2 | 7% → 11% | 2 → 4 | 1 | 3 → 3 | -0.021 | 0.000 |
| Jogador 3 | 1-4 | 3 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 11% → 14% | 4 → 4 | 4 | 3 → 4 | -0.040 | 0.000 |
| Jogador 3 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 14% → 14% | 4 → 10 | 0 | 4 → 4 | 0.002 | 0.912 |
| Jogador 3 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 14% → 14% | 10 → 9 | 8 | 4 → 5 | -0.001 | 0.837 |
| Jogador 3 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 14% → 14% | 9 → 8 | 8 | 5 → 5 | 0.000 | 0.854 |
| Jogador 3 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 14% → 14% | 8 → 6 | 8 | 5 → 6 | -0.001 | 0.000 |
| Jogador 3 | 2-5 | 3 | 4.000 | 0.000 | 0 → 0 | 2 → 2 | 14% → 18% | 6 → 7 | 6 | 6 → 6 | 0.024 | 0.951 |
| Jogador 3 | 2-6 | 4 | 4.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 21% | 7 → 9 | 6 | 6 → 6 | 0.004 | 0.729 |
| Jogador 3 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 9 → 8 | 8 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 8 → 13 | 4 | 6 → 6 | 0.000 | 0.995 |
| Jogador 3 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 13 → 10 | 8 | 6 → 7 | -0.001 | -0.892 |
| Jogador 3 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 10 → 8 | 8 | 7 → 7 | 0.000 | -0.892 |
| Jogador 3 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 8 → 6 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 3 | 3-5 | 3 | 4.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 25% | 6 → 6 | 6 | 7 → 7 | 0.004 | 0.961 |
| Jogador 3 | 3-6 | 3 | 0.000 | 4.000 | 0 → 0 | 2 → 3 | 25% → 25% | 6 → 7 | 6 | 7 → 7 | 0.000 | 1.037 |
| Jogador 3 | 3-7 | 3 | 0.000 | 4.000 | 0 → 0 | 3 → 3 | 25% → 25% | 7 → 7 | 6 | 7 → 7 | -0.020 | 0.000 |
| Jogador 3 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 25% → 25% | 7 → 14 | 0 | 7 → 7 | 0.000 | 1.045 |
| Jogador 3 | 4-2 | 3 | 4.000 | -4.000 | 0 → 0 | 3 → 3 | 25% → 29% | 14 → 13 | 8 | 7 → 8 | 0.013 | 0.961 |
| Jogador 3 | 4-3 | 4 | 0.000 | 24.000 | 0 → 0 | 3 → 3 | 29% → 29% | 13 → 9 | 12 | 8 → 8 | 0.000 | 0.789 |
| Jogador 3 | 4-4 | 4 | 0.000 | 10.000 | 0 → 0 | 3 → 3 | 29% → 29% | 9 → 7 | 9 | 8 → 8 | 0.000 | 0.000 |
| Jogador 3 | 4-5 | 4 | 0.000 | 2.000 | 0 → 0 | 3 → 3 | 29% → 29% | 7 → 11 | 7 | 8 → 8 | 0.000 | 0.721 |
| Jogador 3 | 4-6 | 4 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 11 → 16 | 4 | 8 → 8 | 0.000 | 0.751 |
| Jogador 3 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 16 → 16 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 3 | 5-1 | 4 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 16 → 21 | 4 | 8 → 8 | 0.000 | 0.000 |
| Jogador 3 | 5-2 | 4 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 21 → 19 | 12 | 8 → 8 | 0.000 | 0.734 |
| Jogador 3 | 5-3 | 4 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 19 → 16 | 12 | 8 → 8 | 0.000 | 0.759 |
| Jogador 3 | 5-4 | 3 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 16 → 16 | 8 | 8 → 9 | 0.000 | 0.000 |
| Jogador 3 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 16 → 17 | 8 | 9 → 9 | 0.000 | 1.012 |
| Jogador 3 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 17 → 10 | 12 | 9 → 9 | 0.000 | -0.688 |
| Jogador 3 | 5-7 | 4 | 0.000 | -8.000 | 0 → 0 | 3 → 3 | 29% → 29% | 10 → 11 | 8 | 9 → 9 | 0.000 | 0.000 |
| Jogador 3 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 11 → 9 | 8 | 9 → 9 | 0.000 | -0.712 |
| Jogador 3 | 6-2 | 3 | 0.000 | 0.000 | 0 → 0 | 3 → 3 | 29% → 29% | 9 → 7 | 8 | 9 → 9 | 0.000 | -0.983 |
| Jogador 3 | 6-3 | 5 | 0.000 | -8.000 | 0 → 0 | 3 → 3 | 29% → 29% | 7 → 18 | 0 | 9 → 9 | 0.000 | -0.570 |
| Jogador 3 | 6-4 | 4 | 0.000 | -8.000 | 0 → 0 | 3 → 3 | 29% → 29% | 18 → 25 | 4 | 9 → 10 | 0.000 | 0.000 |
| Jogador 3 | 6-5 | 4 | 0.000 | 8.000 | 0 → 0 | 3 → 2 | 29% → 25% | 25 → 26 | 6 | 10 → 10 | -0.023 | 0.000 |
| Jogador 3 | 6-6 | 4 | 8.000 | -24.000 | 0 → 0 | 2 → 2 | 25% → 29% | 26 → 44 | 0 | 10 → 10 | 0.025 | 0.000 |
| Jogador 3 | 6-7 | 5 | 0.000 | 8.000 | 0 → 0 | 2 → 3 | 29% → 29% | 44 → 50 | 4 | 10 → 10 | 0.000 | 0.000 |
| Jogador 3 | 7-1 | 4 | 0.000 | 20.000 | 0 → 0 | 3 → 3 | 29% → 29% | 50 → 50 | 10 | 10 → 10 | 0.000 | 0.000 |
| Jogador 3 | 7-2 | 5 | -32.000 | -28.000 | 0 → 0 | 3 → 0 | 29% → 0% | 50 → 49 | 9 | 10 → 10 | -0.033 | -0.560 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 14, IMMEDIATE_UPGRADE: 1, PAIR_POTENTIAL: 6; mudanças de composição: 0; posicionamento melhorou em 12 ações e piorou em 11.
- Jogador 3 — estado final: ouro 49, nível 10, vida 9.0, colocação 2.
| Jogador 4 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.155 | 0.000 |
| Jogador 4 | 1-2 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.131 | 0.000 |
| Jogador 4 | 1-3 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 5 | 0 | 3 → 3 | -0.005 | 0.000 |
| Jogador 4 | 1-4 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 1 | 11% → 14% | 5 → 4 | 5 | 3 → 4 | -0.041 | 0.000 |
| Jogador 4 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 4 → 10 | 0 | 4 → 4 | 0.009 | 0.879 |
| Jogador 4 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 10 → 9 | 8 | 4 → 5 | 0.005 | 0.912 |
| Jogador 4 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 9 → 8 | 8 | 5 → 5 | 0.000 | 0.896 |
| Jogador 4 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 8 → 6 | 8 | 5 → 6 | 0.005 | 0.000 |
| Jogador 4 | 2-5 | 3 | 4.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 18% | 6 → 5 | 6 | 6 → 6 | 0.038 | -0.862 |
| Jogador 4 | 2-6 | 4 | 2.000 | 0.000 | 0 → 0 | 1 → 2 | 18% → 21% | 5 → 6 | 5 | 6 → 6 | 0.012 | 0.676 |
| Jogador 4 | 2-7 | 3 | 0.000 | 0.000 | 0 → 1 | 2 → 1 | 21% → 18% | 6 → 6 | 5 | 6 → 6 | -0.006 | 0.000 |
| Jogador 4 | 3-1 | 3 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 18% → 18% | 6 → 7 | 4 | 6 → 6 | 0.000 | -0.938 |
| Jogador 4 | 3-2 | 3 | 4.000 | 0.000 | 1 → 1 | 1 → 1 | 18% → 21% | 7 → 7 | 6 | 6 → 7 | 0.076 | 0.950 |
| Jogador 4 | 3-3 | 3 | 6.000 | 0.000 | 1 → 1 | 1 → 1 | 21% → 25% | 7 → 7 | 7 | 7 → 7 | 0.009 | 1.037 |
| Jogador 4 | 3-4 | 3 | 0.000 | 12.000 | 1 → 1 | 1 → 2 | 25% → 25% | 7 → 7 | 6 | 7 → 7 | 0.000 | 0.000 |
| Jogador 4 | 3-5 | 3 | 0.000 | 6.000 | 1 → 1 | 2 → 2 | 25% → 25% | 7 → 8 | 6 | 7 → 7 | -0.017 | 0.978 |
| Jogador 4 | 3-6 | 3 | 0.000 | 0.000 | 1 → 1 | 2 → 2 | 25% → 25% | 8 → 7 | 8 | 7 → 7 | 0.000 | 1.037 |
| Jogador 4 | 3-7 | 3 | 6.000 | -6.000 | 1 → 2 | 2 → 1 | 25% → 25% | 7 → 6 | 7 | 7 → 7 | 0.010 | 0.000 |
| Jogador 4 | 4-1 | 3 | 0.000 | 0.000 | 2 → 2 | 1 → 1 | 25% → 25% | 6 → 14 | 0 | 7 → 7 | -0.086 | 0.933 |
| Jogador 4 | 4-2 | 3 | 0.000 | 0.000 | 2 → 2 | 1 → 1 | 25% → 25% | 14 → 11 | 8 | 7 → 7 | 0.000 | -0.905 |
| Jogador 4 | 4-3 | 4 | 0.000 | -12.000 | 2 → 2 | 1 → 1 | 25% → 25% | 11 → 18 | 8 | 7 → 7 | 0.015 | 0.713 |
| Jogador 4 | 4-4 | 4 | 0.000 | 0.000 | 2 → 2 | 1 → 1 | 25% → 25% | 18 → 11 | 12 | 7 → 8 | 0.003 | 0.000 |
| Jogador 4 | 4-5 | 4 | 0.000 | 6.000 | 2 → 2 | 1 → 1 | 25% → 25% | 11 → 5 | 11 | 8 → 8 | -0.015 | 0.000 |
| Jogador 4 | 4-6 | 4 | 0.000 | -6.000 | 2 → 2 | 1 → 1 | 25% → 25% | 5 → 7 | 8 | 8 → 8 | 0.015 | 0.721 |
| Jogador 4 | 4-7 | 3 | 6.000 | 0.000 | 2 → 2 | 1 → 1 | 25% → 29% | 7 → 6 | 7 | 8 → 8 | 0.014 | 0.000 |
| Jogador 4 | 5-1 | 4 | 0.000 | 6.000 | 2 → 2 | 1 → 1 | 29% → 29% | 6 → 10 | 3 | 8 → 8 | 0.000 | 0.771 |
| Jogador 4 | 5-2 | 4 | 0.000 | 20.000 | 2 → 2 | 1 → 1 | 29% → 29% | 10 → 7 | 10 | 8 → 8 | 0.000 | 0.734 |
| Jogador 4 | 5-3 | 4 | 0.000 | 0.000 | 2 → 2 | 1 → 1 | 29% → 29% | 7 → 11 | 7 | 8 → 8 | 0.000 | 0.771 |
| Jogador 4 | 5-4 | 3 | 0.000 | 0.000 | 2 → 2 | 1 → 1 | 29% → 29% | 11 → 10 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 4 | 5-5 | 3 | 0.000 | 0.000 | 2 → 2 | 1 → 1 | 29% → 29% | 10 → 7 | 8 | 8 → 8 | 0.000 | -0.967 |
| Jogador 4 | 5-6 | 4 | 0.000 | -4.000 | 2 → 2 | 1 → 1 | 29% → 29% | 7 → 7 | 8 | 8 → 9 | 0.000 | 0.755 |
| Jogador 4 | 5-7 | 4 | 8.000 | -8.000 | 2 → 2 | 1 → 1 | 29% → 32% | 7 → 8 | 6 | 9 → 9 | 0.003 | 0.000 |
| Jogador 4 | 6-1 | 4 | 0.000 | 10.000 | 2 → 2 | 1 → 1 | 32% → 32% | 8 → 10 | 5 | 9 → 9 | 0.000 | 0.762 |
| Jogador 4 | 6-2 | 3 | 0.000 | 16.000 | 2 → 2 | 1 → 2 | 32% → 32% | 10 → 8 | 8 | 9 → 9 | 0.000 | 0.000 |
| Jogador 4 | 6-3 | 5 | -2.000 | 14.000 | 2 → 2 | 2 → 2 | 32% → 32% | 8 → 7 | 8 | 9 → 9 | -0.021 | 0.609 |
| Jogador 4 | 6-4 | 4 | 0.000 | 6.000 | 2 → 2 | 2 → 2 | 32% → 32% | 7 → 6 | 7 | 9 → 9 | -0.030 | 0.000 |
| Jogador 4 | 6-5 | 4 | 0.000 | -8.000 | 2 → 2 | 2 → 2 | 32% → 32% | 6 → 8 | 8 | 9 → 9 | 0.015 | -0.712 |
| Jogador 4 | 6-6 | 4 | 0.000 | -2.000 | 2 → 2 | 2 → 2 | 32% → 32% | 8 → 7 | 8 | 9 → 9 | 0.015 | -0.712 |
| Jogador 4 | 6-7 | 5 | 0.000 | -10.000 | 2 → 2 | 2 → 1 | 32% → 32% | 7 → 10 | 8 | 9 → 9 | 0.012 | 0.000 |
| Jogador 4 | 7-1 | 4 | 0.000 | 0.000 | 2 → 2 | 1 → 1 | 32% → 32% | 10 → 8 | 8 | 9 → 9 | 0.000 | 0.743 |
| Jogador 4 | 7-2 | 5 | 0.000 | 0.000 | 2 → 2 | 1 → 1 | 32% → 32% | 8 → 1 | 11 | 9 → 10 | -0.012 | 0.604 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 21, IMMEDIATE_UPGRADE: 4, PAIR_POTENTIAL: 6; mudanças de composição: 0; posicionamento melhorou em 21 ações e piorou em 14.
- Jogador 4 — estado final: ouro 1, nível 10, vida 19.0, colocação 1.
| Jogador 5 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.228 | 0.000 |
| Jogador 5 | 1-2 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 3 | 3 | 3 → 3 | 0.001 | 0.000 |
| Jogador 5 | 1-3 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 0 | 4% → 11% | 3 → 4 | 2 | 3 → 3 | 0.191 | 0.000 |
| Jogador 5 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 4 | 4 | 3 → 4 | 0.031 | 0.000 |
| Jogador 5 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 4 → 10 | 0 | 4 → 4 | 0.016 | 0.871 |
| Jogador 5 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 10 → 9 | 8 | 4 → 5 | 0.005 | 0.854 |
| Jogador 5 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 9 → 6 | 8 | 5 → 5 | 0.000 | -0.807 |
| Jogador 5 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 6 → 7 | 4 | 5 → 6 | 0.012 | 0.000 |
| Jogador 5 | 2-5 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 7 | 6 | 6 → 6 | 0.007 | 0.912 |
| Jogador 5 | 2-6 | 4 | 4.000 | 0.000 | 0 → 0 | 0 → 1 | 14% → 18% | 7 → 6 | 6 | 6 → 6 | -0.007 | -0.646 |
| Jogador 5 | 2-7 | 3 | 2.000 | 0.000 | 0 → 0 | 1 → 2 | 18% → 21% | 6 → 6 | 5 | 6 → 6 | -0.014 | 0.000 |
| Jogador 5 | 3-1 | 3 | 0.000 | 4.000 | 0 → 0 | 2 → 3 | 21% → 21% | 6 → 10 | 2 | 6 → 6 | 0.000 | 1.028 |
| Jogador 5 | 3-2 | 3 | 2.000 | 4.000 | 0 → 0 | 3 → 2 | 21% → 21% | 10 → 10 | 5 | 6 → 6 | -0.016 | -0.892 |
| Jogador 5 | 3-3 | 3 | 0.000 | 14.000 | 0 → 0 | 2 → 2 | 21% → 21% | 10 → 9 | 7 | 6 → 6 | 0.000 | 0.950 |
| Jogador 5 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 9 → 6 | 8 | 6 → 7 | 0.005 | 0.000 |
| Jogador 5 | 3-5 | 3 | 2.000 | -2.000 | 0 → 0 | 2 → 1 | 21% → 18% | 6 → 8 | 5 | 7 → 7 | -0.026 | 1.017 |
| Jogador 5 | 3-6 | 3 | 8.000 | -8.000 | 0 → 1 | 1 → 1 | 18% → 21% | 8 → 5 | 8 | 7 → 7 | 0.007 | -0.925 |
| Jogador 5 | 3-7 | 3 | 8.000 | -12.000 | 1 → 1 | 1 → 1 | 21% → 25% | 5 → 9 | 4 | 7 → 7 | 0.062 | 0.000 |
| Jogador 5 | 4-1 | 3 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 9 → 16 | 0 | 7 → 7 | 0.000 | 1.045 |
| Jogador 5 | 4-2 | 3 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 16 → 15 | 8 | 7 → 7 | 0.000 | 1.045 |
| Jogador 5 | 4-3 | 4 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 15 → 8 | 12 | 7 → 7 | 0.000 | -0.700 |
| Jogador 5 | 4-4 | 4 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 8 → 5 | 8 | 7 → 8 | 0.002 | 0.000 |
| Jogador 5 | 4-5 | 4 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 5 → 7 | 4 | 8 → 8 | -0.031 | -0.700 |
| Jogador 5 | 4-6 | 4 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 7 → 9 | 4 | 8 → 8 | -0.058 | -0.712 |
| Jogador 5 | 4-7 | 3 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 9 → 7 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 5 | 5-1 | 4 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 7 → 9 | 4 | 8 → 8 | 0.000 | -0.700 |
| Jogador 5 | 5-2 | 4 | -38.000 | 0.000 | 1 → 0 | 1 → 0 | 25% → 0% | 9 → 1 | 8 | 8 → 8 | -0.061 | -0.688 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 7, IMMEDIATE_UPGRADE: 2, PAIR_POTENTIAL: 3; mudanças de composição: 0; posicionamento melhorou em 19 ações e piorou em 13.
- Jogador 5 — estado final: ouro 1, nível 8, vida 8.0, colocação 5.
| Jogador 6 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.025 | 0.000 |
| Jogador 6 | 1-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | -0.224 | 0.000 |
| Jogador 6 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 3 | 4 | 3 → 4 | 0.210 | 0.000 |
| Jogador 6 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 3 → 7 | 0 | 4 → 4 | -0.091 | 0.000 |
| Jogador 6 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 8 | 4 | 4 → 5 | 0.001 | -0.860 |
| Jogador 6 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 8 → 6 | 8 | 5 → 5 | 0.000 | -0.860 |
| Jogador 6 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 6 → 8 | 4 | 5 → 5 | 0.000 | -0.895 |
| Jogador 6 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 8 → 6 | 8 | 5 → 6 | 0.001 | 0.000 |
| Jogador 6 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 6 → 8 | 4 | 6 → 6 | -0.090 | -0.860 |
| Jogador 6 | 2-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 8 → 7 | 8 | 6 → 6 | 0.047 | -0.549 |
| Jogador 6 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 10 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 10 → 12 | 4 | 6 → 6 | 0.000 | 0.885 |
| Jogador 6 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 12 → 13 | 4 | 6 → 6 | 0.000 | -0.971 |
| Jogador 6 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 13 → 15 | 4 | 6 → 6 | 0.000 | -0.971 |
| Jogador 6 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 15 → 18 | 4 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 18 → 21 | 4 | 6 → 6 | 0.000 | -0.958 |
| Jogador 6 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 21 → 24 | 4 | 6 → 7 | 0.001 | -0.983 |
| Jogador 6 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 28 | 4 | 7 → 7 | 0.000 | 0.000 |
| Jogador 6 | 4-1 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 28 → 32 | 5 | 7 → 7 | 0.007 | -0.994 |
| Jogador 6 | 4-2 | 3 | -8.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 0% | 32 → 25 | 7 | 7 → 7 | 0.205 | -0.925 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 2; mudanças de composição: 0; posicionamento melhorou em 9 ações e piorou em 7.
- Jogador 6 — estado final: ouro 25, nível 7, vida 10.0, colocação 7.
| Jogador 7 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.155 | 0.000 |
| Jogador 7 | 1-2 | 4 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.023 | 0.000 |
| Jogador 7 | 1-3 | 3 | 2.000 | 0.000 | 0 → 0 | 0 → 1 | 7% → 11% | 3 → 5 | 1 | 3 → 3 | 0.046 | 0.000 |
| Jogador 7 | 1-4 | 3 | 2.000 | 0.000 | 0 → 0 | 1 → 1 | 11% → 14% | 5 → 4 | 5 | 3 → 4 | -0.003 | 0.000 |
| Jogador 7 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 4 → 10 | 0 | 4 → 4 | 0.009 | 0.912 |
| Jogador 7 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 10 → 7 | 8 | 4 → 5 | 0.013 | -0.791 |
| Jogador 7 | 2-3 | 3 | 4.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 18% | 7 → 7 | 6 | 5 → 5 | 0.031 | 0.951 |
| Jogador 7 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 7 → 8 | 4 | 5 → 5 | 0.149 | 0.000 |
| Jogador 7 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 8 → 7 | 8 | 5 → 6 | 0.016 | 0.918 |
| Jogador 7 | 2-6 | 4 | 4.000 | 0.000 | 0 → 0 | 1 → 2 | 18% → 21% | 7 → 8 | 6 | 6 → 6 | -0.014 | 0.689 |
| Jogador 7 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 8 → 6 | 8 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 6 → 9 | 4 | 6 → 6 | 0.000 | 0.937 |
| Jogador 7 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 9 → 9 | 8 | 6 → 7 | 0.016 | 1.028 |
| Jogador 7 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 9 → 10 | 8 | 7 → 7 | 0.000 | 1.028 |
| Jogador 7 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 10 → 10 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 7 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 10 → 7 | 8 | 7 → 7 | 0.000 | -0.905 |
| Jogador 7 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 7 → 9 | 4 | 7 → 7 | 0.009 | 1.028 |
| Jogador 7 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 9 → 6 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 7 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 6 → 11 | 0 | 7 → 7 | 0.000 | -0.875 |
| Jogador 7 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 11 → 9 | 8 | 7 → 8 | 0.016 | 0.983 |
| Jogador 7 | 4-3 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 9 → 6 | 8 | 8 → 8 | 0.046 | -0.669 |
| Jogador 7 | 4-4 | 4 | 4.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 25% | 6 → 5 | 6 | 8 → 8 | -0.001 | 0.000 |
| Jogador 7 | 4-5 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 5 → 7 | 4 | 8 → 8 | -0.060 | 0.740 |
| Jogador 7 | 4-6 | 4 | 6.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 29% | 7 → 5 | 7 | 8 → 8 | 0.002 | 0.000 |
| Jogador 7 | 4-7 | 3 | 0.000 | 2.000 | 0 → 0 | 2 → 2 | 29% → 29% | 5 → 5 | 5 | 8 → 8 | 0.000 | 0.000 |
| Jogador 7 | 5-1 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 5 → 8 | 4 | 8 → 8 | 0.000 | 0.746 |
| Jogador 7 | 5-2 | 4 | 0.000 | -2.000 | 0 → 0 | 2 → 2 | 29% → 29% | 8 → 6 | 8 | 8 → 8 | 0.000 | -0.696 |
| Jogador 7 | 5-3 | 4 | 0.000 | 0.000 | 0 → 1 | 2 → 1 | 29% → 25% | 6 → 6 | 6 | 8 → 8 | 0.030 | -0.712 |
| Jogador 7 | 5-4 | 3 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 6 → 12 | 0 | 8 → 8 | 0.000 | 0.000 |
| Jogador 7 | 5-5 | 3 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 25% → 25% | 12 → 10 | 8 | 8 → 9 | 0.000 | -0.950 |
| Jogador 7 | 5-6 | 4 | -26.000 | 0.000 | 1 → 0 | 1 → 0 | 25% → 0% | 10 → 2 | 8 | 9 → 9 | -0.168 | -0.712 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 6, IMMEDIATE_UPGRADE: 1, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 15 ações e piorou em 11.
- Jogador 7 — estado final: ouro 2, nível 9, vida 13.0, colocação 4.
| Jogador 8 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.226 | 0.000 |
| Jogador 8 | 1-2 | 4 | 2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 3 | 1 | 3 → 3 | -0.132 | 0.000 |
| Jogador 8 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 3 → 6 | 0 | 3 → 3 | 0.308 | 0.000 |
| Jogador 8 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 6 → 6 | 4 | 3 → 4 | 0.018 | 0.000 |
| Jogador 8 | 2-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 6 → 11 | 0 | 4 → 4 | 0.000 | -0.860 |
| Jogador 8 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 11 → 9 | 8 | 4 → 5 | 0.008 | -0.807 |
| Jogador 8 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 9 → 7 | 8 | 5 → 5 | 0.000 | -0.843 |
| Jogador 8 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 7 → 9 | 4 | 5 → 6 | -0.188 | 0.000 |
| Jogador 8 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 9 → 7 | 8 | 6 → 6 | 0.000 | -0.895 |
| Jogador 8 | 2-6 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 7 → 9 | 4 | 6 → 6 | 0.228 | 0.573 |
| Jogador 8 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 9 → 6 | 8 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 6 → 7 | 4 | 6 → 6 | 0.000 | -0.971 |
| Jogador 8 | 3-2 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 7 → 7 | 6 | 6 → 7 | -0.029 | 0.955 |
| Jogador 8 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 7 → 8 | 4 | 7 → 7 | -0.097 | -0.971 |
| Jogador 8 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 8 → 5 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 8 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 7 | 4 | 7 → 7 | 0.076 | 0.955 |
| Jogador 8 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 7 → 8 | 4 | 7 → 7 | -0.354 | -0.983 |
| Jogador 8 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 8 → 13 | 0 | 7 → 7 | 0.280 | 0.000 |
| Jogador 8 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 13 → 11 | 8 | 7 → 7 | 0.000 | -0.994 |
| Jogador 8 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 11 → 9 | 8 | 7 → 7 | 0.000 | -0.994 |
| Jogador 8 | 4-3 | 4 | -8.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 0% | 9 → 1 | 8 | 7 → 8 | -0.055 | -0.750 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 2; mudanças de composição: 0; posicionamento melhorou em 13 ações e piorou em 8.
- Jogador 8 — estado final: ouro 1, nível 8, vida 11.0, colocação 6.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 26 | 12 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 21 | 9 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 31 | 10 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Jogador 5 | 12 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Jogador 6 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 9 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **5**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


## Ciclo de vida de compras, unidades e custo de oportunidade

| Jogador | Compras executadas | Compras inconclusivas/falhas | Vendas executadas | Rollbacks explícitos | Transições de unidade | Anomalias |
|---|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 26 | 0 | 12 | 0 | 45 | 0 |
- Jogador 1 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (4, step 9): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — BUY (4, step 10): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (6, step 15): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (6, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (7, step 18): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (7, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (8, step 21): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (9, step 24): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (9, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (10, step 27): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (10, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (11, step 31): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (11, step 32): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (12, step 35): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (13, step 38): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (14, step 40): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (14, step 41): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (15, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (16, step 47): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (17, step 50): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (18, step 53): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (21, step 63): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (22, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (22, step 67): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (23, step 70): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (23, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (24, step 73): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (24, step 74): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (24, step 75): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (25, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (25, step 78): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (26, step 82): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (27, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (27, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (27, step 86): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (28, step 88): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (28, step 89): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (28, step 90): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (29, step 92): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (29, step 93): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (30, step 95): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (30, step 96): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (31, step 98): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (31, step 99): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (31, step 100): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (32, step 102): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (32, step 103): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (32, step 104): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (33, step 107): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (33, step 108): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (34, step 110): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (34, step 111): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (35, step 113): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (35, step 114): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (35, step 115): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (35, step 116): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (36, step 118): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (36, step 119): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (36, step 120): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (37, step 122): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (37, step 123): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (37, step 124): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (38, step 126): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (38, step 127): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (38, step 128): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (39, step 130): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (39, step 131): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (39, step 132): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — SELL (39, step 133): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (40, step 136): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (40, step 137): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 2 | 2 | 0 | 0 | 0 | 14 | 0 |
- Jogador 2 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (3, step 6): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (4, step 10): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (5, step 12): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (5, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (6, step 15): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (6, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (7, step 18): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (7, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 21): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (9, step 24): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (9, step 25): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (10, step 27): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (10, step 28): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (10, step 29): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (11, step 31): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (11, step 32): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (12, step 34): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (12, step 35): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (13, step 37): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (13, step 38): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (14, step 40): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (14, step 41): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (15, step 43): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (15, step 44): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (16, step 46): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (16, step 47): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (17, step 49): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (17, step 50): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (18, step 52): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — REROLL (18, step 53): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (19, step 55): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (20, step 58): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (20, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 3 | 21 | 0 | 9 | 0 | 38 | 0 |
- Jogador 3 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (3, step 6): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (4, step 9): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (4, step 10): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (6, step 15): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (6, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (7, step 18): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (7, step 19): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (8, step 21): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (9, step 24): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (9, step 25): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (10, step 27): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (10, step 28): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (11, step 32): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (12, step 35): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-32.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (13, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (14, step 41): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (15, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (16, step 47): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (17, step 50): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (18, step 53): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — BUY (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (21, step 63): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (22, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (22, step 67): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (23, step 70): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (23, step 71): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (24, step 75): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (25, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (25, step 78): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (26, step 82): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (27, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (27, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (27, step 86): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (28, step 88): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (28, step 89): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (28, step 90): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (29, step 92): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (29, step 93): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (30, step 95): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (30, step 96): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (31, step 98): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (31, step 99): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (31, step 100): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (32, step 102): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (32, step 103): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (32, step 104): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (33, step 107): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (33, step 108): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (34, step 110): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (34, step 111): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (35, step 113): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (35, step 116): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (36, step 118): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — SELL (36, step 119): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (37, step 123): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (37, step 124): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (38, step 126): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (38, step 127): ouro gasto realizado=0.0, ouro recuperado=5.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (38, step 128): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (39, step 133): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (40, step 136): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (40, step 137): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (41, step 139): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (41, step 140): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (41, step 141): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — SELL (41, step 142): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 4 | 31 | 0 | 10 | 0 | 51 | 0 |
- Jogador 4 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (4, step 9): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY (4, step 10): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (6, step 15): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (6, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (7, step 18): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (7, step 19): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (8, step 21): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (9, step 24): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (9, step 25): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (10, step 27): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (10, step 28): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (11, step 32): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (12, step 35): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (13, step 38): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (14, step 41): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (15, step 43): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (15, step 44): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (16, step 46): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (16, step 47): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (17, step 50): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (18, step 53): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (21, step 63): ouro gasto realizado=0.0, ouro recuperado=8.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (22, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (22, step 67): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (23, step 70): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (23, step 71): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (24, step 73): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (24, step 74): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (24, step 75): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (25, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (25, step 78): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (26, step 82): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (27, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (27, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (27, step 86): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (28, step 88): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (28, step 89): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (28, step 90): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (29, step 92): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (29, step 93): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (30, step 95): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (30, step 96): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (31, step 98): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (31, step 99): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (31, step 100): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (32, step 102): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (32, step 103): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (32, step 104): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (33, step 107): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (33, step 108): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (34, step 110): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (34, step 111): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (35, step 113): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (35, step 114): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (35, step 115): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (35, step 116): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (36, step 118): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (36, step 119): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (36, step 120): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (37, step 122): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (37, step 123): ouro gasto realizado=0.0, ouro recuperado=5.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (37, step 124): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (38, step 126): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (38, step 127): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (38, step 128): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (39, step 130): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (39, step 131): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (39, step 132): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (39, step 133): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (40, step 136): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (40, step 137): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (41, step 139): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (41, step 140): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — SELL (41, step 141): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (41, step 142): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 5 | 12 | 0 | 2 | 0 | 25 | 0 |
- Jogador 5 — BUY (2, step 2): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (2, step 3): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (4, step 9): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (4, step 10): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (6, step 15): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (6, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (7, step 18): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (7, step 19): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (8, step 21): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (8, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (9, step 24): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (9, step 25): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (10, step 27): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (10, step 28): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (11, step 32): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (12, step 35): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (13, step 37): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (13, step 38): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (14, step 40): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (14, step 41): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (15, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (16, step 47): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (17, step 50): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — SELL (18, step 53): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (21, step 63): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (22, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (23, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (24, step 73): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (24, step 74): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (24, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (25, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (25, step 78): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (26, step 82): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (27, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (27, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (27, step 86): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 6 | 2 | 0 | 0 | 0 | 9 | 0 |
- Jogador 6 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (3, step 6): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (4, step 10): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (5, step 12): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (6, step 15): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (6, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (7, step 18): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (8, step 21): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (9, step 24): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (9, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (10, step 27): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (10, step 28): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (11, step 31): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (11, step 32): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (12, step 34): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (12, step 35): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (13, step 37): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (13, step 38): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (14, step 40): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (14, step 41): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (15, step 43): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (15, step 44): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (16, step 46): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (16, step 47): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (17, step 49): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (17, step 50): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (18, step 52): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (18, step 53): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (19, step 55): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (19, step 56): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — REROLL (20, step 58): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (20, step 59): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 7 | 9 | 0 | 1 | 0 | 29 | 0 |
- Jogador 7 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (3, step 7): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (4, step 9): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY (4, step 10): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (6, step 15): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (6, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (7, step 18): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (7, step 19): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (8, step 21): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (8, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (9, step 24): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (9, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (10, step 27): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (10, step 28): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (11, step 32): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (12, step 35): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (13, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-32.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (14, step 41): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (15, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (16, step 47): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (18, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (21, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (22, step 66): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (22, step 67): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (23, step 70): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (23, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (24, step 73): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (24, step 74): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (24, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (25, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (25, step 78): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (26, step 82): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (27, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (27, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (27, step 86): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (28, step 88): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (28, step 89): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (28, step 90): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (30, step 95): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (30, step 96): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (31, step 98): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (31, step 99): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (31, step 100): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 8 | 2 | 0 | 0 | 0 | 18 | 0 |
- Jogador 8 — BUY (2, step 2): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (4, step 9): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 10): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (6, step 15): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (6, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (7, step 18): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (7, step 19): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (8, step 21): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (8, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (9, step 24): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (9, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (10, step 27): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (10, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (11, step 32): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (12, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-32.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY (13, step 38): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (15, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (18, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (18, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (19, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (19, step 56): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (21, step 61): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.

Custos realizados vêm de deltas observados. Custo potencial só deve ser estimado quando alternativas e premissas estiverem registradas; ausência de evidência permanece indisponível, não zero.
Identidade UUID é a referência forte. Fallback por campeão/estrela/local/slot é explicitamente fraco e não prova continuidade entre movimentos ou compactação.
Falha e rollback só são separados quando há evento explícito de rollback; sem isso o status permanece agrupado ou inconclusivo.


## Loops, indecisão e comportamento estratégico

| Jogador | Ações analisadas | Alertas | Sem mudança | Estado recorrente | Buy/sell/rebuy | Reroll sem progresso | XP/reroll | Pivots sem ganho | Pivot sem evidência nova | Troca de unidade | Plano inviável persistente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 89 | 3 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 |
- **Jogador 1 · round 10** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 1 · round 11** — ações: BUY=2.
- **Jogador 1 · round 12** — ações: BUY=1.
- **Jogador 1 · round 13** — ações: BUY=2.
- **Jogador 1 · round 14** — ações: BUY=2.
- **Jogador 1 · round 15** — ações: BUY_XP=2.
- **Jogador 1 · round 16** — ações: BUY=1, BUY_XP=1.
- **Jogador 1 · round 17** — ações: BUY=1, BUY_XP=1.
- **Jogador 1 · round 18** — ações: BUY=1, BUY_XP=1.
- **Jogador 1 · round 2** — ações: BUY=2, MOVE=1.
- **Jogador 1 · round 20** — ações: BUY_XP=2.
- **Jogador 1 · round 21** — ações: BUY_XP=2, SELL=1.
- **Jogador 1 · round 22** — ações: BUY_XP=2, SELL=1.
- **Jogador 1 · round 23** — ações: BUY_XP=2, MOVE=1.
- **Jogador 1 · round 24** — ações: BUY_XP=2, SELL=1.
- **Jogador 1 · round 25** — ações: BUY_XP=2.
- **Jogador 1 · round 26** — ações: BUY_XP=1.
- **Jogador 1 · round 27** — ações: BUY_XP=2, SELL=1.
- **Jogador 1 · round 28** — ações: BUY_XP=2, SELL=1.
- **Jogador 1 · round 29** — ações: BUY_XP=2.
- **Jogador 1 · round 3** — ações: MOVE=2.
- **Jogador 1 · round 30** — ações: BUY_XP=2.
- **Jogador 1 · round 31** — ações: BUY=1, BUY_XP=1, SELL=1.
- **Jogador 1 · round 32** — ações: BUY=2, SELL=1.
- **Jogador 1 · round 33** — ações: BUY=2.
- **Jogador 1 · round 34** — ações: BUY=2.
- **Jogador 1 · round 35** — ações: BUY=3, SELL=1.
- **Jogador 1 · round 36** — ações: BUY=1, BUY_XP=1, SELL=1.
- **Jogador 1 · round 37** — ações: BUY=1, BUY_XP=1, SELL=1.
- **Jogador 1 · round 38** — ações: BUY_XP=2, SELL=1.
- **Jogador 1 · round 39** — ações: BUY_XP=3, SELL=1.
- **Jogador 1 · round 4** — ações: BUY=1, BUY_XP=1.
- **Jogador 1 · round 40** — ações: BUY_XP=2.
- **Jogador 1 · round 6** — ações: BUY_XP=2.
- **Jogador 1 · round 7** — ações: BUY_XP=1, MOVE=1.
- **Jogador 1 · round 8** — ações: BUY_XP=2.
- **Jogador 1 · round 9** — ações: BUY_XP=2.
- **Jogador 1 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 3 MOVE, step 6 MOVE, step 7 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 1 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 53 BUY, step 75 SELL, step 114 BUY. DA_18_Teemo: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 1 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 38 BUY, step 86 SELL, step 119 BUY. DA_CrimsonRaptor18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
| Jogador 2 | 40 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 2 · round 10** — ações: REROLL=3.
- **Jogador 2 · round 11** — ações: REROLL=2.
- **Jogador 2 · round 12** — ações: REROLL=2.
- **Jogador 2 · round 13** — ações: REROLL=2.
- **Jogador 2 · round 14** — ações: REROLL=2.
- **Jogador 2 · round 15** — ações: REROLL=2.
- **Jogador 2 · round 16** — ações: REROLL=2.
- **Jogador 2 · round 17** — ações: REROLL=2.
- **Jogador 2 · round 18** — ações: REROLL=2.
- **Jogador 2 · round 19** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 2** — ações: HOLD=1, MOVE=2.
- **Jogador 2 · round 20** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 3** — ações: BUY_XP=1, MOVE=1.
- **Jogador 2 · round 4** — ações: MOVE=2.
- **Jogador 2 · round 5** — ações: BUY_XP=1, MOVE=1.
- **Jogador 2 · round 6** — ações: BUY_XP=2.
- **Jogador 2 · round 7** — ações: BUY_XP=1, MOVE=1.
- **Jogador 2 · round 8** — ações: MOVE=2.
- **Jogador 2 · round 9** — ações: REROLL=2.
- **Jogador 2 · REROLL_WITHOUT_BOARD_PROGRESS (CRITICAL)** — hypothesis; confiança=medium; janela=step 24 REROLL, step 25 REROLL, step 27 REROLL, step 28 REROLL, step 29 REROLL, step 31 REROLL, step 32 REROLL, step 34 REROLL, step 35 REROLL, step 37 REROLL, step 38 REROLL, step 40 REROLL, step 41 REROLL, step 43 REROLL, step 44 REROLL, step 46 REROLL, step 47 REROLL, step 49 REROLL, step 50 REROLL, step 52 REROLL, step 53 REROLL. 21 rerolls consecutivos sem ganho mensurável nos indicadores de tabuleiro disponíveis; isso não prova que a loja não trouxe valor. Custo realizado observado=42.0.
| Jogador 3 | 84 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
- **Jogador 3 · round 10** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 3 · round 11** — ações: BUY_XP=2.
- **Jogador 3 · round 12** — ações: BUY_XP=1.
- **Jogador 3 · round 13** — ações: BUY_XP=2.
- **Jogador 3 · round 14** — ações: BUY_XP=2.
- **Jogador 3 · round 15** — ações: BUY_XP=2.
- **Jogador 3 · round 16** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 17** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 18** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 2** — ações: BUY=2, MOVE=1.
- **Jogador 3 · round 20** — ações: BUY_XP=2.
- **Jogador 3 · round 21** — ações: BUY=3.
- **Jogador 3 · round 22** — ações: BUY=2, BUY_XP=1.
- **Jogador 3 · round 23** — ações: BUY=1, BUY_XP=1, SELL=1.
- **Jogador 3 · round 24** — ações: BUY_XP=1.
- **Jogador 3 · round 25** — ações: BUY_XP=2.
- **Jogador 3 · round 26** — ações: BUY_XP=1.
- **Jogador 3 · round 27** — ações: BUY_XP=3.
- **Jogador 3 · round 28** — ações: BUY_XP=3.
- **Jogador 3 · round 29** — ações: BUY_XP=2.
- **Jogador 3 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 30** — ações: BUY_XP=2.
- **Jogador 3 · round 31** — ações: BUY_XP=3.
- **Jogador 3 · round 32** — ações: BUY_XP=2, SELL=1.
- **Jogador 3 · round 33** — ações: BUY_XP=2.
- **Jogador 3 · round 34** — ações: BUY_XP=2.
- **Jogador 3 · round 35** — ações: SELL=2.
- **Jogador 3 · round 36** — ações: BUY_XP=1, SELL=1.
- **Jogador 3 · round 37** — ações: BUY=2.
- **Jogador 3 · round 38** — ações: MOVE=1, SELL=2.
- **Jogador 3 · round 39** — ações: BUY=1.
- **Jogador 3 · round 4** — ações: BUY_XP=1, MOVE=1.
- **Jogador 3 · round 40** — ações: BUY=2.
- **Jogador 3 · round 41** — ações: BUY=2, SELL=2.
- **Jogador 3 · round 6** — ações: BUY_XP=2.
- **Jogador 3 · round 7** — ações: BUY_XP=2.
- **Jogador 3 · round 8** — ações: BUY_XP=2.
- **Jogador 3 · round 9** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 3 MOVE, step 7 MOVE, step 10 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 4 | 93 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
- **Jogador 4 · round 10** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 4 · round 11** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 12** — ações: BUY_XP=1.
- **Jogador 4 · round 13** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 14** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 15** — ações: BUY=2.
- **Jogador 4 · round 16** — ações: BUY=2.
- **Jogador 4 · round 17** — ações: BUY_XP=2.
- **Jogador 4 · round 18** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 2** — ações: BUY=2, MOVE=1.
- **Jogador 4 · round 20** — ações: BUY_XP=2.
- **Jogador 4 · round 21** — ações: BUY_XP=2, SELL=1.
- **Jogador 4 · round 22** — ações: BUY_XP=3.
- **Jogador 4 · round 23** — ações: BUY=1, BUY_XP=2.
- **Jogador 4 · round 24** — ações: BUY_XP=2, SELL=1.
- **Jogador 4 · round 25** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 26** — ações: BUY=1.
- **Jogador 4 · round 27** — ações: BUY=3.
- **Jogador 4 · round 28** — ações: BUY=1, BUY_XP=1, SELL=1.
- **Jogador 4 · round 29** — ações: BUY_XP=2.
- **Jogador 4 · round 3** — ações: MOVE=2.
- **Jogador 4 · round 30** — ações: BUY_XP=2.
- **Jogador 4 · round 31** — ações: BUY_XP=2, SELL=1.
- **Jogador 4 · round 32** — ações: BUY=1, BUY_XP=1, SELL=1.
- **Jogador 4 · round 33** — ações: BUY=2.
- **Jogador 4 · round 34** — ações: BUY=2.
- **Jogador 4 · round 35** — ações: BUY=3, MOVE=1.
- **Jogador 4 · round 36** — ações: BUY=2, BUY_XP=1.
- **Jogador 4 · round 37** — ações: BUY_XP=2, SELL=1.
- **Jogador 4 · round 38** — ações: BUY_XP=2, SELL=1.
- **Jogador 4 · round 39** — ações: BUY_XP=2, SELL=2.
- **Jogador 4 · round 4** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 40** — ações: BUY_XP=2.
- **Jogador 4 · round 41** — ações: BUY=1, BUY_XP=2, SELL=1.
- **Jogador 4 · round 6** — ações: BUY_XP=2.
- **Jogador 4 · round 7** — ações: BUY_XP=2.
- **Jogador 4 · round 8** — ações: BUY_XP=2.
- **Jogador 4 · round 9** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 3 MOVE, step 6 MOVE, step 7 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 4 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 43 BUY, step 63 SELL, step 78 BUY. DA_Vi18: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
| Jogador 5 | 51 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 5 · round 10** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 5 · round 11** — ações: BUY=1, BUY_XP=1.
- **Jogador 5 · round 12** — ações: BUY=1.
- **Jogador 5 · round 13** — ações: BUY=2.
- **Jogador 5 · round 14** — ações: BUY=2.
- **Jogador 5 · round 15** — ações: BUY_XP=2.
- **Jogador 5 · round 16** — ações: BUY=1, BUY_XP=1.
- **Jogador 5 · round 17** — ações: BUY_XP=2.
- **Jogador 5 · round 18** — ações: BUY_XP=1, SELL=1.
- **Jogador 5 · round 2** — ações: BUY=2, SELL=1.
- **Jogador 5 · round 20** — ações: BUY_XP=2.
- **Jogador 5 · round 21** — ações: BUY_XP=3.
- **Jogador 5 · round 22** — ações: BUY_XP=2.
- **Jogador 5 · round 23** — ações: BUY_XP=1, MOVE=1.
- **Jogador 5 · round 24** — ações: BUY_XP=1, MOVE=2.
- **Jogador 5 · round 25** — ações: BUY_XP=2.
- **Jogador 5 · round 26** — ações: BUY_XP=1.
- **Jogador 5 · round 27** — ações: BUY_XP=2, MOVE=1.
- **Jogador 5 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 4** — ações: BUY_XP=1, MOVE=1.
- **Jogador 5 · round 6** — ações: BUY_XP=2.
- **Jogador 5 · round 7** — ações: BUY_XP=2.
- **Jogador 5 · round 8** — ações: BUY_XP=1, MOVE=1.
- **Jogador 5 · round 9** — ações: BUY=1, BUY_XP=1.
- **Jogador 5 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 2 BUY, step 3 SELL, step 25 BUY. DA_18_Elise: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
| Jogador 6 | 38 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 6 · round 10** — ações: BUY_XP=2, MOVE=1.
- **Jogador 6 · round 11** — ações: REROLL=2.
- **Jogador 6 · round 12** — ações: REROLL=2.
- **Jogador 6 · round 13** — ações: REROLL=2.
- **Jogador 6 · round 14** — ações: REROLL=2.
- **Jogador 6 · round 15** — ações: REROLL=2.
- **Jogador 6 · round 16** — ações: REROLL=2.
- **Jogador 6 · round 17** — ações: REROLL=2.
- **Jogador 6 · round 18** — ações: REROLL=2.
- **Jogador 6 · round 19** — ações: BUY=1, REROLL=1.
- **Jogador 6 · round 2** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 20** — ações: BUY=1, REROLL=1.
- **Jogador 6 · round 3** — ações: BUY_XP=1, MOVE=1.
- **Jogador 6 · round 4** — ações: MOVE=2.
- **Jogador 6 · round 5** — ações: BUY_XP=1.
- **Jogador 6 · round 6** — ações: BUY_XP=2.
- **Jogador 6 · round 7** — ações: BUY_XP=1.
- **Jogador 6 · round 8** — ações: BUY_XP=2.
- **Jogador 6 · round 9** — ações: BUY_XP=1, MOVE=1.
- **Jogador 6 · REROLL_WITHOUT_BOARD_PROGRESS (CRITICAL)** — hypothesis; confiança=medium; janela=step 31 REROLL, step 32 REROLL, step 34 REROLL, step 35 REROLL, step 37 REROLL, step 38 REROLL, step 40 REROLL, step 41 REROLL, step 43 REROLL, step 44 REROLL, step 46 REROLL, step 47 REROLL, step 49 REROLL, step 50 REROLL, step 52 REROLL, step 53 REROLL, step 55 REROLL. 17 rerolls consecutivos sem ganho mensurável nos indicadores de tabuleiro disponíveis; isso não prova que a loja não trouxe valor. Custo realizado observado=34.0.
| Jogador 7 | 61 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 7 · round 10** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 7 · round 11** — ações: BUY_XP=2.
- **Jogador 7 · round 12** — ações: BUY_XP=1.
- **Jogador 7 · round 13** — ações: BUY_XP=2.
- **Jogador 7 · round 14** — ações: BUY_XP=2.
- **Jogador 7 · round 15** — ações: BUY_XP=2.
- **Jogador 7 · round 16** — ações: BUY_XP=2.
- **Jogador 7 · round 17** — ações: BUY_XP=1, MOVE=1.
- **Jogador 7 · round 18** — ações: BUY_XP=2.
- **Jogador 7 · round 2** — ações: BUY=1, MOVE=2.
- **Jogador 7 · round 20** — ações: BUY_XP=2.
- **Jogador 7 · round 21** — ações: BUY_XP=2, MOVE=1.
- **Jogador 7 · round 22** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 7 · round 23** — ações: BUY_XP=1, MOVE=2.
- **Jogador 7 · round 24** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 7 · round 25** — ações: BUY=1, BUY_XP=1.
- **Jogador 7 · round 26** — ações: BUY_XP=1.
- **Jogador 7 · round 27** — ações: BUY_XP=2, SELL=1.
- **Jogador 7 · round 28** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 7 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 7 · round 30** — ações: BUY_XP=2.
- **Jogador 7 · round 31** — ações: BUY_XP=2, MOVE=1.
- **Jogador 7 · round 4** — ações: BUY=1, BUY_XP=1.
- **Jogador 7 · round 6** — ações: BUY_XP=2.
- **Jogador 7 · round 7** — ações: BUY=1, BUY_XP=1.
- **Jogador 7 · round 8** — ações: BUY_XP=1, MOVE=1.
- **Jogador 7 · round 9** — ações: BUY_XP=2.
| Jogador 8 | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 8 · round 10** — ações: BUY_XP=1, MOVE=2.
- **Jogador 8 · round 11** — ações: BUY_XP=2.
- **Jogador 8 · round 12** — ações: BUY_XP=1.
- **Jogador 8 · round 13** — ações: BUY=1, BUY_XP=1.
- **Jogador 8 · round 14** — ações: BUY_XP=1, MOVE=1.
- **Jogador 8 · round 15** — ações: BUY_XP=2.
- **Jogador 8 · round 16** — ações: BUY_XP=1, MOVE=1.
- **Jogador 8 · round 17** — ações: BUY_XP=1, MOVE=1.
- **Jogador 8 · round 18** — ações: MOVE=2.
- **Jogador 8 · round 19** — ações: BUY_XP=2.
- **Jogador 8 · round 2** — ações: BUY=1, MOVE=2.
- **Jogador 8 · round 20** — ações: BUY_XP=2.
- **Jogador 8 · round 21** — ações: BUY_XP=2.
- **Jogador 8 · round 3** — ações: MOVE=2.
- **Jogador 8 · round 4** — ações: BUY_XP=1, MOVE=1.
- **Jogador 8 · round 6** — ações: BUY_XP=2.
- **Jogador 8 · round 7** — ações: BUY_XP=2.
- **Jogador 8 · round 8** — ações: BUY_XP=1, MOVE=1.
- **Jogador 8 · round 9** — ações: BUY_XP=2.

Alertas de ciclo e pivot são hipóteses, não vereditos: a ausência de ganho mensurável não prova que a ação foi ruim. Cada evidência preserva referências para decisão, Evaluator, Planner/Controller, máscara e recompensas quando esses dados existem.
Máscaras, recomendações e rewards são contexto de auditoria; esta análise não altera ações, política ou recompensa PPO. Campos ausentes permanecem indisponíveis.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| MEDIUM | Jogador 1 | 5-6 | 100 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 1 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-2 | 81 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-5 | 764 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-6 | 813 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 3-7 | 861 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-1 | 912 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-2 | 960 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-3 | 1021 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-4 | 1081 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-5 | 1141 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-6 | 1201 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 4-7 | 1249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-1 | 1312 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-2 | 1373 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-3 | 1433 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-4 | 1481 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-5 | 1529 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-6 | 1594 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 5-7 | 1656 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-1 | 1720 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-2 | 1770 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-3 | 1845 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-4 | 1907 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-5 | 1969 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-6 | 2030 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 6-7 | 2102 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 1 | 7-1 | 2164 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 7-1 | 2165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 1-2 | 80 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-2 | 81 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-3 | 128 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-3 | 129 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-4 | 177 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-4 | 178 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-1 | 225 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-1 | 226 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-2 | 272 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-2 | 273 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-3 | 320 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-3 | 321 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-4 | 369 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-4 | 370 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-5 | 418 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-5 | 419 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-6 | 479 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-6 | 480 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-7 | 528 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-7 | 529 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-1 | 577 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-1 | 578 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-2 | 626 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-2 | 627 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-3 | 675 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-3 | 676 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-4 | 724 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-4 | 725 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-5 | 773 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-5 | 774 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-6 | 822 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-6 | 823 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-7 | 871 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-7 | 872 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-1 | 920 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-1 | 921 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-2 | 970 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-2 | 971 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 2-5 | 412 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-6 | 471 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-7 | 517 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-1 | 565 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-2 | 611 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 657 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-4 | 703 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 750 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 797 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-7 | 844 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 894 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-2 | 941 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-3 | 1004 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-4 | 1067 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-5 | 1129 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-6 | 1190 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-7 | 1237 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-1 | 1299 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-2 | 1358 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-3 | 1417 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-4 | 1465 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-5 | 1513 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-6 | 1572 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-7 | 1632 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-1 | 1693 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-2 | 1741 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-3 | 1820 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-4 | 1886 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-5 | 1952 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-6 | 2016 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-7 | 2092 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-1 | 2155 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-2 | 2232 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 7-2 | 2233 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 4 | 5-7 | 104 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Sejuani) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 4 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 3-2 | 615 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-3 | 663 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-4 | 713 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-5 | 763 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-6 | 810 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-7 | 858 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-1 | 909 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-2 | 956 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-3 | 1015 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-4 | 1073 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-5 | 1132 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-6 | 1191 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-7 | 1239 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-1 | 1302 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-2 | 1365 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-3 | 1427 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-4 | 1475 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-5 | 1523 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-6 | 1583 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-7 | 1646 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-1 | 1710 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-2 | 1761 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-3 | 1839 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-4 | 1902 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-5 | 1965 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-6 | 2026 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-7 | 2099 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 7-1 | 2161 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 7-2 | 2235 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 1-2 | 81 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-5 | 414 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-6 | 473 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-7 | 520 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-1 | 570 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-2 | 620 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-3 | 671 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-4 | 718 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-5 | 769 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-6 | 816 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-7 | 866 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-1 | 916 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-2 | 962 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-3 | 1019 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-4 | 1078 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-5 | 1141 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-6 | 1202 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-6 | 1203 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-7 | 1251 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 4-7 | 1252 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-1 | 1315 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 5-1 | 1316 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 5-2 | 1379 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 5-2 | 1380 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 1-2 | 80 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-2 | 81 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-3 | 128 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 1-4 | 176 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-4 | 177 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-1 | 225 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-1 | 226 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-2 | 272 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-2 | 273 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-3 | 321 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-3 | 322 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-4 | 368 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-4 | 369 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-5 | 418 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-5 | 419 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-6 | 479 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-6 | 480 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-7 | 528 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-7 | 529 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-1 | 577 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-1 | 578 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-2 | 626 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-2 | 627 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-3 | 675 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-3 | 676 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-4 | 724 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-4 | 725 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-5 | 773 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-5 | 774 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-6 | 822 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-6 | 823 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-7 | 871 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 872 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-1 | 920 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-2 | 969 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-2 | 970 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-2 | 81 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 7 | 1-2 | 82 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-3 | 131 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 7 | 1-4 | 178 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 7 | 2-1 | 228 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 7 | 2-2 | 274 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 7 | 2-3 | 321 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 7 | 2-3 | 322 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-4 | 369 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-5 | 415 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-6 | 474 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-7 | 520 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-1 | 568 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-2 | 615 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-3 | 662 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-4 | 709 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-5 | 756 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-6 | 804 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 851 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-1 | 902 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-2 | 949 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-3 | 1008 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-4 | 1068 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-5 | 1128 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-6 | 1188 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-7 | 1236 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-1 | 1298 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-2 | 1358 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-3 | 1423 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-4 | 1474 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-5 | 1522 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-6 | 1585 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-6 | 1586 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-2 | 81 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 2-4 | 367 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 2-5 | 413 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 2-6 | 472 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 2-6 | 473 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-7 | 519 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 2-7 | 520 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-1 | 568 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 3-1 | 569 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-2 | 617 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 3-3 | 665 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 3-3 | 666 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-4 | 713 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 3-4 | 714 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-5 | 762 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 3-6 | 812 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 3-7 | 863 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 4-1 | 910 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 4-2 | 957 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 4-3 | 1018 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-3 | 1019 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- Alertas de posicionamento dependem de role/row nos dados; em tabuleiro achatado assume-se grade 4x7 com rows 0-1 na frontline, convenção a validar no Viewer.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
