<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **9**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3317**
- Achados: **217**
- CRITICAL: 0 | HIGH: 0 | MEDIUM: 5 | LOW: 212

### Reconciliação dos avisos de posicionamento

- Avisos nos logs completos: **330**
- Avisos dentro do trecho de ações ativas auditado: **212**
- Avisos fora do limite de ações ativas: **118**

Os achados TEXT_POSITION_WARNING consideram o trecho ativo delimitado pelas ações registradas no SQLite. Avisos posteriores continuam contabilizados como evidência textual, mas não são tratados como decisões da política.

## Metadados da sessão

- Match ID: 21c7e0a4-bc76-4c71-a49e-7cb56a3c3558
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: bbc122e7e132347c88b6a509eb3320345b6833da98eb04fd911a6cc22925dbdb
- Policy: TFTPolicy | Action dims: [9, 5, 9, 28, 28, 28]
- Observation carrier: ['agent', 1] (dimensão 1; papel: neutral_scalar_carrier)
- Carrier no Engine: [8, 1] | Carrier esperado pelo checkpoint: 1 (validação: matched)
- Semantic state: tft.ppo.semantic-native-state.v8 v8 | numeric ['agent', 7958] | champion_ids ['agent', 42] | trait_ids ['agent', 42, 10]
- Semantic item blocks: {'components': ['agent', 10], 'inventory': ['agent', 9, 17], 'recipes': ['agent', 100, 17], 'inventory_target_fit': ['agent', 9, 37], 'recipe_target_fit': ['agent', 100, 37], 'anvil_state': ['agent', 3], 'anvil_options': ['agent', 9, 11]}
- Entrada do semantic encoder: 3556 | Dimensões verificadas: True | Origem da validação: checkpoint_training_run_manifest
- Sidecars estruturados descobertos: 0

- Decisões analisadas enquanto os jogadores estavam vivos: **2642**
- Entradas posteriores à eliminação ignoradas: **675**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 1 | 8 | 27 | 0 | 18 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 25 | 10 | 49 | 0 | 14 | 0 | 0 | sim | 0 |
| Jogador 7 | 12 | 10 | 49 | 0 | 15 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings ativos/total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 55 | 14 | 0 | 26 | 0 | 0 | 15 | -0.0018 | 0 | 16/36 |
- Jogador 1 — ações por estratégia: None::BUY: 14, None::BUY_XP: 26, None::MOVE_BENCH: 3, None::MOVE_BOARD: 12
- Jogador 1 — recompensas por ação: BUY: média 0.0000 (n=14), BUY_XP: média -0.0031 (n=26), MOVE_BENCH: média 0.0067 (n=3), MOVE_BOARD: média -0.0033 (n=12)
| Jogador 2 | 79 | 15 | 0 | 50 | 0 | 0 | 13 | -0.0022 | 0 | 51/55 |
- Jogador 2 — ações por estratégia: None::BUY: 15, None::BUY_XP: 50, None::ITEM: 1, None::MOVE_BENCH: 2, None::MOVE_BOARD: 11
- Jogador 2 — recompensas por ação: BUY: média -0.0013 (n=15), BUY_XP: média -0.0036 (n=50), ITEM: média 0.0000 (n=1), MOVE_BENCH: média 0.0000 (n=2), MOVE_BOARD: média 0.0027 (n=11)
| Jogador 3 | 47 | 15 | 0 | 22 | 0 | 0 | 10 | 0.0006 | 0 | 5/33 |
- Jogador 3 — ações por estratégia: None::BUY: 15, None::BUY_XP: 22, None::MOVE_BENCH: 3, None::MOVE_BOARD: 7
- Jogador 3 — recompensas por ação: BUY: média 0.0007 (n=15), BUY_XP: média -0.0004 (n=22), MOVE_BENCH: média 0.0067 (n=3), MOVE_BOARD: média 0.0014 (n=7)
| Jogador 4 | 58 | 18 | 3 | 27 | 0 | 0 | 5 | 0.0002 | 0 | 21/39 |
- Jogador 4 — ações por estratégia: None::BUY: 18, None::BUY_XP: 27, None::ITEM: 5, None::MOVE_BENCH: 4, None::MOVE_BOARD: 1, None::SELL: 3
- Jogador 4 — recompensas por ação: BUY: média 0.0000 (n=18), BUY_XP: média -0.0004 (n=27), ITEM: média 0.0000 (n=5), MOVE_BENCH: média 0.0050 (n=4), MOVE_BOARD: média 0.0000 (n=1), SELL: média 0.0000 (n=3)
| Jogador 5 | 38 | 9 | 0 | 1 | 0 | 0 | 28 | 0.0005 | 0 | 37/73 |
- Jogador 5 — ações por estratégia: None::BUY: 9, None::BUY_XP: 1, None::MOVE_BENCH: 3, None::MOVE_BOARD: 25
- Jogador 5 — recompensas por ação: BUY: média 0.0011 (n=9), BUY_XP: média 0.0000 (n=1), MOVE_BENCH: média 0.0100 (n=3), MOVE_BOARD: média -0.0008 (n=25)
| Jogador 6 | 86 | 14 | 0 | 49 | 0 | 1 | 21 | -0.0016 | 0 | 37/37 |
- Jogador 6 — ações por estratégia: None::BUY: 14, None::BUY_XP: 49, None::MOVE_BENCH: 2, None::MOVE_BOARD: 19, None::OTHER: 1, None::PASS: 1
- Jogador 6 — recompensas por ação: BUY: média 0.0014 (n=14), BUY_XP: média -0.0031 (n=49), MOVE_BENCH: média 0.0000 (n=2), MOVE_BOARD: média 0.0000 (n=19), OTHER: média -0.0100 (n=1), PASS: média 0.0000 (n=1)
| Jogador 7 | 86 | 15 | 8 | 49 | 0 | 3 | 3 | 0.0009 | 0 | 36/36 |
- Jogador 7 — ações por estratégia: None::BUY: 15, None::BUY_XP: 49, None::ITEM: 8, None::MOVE_BENCH: 3, None::PASS: 3, None::SELL: 8
- Jogador 7 — recompensas por ação: BUY: média 0.0007 (n=15), BUY_XP: média -0.0002 (n=49), ITEM: média 0.0050 (n=8), MOVE_BENCH: média 0.0067 (n=3), PASS: média 0.0000 (n=3), SELL: média 0.0025 (n=8)
| Jogador 8 | 67 | 11 | 1 | 37 | 0 | 1 | 17 | -0.0004 | 0 | 9/21 |
- Jogador 8 — ações por estratégia: None::BUY: 11, None::BUY_XP: 37, None::MOVE_BENCH: 3, None::MOVE_BOARD: 14, None::PASS: 1, None::SELL: 1
- Jogador 8 — recompensas por ação: BUY: média 0.0000 (n=11), BUY_XP: média -0.0019 (n=37), MOVE_BENCH: média 0.0067 (n=3), MOVE_BOARD: média 0.0014 (n=14), PASS: média 0.0000 (n=1), SELL: média 0.0000 (n=1)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | ? | 12:59:10 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 12:59:16 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 12:59:18 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-1 | 12:59:21 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-2 | 12:59:26 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-2 | 12:59:28 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 12:59:34 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 12:59:37 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 12:59:42 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 12:59:45 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 12:59:51 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 12:59:54 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 12:59:59 | BUY XP | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 2-2 | 13:00:02 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 13:00:08 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 13:00:10 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 13:00:17 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 13:00:20 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 13:00:25 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 13:00:28 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 13:00:33 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 13:00:36 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 13:00:42 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 13:00:45 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 13:00:51 | MOVE Board -> Board: Kog'Maw (i:6.0) <-> Camille (i:2.0) | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 3-1 | 13:00:54 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 13:00:59 | BUY XP | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 3-2 | 13:01:02 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 13:01:07 | BUY XP | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 3-3 | 13:01:10 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 13:01:15 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 3-4 | 13:01:18 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 13:01:24 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 13:01:27 | MOVE Board -> Board: Kayle (i:4.0) <-> Camille (i:2.0) | None | — | 3 | 0 | — | — | -0.0200 |  |
| Jogador 1 | 3-6 | 13:01:32 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 13:01:35 | MOVE Board -> Board: Kayle (i:4.0) <-> Kog'Maw (i:6.0) | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 13:01:40 | BUY XP | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 13:01:43 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-1 | 13:01:49 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-1 | 13:01:51 | MOVE Board -> Board: Kog'Maw (i:6.0) <-> Camille (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 13:01:54 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 13:01:59 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 13:02:02 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 13:02:08 | MOVE Board -> Board: Camille (i:2.0) <-> Kayle (i:4.0) | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-3 | 13:02:10 | MOVE Board -> Board: Kayle (i:4.0) <-> Kog'Maw (i:6.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 13:02:15 | MOVE Board -> Board: Kog'Maw (i:6.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 4-4 | 13:02:18 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-5 | 13:02:25 | BUY XP | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-5 | 13:02:27 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 13:02:33 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-6 | 13:02:36 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 13:02:42 | MOVE Board -> Board: Karma (i:2.0) <-> Camille (i:2.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 4-7 | 13:02:45 | MOVE Board -> Board: Camille (i:2.0) <-> Vazio | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 13:02:50 | BUY XP | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 13:02:52 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 2 | ? | 12:59:10 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 12:59:16 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-1 | 12:59:18 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-1 | 12:59:21 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 12:59:26 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 12:59:28 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 12:59:34 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 12:59:37 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 12:59:42 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 12:59:45 | COMPROU: Rakan (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 12:59:51 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 12:59:54 | MOVE Board -> Board: Yunara (i:4.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 12:59:59 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 13:00:02 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 13:00:08 | BUY XP | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 13:00:10 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 2-4 | 13:00:17 | MOVE Board -> Board: Veigar (i:2.0) <-> Yunara (i:4.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 13:00:20 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 2-5 | 13:00:25 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 13 | 1 | — | — | -0.0100 |  |
| Jogador 2 | 2-5 | 13:00:28 | BUY XP | None | — | 9 | 1 | — | — | -0.0100 |  |
| Jogador 2 | 2-6 | 13:00:33 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 14 | 1 | — | — | 0.0100 |  |
| Jogador 2 | 2-6 | 13:00:36 | BUY XP | None | — | 10 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 13:00:42 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 13:00:45 | BUY XP | None | — | 9 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 13:00:51 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 13:00:54 | BUY XP | None | — | 9 | 1 | — | — | -0.0100 |  |
| Jogador 2 | 3-2 | 13:00:59 | MOVE Board -> Board: Rengar (i:6.0) <-> Veigar (i:2.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 13:01:02 | MOVE Board -> Board: Veigar (i:2.0) <-> Yunara (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 13:01:07 | MOVE Board -> Board: Yunara (i:4.0) <-> Rengar (i:6.0) | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 13:01:10 | MOVE Board -> Board: Rengar (i:6.0) <-> Veigar (i:2.0) | None | — | 26 | 1 | — | — | 0.0200 |  |
| Jogador 2 | 3-4 | 13:01:15 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 35 | 2 | — | — | -0.0100 |  |
| Jogador 2 | 3-4 | 13:01:18 | BUY XP | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 13:01:24 | BUY XP | None | — | 35 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 13:01:27 | BUY XP | None | — | 31 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 13:01:32 | BUY XP | None | — | 36 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 13:01:35 | BUY XP | None | — | 32 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 13:01:40 | BUY XP | None | — | 37 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 3-7 | 13:01:43 | BUY XP | None | — | 33 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 13:01:49 | BUY XP | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 4-1 | 13:01:51 | BUY XP | None | — | 34 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 13:01:54 | BUY XP | None | — | 30 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 13:01:59 | BUY XP | None | — | 34 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 13:02:02 | BUY XP | None | — | 30 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 13:02:08 | BUY XP | None | — | 36 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 4-3 | 13:02:10 | BUY XP | None | — | 32 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 13:02:15 | MOVE Board -> Board: Sejuani (i:4.0) <-> Veigar (i:2.0) | None | — | 41 | 3 | — | — | 0.0100 |  |
| Jogador 2 | 4-4 | 13:02:18 | BUY XP | None | — | 37 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 4-5 | 13:02:25 | BUY XP | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 13:02:27 | BUY XP | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 4-6 | 13:02:33 | BUY XP | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 4-6 | 13:02:36 | BUY XP | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 4-7 | 13:02:42 | BUY XP | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 4-7 | 13:02:45 | BUY XP | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 5-1 | 13:02:50 | BUY XP | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-1 | 13:02:52 | BUY XP | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 5-2 | 13:02:58 | BUY XP | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-2 | 13:03:00 | BUY XP | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 5-2 | 13:03:02 | BUY XP | None | — | 35 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 13:03:06 | BUY XP | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-3 | 13:03:08 | BUY XP | None | — | 36 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 5-3 | 13:03:11 | BUY XP | None | — | 32 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 13:03:15 | BUY XP | None | — | 36 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 13:03:18 | BUY XP | None | — | 32 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-4 | 13:03:20 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 32 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 13:03:24 | BUY XP | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 5-5 | 13:03:26 | BUY XP | None | — | 34 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-5 | 13:03:29 | BUY XP | None | — | 30 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 13:03:33 | BUY XP | None | — | 36 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 5-6 | 13:03:35 | BUY XP | None | — | 32 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 5-6 | 13:03:37 | BUY XP | None | — | 28 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 5-7 | 13:03:41 | EQUIP_FROM_INVENTORY: TFT_Item_GargoyleStoneplate -> Master Yi (i:6.0) (banco slot 5) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 13:03:43 | BUY XP | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 5-7 | 13:03:45 | BUY XP | None | — | 28 | 2 | — | — | -0.0100 |  |
| Jogador 2 | 6-1 | 13:03:51 | BUY XP | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 6-1 | 13:03:53 | BUY XP | None | — | 27 | 2 | — | — | -0.0100 |  |
| Jogador 2 | 6-1 | 13:03:55 | BUY XP | None | — | 23 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 6-2 | 13:03:58 | BUY XP | None | — | 27 | 2 | — | — | -0.0100 |  |
| Jogador 2 | 6-2 | 13:04:00 | COMPROU: Alune (Custo 5 \| i:10.0) | None | — | 22 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 6-2 | 13:04:02 | COMPROU: Zyra (Custo 4 \| i:8.0) | None | — | 18 | 2 | — | — | -0.0100 |  |
| Jogador 3 | ? | 12:59:10 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-1 | 12:59:16 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 12:59:18 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-1 | 12:59:21 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 12:59:26 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 12:59:28 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-3 | 12:59:34 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 12:59:37 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 12:59:42 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 12:59:45 | COMPROU: Sejuani (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 12:59:51 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 12:59:54 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 12:59:59 | BUY XP | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 2-2 | 13:00:02 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 13:00:08 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 13:00:10 | COMPROU: Caitlyn (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 13:00:17 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 13:00:20 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 13:00:25 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 13:00:28 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-6 | 13:00:33 | MOVE Board -> Board: Lobo Trevoguari (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 13:00:36 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 2-7 | 13:00:42 | BUY XP | None | — | 9 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 13:00:45 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 13:00:51 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 3-1 | 13:00:54 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 13:00:59 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 13:01:02 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Lobo Trevoguari (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 13:01:07 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 3-3 | 13:01:10 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 13:01:15 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 13:01:18 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 13:01:24 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 13:01:27 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 13:01:32 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 13:01:35 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 13:01:40 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 13:01:43 | MOVE Board -> Board: Grompe (i:4.0) <-> Rek'Sai (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 13:01:49 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 13:01:51 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 13:01:54 | MOVE Board -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 13:01:59 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 13:02:02 | MOVE Board -> Board: Lobo Trevoguari (i:4.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 4-3 | 13:02:08 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 13:02:10 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 13:02:15 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 13:02:18 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | ? | 12:59:10 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-1 | 12:59:16 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 12:59:18 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 12:59:21 | MOVE Bench -> Board: Camille (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 12:59:26 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 12:59:28 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-3 | 12:59:34 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 12:59:37 | COMPROU: Akali (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 12:59:42 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 12:59:45 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 12:59:51 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 12:59:54 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 2-2 | 12:59:59 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 13:00:02 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 13:00:08 | BUY XP | None | — | 5 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 2-3 | 13:00:10 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 13:00:17 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 13:00:20 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 13:00:25 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 13:00:28 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Rakan (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 13:00:33 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 13:00:36 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 13:00:42 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 13:00:45 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 3-1 | 13:00:51 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 13:00:54 | VENDEU: Akali (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 13:00:59 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 3-2 | 13:01:02 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 13:01:07 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 13:01:10 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 13:01:15 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 13:01:18 | VENDEU: Rakan (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 13:01:24 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 13:01:27 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 13:01:32 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 13:01:35 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 13:01:40 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 13:01:43 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_RecurveBow -> Elise (i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 13:01:49 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 13:01:51 | MOVE Board -> Board: Fiddlesticks (i:6.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 13:01:54 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_BFSword -> Elise (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 13:01:59 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 4-2 | 13:02:02 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 13:02:08 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 13:02:10 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_BFSword -> Elise (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 13:02:15 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 13:02:18 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 13:02:25 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 13:02:27 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_TearOfTheGoddess -> Teemo (i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 13:02:33 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 13:02:36 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 13:02:42 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 13:02:45 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 13:02:50 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 13:02:52 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Teemo (i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 13:02:58 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 13:03:00 | VENDEU: Elise (i:4.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 13:03:02 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | ? | 12:59:10 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 5 | 1-1 | 12:59:16 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 12:59:18 | MOVE Bench -> Board: Elise (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | -0.0100 |  |
| Jogador 5 | 1-1 | 12:59:21 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | -0.0100 |  |
| Jogador 5 | 1-2 | 12:59:26 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 1-2 | 12:59:28 | MOVE Bench -> Board: Yunara (i:4.0) <-> Elise (i:4.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 1-3 | 12:59:34 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 12:59:37 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 12:59:42 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 12:59:45 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 12:59:51 | MOVE Board -> Board: Kayle (i:4.0) <-> Yorick (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 12:59:54 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 12:59:59 | MOVE Board -> Board: Yunara (i:4.0) <-> Kayle (i:4.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 13:00:02 | MOVE Board -> Board: Kayle (i:4.0) <-> Yorick (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 13:00:08 | MOVE Board -> Board: Yorick (i:2.0) <-> Yunara (i:4.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 13:00:10 | MOVE Board -> Board: Yunara (i:4.0) <-> Kayle (i:4.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 13:00:17 | MOVE Board -> Board: Yunara (i:4.0) <-> Vazio | None | — | 25 | 1 | — | — | -0.0100 |  |
| Jogador 5 | 2-4 | 13:00:20 | MOVE Board -> Board: Yunara (i:4.0) <-> Vazio | None | — | 25 | 1 | — | — | 0.0100 |  |
| Jogador 5 | 2-5 | 13:00:25 | MOVE Board -> Board: Kayle (i:4.0) <-> Vazio | None | — | 33 | 2 | — | — | -0.0100 |  |
| Jogador 5 | 2-5 | 13:00:28 | MOVE Board -> Board: Kayle (i:4.0) <-> Yunara (i:4.0) | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 13:00:33 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 41 | 3 | — | — | 0.0100 |  |
| Jogador 5 | 2-6 | 13:00:36 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 40 | 3 | — | — | 0.0100 |  |
| Jogador 5 | 2-7 | 13:00:42 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 49 | 4 | — | — | -0.0200 |  |
| Jogador 5 | 2-7 | 13:00:45 | BUY XP | None | — | 45 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 13:00:51 | MOVE Board -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 57 | 4 | — | — | 0.0200 |  |
| Jogador 5 | 3-1 | 13:00:54 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 57 | 4 | — | — | -0.0100 |  |
| Jogador 5 | 3-2 | 13:00:59 | MOVE Board -> Board: Yorick (i:2.0) <-> Yunara (i:4.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 13:01:02 | MOVE Board -> Board: Yunara (i:4.0) <-> Vazio | None | — | 70 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-3 | 13:01:07 | MOVE Board -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 83 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 3-3 | 13:01:10 | MOVE Board -> Board: Yorick (i:2.0) <-> Kayle (i:4.0) | None | — | 83 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-4 | 13:01:15 | MOVE Board -> Board: Kayle (i:4.0) <-> Yunara (i:4.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 13:01:18 | MOVE Board -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 96 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-5 | 13:01:24 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 109 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-5 | 13:01:27 | MOVE Board -> Board: Yorick (i:2.0) <-> Cascalho (i:2.0) | None | — | 109 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-6 | 13:01:32 | MOVE Board -> Board: Cascalho (i:2.0) <-> Kayle (i:4.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 13:01:35 | MOVE Board -> Board: Kayle (i:4.0) <-> Yunara (i:4.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 13:01:40 | MOVE Board -> Board: Yunara (i:4.0) <-> Cascalho (i:2.0) | None | — | 135 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 13:01:43 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 135 | 5 | — | — | 0.0100 |  |
| Jogador 6 | ? | 12:59:10 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-1 | 12:59:16 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 1-1 | 12:59:18 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-1 | 12:59:21 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 12:59:26 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-2 | 12:59:28 | MOVE Bench -> Board: Teemo (i:4.0) <-> Vazio | None | — | 0 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 1-3 | 12:59:34 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 12:59:37 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 12:59:42 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 12:59:45 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 12:59:51 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 12:59:54 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 12:59:59 | COMPROU: Grompe (Custo 2 \| i:4.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 13:00:02 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 13:00:08 | BUY XP | None | — | 5 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 2-3 | 13:00:10 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 13:00:17 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 13:00:20 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 13:00:25 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 13:00:28 | COMPROU: Kayle (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 2-6 | 13:00:33 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 13:00:36 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 13:00:42 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 13:00:45 | MOVE Board -> Board: Kayle (i:4.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 13:00:51 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 13:00:54 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 13:00:59 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 13:01:02 | MOVE Board -> Board: Cascalho (i:2.0) <-> Kayle (i:4.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 13:01:07 | MOVE Board -> Board: Kayle (i:4.0) <-> Vazio | None | — | 11 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 3-3 | 13:01:10 | MOVE Board -> Board: Kayle (i:4.0) <-> Cascalho (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 13:01:15 | BUY XP | None | — | 16 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 3-4 | 13:01:18 | BUY XP | None | — | 12 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 13:01:24 | MOVE Board -> Board: Karma (i:2.0) <-> Kayle (i:4.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 13:01:27 | MOVE Board -> Board: Kayle (i:4.0) <-> Vazio | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 13:01:32 | COMPROU: Gnar (Custo 5 \| i:10.0) | None | — | 23 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 13:01:35 | BUY XP | None | — | 19 | 2 | — | — | -0.0100 |  |
| Jogador 6 | 3-7 | 13:01:40 | BUY XP | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 13:01:43 | BUY XP | None | — | 18 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 4-1 | 13:01:49 | BUY XP | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 13:01:51 | BUY XP | None | — | 18 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 4-1 | 13:01:54 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 13:01:59 | BUY XP | None | — | 16 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 4-2 | 13:02:02 | BUY XP | None | — | 12 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 13:02:08 | BUY XP | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 13:02:10 | BUY XP | None | — | 11 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 13:02:15 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 13:02:18 | BUY XP | None | — | 10 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 13:02:25 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 13:02:27 | BUY XP | None | — | 9 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 4-6 | 13:02:33 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 13:02:36 | BUY XP | None | — | 9 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 4-7 | 13:02:42 | BUY XP | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 13:02:45 | MOVE Board -> Board: Gnar (i:10.0) <-> Cascalho (i:2.0) | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 5-1 | 13:02:50 | MOVE Board -> Board: Cascalho (i:2.0) <-> Karma (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 13:02:52 | MOVE Board -> Board: Karma (i:2.0) <-> Gnar (i:10.0) | None | — | 19 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 5-2 | 13:02:58 | MOVE Board -> Board: Gnar (i:10.0) <-> Cascalho (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 13:03:00 | MOVE Board -> Board: Cascalho (i:2.0) <-> Kayle (i:4.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 13:03:02 | MOVE Board -> Board: Kayle (i:4.0) <-> Karma (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 13:03:06 | MOVE Board -> Board: Karma (i:2.0) <-> Cascalho (i:2.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 13:03:08 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 13:03:11 | PASSOU TURNO | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 13:03:15 | MOVE Board -> Board: Kayle (i:4.0) <-> Gnar (i:10.0) | None | — | 45 | 3 | — | — | 0.0100 |  |
| Jogador 6 | 5-4 | 13:03:18 | MOVE Board -> Board: Gnar (i:10.0) <-> Karma (i:2.0) | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 13:03:20 | BUY XP | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 13:03:24 | BUY XP | None | — | 46 | 4 | — | — | -0.0100 |  |
| Jogador 6 | 5-5 | 13:03:26 | BUY XP | None | — | 42 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 13:03:29 | BUY XP | None | — | 38 | 4 | — | — | -0.0100 |  |
| Jogador 6 | 5-6 | 13:03:33 | MOVE Board -> Board: Karma (i:2.0) <-> Kayle (i:4.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 13:03:35 | BUY XP | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 13:03:37 | BUY XP | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 6 | 5-7 | 13:03:41 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Grompe (i:4.0) (banco slot 5) | None | — | 48 | 3 | — | — | -0.0100 |  |
| Jogador 6 | 5-7 | 13:03:43 | BUY XP | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 13:03:45 | BUY XP | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 13:03:51 | BUY XP | None | — | 46 | 4 | — | — | -0.0100 |  |
| Jogador 6 | 6-1 | 13:03:53 | BUY XP | None | — | 42 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 13:03:55 | BUY XP | None | — | 38 | 4 | — | — | -0.0100 |  |
| Jogador 6 | 6-2 | 13:03:58 | BUY XP | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 13:04:00 | BUY XP | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 6 | 6-2 | 13:04:02 | BUY XP | None | — | 35 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 13:04:05 | BUY XP | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 13:04:07 | BUY XP | None | — | 36 | 3 | — | — | -0.0100 |  |
| Jogador 6 | 6-3 | 13:04:09 | BUY XP | None | — | 32 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 13:04:12 | BUY XP | None | — | 37 | 3 | — | — | -0.0100 |  |
| Jogador 6 | 6-4 | 13:04:14 | BUY XP | None | — | 33 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 13:04:16 | BUY XP | None | — | 29 | 3 | — | — | -0.0100 |  |
| Jogador 6 | 6-4 | 13:04:17 | BUY XP | None | — | 25 | 3 | — | — | 0.0000 |  |
| Jogador 7 | ? | 12:59:10 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 7 | 1-1 | 12:59:16 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 12:59:18 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-1 | 12:59:21 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 1-2 | 12:59:26 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 12:59:28 | VENDEU: Kobuko (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 12:59:34 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-3 | 12:59:37 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 12:59:42 | COMPROU: Alistar (Custo 2 \| i:4.0) | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-4 | 12:59:45 | COMPROU: Shen (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 12:59:51 | BUY XP | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-1 | 12:59:54 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 12:59:59 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 13:00:02 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 13:00:08 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 13:00:10 | VENDEU: Camille (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 13:00:17 | BUY XP | None | — | 6 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 2-4 | 13:00:20 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 13:00:25 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 13:00:28 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 13:00:33 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 13:00:36 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 13:00:42 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 13:00:45 | VENDEU: Shen (i:4.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 13:00:51 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 13:00:54 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 13:00:59 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 13:01:02 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 13:01:07 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 13:01:10 | VENDEU: Cassiopeia (i:6.0) | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 13:01:15 | BUY XP | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 3-4 | 13:01:18 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 13:01:24 | BUY XP | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 13:01:27 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 13:01:32 | BUY XP | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 13:01:35 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 13:01:40 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 13:01:43 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 13:01:49 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 13:01:51 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_GiantsBelt -> Kobuko (i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 4-1 | 13:01:54 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_SparringGloves -> Kobuko (i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 4-2 | 13:01:59 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 13:02:02 | CRAFT_AND_EQUIP: TFT_Item_NegatronCloak + TFT_Item_ChainVest -> Kobuko (i:2.0) | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 4-3 | 13:02:08 | BUY XP | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 13:02:10 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 13:02:15 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 13:02:18 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 13:02:25 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 13:02:27 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_ChainVest -> Alistar (i:4.0) | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 4-6 | 13:02:33 | BUY XP | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 13:02:36 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 13:02:42 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 13:02:45 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 13:02:50 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 13:02:52 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_ChainVest -> Kha'Zix (i:6.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 13:02:58 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 13:03:00 | COMPROU: Kha'Zix (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 5-2 | 13:03:02 | MOVE Bench -> Board: Kha'Zix (i:6.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 13:03:06 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 13:03:08 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_TearOfTheGoddess -> Kha'Zix (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 13:03:11 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_RecurveBow -> Kha'Zix (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 13:03:15 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 13:03:18 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 13:03:20 | PASSOU TURNO | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 13:03:24 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 13:03:26 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 13:03:29 | PASSOU TURNO | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 13:03:33 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 13:03:35 | COMPROU: Mamãe Bicuda (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 13:03:37 | VENDEU: Mamãe Bicuda (i:6.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 13:03:41 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 13:03:43 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 13:03:45 | EQUIP_FROM_INVENTORY: TFT_Item_StatikkShiv -> Kha'Zix (i:6.0) (tabuleiro slot 27) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 13:03:51 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 13:03:53 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 13:03:55 | PASSOU TURNO | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 13:03:58 | BUY XP | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 13:04:00 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 13:04:02 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 13:04:05 | BUY XP | None | — | 6 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 13:04:07 | BUY XP | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 13:04:09 | VENDEU: Camille (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 6-4 | 13:04:12 | COMPROU: Morgana (Custo 4 \| i:8.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 6-4 | 13:04:14 | VENDEU: Morgana (i:8.0) | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 6-4 | 13:04:16 | COMPROU: Lillia (Custo 4 \| i:8.0) | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 6-4 | 13:04:17 | VENDEU: Lillia (i:8.0) | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 8 | ? | 12:59:10 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-1 | 12:59:16 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 12:59:18 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 12:59:21 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 12:59:26 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 12:59:28 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 12:59:34 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 12:59:37 | MOVE Board -> Board: Rakan (i:2.0) <-> Karma (i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 12:59:42 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 1-4 | 12:59:45 | MOVE Board -> Board: Karma (i:2.0) <-> Rakan (i:2.0) | None | — | 7 | 0 | — | — | 0.0200 |  |
| Jogador 8 | 2-1 | 12:59:51 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 12:59:54 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 2-2 | 12:59:59 | COMPROU: Cassiopeia (Custo 3 \| i:6.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 13:00:02 | COMPROU: Xayah (Custo 1 \| i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 13:00:08 | BUY XP | None | — | 15 | 1 | — | — | 0.0100 |  |
| Jogador 8 | 2-3 | 13:00:10 | BUY XP | None | — | 11 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 13:00:17 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 13:00:20 | BUY XP | None | — | 10 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 13:00:25 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 13:00:28 | BUY XP | None | — | 10 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 13:00:33 | BUY XP | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 13:00:36 | BUY XP | None | — | 11 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 13:00:42 | BUY XP | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 13:00:45 | BUY XP | None | — | 11 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 13:00:51 | BUY XP | None | — | 17 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 3-1 | 13:00:54 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 13:00:59 | BUY XP | None | — | 15 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 13:01:02 | BUY XP | None | — | 11 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 13:01:07 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 13:01:10 | BUY XP | None | — | 10 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 13:01:15 | BUY XP | None | — | 13 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 13:01:18 | BUY XP | None | — | 9 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 3-5 | 13:01:24 | BUY XP | None | — | 12 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 13:01:27 | BUY XP | None | — | 8 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 3-6 | 13:01:32 | BUY XP | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 13:01:35 | BUY XP | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 3-7 | 13:01:40 | BUY XP | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 3-7 | 13:01:43 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 13:01:49 | BUY XP | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 4-1 | 13:01:51 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 13:01:54 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 13:01:59 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 13:02:02 | VENDEU: Xayah (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 13:02:08 | BUY XP | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 13:02:10 | BUY XP | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 13:02:15 | COMPROU: Soraka (Custo 4 \| i:8.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 13:02:18 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 13:02:25 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 13:02:27 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 4-6 | 13:02:33 | MOVE Board -> Board: Warwick (i:4.0) <-> Karma (i:2.0) | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 13:02:36 | MOVE Board -> Board: Karma (i:2.0) <-> Vazio | None | — | 5 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 4-7 | 13:02:42 | MOVE Board -> Board: Rakan (i:2.0) <-> Warwick (i:4.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 4-7 | 13:02:45 | MOVE Board -> Board: Warwick (i:4.0) <-> Karma (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 13:02:50 | MOVE Board -> Board: Karma (i:2.0) <-> Rakan (i:2.0) | None | — | 17 | 1 | — | — | 0.0200 |  |
| Jogador 8 | 5-1 | 13:02:52 | MOVE Board -> Board: Rakan (i:2.0) <-> Warwick (i:4.0) | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 13:02:58 | MOVE Board -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 23 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 5-2 | 13:03:00 | MOVE Board -> Board: Rubrivirim (i:2.0) <-> Karma (i:2.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 13:03:02 | PASSOU TURNO | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 13:03:06 | MOVE Board -> Board: Karma (i:2.0) <-> Warwick (i:4.0) | None | — | 31 | 2 | — | — | 0.0100 |  |
| Jogador 8 | 5-3 | 13:03:08 | MOVE Board -> Board: Warwick (i:4.0) <-> Vazio | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 5-3 | 13:03:11 | BUY XP | None | — | 27 | 2 | — | — | -0.0100 |  |
| Jogador 8 | 5-4 | 13:03:15 | BUY XP | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 5-4 | 13:03:18 | BUY XP | None | — | 27 | 2 | — | — | -0.0100 |  |
| Jogador 8 | 5-4 | 13:03:20 | BUY XP | None | — | 23 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 13:03:24 | BUY XP | None | — | 27 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 13:03:26 | BUY XP | None | — | 23 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 5-5 | 13:03:29 | MOVE Bench -> Board: Soraka (i:8.0) <-> Vazio | None | — | 23 | 2 | — | — | 0.0100 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings ativos/totais |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 27 | 27 | 135 | 27 | 23 | 55 | 0 | 16/36 |
| Jogador 2 | 35 | 35 | 175 | 35 | 32 | 79 | 0 | 51/55 |
| Jogador 3 | 23 | 23 | 115 | 23 | 19 | 47 | 0 | 5/33 |
| Jogador 4 | 28 | 28 | 140 | 28 | 24 | 58 | 0 | 21/39 |
| Jogador 5 | 19 | 19 | 95 | 19 | 15 | 38 | 0 | 37/73 |
| Jogador 6 | 37 | 37 | 185 | 37 | 34 | 86 | 0 | 37/37 |
| Jogador 7 | 37 | 37 | 185 | 37 | 26 | 86 | 0 | 36/36 |
| Jogador 8 | 31 | 31 | 155 | 31 | 27 | 67 | 0 | 9/21 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 55 | 55 | 55 | 0 | 55 | 0 | 55 | 55 | 55 | 14/0 |
| Jogador 2 | 79 | 79 | 79 | 0 | 78 | 0 | 79 | 79 | 79 | 15/0 |
| Jogador 3 | 47 | 47 | 47 | 0 | 47 | 0 | 47 | 47 | 47 | 15/0 |
| Jogador 4 | 58 | 58 | 58 | 0 | 53 | 0 | 58 | 58 | 58 | 18/3 |
| Jogador 5 | 38 | 38 | 38 | 0 | 38 | 0 | 38 | 38 | 38 | 9/0 |
| Jogador 6 | 86 | 86 | 86 | 0 | 85 | 0 | 86 | 86 | 86 | 14/0 |
| Jogador 7 | 86 | 86 | 86 | 0 | 78 | 0 | 86 | 86 | 86 | 15/8 |
| Jogador 8 | 67 | 67 | 67 | 0 | 67 | 0 | 67 | 67 | 67 | 11/1 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.0002854402409866452 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb / -— |
| Jogador 1 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +679fe281-674a-438b-bdcf-57229a283d44 / -— |
| Jogador 1 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.010370512492954731 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 7 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.010774505324661732 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 8 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +24247863-54d4-4674-86e9-9a45609a440e / -— |
| Jogador 1 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +f712c9f5-96de-4ff5-93b8-5cad16b3cb05 / -— |
| Jogador 1 | 1-4 | 11 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +50fd90d6-9c1c-467f-bb3c-e88ca8815ef7 / -— |
| Jogador 1 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +3a74be8d-bf7c-4449-9f1b-d76521e73e6f / -— |
| Jogador 1 | 2-1 | 14 | BUY | UNKNOWN | 100.0 | 4 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +57652644-f861-47bc-addd-90760a272b22 / -— |
| Jogador 1 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +3a43ff36-dccd-49a7-92d8-0b01e739ea89 / -— |
| Jogador 1 | 2-2 | 17 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +56a8c7e1-c6a6-47e0-9a00-6416cf6f068f / -— |
| Jogador 1 | 2-3 | 19 | BUY_XP | UNKNOWN | 95.0 | 4 | 8 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005608121864497662 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 20 | BUY_XP | UNKNOWN | 95.0 | 4 | 4 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004296686500310898 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 22 | BUY | UNKNOWN | 95.0 | 5 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +d01cae02-d8ba-491e-841f-bf3120953933 / -— |
| Jogador 1 | 2-4 | 23 | BUY | UNKNOWN | 95.0 | 5 | 3 | 0 | 16.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +8c5a0cda-86da-4f36-bee3-c2eae934e263 / -— |
| Jogador 1 | 2-5 | 25 | BUY_XP | UNKNOWN | 95.0 | 5 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002828057622537017 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 26 | BUY | UNKNOWN | 95.0 | 5 | 2 | 0 | 16.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +f44d5eea-6187-4ea9-ab49-79077393b7de / -— |
| Jogador 1 | 2-6 | 28 | BUY_XP | UNKNOWN | 95.0 | 5 | 7 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0028008504305034876 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 29 | BUY | UNKNOWN | 95.0 | 5 | 3 | 0 | 16.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +15893185-b1a5-4725-9e46-964e149ec287 / -— |
| Jogador 1 | 2-7 | 31 | BUY_XP | UNKNOWN | 90.0 | 5 | 5 | 0 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0023279027082026005 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 32 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 1 | 0 | 16.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006716237403452396 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 34 | BUY_XP | UNKNOWN | 90.0 | 6 | 6 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001739801256917417 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 35 | BUY | UNKNOWN | 90.0 | 6 | 2 | 0 | 22.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +8980fd33-79c8-4825-95e9-9298680cbc6d / -— |
| Jogador 1 | 3-2 | 37 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 6 | 0 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.011483418755233288 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 38 | MOVE_BOARD | UNKNOWN | 90.0 | 6 | 6 | 0 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004531543236225843 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 40 | BUY_XP | UNKNOWN | 90.0 | 6 | 13 | 1 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008324685506522655 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 41 | BUY_XP | UNKNOWN | 90.0 | 6 | 9 | 0 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001675314735621214 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 43 | BUY_XP | UNKNOWN | 90.0 | 6 | 12 | 1 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00834081694483757 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 44 | BUY_XP | UNKNOWN | 90.0 | 6 | 8 | 0 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016591831808909774 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 46 | BUY_XP | UNKNOWN | 90.0 | 6 | 10 | 1 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00834081694483757 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 47 | BUY_XP | UNKNOWN | 90.0 | 7 | 6 | 0 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 49 | BUY_XP | UNKNOWN | 80.0 | 7 | 7 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011735964799299836 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 50 | MOVE_BOARD | UNKNOWN | 80.0 | 7 | 3 | 0 | 26.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.015301520936191082 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 52 | MOVE_BOARD | UNKNOWN | 80.0 | 7 | 9 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004954617936164141 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 53 | MOVE_BOARD | UNKNOWN | 80.0 | 7 | 9 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 55 | BUY_XP | UNKNOWN | 80.0 | 7 | 14 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001188716385513544 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 56 | BUY_XP | UNKNOWN | 80.0 | 7 | 10 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008811283856630325 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 58 | BUY_XP | UNKNOWN | 68.0 | 7 | 11 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008713596500456333 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 59 | MOVE_BOARD | UNKNOWN | 68.0 | 7 | 7 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004178124014288187 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 60 | BUY_XP | UNKNOWN | 68.0 | 7 | 7 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012864036252722144 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 62 | BUY_XP | UNKNOWN | 68.0 | 7 | 9 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012538530863821507 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 63 | BUY_XP | UNKNOWN | 68.0 | 7 | 5 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012538530863821507 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 65 | MOVE_BOARD | UNKNOWN | 56.0 | 7 | 6 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006798496935516596 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 66 | MOVE_BOARD | UNKNOWN | 56.0 | 7 | 6 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 68 | MOVE_BOARD | UNKNOWN | 56.0 | 7 | 11 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008043501526117325 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 69 | BUY_XP | UNKNOWN | 56.0 | 7 | 11 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008648531511425972 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 71 | BUY_XP | UNKNOWN | 43.0 | 7 | 13 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008556446060538292 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 72 | BUY_XP | UNKNOWN | 43.0 | 8 | 9 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 74 | BUY_XP | UNKNOWN | 28.0 | 8 | 11 | 1 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00872508343309164 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 75 | BUY_XP | UNKNOWN | 28.0 | 8 | 7 | 0 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012749165762215853 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 77 | MOVE_BOARD | UNKNOWN | 28.0 | 8 | 9 | 0 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0071340641006827354 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 78 | MOVE_BOARD | UNKNOWN | 28.0 | 8 | 9 | 0 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001150695257820189 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 80 | BUY_XP | UNKNOWN | 13.0 | 8 | 15 | 1 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001398864551447332 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 81 | BUY_XP | UNKNOWN | 13.0 | 8 | 11 | 1 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008601135574281216 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.003324416931718588 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.008388769812881947 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.008739301934838295 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 5 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +e0168c63-e704-4dde-8311-b514c6f4093b / -— |
| Jogador 2 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +de00430a-8a57-423c-887c-317d53c2cdd3 / -— |
| Jogador 2 | 1-3 | 8 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +18770ba0-b5a0-4c41-92a5-de4d5e3078b9 / -— |
| Jogador 2 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +9a6f90da-bbac-4ba0-b2a3-729a1a2deab5 / -— |
| Jogador 2 | 1-4 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +0023ba20-d605-41fb-8002-3b6920635c59 / -— |
| Jogador 2 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +3eefd13b-5716-4917-a616-c3589f115098 / -— |
| Jogador 2 | 2-1 | 14 | BUY | UNKNOWN | 100.0 | 4 | 1 | 0 | 8.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +6556f264-6237-4af2-ab1b-52bf9a6246c1 / -— |
| Jogador 2 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +561fb9a8-e987-4935-b11c-6c6104ced65d / -— |
| Jogador 2 | 2-2 | 17 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 4 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004693940281867981 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 19 | BUY | UNKNOWN | 100.0 | 4 | 11 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004172170534729958 | 0.0 | 0.0 | +8c364966-f97c-4f54-b087-ddd182a9f8ea / -— |
| Jogador 2 | 2-3 | 20 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +95dad944-37ad-4a7a-ab57-8b92635fb4b2 / -— |
| Jogador 2 | 2-4 | 22 | BUY_XP | UNKNOWN | 94.0 | 4 | 11 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0043676369823515415 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 23 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 7 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0109280776232481 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 25 | MOVE_BOARD | UNKNOWN | 94.0 | 5 | 12 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 26 | BUY | UNKNOWN | 94.0 | 5 | 12 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +6a071ec5-c3f4-41b3-a0d8-c1aee62cffee / -— |
| Jogador 2 | 2-6 | 28 | BUY | UNKNOWN | 94.0 | 5 | 16 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006408726796507835 | 0.0 | 0.0 | +97fc5647-5995-4f21-aa03-13454546919a / -— |
| Jogador 2 | 2-6 | 29 | BUY_XP | UNKNOWN | 94.0 | 5 | 13 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0071583460085093975 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 31 | BUY | UNKNOWN | 94.0 | 5 | 17 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +729ccd5b-adc5-4bca-9523-dcb532e93ecb / -— |
| Jogador 2 | 2-7 | 32 | BUY_XP | UNKNOWN | 94.0 | 5 | 14 | 1 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0028144565876573324 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 34 | BUY_XP | UNKNOWN | 94.0 | 5 | 17 | 1 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0029312099795788527 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 35 | BUY_XP | UNKNOWN | 94.0 | 6 | 13 | 1 | 18.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 37 | BUY_XP | UNKNOWN | 94.0 | 6 | 17 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016269084298983216 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 38 | BUY_XP | UNKNOWN | 94.0 | 6 | 13 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00837309192866087 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 40 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 17 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019392116228118539 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 41 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 17 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 43 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 26 | 2 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0019392116228118539 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 44 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 26 | 2 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.02009984292089939 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 46 | MOVE_BOARD | UNKNOWN | 94.0 | 6 | 35 | 3 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00813477672636509 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 47 | BUY_XP | UNKNOWN | 94.0 | 6 | 35 | 3 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016269084298983216 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 49 | BUY_XP | UNKNOWN | 83.0 | 6 | 39 | 3 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017961737466976047 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 50 | BUY_XP | UNKNOWN | 83.0 | 6 | 35 | 3 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017961737466976047 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 52 | BUY_XP | UNKNOWN | 73.0 | 7 | 40 | 4 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 53 | BUY_XP | UNKNOWN | 73.0 | 7 | 36 | 3 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 55 | BUY_XP | UNKNOWN | 73.0 | 7 | 41 | 4 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008719020523130894 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 56 | BUY_XP | UNKNOWN | 73.0 | 7 | 37 | 3 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012809793697670102 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 58 | BUY_XP | UNKNOWN | 73.0 | 7 | 42 | 4 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00877328123897314 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 59 | BUY_XP | UNKNOWN | 73.0 | 7 | 38 | 3 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012267184210941195 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 60 | BUY_XP | UNKNOWN | 73.0 | 7 | 34 | 3 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012267184210941195 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 62 | BUY_XP | UNKNOWN | 73.0 | 7 | 38 | 3 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012267184210941195 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 63 | BUY_XP | UNKNOWN | 73.0 | 7 | 34 | 3 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012267184210941195 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 65 | BUY_XP | UNKNOWN | 73.0 | 7 | 40 | 4 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008784137666225433 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 66 | BUY_XP | UNKNOWN | 73.0 | 7 | 36 | 3 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012158623430877924 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 68 | MOVE_BOARD | UNKNOWN | 73.0 | 7 | 41 | 4 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014839671552181244 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 69 | BUY_XP | UNKNOWN | 73.0 | 7 | 41 | 4 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008891009725630283 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 71 | BUY_XP | UNKNOWN | 73.0 | 8 | 46 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001002005534246564 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 72 | BUY_XP | UNKNOWN | 73.0 | 8 | 42 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008997994475066662 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 74 | BUY_XP | UNKNOWN | 61.0 | 8 | 46 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010915669845417142 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-7 | 75 | BUY_XP | UNKNOWN | 61.0 | 8 | 42 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00890843290835619 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 77 | BUY_XP | UNKNOWN | 61.0 | 8 | 46 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011342132929712534 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-1 | 78 | BUY_XP | UNKNOWN | 61.0 | 8 | 42 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008865786716341972 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 80 | BUY_XP | UNKNOWN | 61.0 | 8 | 47 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011063109850510955 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-2 | 81 | BUY_XP | UNKNOWN | 61.0 | 8 | 43 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008893689140677452 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 83 | BUY_XP | UNKNOWN | 46.0 | 8 | 47 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012039340799674392 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 84 | BUY_XP | UNKNOWN | 46.0 | 8 | 43 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008796066045761108 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-3 | 85 | BUY_XP | UNKNOWN | 46.0 | 8 | 39 | 3 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012039340799674392 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 87 | BUY_XP | UNKNOWN | 46.0 | 8 | 44 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011760519118979573 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 88 | BUY_XP | UNKNOWN | 46.0 | 8 | 40 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008823947980999947 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-4 | 89 | BUY_XP | UNKNOWN | 46.0 | 8 | 36 | 3 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011760519118979573 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 91 | BUY_XP | UNKNOWN | 46.0 | 9 | 40 | 4 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 92 | BUY_XP | UNKNOWN | 46.0 | 9 | 36 | 3 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-5 | 93 | MOVE_BENCH | UNKNOWN | 46.0 | 9 | 32 | 3 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004751235246658325 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 95 | BUY_XP | UNKNOWN | 46.0 | 9 | 42 | 4 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008833244442939758 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 96 | BUY_XP | UNKNOWN | 46.0 | 9 | 38 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011667560320347548 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-6 | 97 | BUY_XP | UNKNOWN | 46.0 | 9 | 34 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011667560320347548 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-7 | 99 | BUY_XP | UNKNOWN | 46.0 | 9 | 40 | 4 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00884254090487957 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-7 | 100 | BUY_XP | UNKNOWN | 46.0 | 9 | 36 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011574592208489776 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 5-7 | 101 | BUY_XP | UNKNOWN | 46.0 | 9 | 32 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00884254090487957 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 103 | EQUIP_FROM_INVENTORY | UNKNOWN | 46.0 | 9 | 36 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.0012354888021945953 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 104 | BUY_XP | UNKNOWN | 46.0 | 9 | 36 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012009533820673823 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-1 | 105 | BUY_XP | UNKNOWN | 46.0 | 9 | 32 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008799046277999878 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 107 | BUY_XP | UNKNOWN | 27.0 | 9 | 35 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013406774960458279 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 108 | BUY_XP | UNKNOWN | 27.0 | 9 | 31 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008659322746098042 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-2 | 109 | BUY_XP | UNKNOWN | 27.0 | 9 | 27 | 2 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013406774960458279 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-3 | 111 | BUY_XP | UNKNOWN | 8.0 | 9 | 31 | 3 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.009272629395127296 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 6-3 | 112 | BUY | UNKNOWN | 8.0 | 10 | 27 | 2 | 32.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3ae84928-bc2a-4c1e-8663-b7ad05da4501 / -— |
| Jogador 2 | 6-3 | 113 | BUY | UNKNOWN | 8.0 | 10 | 22 | 2 | 32.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0077081099152565 | 0.0 | 0.0 | +caeaaabc-213a-4018-97f3-8797a0711863 / -— |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.007674001157283783 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +bdef75b2-081b-43df-9efb-fc0bc5ee2935 / -— |
| Jogador 3 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012739248340949416 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +405de1b8-45c1-4b7f-b044-f12b819507c3 / -— |
| Jogador 3 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.012148313224315643 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +ab6084b0-65df-4a70-8591-687b320d98b6 / -— |
| Jogador 3 | 1-4 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1ae45649-74e3-49be-bdb6-0d9f38e396ab / -— |
| Jogador 3 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +c70251e8-af44-4466-808f-d49e9e5f57e9 / -— |
| Jogador 3 | 2-1 | 14 | BUY | UNKNOWN | 100.0 | 4 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +70d8224e-5996-4629-b4f6-761ef5f01525 / -— |
| Jogador 3 | 2-2 | 16 | BUY | UNKNOWN | 96.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +8a68772c-3f02-4f2e-882b-4fa69fbb6750 / -— |
| Jogador 3 | 2-2 | 17 | BUY | UNKNOWN | 96.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +1ced81e2-6b0b-4414-85f0-a630c56c0fe0 / -— |
| Jogador 3 | 2-3 | 19 | BUY_XP | UNKNOWN | 90.0 | 4 | 6 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005825052037835121 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 20 | BUY | UNKNOWN | 90.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +475e5206-4f54-4bbb-9db9-99d1895f0887 / -— |
| Jogador 3 | 2-4 | 22 | BUY_XP | UNKNOWN | 90.0 | 5 | 6 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 23 | BUY | UNKNOWN | 90.0 | 5 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +669a8da1-dcc8-403b-a7af-7c96abdc464d / -— |
| Jogador 3 | 2-5 | 25 | BUY_XP | UNKNOWN | 90.0 | 5 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0028959910850971937 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 26 | BUY | UNKNOWN | 90.0 | 5 | 1 | 0 | 16.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d2a85061-235a-4ce6-816f-6fa27bf02754 / -— |
| Jogador 3 | 2-6 | 28 | BUY_XP | UNKNOWN | 83.0 | 5 | 5 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.003072034567594528 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 29 | MOVE_BOARD | UNKNOWN | 83.0 | 5 | 1 | 0 | 16.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00536725576967001 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 31 | MOVE_BOARD | UNKNOWN | 76.0 | 5 | 7 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 32 | MOVE_BOARD | UNKNOWN | 76.0 | 5 | 7 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005777005571871996 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 34 | BUY_XP | UNKNOWN | 76.0 | 6 | 13 | 1 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 35 | BUY_XP | UNKNOWN | 76.0 | 6 | 9 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 37 | BUY_XP | UNKNOWN | 66.0 | 6 | 11 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008002926595509052 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 38 | BUY_XP | UNKNOWN | 66.0 | 6 | 7 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001997072948142886 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 40 | BUY_XP | UNKNOWN | 55.0 | 6 | 9 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0021172682754695415 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 41 | MOVE_BOARD | UNKNOWN | 55.0 | 6 | 5 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 43 | BUY_XP | UNKNOWN | 55.0 | 6 | 11 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008026997558772564 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 44 | BUY_XP | UNKNOWN | 55.0 | 6 | 7 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019730019848793745 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 46 | BUY_XP | UNKNOWN | 55.0 | 7 | 8 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 47 | BUY_XP | UNKNOWN | 55.0 | 7 | 4 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 49 | BUY_XP | UNKNOWN | 44.0 | 7 | 5 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013612445909529924 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 50 | BUY | UNKNOWN | 44.0 | 7 | 1 | 0 | 22.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +daad4576-7a5d-4154-9b81-963d092a7207 / -— |
| Jogador 3 | 3-7 | 52 | BUY_XP | UNKNOWN | 33.0 | 7 | 6 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014393081655725837 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 53 | BUY | UNKNOWN | 33.0 | 7 | 2 | 0 | 22.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +f5ae964e-f157-48d1-8088-8b8a45a398b6 / -— |
| Jogador 3 | 4-1 | 55 | BUY_XP | UNKNOWN | 33.0 | 7 | 6 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014976718230172992 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 56 | MOVE_BOARD | UNKNOWN | 33.0 | 7 | 2 | 0 | 22.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000985180726274848 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 58 | BUY_XP | UNKNOWN | 21.0 | 7 | 8 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015841774875298142 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 59 | BUY_XP | UNKNOWN | 21.0 | 7 | 4 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015841774875298142 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 60 | MOVE_BOARD | UNKNOWN | 21.0 | 7 | 0 | 0 | 22.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0039655910804867744 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 62 | BUY_XP | UNKNOWN | 9.0 | 7 | 6 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016327905468642712 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 63 | MOVE_BOARD | UNKNOWN | 9.0 | 7 | 2 | 0 | 22.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00619119219481945 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 65 | BUY_XP | UNKNOWN | 9.0 | 7 | 8 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016327905468642712 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 66 | BUY_XP | UNKNOWN | 9.0 | 7 | 4 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016327905468642712 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 68 | BUY_XP | UNKNOWN | 9.0 | 7 | 6 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014897157670930028 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 69 | BUY | UNKNOWN | 9.0 | 8 | 2 | 0 | 22.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007615941576659679 | 0.0 | 0.0 | +bae633d7-8337-461a-9a84-9c9758392bb6 / -— |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.007674001157283783 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +95829f2e-ad17-448d-a385-fdcf81872dc8 / -— |
| Jogador 4 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +75da0978-cc05-4bcc-aefd-fb265a4c80c3 / -— |
| Jogador 4 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012739248340949416 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +a19fc47b-fc81-49b2-bc25-d25d58b8deef / -— |
| Jogador 4 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.011998599395155907 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +df71e10d-846b-4b12-8eb4-53633834303f / -— |
| Jogador 4 | 1-4 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +eddd35aa-7d38-4d71-8984-e4768f06379e / -— |
| Jogador 4 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +9819422b-1f51-47b5-89b7-9d6e906ddff2 / -— |
| Jogador 4 | 2-1 | 14 | BUY | UNKNOWN | 100.0 | 4 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0033637555316090584 | 0.0 | 0.0 | +c05579e6-aa73-434f-8a91-c58d68a81ced / -— |
| Jogador 4 | 2-2 | 16 | BUY | UNKNOWN | 95.0 | 4 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +4e00fb2f-75c1-4580-bd09-cb73c31af01f / -— |
| Jogador 4 | 2-2 | 17 | BUY | UNKNOWN | 95.0 | 4 | 2 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +e989a0cc-848a-4c45-b153-315877aee8f7 / -— |
| Jogador 4 | 2-3 | 19 | BUY | UNKNOWN | 89.0 | 4 | 6 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +9db562a0-c8a9-4291-8623-b7b6afbf2606 / -— |
| Jogador 4 | 2-3 | 20 | BUY | UNKNOWN | 89.0 | 4 | 4 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +e98ea24f-414b-4ccd-a19a-d98965ccc21c / -— |
| Jogador 4 | 2-4 | 22 | BUY_XP | UNKNOWN | 84.0 | 4 | 9 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006062761880457401 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 23 | BUY_XP | UNKNOWN | 84.0 | 5 | 5 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 25 | BUY_XP | UNKNOWN | 84.0 | 5 | 7 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0031664660200476646 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 26 | BUY | UNKNOWN | 84.0 | 5 | 3 | 0 | 16.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +a92eca5d-299f-4f4d-a16b-d23981ef719f / -— |
| Jogador 4 | 2-6 | 28 | BUY | UNKNOWN | 78.0 | 5 | 6 | 0 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +b0ebdf40-a5bf-4ee6-b58a-a89ac9e3fb8a / -— |
| Jogador 4 | 2-6 | 29 | MOVE_BENCH | UNKNOWN | 78.0 | 5 | 3 | 0 | 16.0 | —/— | REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -8.03614457254298e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 31 | BUY_XP | UNKNOWN | 78.0 | 5 | 9 | 0 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.003058523405343294 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 32 | BUY_XP | UNKNOWN | 78.0 | 5 | 5 | 0 | 16.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0023920738603919744 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 34 | BUY_XP | UNKNOWN | 78.0 | 6 | 6 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017881236271932721 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 35 | BUY | UNKNOWN | 78.0 | 6 | 2 | 0 | 22.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006408726796507835 | 0.0 | 0.0 | +6bbf1aa9-e129-45c6-8668-699425d97c5d / -— |
| Jogador 4 | 3-2 | 37 | BUY_XP | UNKNOWN | 78.0 | 6 | 7 | 0 | 22.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017720202449709177 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 38 | SELL | UNKNOWN | 78.0 | 6 | 3 | 0 | 22.0 | —/— | REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -eddd35aa-7d38-4d71-8984-e4768f06379e |
| Jogador 4 | 3-3 | 40 | BUY_XP | UNKNOWN | 78.0 | 6 | 11 | 1 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008244086988270283 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 41 | BUY_XP | UNKNOWN | 78.0 | 6 | 7 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017559127882122993 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 43 | BUY_XP | UNKNOWN | 67.0 | 6 | 8 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019248293247073889 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 44 | BUY_XP | UNKNOWN | 67.0 | 6 | 4 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019248293247073889 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 46 | BUY | UNKNOWN | 67.0 | 7 | 5 | 0 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +805375b9-df52-4342-b581-4b92fcd12033 / -— |
| Jogador 4 | 3-5 | 47 | SELL | UNKNOWN | 67.0 | 7 | 2 | 0 | 22.0 | —/— | REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010000000474974513 | 0.0 | 0.0 | +— / -9614eae9-6f31-48db-a3be-9b4b2c5034c8 |
| Jogador 4 | 3-6 | 49 | BUY | UNKNOWN | 67.0 | 7 | 9 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +f722cd46-0c4e-42e7-80ff-4b910c28d572 / -— |
| Jogador 4 | 3-6 | 50 | BUY_XP | UNKNOWN | 67.0 | 7 | 6 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012101144529879093 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 52 | BUY_XP | UNKNOWN | 56.0 | 7 | 7 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001298739924095571 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 53 | BUY | UNKNOWN | 56.0 | 7 | 3 | 0 | 26.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +05be69ba-41c7-4dee-9799-dabbd60f0dc9 / -— |
| Jogador 4 | 4-1 | 55 | BUY_XP | UNKNOWN | 56.0 | 7 | 5 | 0 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013514680322259665 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 56 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 7 | 1 | 0 | 26.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0020631998777389526 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 58 | BUY_XP | UNKNOWN | 56.0 | 7 | 7 | 0 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013189420569688082 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 59 | MOVE_BOARD | UNKNOWN | 56.0 | 7 | 3 | 0 | 26.0 | —/— | REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00030859510297887027 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 60 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 7 | 3 | 0 | 26.0 | —/— | REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0006209737039171159 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 62 | BUY_XP | UNKNOWN | 56.0 | 7 | 10 | 1 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00869190227240324 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 63 | BUY_XP | UNKNOWN | 56.0 | 7 | 6 | 0 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00130809738766402 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 65 | BUY_XP | UNKNOWN | 44.0 | 7 | 7 | 0 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014164812164381146 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 66 | CRAFT_AND_EQUIP | UNKNOWN | 44.0 | 7 | 3 | 0 | 26.0 | —/— | REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0006209737039171159 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 68 | BUY_XP | UNKNOWN | 44.0 | 7 | 8 | 0 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014164812164381146 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 69 | BUY_XP | UNKNOWN | 44.0 | 7 | 4 | 0 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014164812164381146 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 71 | BUY_XP | UNKNOWN | 30.0 | 7 | 6 | 0 | 26.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015138995368033648 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 72 | CRAFT_AND_EQUIP | UNKNOWN | 30.0 | 8 | 2 | 0 | 26.0 | —/— | REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.004779919981956482 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 74 | BUY_XP | UNKNOWN | 30.0 | 8 | 8 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001203408115543425 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 75 | BUY_XP | UNKNOWN | 30.0 | 8 | 4 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001203408115543425 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 77 | BUY_XP | UNKNOWN | 30.0 | 8 | 5 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012503857724368572 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 78 | BUY | UNKNOWN | 30.0 | 8 | 1 | 0 | 32.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3a86599a-ebbe-4e57-8284-69fdd6e2d8a1 / -— |
| Jogador 4 | 5-2 | 80 | BUY_XP | UNKNOWN | 15.0 | 8 | 5 | 0 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013478546170517802 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 15.0 | 8 | 1 | 0 | 32.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0011491645127534866 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 83 | BUY_XP | UNKNOWN | 15.0 | 8 | 7 | 0 | 32.0 | —/— | REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001320017734542489 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 84 | SELL | UNKNOWN | 15.0 | 8 | 3 | 0 | 32.0 | —/— | REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0010000000474974513 | 0.0 | 0.0 | +— / -9819422b-1f51-47b5-89b7-9d6e906ddff2 |
| Jogador 4 | 5-3 | 85 | BUY_XP | UNKNOWN | 15.0 | 8 | 5 | 0 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001320017734542489 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.028078343719244003 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +df7d3860-9b2e-45ed-b564-281d95e64e82 / -— |
| Jogador 5 | 1-2 | 4 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.005234242882579565 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | -0.012927391566336155 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +7098795b-11bf-4b73-837a-87f5d8aece4c / -— |
| Jogador 5 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005571291781961918 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4c71fb0c-00db-4e1e-8563-2ca901248b7f / -— |
| Jogador 5 | 1-4 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +9f7fed06-4220-46d5-a6c9-a7cda1f846d6 / -— |
| Jogador 5 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +df330dae-9fc1-440f-896d-a733d052e5ba / -— |
| Jogador 5 | 2-1 | 14 | BUY | UNKNOWN | 100.0 | 4 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +eecc4b9d-82ef-4c04-ba8d-b299fcec55ed / -— |
| Jogador 5 | 2-2 | 16 | MOVE_BOARD | UNKNOWN | 95.0 | 4 | 5 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0029912502504885197 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 17 | MOVE_BOARD | UNKNOWN | 95.0 | 4 | 5 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0007904473459348083 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 19 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 11 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 20 | MOVE_BOARD | UNKNOWN | 89.0 | 4 | 11 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005064589204266667 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 22 | MOVE_BOARD | UNKNOWN | 83.0 | 4 | 18 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0014696557773277164 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 23 | MOVE_BOARD | UNKNOWN | 83.0 | 4 | 18 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 25 | MOVE_BOARD | UNKNOWN | 83.0 | 4 | 25 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010313290171325207 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 26 | MOVE_BOARD | UNKNOWN | 83.0 | 4 | 25 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007046569604426622 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 28 | MOVE_BOARD | UNKNOWN | 76.0 | 5 | 33 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0092945396900177 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 29 | MOVE_BOARD | UNKNOWN | 76.0 | 5 | 33 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 31 | BUY | UNKNOWN | 69.0 | 5 | 43 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.007615941576659679 | 0.0 | 0.0 | +837b2d09-a207-4830-b36d-29e493bbcc22 / -— |
| Jogador 5 | 2-7 | 32 | BUY | UNKNOWN | 69.0 | 5 | 41 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005116333719342947 | 0.0 | 0.0 | +c5593e47-f48a-4362-b230-dfa3d7d36ec9 / -— |
| Jogador 5 | 3-1 | 34 | BUY | UNKNOWN | 69.0 | 5 | 51 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.016408726572990417 | 0.0 | 0.0 | +79ed9815-7667-4e50-86a3-420599ce8c79 / -— |
| Jogador 5 | 3-1 | 35 | BUY_XP | UNKNOWN | 69.0 | 5 | 49 | 4 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0036170415114611387 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 37 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 57 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.016278719529509544 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 38 | MOVE_BOARD | UNKNOWN | 57.0 | 5 | 57 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005401789676398039 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 40 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 70 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001583835924975574 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 41 | MOVE_BOARD | UNKNOWN | 45.0 | 5 | 70 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007009387947618961 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 43 | MOVE_BOARD | UNKNOWN | 35.0 | 5 | 83 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.024119317531585693 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 44 | MOVE_BOARD | UNKNOWN | 35.0 | 5 | 83 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.011074229143559933 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 46 | MOVE_BOARD | UNKNOWN | 35.0 | 5 | 96 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 47 | MOVE_BOARD | UNKNOWN | 35.0 | 5 | 96 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011074229143559933 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 49 | MOVE_BOARD | UNKNOWN | 22.0 | 5 | 109 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010552702471613884 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 50 | MOVE_BOARD | UNKNOWN | 22.0 | 5 | 109 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01883009262382984 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 52 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 122 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 53 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 122 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 55 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 135 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 56 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 135 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008111557923257351 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.005130387376993895 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.005437225103378296 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 4 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.008739301934838295 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 5 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +4d0bf502-ac30-4cdb-9da7-4f9a7ab054b1 / -— |
| Jogador 6 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +c3c53e80-c8e2-4774-afa2-9b0f4ab3b326 / -— |
| Jogador 6 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006535226479172707 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 3 | 0 | 10.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +c19cf6a8-c66e-4670-b0fc-fb83453f22e7 / -— |
| Jogador 6 | 1-4 | 11 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +72aa8420-8dc2-4e9b-a10a-bd2a36f26656 / -— |
| Jogador 6 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 4 | 0 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +75005e9c-56d1-48d6-815e-573e489e3dd7 / -— |
| Jogador 6 | 2-1 | 14 | BUY | UNKNOWN | 100.0 | 4 | 1 | 0 | 10.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +185ee377-0917-4209-905b-9486d5be0193 / -— |
| Jogador 6 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +43da0d73-facd-488b-b856-94e9496a97f9 / -— |
| Jogador 6 | 2-2 | 17 | BUY | UNKNOWN | 100.0 | 4 | 3 | 0 | 14.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +f1876a44-285c-4a57-8129-205768cd6ee6 / -— |
| Jogador 6 | 2-3 | 19 | BUY | UNKNOWN | 100.0 | 4 | 8 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +8d5fe8a4-6e8b-4dbf-9460-8abe2d4481d1 / -— |
| Jogador 6 | 2-3 | 20 | BUY | UNKNOWN | 100.0 | 4 | 6 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +0fff7760-179f-4d7c-8267-08d70cb6c1bd / -— |
| Jogador 6 | 2-4 | 22 | BUY_XP | UNKNOWN | 96.0 | 4 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005583846941590309 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 23 | BUY_XP | UNKNOWN | 96.0 | 5 | 5 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 25 | BUY_XP | UNKNOWN | 96.0 | 5 | 6 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0028959910850971937 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 26 | BUY | UNKNOWN | 96.0 | 5 | 2 | 0 | 20.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +c7d30607-e33e-4e6e-902a-3fd37223a8de / -— |
| Jogador 6 | 2-6 | 28 | BUY_XP | UNKNOWN | 91.0 | 5 | 6 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0030179587192833424 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 29 | BUY | UNKNOWN | 91.0 | 5 | 2 | 0 | 20.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0065788826905190945 | 0.0 | 0.0 | +53bbd605-d60b-4555-b5e8-29f1cfbb83b4 / -— |
| Jogador 6 | 2-7 | 31 | BUY_XP | UNKNOWN | 85.0 | 5 | 6 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002466826466843486 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 32 | BUY | UNKNOWN | 85.0 | 6 | 2 | 0 | 20.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +eafa585a-9474-415b-b46b-d3ce86f4a066 / -— |
| Jogador 6 | 3-1 | 34 | BUY_XP | UNKNOWN | 85.0 | 6 | 6 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018444519955664873 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 35 | MOVE_BOARD | UNKNOWN | 85.0 | 6 | 2 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0014348520198836923 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 37 | BUY_XP | UNKNOWN | 75.0 | 6 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001956949010491371 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 38 | BUY_XP | UNKNOWN | 75.0 | 6 | 4 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001956949010491371 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 40 | BUY_XP | UNKNOWN | 66.0 | 6 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002061210572719574 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 41 | MOVE_BOARD | UNKNOWN | 66.0 | 6 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 43 | MOVE_BOARD | UNKNOWN | 57.0 | 6 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005594208370894194 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 44 | MOVE_BOARD | UNKNOWN | 57.0 | 6 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 46 | BUY_XP | UNKNOWN | 57.0 | 6 | 20 | 2 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007863542065024376 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 47 | BUY_XP | UNKNOWN | 57.0 | 6 | 16 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002136457711458206 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 49 | MOVE_BOARD | UNKNOWN | 57.0 | 7 | 19 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 50 | MOVE_BOARD | UNKNOWN | 57.0 | 7 | 19 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00228939694352448 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 52 | BUY | UNKNOWN | 57.0 | 7 | 28 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +891aea62-e06a-46d4-8250-a3d4a56e847d / -— |
| Jogador 6 | 3-7 | 53 | BUY_XP | UNKNOWN | 57.0 | 7 | 23 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008744782768189907 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 55 | BUY_XP | UNKNOWN | 57.0 | 7 | 26 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013061963254585862 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 56 | BUY_XP | UNKNOWN | 57.0 | 7 | 22 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008693804033100605 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 58 | BUY_XP | UNKNOWN | 57.0 | 7 | 26 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012953500263392925 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 59 | BUY_XP | UNKNOWN | 57.0 | 7 | 22 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008704650215804577 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 60 | BUY_XP | UNKNOWN | 57.0 | 7 | 18 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012953500263392925 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 62 | BUY_XP | UNKNOWN | 47.0 | 7 | 20 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008596249856054783 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 63 | BUY_XP | UNKNOWN | 47.0 | 7 | 16 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014037506189197302 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 65 | BUY_XP | UNKNOWN | 34.0 | 7 | 19 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014957754174247384 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 66 | BUY_XP | UNKNOWN | 34.0 | 7 | 15 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014957754174247384 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 68 | BUY_XP | UNKNOWN | 34.0 | 7 | 18 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001364559750072658 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 69 | BUY_XP | UNKNOWN | 34.0 | 8 | 14 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 71 | BUY_XP | UNKNOWN | 34.0 | 8 | 17 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011865742271766067 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 72 | BUY_XP | UNKNOWN | 34.0 | 8 | 13 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008813425898551941 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 74 | BUY_XP | UNKNOWN | 34.0 | 8 | 17 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001177630154415965 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 75 | BUY_XP | UNKNOWN | 34.0 | 8 | 13 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008822370320558548 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 77 | BUY_XP | UNKNOWN | 34.0 | 8 | 15 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001223610364831984 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 78 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 11 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008063392713665962 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 80 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 19 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 81 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 19 | 1 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008063392713665962 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 83 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 28 | 2 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011326634557917714 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 84 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 28 | 2 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 85 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 28 | 2 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 87 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 36 | 3 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 88 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 36 | 3 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0006906412309035659 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 89 | PASS | UNKNOWN | 34.0 | 8 | 36 | 3 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 91 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 45 | 4 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006803577765822411 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 92 | MOVE_BOARD | UNKNOWN | 34.0 | 8 | 45 | 4 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0007850639522075653 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 93 | BUY_XP | UNKNOWN | 34.0 | 8 | 45 | 4 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012039340799674392 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 95 | BUY_XP | UNKNOWN | 18.0 | 8 | 50 | 5 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008666062727570534 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 96 | BUY_XP | UNKNOWN | 18.0 | 8 | 46 | 4 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013339373981580138 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 97 | BUY_XP | UNKNOWN | 18.0 | 8 | 42 | 4 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008666062727570534 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 99 | MOVE_BOARD | UNKNOWN | 4.0 | 8 | 47 | 4 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 100 | BUY_XP | UNKNOWN | 4.0 | 8 | 47 | 4 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001398864551447332 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 101 | BUY_XP | UNKNOWN | 4.0 | 8 | 43 | 4 | 36.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008601135574281216 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 103 | EQUIP_FROM_INVENTORY | UNKNOWN | 4.0 | 9 | 48 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | -0.006487174890935421 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 104 | BUY_XP | UNKNOWN | 4.0 | 9 | 48 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001451327814720571 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 105 | BUY_XP | UNKNOWN | 4.0 | 9 | 44 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001451327814720571 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 107 | BUY_XP | UNKNOWN | 4.0 | 9 | 50 | 5 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008548672311007977 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 108 | BUY_XP | UNKNOWN | 4.0 | 9 | 46 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001451327814720571 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 109 | BUY_XP | UNKNOWN | 4.0 | 9 | 42 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008548672311007977 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 111 | BUY_XP | UNKNOWN | 4.0 | 9 | 47 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001451327814720571 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 112 | BUY_XP | UNKNOWN | 4.0 | 9 | 43 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008548672311007977 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 113 | BUY_XP | UNKNOWN | 4.0 | 9 | 39 | 3 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001451327814720571 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 115 | BUY_XP | UNKNOWN | 4.0 | 9 | 44 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001451327814720571 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 116 | BUY_XP | UNKNOWN | 4.0 | 9 | 40 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008548672311007977 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 117 | BUY_XP | UNKNOWN | 4.0 | 9 | 36 | 3 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001451327814720571 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 119 | BUY_XP | UNKNOWN | 4.0 | 9 | 41 | 4 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008548672311007977 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 120 | BUY_XP | UNKNOWN | 4.0 | 9 | 37 | 3 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001451327814720571 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 121 | BUY_XP | UNKNOWN | 4.0 | 9 | 33 | 3 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008548672311007977 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 122 | BUY_XP | UNKNOWN | 4.0 | 9 | 29 | 2 | 42.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0007273702649399638 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.02938772737979889 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b21d3fc8-71ce-4669-b0ba-931c6e11cb69 / -— |
| Jogador 7 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +00a1ebb3-acfd-44df-9190-4f51a47d48c7 / -— |
| Jogador 7 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0061194272711873055 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +42edb83f-b613-45e2-95e2-d603ddf9d104 / -— |
| Jogador 7 | 1-3 | 8 | SELL | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -00a1ebb3-acfd-44df-9190-4f51a47d48c7 |
| Jogador 7 | 1-4 | 10 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.008229408413171768 | 0.0 | 0.0 | +a179e7d4-31e2-4a74-9905-0daede16517e / -— |
| Jogador 7 | 1-4 | 11 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +bb7ed7a4-035a-4798-a9b2-44893057ab84 / -— |
| Jogador 7 | 2-1 | 13 | BUY | UNKNOWN | 100.0 | 4 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +de82e676-8d8b-4437-958e-a8398a3cfade / -— |
| Jogador 7 | 2-1 | 14 | BUY | UNKNOWN | 100.0 | 4 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef / -— |
| Jogador 7 | 2-2 | 16 | BUY_XP | UNKNOWN | 94.0 | 4 | 6 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005632363259792328 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 17 | BUY | UNKNOWN | 94.0 | 4 | 2 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0026127020828425884 | 0.0 | 0.0 | +80050756-f952-4311-8412-ecfa6a59fe25 / -— |
| Jogador 7 | 2-3 | 19 | BUY_XP | UNKNOWN | 94.0 | 4 | 7 | 0 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004199418239295483 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 20 | BUY | UNKNOWN | 94.0 | 5 | 3 | 0 | 12.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +3ffefe44-52ff-4118-83fb-ae8237b6caa0 / -— |
| Jogador 7 | 2-4 | 22 | BUY_XP | UNKNOWN | 94.0 | 5 | 7 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0028144565876573324 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 23 | SELL | UNKNOWN | 94.0 | 5 | 3 | 0 | 14.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -bb7ed7a4-035a-4798-a9b2-44893057ab84 |
| Jogador 7 | 2-5 | 25 | BUY_XP | UNKNOWN | 94.0 | 5 | 10 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007185543421655893 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 26 | BUY_XP | UNKNOWN | 94.0 | 5 | 6 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0028144565876573324 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 28 | BUY_XP | UNKNOWN | 94.0 | 6 | 9 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 29 | BUY_XP | UNKNOWN | 94.0 | 6 | 5 | 0 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 31 | BUY_XP | UNKNOWN | 94.0 | 6 | 8 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015609946567565203 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 32 | BUY_XP | UNKNOWN | 94.0 | 6 | 4 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015609946567565203 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 34 | BUY_XP | UNKNOWN | 94.0 | 6 | 6 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016269084298983216 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 35 | SELL | UNKNOWN | 94.0 | 6 | 2 | 0 | 18.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -5e5e26d8-72ac-4e99-bb6f-2e8de4a415ef |
| Jogador 7 | 3-2 | 37 | BUY_XP | UNKNOWN | 84.0 | 6 | 9 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017881236271932721 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 38 | BUY_XP | UNKNOWN | 84.0 | 6 | 5 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017881236271932721 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 40 | BUY_XP | UNKNOWN | 84.0 | 7 | 7 | 0 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 41 | BUY | UNKNOWN | 84.0 | 7 | 3 | 0 | 18.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +4d03897d-0113-4a29-a864-75305c142d97 / -— |
| Jogador 7 | 3-4 | 43 | BUY_XP | UNKNOWN | 84.0 | 7 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011109618935734034 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 44 | SELL | UNKNOWN | 84.0 | 7 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -3ffefe44-52ff-4118-83fb-ae8237b6caa0 |
| Jogador 7 | 3-5 | 46 | BUY_XP | UNKNOWN | 84.0 | 7 | 12 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.008889038115739822 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 47 | BUY_XP | UNKNOWN | 84.0 | 7 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0011109618935734034 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 49 | BUY_XP | UNKNOWN | 84.0 | 7 | 11 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 50 | BUY_XP | UNKNOWN | 84.0 | 7 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 52 | BUY_XP | UNKNOWN | 84.0 | 7 | 10 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 53 | BUY_XP | UNKNOWN | 84.0 | 7 | 6 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 55 | BUY_XP | UNKNOWN | 84.0 | 7 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 56 | BUY_XP | UNKNOWN | 84.0 | 7 | 4 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 58 | BUY_XP | UNKNOWN | 71.0 | 7 | 5 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 59 | CRAFT_AND_EQUIP | UNKNOWN | 71.0 | 8 | 1 | 0 | 24.0 | —/— | MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.00932695996016264 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 60 | CRAFT_AND_EQUIP | UNKNOWN | 71.0 | 8 | 1 | 0 | 24.0 | —/— | MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.00846534501761198 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 62 | BUY_XP | UNKNOWN | 71.0 | 8 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 63 | CRAFT_AND_EQUIP | UNKNOWN | 71.0 | 8 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.008598405867815018 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 65 | BUY_XP | UNKNOWN | 71.0 | 8 | 10 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 66 | BUY_XP | UNKNOWN | 71.0 | 8 | 6 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 68 | BUY_XP | UNKNOWN | 71.0 | 8 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 69 | BUY_XP | UNKNOWN | 71.0 | 8 | 4 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 71 | BUY_XP | UNKNOWN | 71.0 | 8 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 72 | CRAFT_AND_EQUIP | UNKNOWN | 71.0 | 8 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.008141947910189629 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 74 | BUY_XP | UNKNOWN | 71.0 | 8 | 10 | 1 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 75 | BUY_XP | UNKNOWN | 71.0 | 8 | 6 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 77 | BUY_XP | UNKNOWN | 71.0 | 8 | 8 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 78 | BUY_XP | UNKNOWN | 71.0 | 8 | 4 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 80 | BUY_XP | UNKNOWN | 56.0 | 8 | 5 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 81 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 8 | 1 | 0 | 24.0 | —/— | MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.00043342739809304476 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 83 | BUY_XP | UNKNOWN | 56.0 | 8 | 7 | 0 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 84 | BUY | UNKNOWN | 56.0 | 8 | 3 | 0 | 24.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.008322786539793015 | 0.0 | 0.0 | +5821f43b-b898-4842-b309-d175f2284a84 / -— |
| Jogador 7 | 5-3 | 85 | MOVE_BENCH | UNKNOWN | 56.0 | 8 | 0 | 0 | 24.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012563096825033426 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 87 | BUY_XP | UNKNOWN | 56.0 | 8 | 7 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 9 | 3 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0026452161837369204 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 89 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 9 | 3 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.00438725296407938 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 91 | BUY_XP | UNKNOWN | 56.0 | 9 | 9 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 92 | BUY_XP | UNKNOWN | 56.0 | 9 | 5 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 93 | PASS | UNKNOWN | 56.0 | 9 | 1 | 0 | 30.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 95 | BUY_XP | UNKNOWN | 56.0 | 9 | 8 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 96 | BUY_XP | UNKNOWN | 56.0 | 9 | 4 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 97 | PASS | UNKNOWN | 56.0 | 9 | 0 | 0 | 30.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 99 | BUY_XP | UNKNOWN | 56.0 | 9 | 7 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 100 | BUY | UNKNOWN | 56.0 | 9 | 3 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +91eb044c-6989-4b6a-a9fa-a59f75b56743 / -— |
| Jogador 7 | 5-7 | 101 | SELL | UNKNOWN | 56.0 | 9 | 0 | 0 | 30.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -91eb044c-6989-4b6a-a9fa-a59f75b56743 |
| Jogador 7 | 6-1 | 103 | BUY_XP | UNKNOWN | 56.0 | 9 | 9 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 104 | BUY_XP | UNKNOWN | 56.0 | 9 | 5 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 105 | EQUIP_FROM_INVENTORY | UNKNOWN | 56.0 | 9 | 1 | 0 | 30.0 | —/— | MOVE_BOARD, PASS, EQUIP_FROM_INVENTORY | True | — | -0.002801489783450961 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 107 | BUY_XP | UNKNOWN | 56.0 | 9 | 9 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 108 | BUY_XP | UNKNOWN | 56.0 | 9 | 5 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 109 | PASS | UNKNOWN | 56.0 | 9 | 1 | 0 | 30.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 111 | BUY_XP | UNKNOWN | 56.0 | 9 | 10 | 1 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 112 | BUY_XP | UNKNOWN | 56.0 | 9 | 6 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 113 | BUY | UNKNOWN | 56.0 | 9 | 2 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +3365b4aa-125c-4f72-bcc5-01c5a205b9b0 / -— |
| Jogador 7 | 6-4 | 115 | BUY_XP | UNKNOWN | 56.0 | 9 | 10 | 1 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 116 | BUY_XP | UNKNOWN | 56.0 | 9 | 6 | 0 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 117 | SELL | UNKNOWN | 56.0 | 10 | 2 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -3365b4aa-125c-4f72-bcc5-01c5a205b9b0 |
| Jogador 7 | 6-5 | 119 | BUY | UNKNOWN | 56.0 | 10 | 11 | 1 | 30.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0077081099152565 | 0.0 | 0.0 | +7d8564c6-8151-4e04-b028-2121cb064215 / -— |
| Jogador 7 | 6-5 | 120 | SELL | UNKNOWN | 56.0 | 10 | 7 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009999999776482582 | 0.0 | 0.0 | +— / -7d8564c6-8151-4e04-b028-2121cb064215 |
| Jogador 7 | 6-5 | 121 | BUY | UNKNOWN | 56.0 | 10 | 11 | 1 | 30.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.0077081099152565 | 0.0 | 0.0 | +194da7dc-39b4-40e3-869d-326ace65137b / -— |
| Jogador 7 | 6-5 | 122 | SELL | UNKNOWN | 56.0 | 10 | 7 | 0 | 30.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009999999776482582 | 0.0 | 0.0 | +— / -194da7dc-39b4-40e3-869d-326ace65137b |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.007674001157283783 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +fddba3f3-87f3-4c97-a7b2-e5d1ef789709 / -— |
| Jogador 8 | 1-2 | 4 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +47feb452-27a0-43f6-983f-ea1674f17ab8 / -— |
| Jogador 8 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 2.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012739248340949416 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 7 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +dfc76a7d-9a2b-4b35-b341-60eefe095b71 / -— |
| Jogador 8 | 1-3 | 8 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +a8449841-8124-415a-bb0f-eac35a0bd605 / -— |
| Jogador 8 | 1-4 | 10 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.002934626769274473 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0007582035032100976 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.011834644712507725 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 14 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 7 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.021797355264425278 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 16 | BUY | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +4b4cc4ba-04a0-4e04-88f2-e6913a342285 / -— |
| Jogador 8 | 2-2 | 17 | BUY | UNKNOWN | 100.0 | 4 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010923237539827824 | 0.0 | 0.0 | +a3df8a2b-03f3-406d-88a0-1df3c7efa789 / -— |
| Jogador 8 | 2-3 | 19 | BUY | UNKNOWN | 100.0 | 4 | 15 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +b280845c-ba0a-4ef6-95ae-eae11f4882a1 / -— |
| Jogador 8 | 2-3 | 20 | BUY | UNKNOWN | 100.0 | 4 | 12 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +01f4a73c-7202-4ee3-964e-d32370c3c547 / -— |
| Jogador 8 | 2-4 | 22 | BUY_XP | UNKNOWN | 100.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00538842985406518 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 23 | BUY_XP | UNKNOWN | 100.0 | 5 | 15 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 25 | BUY_XP | UNKNOWN | 100.0 | 5 | 18 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0027872396167367697 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 26 | BUY_XP | UNKNOWN | 100.0 | 5 | 14 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0027872396167367697 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 28 | BUY_XP | UNKNOWN | 100.0 | 5 | 18 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0027872396167367697 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 29 | BUY_XP | UNKNOWN | 100.0 | 6 | 14 | 1 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 31 | BUY_XP | UNKNOWN | 100.0 | 6 | 19 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015609946567565203 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 32 | BUY_XP | UNKNOWN | 100.0 | 6 | 15 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015609946567565203 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 34 | BUY_XP | UNKNOWN | 100.0 | 6 | 19 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016269084298983216 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 35 | BUY_XP | UNKNOWN | 100.0 | 6 | 15 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016269084298983216 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 37 | BUY_XP | UNKNOWN | 100.0 | 6 | 21 | 2 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00837309192866087 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 38 | BUY_XP | UNKNOWN | 100.0 | 6 | 17 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016269084298983216 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 40 | BUY_XP | UNKNOWN | 89.0 | 7 | 19 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 41 | BUY_XP | UNKNOWN | 89.0 | 7 | 15 | 1 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 43 | BUY_XP | UNKNOWN | 78.0 | 7 | 18 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012048984644934535 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 44 | BUY_XP | UNKNOWN | 78.0 | 7 | 14 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012048984644934535 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 46 | BUY_XP | UNKNOWN | 78.0 | 7 | 17 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012048984644934535 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 47 | BUY_XP | UNKNOWN | 78.0 | 7 | 13 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008795101195573807 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 49 | BUY_XP | UNKNOWN | 78.0 | 7 | 16 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001152722747065127 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 50 | BUY_XP | UNKNOWN | 78.0 | 7 | 12 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008847277611494064 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 52 | BUY_XP | UNKNOWN | 78.0 | 7 | 15 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0011422841344028711 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 53 | BUY_XP | UNKNOWN | 78.0 | 7 | 11 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008857715874910355 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 55 | BUY_XP | UNKNOWN | 78.0 | 7 | 13 | 1 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.008811283856630325 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 56 | BUY_XP | UNKNOWN | 78.0 | 7 | 9 | 0 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010842130286619067 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 58 | BUY_XP | UNKNOWN | 78.0 | 8 | 12 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.009029358625411987 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 59 | BUY_XP | UNKNOWN | 78.0 | 8 | 8 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0009706417913548648 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 60 | BUY_XP | UNKNOWN | 78.0 | 8 | 4 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0009706417913548648 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 62 | BUY_XP | UNKNOWN | 66.0 | 8 | 5 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010691836941987276 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 63 | SELL | UNKNOWN | 66.0 | 8 | 1 | 0 | 26.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -01f4a73c-7202-4ee3-964e-d32370c3c547 |
| Jogador 8 | 4-4 | 65 | BUY_XP | UNKNOWN | 66.0 | 8 | 8 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 66 | BUY_XP | UNKNOWN | 66.0 | 8 | 4 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 68 | BUY | UNKNOWN | 66.0 | 8 | 5 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +111acae7-a889-409f-a15e-419d250fccd0 / -— |
| Jogador 8 | 4-5 | 69 | BUY | UNKNOWN | 66.0 | 8 | 1 | 0 | 26.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0009232374140992761 | 0.0 | 0.0 | +fcc4f620-7b85-40ed-a42c-2eadd37a82fd / -— |
| Jogador 8 | 4-6 | 71 | BUY_XP | UNKNOWN | 66.0 | 8 | 7 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010333606041967869 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 72 | BUY | UNKNOWN | 66.0 | 8 | 3 | 0 | 26.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +ded275a3-9551-4816-8112-f0a25524412c / -— |
| Jogador 8 | 4-7 | 74 | MOVE_BOARD | UNKNOWN | 51.0 | 8 | 5 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001630615210160613 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 75 | MOVE_BOARD | UNKNOWN | 51.0 | 8 | 5 | 0 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.007558753248304129 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 77 | MOVE_BOARD | UNKNOWN | 51.0 | 8 | 10 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 78 | MOVE_BOARD | UNKNOWN | 51.0 | 8 | 10 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004163396079093218 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 80 | MOVE_BOARD | UNKNOWN | 51.0 | 8 | 17 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015574200078845024 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 81 | MOVE_BOARD | UNKNOWN | 51.0 | 8 | 17 | 1 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 83 | MOVE_BOARD | UNKNOWN | 36.0 | 8 | 23 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010021398775279522 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 84 | MOVE_BOARD | UNKNOWN | 36.0 | 8 | 23 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 85 | PASS | UNKNOWN | 36.0 | 8 | 23 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 87 | MOVE_BOARD | UNKNOWN | 20.0 | 8 | 31 | 3 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010021398775279522 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 88 | MOVE_BOARD | UNKNOWN | 20.0 | 8 | 31 | 3 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.003718871157616377 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 89 | BUY_XP | UNKNOWN | 20.0 | 8 | 31 | 3 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00865678396075964 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 91 | BUY_XP | UNKNOWN | 20.0 | 8 | 35 | 3 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013432158157229424 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 92 | BUY_XP | UNKNOWN | 20.0 | 8 | 31 | 3 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00865678396075964 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 93 | BUY_XP | UNKNOWN | 20.0 | 8 | 27 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013432158157229424 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 95 | BUY_XP | UNKNOWN | 4.0 | 9 | 31 | 3 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 96 | BUY_XP | UNKNOWN | 4.0 | 9 | 27 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 97 | MOVE_BENCH | UNKNOWN | 4.0 | 9 | 23 | 2 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006164755672216415 | 0.0 | 0.0 | +— / -— |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 55 | 130 | 0 | 9 | 22 | 4 | 0 | 0 | 7 | 28.0 |
- Jogador 1 — gasto por ação: BUY: 26g, BUY_XP: 104g, MOVE_BENCH: 0g, MOVE_BOARD: 0g
- Jogador 1 — gasto por estágio: stage 1: 6g, stage 2: 38g, stage 3: 34g, stage 4: 44g, stage 5: 8g
| Jogador 2 | 79 | 236 | 0 | 25 | 45 | 5 | 0 | 0 | 18 | 32.0 |
- Jogador 2 — gasto por ação: BUY: 36g, BUY_XP: 200g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g
- Jogador 2 — gasto por estágio: stage 1: 7g, stage 2: 32g, stage 3: 36g, stage 4: 56g, stage 5: 72g, stage 6: 33g
| Jogador 3 | 47 | 114 | 0 | 3 | 21 | 1 | 0 | 0 | 0 | 22.0 |
- Jogador 3 — gasto por ação: BUY: 26g, BUY_XP: 88g, MOVE_BENCH: 0g, MOVE_BOARD: 0g
- Jogador 3 — gasto por estágio: stage 1: 7g, stage 2: 30g, stage 3: 47g, stage 4: 30g
| Jogador 4 | 58 | 145 | 4 | 2 | 24 | 3 | 0 | 0 | 1 | 32.0 |
- Jogador 4 — gasto por ação: BUY: 37g, BUY_XP: 108g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 7g, stage 2: 38g, stage 3: 43g, stage 4: 40g, stage 5: 17g
| Jogador 5 | 38 | 20 | 0 | 1 | 1 | 0 | 0 | 0 | 135 | 20.0 |
- Jogador 5 — gasto por ação: BUY: 16g, BUY_XP: 4g, MOVE_BENCH: 0g, MOVE_BOARD: 0g
- Jogador 5 — gasto por estágio: stage 1: 7g, stage 2: 7g, stage 3: 6g, stage 4: 0g
| Jogador 6 | 86 | 227 | 0 | 16 | 43 | 6 | 0 | 0 | 25 | 42.0 |
- Jogador 6 — gasto por ação: BUY: 31g, BUY_XP: 196g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 6 — gasto por estágio: stage 1: 7g, stage 2: 39g, stage 3: 33g, stage 4: 60g, stage 5: 28g, stage 6: 60g
| Jogador 7 | 86 | 229 | 19 | 10 | 45 | 4 | 0 | 0 | 11 | 30.0 |
- Jogador 7 — gasto por ação: BUY: 33g, BUY_XP: 196g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 7 — gasto por estágio: stage 1: 7g, stage 2: 44g, stage 3: 47g, stage 4: 44g, stage 5: 46g, stage 6: 41g
| Jogador 8 | 67 | 169 | 1 | 10 | 33 | 4 | 0 | 0 | 23 | 34.0 |
- Jogador 8 — gasto por ação: BUY: 21g, BUY_XP: 148g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g, SELL: 0g
- Jogador 8 — gasto por estágio: stage 1: 4g, stage 2: 41g, stage 3: 56g, stage 4: 44g, stage 5: 24g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 26 | 0 |
| Jogador 2 | 50 | 0 |
| Jogador 3 | 22 | 0 |
| Jogador 4 | 27 | 0 |
| Jogador 5 | 1 | 0 |
| Jogador 6 | 49 | 0 |
| Jogador 7 | 49 | 0 |
| Jogador 8 | 37 | 0 |

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 55 | 8 | 10 | 37 | -0.0100 | -0.3801 | -0.0136 | 0.3530 | 0.0037 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0129 (14 ações), BUY_XP: Δ -0.0007 (26 ações), MOVE_BENCH: Δ 0.0774 (3 ações), MOVE_BOARD: Δ -0.0485 (12 ações)
| Jogador 2 | 79 | 12 | 8 | 59 | 0.0066 | -0.1768 | -0.0026 | 0.3390 | 0.0092 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ -0.0079 (15 ações), BUY_XP: Δ 0.0035 (50 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ -0.2230 (2 ações), MOVE_BOARD: Δ 0.0827 (11 ações)
| Jogador 3 | 47 | 7 | 11 | 29 | 0.0001 | 0.0598 | -0.0031 | 0.1362 | 0.0033 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0273 (15 ações), BUY_XP: Δ 0.0021 (22 ações), MOVE_BENCH: Δ 0.0446 (3 ações), MOVE_BOARD: Δ 0.0338 (7 ações)
| Jogador 4 | 58 | 8 | 7 | 43 | -0.0016 | 0.0785 | -0.0044 | 0.2195 | 0.0028 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0161 (18 ações), BUY_XP: Δ 0.0017 (27 ações), CRAFT_AND_EQUIP: Δ 0.0000 (5 ações), MOVE_BENCH: Δ 0.0356 (4 ações), MOVE_BOARD: Δ 0.0079 (1 ações), SELL: Δ 0.0000 (3 ações)
| Jogador 5 | 38 | 10 | 15 | 13 | -0.0113 | -0.4560 | -0.0166 | 0.2829 | 0.0053 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0056 (9 ações), BUY_XP: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.1147 (3 ações), MOVE_BOARD: Δ -0.0289 (25 ações)
| Jogador 6 | 86 | 8 | 18 | 60 | -0.0080 | -1.0259 | -0.0119 | 0.4222 | 0.0039 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0268 (14 ações), BUY_XP: Δ 0.0015 (49 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ -0.2370 (2 ações), MOVE_BOARD: Δ 0.0047 (19 ações), PASS: Δ 0.0000 (1 ações)
| Jogador 7 | 86 | 5 | 6 | 75 | 0.0026 | 0.1751 | -0.0002 | 0.1571 | 0.0028 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0120 (15 ações), BUY_XP: Δ 0.0002 (49 ações), CRAFT_AND_EQUIP: Δ 0.0009 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ 0.0877 (3 ações), PASS: Δ 0.0000 (3 ações), SELL: Δ 0.0150 (8 ações)
| Jogador 8 | 67 | 8 | 10 | 49 | 0.0022 | -0.0648 | 0.0011 | 0.2419 | 0.0012 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0164 (11 ações), BUY_XP: Δ 0.0004 (37 ações), MOVE_BENCH: Δ -0.0195 (3 ações), MOVE_BOARD: Δ 0.0266 (14 ações), PASS: Δ 0.0000 (1 ações), SELL: Δ 0.0000 (1 ações)
- Jogador 1 — rounds avaliados: 27; correlação estrutural/combate: 0.279; posicional/combate: -0.067.
- Jogador 1 — combate positive: score estrutural prévio -0.352
  score posicional prévio 0.375
- Jogador 1 — combate negative: score estrutural prévio -0.472
  score posicional prévio 0.386
- Jogador 2 — rounds avaliados: 35; correlação estrutural/combate: -0.284; posicional/combate: -0.234.
- Jogador 2 — combate positive: score estrutural prévio -0.290
  score posicional prévio 0.277
- Jogador 2 — combate negative: score estrutural prévio -0.006
  score posicional prévio 0.355
- Jogador 3 — rounds avaliados: 23; correlação estrutural/combate: -0.212; posicional/combate: -0.166.
- Jogador 3 — combate positive: score estrutural prévio -0.206
  score posicional prévio 0.122
- Jogador 3 — combate negative: score estrutural prévio 0.091
  score posicional prévio 0.149
- Jogador 4 — rounds avaliados: 28; correlação estrutural/combate: 0.234; posicional/combate: -0.058.
- Jogador 4 — combate positive: score estrutural prévio 0.182
  score posicional prévio 0.239
- Jogador 4 — combate negative: score estrutural prévio 0.062
  score posicional prévio 0.246
- Jogador 5 — rounds avaliados: 19; correlação estrutural/combate: 0.159; posicional/combate: 0.077.
- Jogador 5 — combate positive: sem amostra estrutural prévia
- Jogador 5 — combate negative: score estrutural prévio -0.512
  score posicional prévio 0.273
- Jogador 6 — rounds avaliados: 37; correlação estrutural/combate: -0.178; posicional/combate: -0.180.
- Jogador 6 — combate positive: score estrutural prévio -1.300
  score posicional prévio 0.388
- Jogador 6 — combate negative: score estrutural prévio -1.089
  score posicional prévio 0.429
- Jogador 7 — rounds avaliados: 37; correlação estrutural/combate: 0.134; posicional/combate: -0.223.
- Jogador 7 — combate positive: score estrutural prévio 0.179
  score posicional prévio 0.141
- Jogador 7 — combate negative: score estrutural prévio 0.169
  score posicional prévio 0.154
- Jogador 8 — rounds avaliados: 31; correlação estrutural/combate: -0.212; posicional/combate: -0.100.
- Jogador 8 — combate positive: score estrutural prévio -0.067
  score posicional prévio 0.248
- Jogador 8 — combate negative: score estrutural prévio 0.028
  score posicional prévio 0.282

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 81 | OK (81) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 1 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 1 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 2 | 113 | OK (113) | 0 | 1 | 0 | 14 | 1 | 1 |
- Jogador 2 — IDs equipados observados: TFT_Item_GargoyleStoneplate; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 2 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 3 | 69 | OK (69) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 3 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 3 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 4 | 85 | OK (85) | 0 | 5 | 0 | 4 | 5 | 0 |
- Jogador 4 — IDs equipados observados: TFT_Item_LastWhisper, TFT_Item_Quicksilver, TFT_Item_Redemption, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 5 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 56 | OK (56) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 5 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
- Jogador 5 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 6 | 122 | OK (122) | 0 | 1 | 0 | 14 | 1 | 1 |
- Jogador 6 — IDs equipados observados: DA_18_EmblemSpellweaver; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 6 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 7 | 123 | OK (123) | 8 | 0 | 0 | 0 | 8 | 1 |
- Jogador 7 — IDs equipados observados: TFT_Item_Crownguard, TFT_Item_GargoyleStoneplate, TFT_Item_GuinsoosRageblade, TFT_Item_Quicksilver, TFT_Item_RedBuff, TFT_Item_StatikkShiv, TFT_Item_WarmogsArmor; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 97 | OK (97) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 8 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 8 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.117 | 0.000 |
| Jogador 1 | 1-2 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.035 | 0.000 |
| Jogador 1 | 1-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | 0.088 | 0.000 |
| Jogador 1 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 5 | 2 | 3 → 4 | 0.000 | 0.000 |
| Jogador 1 | 2-1 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 5 → 8 | 3 | 4 → 4 | -0.065 | 0.837 |
| Jogador 1 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 8 → 8 | 5 | 4 → 4 | -0.020 | -0.791 |
| Jogador 1 | 2-3 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 14% → 18% | 8 → 6 | 8 | 4 → 5 | 0.085 | 0.879 |
| Jogador 1 | 2-4 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 18% → 18% | 6 → 6 | 5 | 5 → 5 | 0.000 | 0.000 |
| Jogador 1 | 2-5 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 6 → 7 | 6 | 5 → 5 | 0.000 | 0.837 |
| Jogador 1 | 2-6 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 7 → 5 | 7 | 5 → 5 | 0.000 | -0.774 |
| Jogador 1 | 2-7 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 18% → 21% | 5 → 6 | 4 | 5 → 6 | 0.044 | 0.000 |
| Jogador 1 | 3-1 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 21% → 21% | 6 → 6 | 6 | 6 → 6 | 0.000 | 0.937 |
| Jogador 1 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 6 → 13 | 0 | 6 → 6 | -0.067 | 0.967 |
| Jogador 1 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 13 → 12 | 8 | 6 → 6 | 0.000 | 0.922 |
| Jogador 1 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 12 → 10 | 8 | 6 → 6 | 0.000 | 0.000 |
| Jogador 1 | 3-5 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 21% → 25% | 10 → 7 | 8 | 6 → 7 | 0.006 | -0.861 |
| Jogador 1 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 7 → 9 | 4 | 7 → 7 | -0.184 | 1.028 |
| Jogador 1 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 9 → 14 | 0 | 7 → 7 | 0.068 | 0.000 |
| Jogador 1 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 14 → 11 | 8 | 7 → 7 | 0.000 | -0.921 |
| Jogador 1 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 11 → 9 | 8 | 7 → 7 | 0.034 | 0.690 |
| Jogador 1 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 9 → 6 | 8 | 7 → 7 | 0.000 | -0.921 |
| Jogador 1 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 6 → 11 | 0 | 7 → 7 | -0.074 | 0.000 |
| Jogador 1 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 11 → 13 | 4 | 7 → 7 | 0.088 | -0.933 |
| Jogador 1 | 4-6 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 25% → 29% | 13 → 11 | 8 | 7 → 8 | 0.004 | -0.983 |
| Jogador 1 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 11 → 9 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 1 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 9 → 15 | 0 | 8 → 8 | -0.075 | -0.933 |
| Jogador 1 | 5-2 | 3 | -28.000 | -26.000 | 0 → 0 | 0 → 0 | 29% → 0% | 15 → 7 | 8 | 8 → 8 | 0.088 | -0.950 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 14; mudanças de composição: 0; posicionamento melhorou em 13 ações e piorou em 11.
- Jogador 1 — estado final: ouro 7, nível 8, vida 13.0, colocação 6.
| Jogador 2 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.269 | 0.000 |
| Jogador 2 | 1-2 | 4 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 3 | 1 | 3 → 3 | 0.165 | 0.000 |
| Jogador 2 | 1-3 | 3 | 2.000 | 4.000 | 0 → 0 | 0 → 0 | 4% → 7% | 3 → 3 | 3 | 3 → 3 | -0.066 | 0.000 |
| Jogador 2 | 1-4 | 3 | 4.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 3 → 4 | 3 | 3 → 4 | -0.004 | 0.000 |
| Jogador 2 | 2-1 | 3 | 6.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 4 → 6 | 4 | 4 → 4 | 0.028 | 0.837 |
| Jogador 2 | 2-2 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 1 | 14% → 14% | 6 → 11 | 2 | 4 → 4 | -0.048 | 0.837 |
| Jogador 2 | 2-3 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 14% → 14% | 11 → 11 | 5 | 4 → 4 | 0.000 | -0.827 |
| Jogador 2 | 2-4 | 3 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 14% → 18% | 11 → 12 | 4 | 4 → 5 | -0.065 | 0.000 |
| Jogador 2 | 2-5 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 12 → 16 | 3 | 5 → 5 | -0.073 | 0.951 |
| Jogador 2 | 2-6 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 18% → 18% | 16 → 17 | 7 | 5 → 5 | 0.000 | 0.918 |
| Jogador 2 | 2-7 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 2 | 18% → 18% | 17 → 17 | 7 | 5 → 5 | 0.000 | 0.000 |
| Jogador 2 | 3-1 | 3 | 6.000 | -6.000 | 0 → 0 | 2 → 2 | 18% → 21% | 17 → 17 | 8 | 5 → 6 | 0.028 | 0.937 |
| Jogador 2 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 17 → 17 | 8 | 6 → 6 | 0.000 | 0.950 |
| Jogador 2 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 17 → 26 | 0 | 6 → 6 | 0.088 | 0.950 |
| Jogador 2 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 26 → 35 | 0 | 6 → 6 | 0.176 | 0.000 |
| Jogador 2 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 35 → 39 | 4 | 6 → 6 | -0.074 | -0.892 |
| Jogador 2 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 39 → 40 | 8 | 6 → 7 | 0.043 | -0.861 |
| Jogador 2 | 3-7 | 3 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 25% | 40 → 41 | 8 | 7 → 7 | -0.005 | 0.000 |
| Jogador 2 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 41 → 42 | 8 | 7 → 7 | 0.000 | 0.961 |
| Jogador 2 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 42 → 38 | 12 | 7 → 7 | 0.000 | 0.000 |
| Jogador 2 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 38 → 40 | 8 | 7 → 7 | 0.000 | 1.021 |
| Jogador 2 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 40 → 41 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 2 | 4-5 | 3 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 25% → 29% | 41 → 46 | 4 | 7 → 8 | 0.094 | 0.000 |
| Jogador 2 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 46 → 46 | 8 | 8 → 8 | 0.000 | -0.888 |
| Jogador 2 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 46 → 46 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 2 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 46 → 47 | 8 | 8 → 8 | 0.000 | 0.985 |
| Jogador 2 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 47 → 47 | 8 | 8 → 8 | 0.000 | -0.967 |
| Jogador 2 | 5-3 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 47 → 44 | 12 | 8 → 8 | 0.000 | 0.739 |
| Jogador 2 | 5-4 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 44 → 40 | 12 | 8 → 9 | 0.000 | 0.000 |
| Jogador 2 | 5-5 | 4 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 29% → 32% | 40 → 42 | 8 | 9 → 9 | 0.018 | 0.743 |
| Jogador 2 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 32% → 32% | 42 → 40 | 12 | 9 → 9 | 0.000 | 0.734 |
| Jogador 2 | 5-7 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 32% → 32% | 40 → 36 | 12 | 9 → 9 | 0.000 | 0.000 |
| Jogador 2 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 32% → 32% | 36 → 35 | 8 | 9 → 9 | 0.000 | -0.725 |
| Jogador 2 | 6-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 32% → 32% | 35 → 31 | 12 | 9 → 9 | 0.000 | -0.725 |
| Jogador 2 | 6-3 | 4 | -32.000 | -24.000 | 0 → 0 | 2 → 0 | 32% → 0% | 31 → 18 | 13 | 9 → 10 | -0.140 | -0.700 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 13, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 16 ações e piorou em 14.
- Jogador 2 — estado final: ouro 18, nível 10, vida 8.0, colocação 3.
| Jogador 3 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.113 | 0.000 |
| Jogador 3 | 1-2 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.004 | 0.000 |
| Jogador 3 | 1-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | 0.138 | 0.000 |
| Jogador 3 | 1-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 4 | 3 | 3 → 4 | -0.035 | 0.000 |
| Jogador 3 | 2-1 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 4 → 5 | 4 | 4 → 4 | -0.042 | -0.754 |
| Jogador 3 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 5 → 6 | 5 | 4 → 4 | -0.040 | -0.827 |
| Jogador 3 | 2-3 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 14% → 14% | 6 → 6 | 6 | 4 → 5 | -0.015 | 0.896 |
| Jogador 3 | 2-4 | 3 | 6.000 | -2.000 | 0 → 0 | 0 → 1 | 14% → 18% | 6 → 5 | 6 | 5 → 5 | 0.066 | 0.000 |
| Jogador 3 | 2-5 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 5 → 5 | 5 | 5 → 5 | 0.000 | -0.845 |
| Jogador 3 | 2-6 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 5 → 7 | 4 | 5 → 5 | -0.051 | -0.862 |
| Jogador 3 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 7 → 13 | 0 | 5 → 6 | 0.059 | 0.000 |
| Jogador 3 | 3-1 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 21% | 13 → 11 | 8 | 6 → 6 | 0.002 | -0.861 |
| Jogador 3 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 11 → 9 | 8 | 6 → 6 | 0.000 | -0.908 |
| Jogador 3 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 9 → 11 | 4 | 6 → 6 | 0.000 | 0.937 |
| Jogador 3 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 11 → 8 | 8 | 6 → 7 | 0.004 | 0.000 |
| Jogador 3 | 3-5 | 3 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 25% | 8 → 5 | 8 | 7 → 7 | 0.193 | -0.892 |
| Jogador 3 | 3-6 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 5 → 6 | 5 | 7 → 7 | 0.000 | -0.925 |
| Jogador 3 | 3-7 | 3 | 0.000 | 4.000 | 0 → 0 | 1 → 1 | 25% → 25% | 6 → 6 | 6 | 7 → 7 | 0.000 | 0.000 |
| Jogador 3 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 6 → 8 | 4 | 7 → 7 | -0.009 | -0.905 |
| Jogador 3 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 8 → 6 | 8 | 7 → 7 | 0.025 | -0.666 |
| Jogador 3 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 6 → 8 | 4 | 7 → 7 | 0.051 | 0.000 |
| Jogador 3 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 8 → 6 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 3 | 4-5 | 3 | -22.000 | -28.000 | 0 → 0 | 1 → 0 | 25% → 0% | 6 → 0 | 6 | 7 → 8 | -0.285 | -0.905 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 13, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 14 ações e piorou em 13.
- Jogador 3 — estado final: ouro 0, nível 8, vida 9.0, colocação 7.
| Jogador 4 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.113 | 0.000 |
| Jogador 4 | 1-2 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.004 | 0.000 |
| Jogador 4 | 1-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | 0.093 | 0.000 |
| Jogador 4 | 1-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 4 | 3 | 3 → 4 | 0.008 | 0.000 |
| Jogador 4 | 2-1 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 1 | 11% → 14% | 4 → 5 | 4 | 4 → 4 | 0.017 | -0.791 |
| Jogador 4 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 2 | 14% → 14% | 5 → 6 | 5 | 4 → 4 | -0.040 | -0.843 |
| Jogador 4 | 2-3 | 3 | 0.000 | 6.000 | 0 → 0 | 2 → 2 | 14% → 14% | 6 → 9 | 3 | 4 → 4 | 0.000 | -0.807 |
| Jogador 4 | 2-4 | 3 | 6.000 | -6.000 | 0 → 0 | 2 → 2 | 14% → 18% | 9 → 7 | 8 | 4 → 5 | 0.091 | 0.000 |
| Jogador 4 | 2-5 | 3 | 0.000 | 6.000 | 0 → 0 | 2 → 2 | 18% → 18% | 7 → 6 | 7 | 5 → 5 | 0.000 | -0.810 |
| Jogador 4 | 2-6 | 3 | 0.000 | 6.000 | 0 → 0 | 2 → 2 | 18% → 18% | 6 → 9 | 3 | 5 → 5 | 0.004 | 0.821 |
| Jogador 4 | 2-7 | 3 | 6.000 | -6.000 | 0 → 0 | 2 → 2 | 18% → 21% | 9 → 6 | 8 | 5 → 6 | 0.030 | 0.000 |
| Jogador 4 | 3-1 | 3 | 0.000 | 4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 6 → 7 | 6 | 6 → 6 | 0.000 | 0.921 |
| Jogador 4 | 3-2 | 3 | 0.000 | -2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 7 → 11 | 4 | 6 → 6 | 0.000 | 1.028 |
| Jogador 4 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 11 → 8 | 8 | 6 → 6 | 0.000 | -0.892 |
| Jogador 4 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 8 → 5 | 8 | 6 → 7 | 0.005 | 0.000 |
| Jogador 4 | 3-5 | 3 | 4.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 25% | 5 → 9 | 3 | 7 → 7 | -0.000 | 0.921 |
| Jogador 4 | 3-6 | 3 | 0.000 | 6.000 | 0 → 0 | 2 → 2 | 25% → 25% | 9 → 7 | 7 | 7 → 7 | 0.000 | -0.892 |
| Jogador 4 | 3-7 | 3 | 0.000 | 6.000 | 0 → 0 | 2 → 2 | 25% → 25% | 7 → 5 | 7 | 7 → 7 | 0.000 | 0.000 |
| Jogador 4 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 5 → 7 | 4 | 7 → 7 | 0.000 | 0.954 |
| Jogador 4 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 7 → 10 | 4 | 7 → 7 | 0.002 | 0.708 |
| Jogador 4 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 10 → 7 | 8 | 7 → 7 | 0.000 | -0.888 |
| Jogador 4 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 7 → 8 | 4 | 7 → 7 | 0.000 | 0.000 |
| Jogador 4 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 8 → 6 | 8 | 7 → 7 | 0.000 | -0.977 |
| Jogador 4 | 4-6 | 3 | 6.000 | -6.000 | 0 → 0 | 2 → 2 | 25% → 29% | 6 → 8 | 4 | 7 → 8 | 0.038 | 1.035 |
| Jogador 4 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 8 → 5 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 4 | 5-1 | 3 | 0.000 | 2.000 | 0 → 0 | 2 → 2 | 29% → 29% | 5 → 5 | 5 | 8 → 8 | 0.000 | -0.933 |
| Jogador 4 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 5 → 7 | 4 | 8 → 8 | 0.000 | 1.016 |
| Jogador 4 | 5-3 | 4 | -32.000 | -40.000 | 0 → 0 | 2 → 0 | 29% → 0% | 7 → 1 | 8 | 8 → 8 | -0.135 | -0.700 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 16, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 14 ações e piorou em 9.
- Jogador 4 — estado final: ouro 1, nível 8, vida 15.0, colocação 5.
| Jogador 5 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.242 | 0.000 |
| Jogador 5 | 1-2 | 4 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.155 | 0.000 |
| Jogador 5 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | 0.005 | 0.000 |
| Jogador 5 | 1-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 4 | 3 | 3 → 4 | 0.013 | 0.000 |
| Jogador 5 | 2-1 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 4 → 5 | 4 | 4 → 4 | 0.042 | -0.791 |
| Jogador 5 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 5 → 11 | 0 | 4 → 4 | -0.038 | -0.827 |
| Jogador 5 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 11 → 18 | 0 | 4 → 4 | 0.005 | -0.843 |
| Jogador 5 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 18 → 25 | 0 | 4 → 4 | -0.020 | 0.000 |
| Jogador 5 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 25 → 33 | 0 | 4 → 5 | -0.093 | -0.895 |
| Jogador 5 | 2-6 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 33 → 43 | 0 | 5 → 5 | -0.061 | -0.845 |
| Jogador 5 | 2-7 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 2 | 18% → 18% | 43 → 51 | 3 | 5 → 5 | 0.000 | 0.000 |
| Jogador 5 | 3-1 | 3 | 0.000 | 4.000 | 0 → 0 | 2 → 2 | 18% → 18% | 51 → 57 | 6 | 5 → 5 | 0.000 | -0.955 |
| Jogador 5 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 57 → 70 | 0 | 5 → 5 | 0.195 | -0.971 |
| Jogador 5 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 70 → 83 | 0 | 5 → 5 | -0.170 | -0.878 |
| Jogador 5 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 83 → 96 | 0 | 5 → 5 | 0.217 | 0.000 |
| Jogador 5 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 96 → 109 | 0 | 5 → 5 | 0.127 | -0.983 |
| Jogador 5 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 109 → 122 | 0 | 5 → 6 | -0.379 | -0.971 |
| Jogador 5 | 3-7 | 3 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 18% → 21% | 122 → 135 | 0 | 6 → 6 | -0.011 | 0.000 |
| Jogador 5 | 4-1 | 3 | -20.000 | -14.000 | 0 → 0 | 2 → 0 | 21% → 0% | 135 → 135 | 0 | 6 → 6 | 0.212 | -0.961 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 7, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 16 ações e piorou em 17.
- Jogador 5 — estado final: ouro 135, nível 6, vida 10.0, colocação 8.
| Jogador 6 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.013 | 0.000 |
| Jogador 6 | 1-2 | 4 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 2 | 2 | 3 → 3 | 0.035 | 0.000 |
| Jogador 6 | 1-3 | 3 | 8.000 | -4.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 3 | 2 | 3 → 3 | -0.222 | 0.000 |
| Jogador 6 | 1-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 4 | 3 | 3 → 4 | 0.006 | 0.000 |
| Jogador 6 | 2-1 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 11% → 14% | 4 → 6 | 4 | 4 → 4 | 0.026 | 0.793 |
| Jogador 6 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 6 → 8 | 5 | 4 → 4 | -0.020 | 0.896 |
| Jogador 6 | 2-3 | 3 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 8 → 9 | 4 | 4 → 4 | -0.020 | -0.754 |
| Jogador 6 | 2-4 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 14% → 18% | 9 → 6 | 8 | 4 → 5 | 0.020 | 0.000 |
| Jogador 6 | 2-5 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 6 → 6 | 6 | 5 → 5 | 0.000 | -0.791 |
| Jogador 6 | 2-6 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 1 | 18% → 18% | 6 → 6 | 6 | 5 → 5 | 0.000 | -0.810 |
| Jogador 6 | 2-7 | 3 | 4.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 21% | 6 → 6 | 6 | 5 → 6 | -0.069 | 0.000 |
| Jogador 6 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 6 → 8 | 4 | 6 → 6 | -0.001 | -0.878 |
| Jogador 6 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 8 → 7 | 8 | 6 → 6 | 0.000 | -0.846 |
| Jogador 6 | 3-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 7 → 11 | 4 | 6 → 6 | 0.000 | -0.862 |
| Jogador 6 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 11 → 20 | 0 | 6 → 6 | -0.167 | 0.000 |
| Jogador 6 | 3-5 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 25% | 20 → 19 | 8 | 6 → 7 | -0.030 | 1.037 |
| Jogador 6 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 19 → 28 | 0 | 7 → 7 | -0.022 | 0.983 |
| Jogador 6 | 3-7 | 3 | 0.000 | 10.000 | 0 → 0 | 1 → 1 | 25% → 25% | 28 → 26 | 9 | 7 → 7 | -0.020 | 0.000 |
| Jogador 6 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 26 → 26 | 8 | 7 → 7 | 0.000 | 0.978 |
| Jogador 6 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 26 → 20 | 12 | 7 → 7 | 0.000 | -0.646 |
| Jogador 6 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 20 → 19 | 8 | 7 → 7 | 0.000 | -0.967 |
| Jogador 6 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 19 → 18 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 6 | 4-5 | 3 | 10.000 | -10.000 | 0 → 0 | 1 → 1 | 25% → 29% | 18 → 17 | 8 | 7 → 8 | 0.217 | 1.028 |
| Jogador 6 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 17 → 17 | 8 | 8 → 8 | 0.000 | 1.052 |
| Jogador 6 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 17 → 15 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 6 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 15 → 19 | 4 | 8 → 8 | 0.181 | 0.985 |
| Jogador 6 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 19 → 28 | 0 | 8 → 8 | -0.107 | 1.018 |
| Jogador 6 | 5-3 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 28 → 36 | 0 | 8 → 8 | -0.065 | 0.000 |
| Jogador 6 | 5-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 36 → 45 | 0 | 8 → 8 | 0.045 | 0.000 |
| Jogador 6 | 5-5 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 45 → 50 | 4 | 8 → 8 | 0.094 | -0.738 |
| Jogador 6 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 29% → 29% | 50 → 47 | 12 | 8 → 8 | 0.000 | -0.696 |
| Jogador 6 | 5-7 | 4 | 6.000 | -6.000 | 0 → 0 | 1 → 1 | 29% → 32% | 47 → 48 | 8 | 8 → 9 | 0.054 | 0.000 |
| Jogador 6 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 32% → 32% | 48 → 50 | 8 | 9 → 9 | 0.000 | 0.000 |
| Jogador 6 | 6-2 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 32% → 32% | 50 → 47 | 12 | 9 → 9 | 0.000 | 0.000 |
| Jogador 6 | 6-3 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 32% → 32% | 47 → 44 | 12 | 9 → 9 | 0.000 | 0.000 |
| Jogador 6 | 6-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 32% → 32% | 44 → 41 | 12 | 9 → 9 | 0.000 | 0.000 |
| Jogador 6 | 6-5 | 5 | -42.000 | -22.000 | 0 → 0 | 1 → 0 | 32% → 0% | 41 → 25 | 16 | 9 → 10 | 0.012 | -0.580 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 13, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 14 ações e piorou em 22.
- Jogador 6 — estado final: ouro 25, nível 10, vida 4.0, colocação 2.
| Jogador 7 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.222 | 0.000 |
| Jogador 7 | 1-2 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.041 | 0.000 |
| Jogador 7 | 1-3 | 3 | 4.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 4 | 2 | 3 → 3 | -0.014 | 0.000 |
| Jogador 7 | 1-4 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 1 | 11% → 11% | 4 → 5 | 3 | 3 → 4 | 0.005 | 0.000 |
| Jogador 7 | 2-1 | 3 | 4.000 | 4.000 | 0 → 0 | 1 → 1 | 11% → 14% | 5 → 6 | 4 | 4 → 4 | -0.044 | -0.810 |
| Jogador 7 | 2-2 | 3 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 14% → 14% | 6 → 7 | 5 | 4 → 4 | 0.000 | 0.879 |
| Jogador 7 | 2-3 | 3 | 2.000 | 4.000 | 0 → 0 | 1 → 1 | 14% → 18% | 7 → 7 | 7 | 4 → 5 | 0.009 | 0.793 |
| Jogador 7 | 2-4 | 3 | 0.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 7 → 10 | 4 | 5 → 5 | 0.000 | 0.000 |
| Jogador 7 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 10 → 9 | 8 | 5 → 6 | -0.001 | 0.862 |
| Jogador 7 | 2-6 | 3 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 18% → 21% | 9 → 8 | 8 | 6 → 6 | 0.040 | 0.901 |
| Jogador 7 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 8 → 6 | 8 | 6 → 6 | 0.000 | 0.000 |
| Jogador 7 | 3-1 | 3 | 0.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 6 → 9 | 4 | 6 → 6 | 0.000 | -0.878 |
| Jogador 7 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 9 → 7 | 8 | 6 → 7 | 0.004 | 0.905 |
| Jogador 7 | 3-3 | 3 | 6.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 25% | 7 → 7 | 7 | 7 → 7 | 0.013 | 0.933 |
| Jogador 7 | 3-4 | 3 | 0.000 | -6.000 | 0 → 0 | 1 → 1 | 25% → 25% | 7 → 12 | 4 | 7 → 7 | 0.020 | 0.000 |
| Jogador 7 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 12 → 11 | 8 | 7 → 7 | 0.000 | 0.950 |
| Jogador 7 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 11 → 10 | 8 | 7 → 7 | 0.000 | 0.921 |
| Jogador 7 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 10 → 8 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 7 | 4-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 8 → 5 | 8 | 7 → 7 | 0.000 | -0.900 |
| Jogador 7 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 5 → 7 | 4 | 7 → 8 | 0.005 | 0.721 |
| Jogador 7 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 7 → 10 | 4 | 8 → 8 | 0.000 | 0.945 |
| Jogador 7 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 10 → 8 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 7 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 8 → 7 | 8 | 8 → 8 | 0.000 | 0.961 |
| Jogador 7 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 7 → 10 | 4 | 8 → 8 | 0.000 | 0.945 |
| Jogador 7 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 10 → 8 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 7 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 8 → 5 | 8 | 8 → 8 | 0.000 | -0.933 |
| Jogador 7 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 5 → 7 | 4 | 8 → 8 | 0.000 | 1.002 |
| Jogador 7 | 5-3 | 4 | 6.000 | 0.000 | 0 → 0 | 1 → 2 | 25% → 29% | 7 → 7 | 7 | 8 → 8 | -0.004 | 0.755 |
| Jogador 7 | 5-4 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 7 → 9 | 4 | 8 → 9 | 0.000 | 0.000 |
| Jogador 7 | 5-5 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 9 → 8 | 8 | 9 → 9 | 0.000 | 0.780 |
| Jogador 7 | 5-6 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 8 → 7 | 8 | 9 → 9 | 0.000 | 0.759 |
| Jogador 7 | 5-7 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 7 → 9 | 7 | 9 → 9 | 0.000 | 0.000 |
| Jogador 7 | 6-1 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 9 → 9 | 8 | 9 → 9 | 0.000 | 0.777 |
| Jogador 7 | 6-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 9 → 10 | 8 | 9 → 9 | 0.000 | 0.777 |
| Jogador 7 | 6-3 | 4 | 0.000 | 2.000 | 0 → 0 | 2 → 2 | 29% → 29% | 10 → 10 | 9 | 9 → 9 | 0.000 | 0.749 |
| Jogador 7 | 6-4 | 4 | 0.000 | -2.000 | 0 → 0 | 2 → 2 | 29% → 29% | 10 → 11 | 8 | 9 → 10 | 0.000 | 0.000 |
| Jogador 7 | 6-5 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 29% → 29% | 11 → 12 | 8 | 10 → 10 | 0.000 | 0.619 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 13, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 11 ações e piorou em 8.
- Jogador 7 — estado final: ouro 12, nível 10, vida 56.0, colocação 1.
| Jogador 8 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.113 | 0.000 |
| Jogador 8 | 1-2 | 4 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.004 | 0.000 |
| Jogador 8 | 1-3 | 3 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 3 | 2 | 3 → 3 | 0.052 | 0.000 |
| Jogador 8 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 3 → 7 | 0 | 3 → 4 | -0.024 | 0.000 |
| Jogador 8 | 2-1 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 7 → 13 | 0 | 4 → 4 | 0.085 | 0.862 |
| Jogador 8 | 2-2 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 15 | 5 | 4 → 4 | -0.020 | 0.879 |
| Jogador 8 | 2-3 | 3 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 14% → 14% | 15 → 19 | 4 | 4 → 4 | 0.000 | 0.854 |
| Jogador 8 | 2-4 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 14% → 18% | 19 → 18 | 8 | 4 → 5 | 0.030 | 0.000 |
| Jogador 8 | 2-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 18 → 18 | 8 | 5 → 5 | 0.000 | 0.901 |
| Jogador 8 | 2-6 | 3 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 18 → 19 | 8 | 5 → 6 | 0.004 | 0.862 |
| Jogador 8 | 2-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 19 → 19 | 8 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 3-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 19 → 21 | 8 | 6 → 6 | 0.000 | 1.011 |
| Jogador 8 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 21 → 19 | 8 | 6 → 7 | 0.000 | -0.892 |
| Jogador 8 | 3-3 | 3 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 21% → 25% | 19 → 18 | 8 | 7 → 7 | 0.005 | -0.875 |
| Jogador 8 | 3-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 18 → 17 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 8 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 17 → 16 | 8 | 7 → 7 | 0.045 | 0.950 |
| Jogador 8 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 16 → 15 | 8 | 7 → 7 | 0.000 | 0.950 |
| Jogador 8 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 25% → 25% | 15 → 13 | 8 | 7 → 7 | 0.000 | 0.000 |
| Jogador 8 | 4-1 | 3 | 6.000 | -6.000 | 0 → 0 | 0 → 0 | 25% → 29% | 13 → 12 | 8 | 7 → 8 | -0.005 | 1.012 |
| Jogador 8 | 4-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 12 → 5 | 12 | 8 → 8 | 0.000 | -0.679 |
| Jogador 8 | 4-3 | 3 | 0.000 | -2.000 | 0 → 0 | 0 → 0 | 29% → 29% | 5 → 8 | 4 | 8 → 8 | 0.000 | 0.978 |
| Jogador 8 | 4-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 8 → 5 | 8 | 8 → 8 | 0.000 | 0.000 |
| Jogador 8 | 4-5 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 0 | 29% → 29% | 5 → 7 | 5 | 8 → 8 | 0.000 | 0.987 |
| Jogador 8 | 4-6 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 29% → 29% | 7 → 5 | 7 | 8 → 8 | 0.000 | -1.000 |
| Jogador 8 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 5 → 10 | 0 | 8 → 8 | -0.094 | 0.000 |
| Jogador 8 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 10 → 17 | 0 | 8 → 8 | -0.043 | 0.985 |
| Jogador 8 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 17 → 23 | 0 | 8 → 8 | 0.154 | -0.950 |
| Jogador 8 | 5-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 23 → 31 | 0 | 8 → 8 | -0.066 | -0.712 |
| Jogador 8 | 5-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 31 → 35 | 4 | 8 → 8 | 0.090 | 0.000 |
| Jogador 8 | 5-5 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 29% → 29% | 35 → 31 | 12 | 8 → 9 | 0.000 | -0.700 |
| Jogador 8 | 5-6 | 4 | -26.000 | -16.000 | 0 → 0 | 0 → 0 | 29% → 0% | 31 → 23 | 8 | 9 → 9 | -0.114 | -0.712 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 11; mudanças de composição: 0; posicionamento melhorou em 13 ações e piorou em 13.
- Jogador 8 — estado final: ouro 23, nível 9, vida 4.0, colocação 4.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 18 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 5 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 6 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 15 | 8 | 3 | 3 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 11 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **1**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


## Ciclo de vida de compras, unidades e custo de oportunidade

| Jogador | Compras executadas | Compras inconclusivas/falhas | Vendas executadas | Rollbacks explícitos | Transições de unidade | Anomalias |
|---|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 14 | 0 | 0 | 0 | 36 | 0 |
- Jogador 1 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (2, step 3): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BENCH (3, step 7): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (3, step 8): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (4, step 10): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (4, step 11): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (5, step 13): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (5, step 14): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (6, step 17): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (7, step 19): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (7, step 20): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — BUY (8, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (8, step 23): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (9, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (9, step 26): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (10, step 28): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (10, step 29): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (12, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY (12, step 35): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (13, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (14, step 41): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (15, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-32.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (16, step 47): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (18, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (18, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (19, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (19, step 56): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (20, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (20, step 60): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (21, step 63): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (22, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (22, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (24, step 71): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (24, step 72): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (25, step 74): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (25, step 75): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (26, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (26, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (27, step 80): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — BUY_XP (27, step 81): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 2 | 15 | 0 | 0 | 0 | 34 | 0 |
- Jogador 2 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (2, step 5): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (3, step 8): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (4, step 11): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (5, step 13): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (5, step 14): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (6, step 16): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (6, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (7, step 19): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (7, step 20): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (9, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (9, step 26): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (10, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (10, step 29): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (11, step 31): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (11, step 32): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (12, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (12, step 35): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (13, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (14, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (15, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (16, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (16, step 47): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (17, step 50): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (18, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (19, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (19, step 56): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (20, step 60): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (21, step 63): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (22, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (23, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (24, step 71): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (24, step 72): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (25, step 74): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (25, step 75): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (26, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (26, step 78): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (27, step 80): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (27, step 81): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (28, step 83): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (28, step 84): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (28, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (29, step 87): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (29, step 88): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (29, step 89): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (30, step 91): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (30, step 92): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BENCH (30, step 93): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (31, step 95): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (31, step 96): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (31, step 97): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (32, step 99): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (32, step 100): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (32, step 101): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (33, step 104): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (33, step 105): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (34, step 107): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (34, step 108): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (34, step 109): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY_XP (35, step 111): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 2 — BUY (35, step 112): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — BUY (35, step 113): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 3 | 15 | 0 | 0 | 0 | 28 | 0 |
- Jogador 3 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (2, step 3): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (4, step 11): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (5, step 13): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (5, step 14): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (6, step 17): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (7, step 19): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (7, step 20): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (8, step 23): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (9, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (9, step 26): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (10, step 28): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (11, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (11, step 32): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (12, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (12, step 35): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (13, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (15, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (16, step 47): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (17, step 50): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (18, step 53): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (19, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (20, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (21, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (22, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (23, step 68): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — BUY (23, step 69): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 4 | 18 | 0 | 3 | 0 | 27 | 0 |
- Jogador 4 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (2, step 3): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (4, step 11): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (5, step 13): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (5, step 14): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (6, step 17): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (7, step 19): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (7, step 20): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (8, step 23): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (9, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (9, step 26): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (10, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (11, step 32): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (12, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (12, step 35): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (13, step 38): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (14, step 41): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (15, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (16, step 46): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (16, step 47): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (17, step 49): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (17, step 50): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (18, step 53): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (19, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (20, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (21, step 63): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (23, step 68): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (24, step 71): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (25, step 74): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (25, step 75): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (26, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (26, step 78): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (27, step 80): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (28, step 83): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — SELL (28, step 84): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (28, step 85): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 5 | 9 | 0 | 0 | 0 | 54 | 0 |
- Jogador 5 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (2, step 3): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (4, step 11): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (5, step 13): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (5, step 14): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (6, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (6, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (7, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (7, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (8, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (8, step 23): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (9, step 25): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (9, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (10, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (10, step 29): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (11, step 31): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (11, step 32): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY (12, step 34): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — BUY_XP (12, step 35): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (13, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (13, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (14, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (15, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (16, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (16, step 47): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (17, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (18, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (18, step 53): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (19, step 55): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (19, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 6 | 14 | 0 | 0 | 0 | 48 | 0 |
- Jogador 6 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (2, step 4): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (2, step 5): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BENCH (3, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (4, step 11): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (5, step 13): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (5, step 14): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (6, step 17): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (7, step 19): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (7, step 20): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (8, step 23): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (9, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (9, step 26): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (10, step 28): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (10, step 29): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 6 — BUY (11, step 32): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (12, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (12, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (13, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (14, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (15, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (15, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (16, step 47): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-32.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (17, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (17, step 50): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY (18, step 52): ouro gasto realizado=5.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (18, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (19, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (19, step 56): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (20, step 60): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (21, step 63): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (22, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (23, step 68): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (24, step 71): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (24, step 72): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (25, step 74): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (25, step 75): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (26, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (26, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (27, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (27, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (28, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (28, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (28, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (29, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (29, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (30, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (30, step 92): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (30, step 93): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (31, step 95): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (31, step 96): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (31, step 97): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (32, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (32, step 100): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (32, step 101): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (33, step 104): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (33, step 105): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (34, step 107): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (34, step 108): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (34, step 109): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (35, step 111): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (35, step 112): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (35, step 113): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (36, step 115): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (36, step 116): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (36, step 117): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (37, step 119): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (37, step 120): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (37, step 121): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — BUY_XP (37, step 122): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
| Jogador 7 | 15 | 0 | 8 | 0 | 26 | 0 |
- Jogador 7 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (2, step 3): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (3, step 7): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (3, step 8): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (4, step 10): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (4, step 11): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (5, step 13): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (5, step 14): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (6, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (6, step 17): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (7, step 19): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY (7, step 20): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (8, step 23): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (9, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (9, step 26): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (10, step 28): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (10, step 29): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (11, step 32): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (12, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (12, step 35): ouro gasto realizado=0.0, ouro recuperado=2.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (13, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (14, step 41): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (15, step 44): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (16, step 47): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (17, step 50): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (18, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (19, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (19, step 56): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (22, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (23, step 68): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (23, step 69): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (24, step 71): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (25, step 74): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (25, step 75): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (26, step 77): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (26, step 78): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (27, step 80): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (28, step 83): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (28, step 84): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BENCH (28, step 85): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (29, step 87): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (30, step 91): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (30, step 92): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (31, step 95): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (31, step 96): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (32, step 99): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (32, step 100): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (32, step 101): ouro gasto realizado=0.0, ouro recuperado=3.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (33, step 103): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (33, step 104): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (34, step 107): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (34, step 108): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (35, step 111): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (35, step 112): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (35, step 113): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (36, step 115): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (36, step 116): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 7 — SELL (36, step 117): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (37, step 119): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (37, step 120): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY (37, step 121): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — SELL (37, step 122): ouro gasto realizado=0.0, ouro recuperado=4.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 8 | 11 | 0 | 1 | 0 | 39 | 0 |
- Jogador 8 — MOVE_BENCH (1, step 1): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (2, step 3): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (2, step 4): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (2, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (3, step 7): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (3, step 8): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 10): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (5, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (5, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (6, step 16): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (6, step 17): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (7, step 19): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (7, step 20): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (8, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (8, step 23): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (9, step 25): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (9, step 26): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (10, step 28): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (10, step 29): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (11, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (11, step 32): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (12, step 34): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (12, step 35): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (13, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (13, step 38): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (14, step 40): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (14, step 41): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (15, step 43): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (15, step 44): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (16, step 46): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (16, step 47): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (17, step 49): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (17, step 50): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (18, step 52): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (18, step 53): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (19, step 55): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (19, step 56): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-52.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 58): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 59): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (20, step 60): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (21, step 62): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — SELL (21, step 63): ouro gasto realizado=0.0, ouro recuperado=1.0, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (22, step 65): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (22, step 66): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (23, step 68): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (23, step 69): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (24, step 71): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY (24, step 72): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (25, step 74): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (25, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (26, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (26, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (27, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (27, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (28, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (28, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (29, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (29, step 88): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (29, step 89): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (30, step 91): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (30, step 92): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (30, step 93): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-64.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (31, step 95): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (31, step 96): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BENCH (31, step 97): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.

Custos realizados vêm de deltas observados. Custo potencial só deve ser estimado quando alternativas e premissas estiverem registradas; ausência de evidência permanece indisponível, não zero.
Identidade UUID é a referência forte. Fallback por campeão/estrela/local/slot é explicitamente fraco e não prova continuidade entre movimentos ou compactação.
Falha e rollback só são separados quando há evento explícito de rollback; sem isso o status permanece agrupado ou inconclusivo.


## Loops, indecisão e comportamento estratégico

| Jogador | Ações analisadas | Alertas | Sem mudança | Estado recorrente | Buy/sell/rebuy | Reroll sem progresso | XP/reroll | Pivots sem ganho | Pivot sem evidência nova | Troca de unidade | Plano inviável persistente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 1 · round 1** — ações: MOVE=1.
- **Jogador 1 · round 10** — ações: BUY=1, BUY_XP=1.
- **Jogador 1 · round 11** — ações: BUY_XP=1, MOVE=1.
- **Jogador 1 · round 12** — ações: BUY=1, BUY_XP=1.
- **Jogador 1 · round 13** — ações: MOVE=2.
- **Jogador 1 · round 14** — ações: BUY_XP=2.
- **Jogador 1 · round 15** — ações: BUY_XP=2.
- **Jogador 1 · round 16** — ações: BUY_XP=2.
- **Jogador 1 · round 17** — ações: BUY_XP=1, MOVE=1.
- **Jogador 1 · round 18** — ações: MOVE=2.
- **Jogador 1 · round 19** — ações: BUY_XP=2.
- **Jogador 1 · round 2** — ações: BUY=2, MOVE=1.
- **Jogador 1 · round 20** — ações: BUY_XP=2, MOVE=1.
- **Jogador 1 · round 21** — ações: BUY_XP=2.
- **Jogador 1 · round 22** — ações: MOVE=2.
- **Jogador 1 · round 23** — ações: BUY_XP=1, MOVE=1.
- **Jogador 1 · round 24** — ações: BUY_XP=2.
- **Jogador 1 · round 25** — ações: BUY_XP=2.
- **Jogador 1 · round 26** — ações: MOVE=2.
- **Jogador 1 · round 27** — ações: BUY_XP=2.
- **Jogador 1 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 1 · round 4** — ações: BUY=2.
- **Jogador 1 · round 5** — ações: BUY=2.
- **Jogador 1 · round 6** — ações: BUY=2.
- **Jogador 1 · round 7** — ações: BUY_XP=2.
- **Jogador 1 · round 8** — ações: BUY=2.
- **Jogador 1 · round 9** — ações: BUY=1, BUY_XP=1.
| Jogador 2 | 78 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 2 · round 1** — ações: MOVE=1.
- **Jogador 2 · round 10** — ações: BUY=1, BUY_XP=1.
- **Jogador 2 · round 11** — ações: BUY=1, BUY_XP=1.
- **Jogador 2 · round 12** — ações: BUY_XP=2.
- **Jogador 2 · round 13** — ações: BUY_XP=2.
- **Jogador 2 · round 14** — ações: MOVE=2.
- **Jogador 2 · round 15** — ações: MOVE=2.
- **Jogador 2 · round 16** — ações: BUY_XP=1, MOVE=1.
- **Jogador 2 · round 17** — ações: BUY_XP=2.
- **Jogador 2 · round 18** — ações: BUY_XP=2.
- **Jogador 2 · round 19** — ações: BUY_XP=2.
- **Jogador 2 · round 2** — ações: BUY=1, MOVE=2.
- **Jogador 2 · round 20** — ações: BUY_XP=3.
- **Jogador 2 · round 21** — ações: BUY_XP=2.
- **Jogador 2 · round 22** — ações: BUY_XP=2.
- **Jogador 2 · round 23** — ações: BUY_XP=1, MOVE=1.
- **Jogador 2 · round 24** — ações: BUY_XP=2.
- **Jogador 2 · round 25** — ações: BUY_XP=2.
- **Jogador 2 · round 26** — ações: BUY_XP=2.
- **Jogador 2 · round 27** — ações: BUY_XP=2.
- **Jogador 2 · round 28** — ações: BUY_XP=3.
- **Jogador 2 · round 29** — ações: BUY_XP=3.
- **Jogador 2 · round 3** — ações: BUY=2.
- **Jogador 2 · round 30** — ações: BUY_XP=2, MOVE=1.
- **Jogador 2 · round 31** — ações: BUY_XP=3.
- **Jogador 2 · round 32** — ações: BUY_XP=3.
- **Jogador 2 · round 33** — ações: BUY_XP=2.
- **Jogador 2 · round 34** — ações: BUY_XP=3.
- **Jogador 2 · round 35** — ações: BUY=2, BUY_XP=1.
- **Jogador 2 · round 4** — ações: BUY=2.
- **Jogador 2 · round 5** — ações: BUY=2.
- **Jogador 2 · round 6** — ações: BUY=1, MOVE=1.
- **Jogador 2 · round 7** — ações: BUY=2.
- **Jogador 2 · round 8** — ações: BUY_XP=1, MOVE=1.
- **Jogador 2 · round 9** — ações: BUY=1, MOVE=1.
| Jogador 3 | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 3 · round 1** — ações: MOVE=1.
- **Jogador 3 · round 10** — ações: BUY_XP=1, MOVE=1.
- **Jogador 3 · round 11** — ações: MOVE=2.
- **Jogador 3 · round 12** — ações: BUY_XP=2.
- **Jogador 3 · round 13** — ações: BUY_XP=2.
- **Jogador 3 · round 14** — ações: BUY_XP=1, MOVE=1.
- **Jogador 3 · round 15** — ações: BUY_XP=2.
- **Jogador 3 · round 16** — ações: BUY_XP=2.
- **Jogador 3 · round 17** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 18** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 19** — ações: BUY_XP=1, MOVE=1.
- **Jogador 3 · round 2** — ações: BUY=2, MOVE=1.
- **Jogador 3 · round 20** — ações: BUY_XP=2, MOVE=1.
- **Jogador 3 · round 21** — ações: BUY_XP=1, MOVE=1.
- **Jogador 3 · round 22** — ações: BUY_XP=2.
- **Jogador 3 · round 23** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 4** — ações: BUY=2.
- **Jogador 3 · round 5** — ações: BUY=2.
- **Jogador 3 · round 6** — ações: BUY=2.
- **Jogador 3 · round 7** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 8** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 9** — ações: BUY=1, BUY_XP=1.
| Jogador 4 | 53 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 4 · round 1** — ações: MOVE=1.
- **Jogador 4 · round 10** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 11** — ações: BUY_XP=2.
- **Jogador 4 · round 12** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 13** — ações: BUY_XP=1, SELL=1.
- **Jogador 4 · round 14** — ações: BUY_XP=2.
- **Jogador 4 · round 15** — ações: BUY_XP=2.
- **Jogador 4 · round 16** — ações: BUY=1, SELL=1.
- **Jogador 4 · round 17** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 18** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 19** — ações: BUY_XP=1.
- **Jogador 4 · round 2** — ações: BUY=2, MOVE=1.
- **Jogador 4 · round 20** — ações: BUY_XP=1, MOVE=1.
- **Jogador 4 · round 21** — ações: BUY_XP=2.
- **Jogador 4 · round 22** — ações: BUY_XP=1.
- **Jogador 4 · round 23** — ações: BUY_XP=2.
- **Jogador 4 · round 24** — ações: BUY_XP=1.
- **Jogador 4 · round 25** — ações: BUY_XP=2.
- **Jogador 4 · round 26** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 27** — ações: BUY_XP=1.
- **Jogador 4 · round 28** — ações: BUY_XP=2, SELL=1.
- **Jogador 4 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 4** — ações: BUY=2.
- **Jogador 4 · round 5** — ações: BUY=2.
- **Jogador 4 · round 6** — ações: BUY=2.
- **Jogador 4 · round 7** — ações: BUY=2.
- **Jogador 4 · round 8** — ações: BUY_XP=2.
- **Jogador 4 · round 9** — ações: BUY=1, BUY_XP=1.
| Jogador 5 | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 5 · round 1** — ações: MOVE=1.
- **Jogador 5 · round 10** — ações: MOVE=2.
- **Jogador 5 · round 11** — ações: BUY=2.
- **Jogador 5 · round 12** — ações: BUY=1, BUY_XP=1.
- **Jogador 5 · round 13** — ações: MOVE=2.
- **Jogador 5 · round 14** — ações: MOVE=2.
- **Jogador 5 · round 15** — ações: MOVE=2.
- **Jogador 5 · round 16** — ações: MOVE=2.
- **Jogador 5 · round 17** — ações: MOVE=2.
- **Jogador 5 · round 18** — ações: MOVE=2.
- **Jogador 5 · round 19** — ações: MOVE=2.
- **Jogador 5 · round 2** — ações: BUY=1, MOVE=2.
- **Jogador 5 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 5 · round 4** — ações: BUY=2.
- **Jogador 5 · round 5** — ações: BUY=2.
- **Jogador 5 · round 6** — ações: MOVE=2.
- **Jogador 5 · round 7** — ações: MOVE=2.
- **Jogador 5 · round 8** — ações: MOVE=2.
- **Jogador 5 · round 9** — ações: MOVE=2.
| Jogador 6 | 85 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 6 · round 1** — ações: MOVE=1.
- **Jogador 6 · round 10** — ações: BUY=1, BUY_XP=1.
- **Jogador 6 · round 11** — ações: BUY=1, BUY_XP=1.
- **Jogador 6 · round 12** — ações: BUY_XP=1, MOVE=1.
- **Jogador 6 · round 13** — ações: BUY_XP=2.
- **Jogador 6 · round 14** — ações: BUY_XP=1, MOVE=1.
- **Jogador 6 · round 15** — ações: MOVE=2.
- **Jogador 6 · round 16** — ações: BUY_XP=2.
- **Jogador 6 · round 17** — ações: MOVE=2.
- **Jogador 6 · round 18** — ações: BUY=1, BUY_XP=1.
- **Jogador 6 · round 19** — ações: BUY_XP=2.
- **Jogador 6 · round 2** — ações: BUY=1, MOVE=2.
- **Jogador 6 · round 20** — ações: BUY_XP=3.
- **Jogador 6 · round 21** — ações: BUY_XP=2.
- **Jogador 6 · round 22** — ações: BUY_XP=2.
- **Jogador 6 · round 23** — ações: BUY_XP=2.
- **Jogador 6 · round 24** — ações: BUY_XP=2.
- **Jogador 6 · round 25** — ações: BUY_XP=2.
- **Jogador 6 · round 26** — ações: BUY_XP=1, MOVE=1.
- **Jogador 6 · round 27** — ações: MOVE=2.
- **Jogador 6 · round 28** — ações: MOVE=3.
- **Jogador 6 · round 29** — ações: HOLD=1, MOVE=2.
- **Jogador 6 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 6 · round 30** — ações: BUY_XP=1, MOVE=2.
- **Jogador 6 · round 31** — ações: BUY_XP=3.
- **Jogador 6 · round 32** — ações: BUY_XP=2, MOVE=1.
- **Jogador 6 · round 33** — ações: BUY_XP=2.
- **Jogador 6 · round 34** — ações: BUY_XP=3.
- **Jogador 6 · round 35** — ações: BUY_XP=3.
- **Jogador 6 · round 36** — ações: BUY_XP=3.
- **Jogador 6 · round 37** — ações: BUY_XP=4.
- **Jogador 6 · round 4** — ações: BUY=2.
- **Jogador 6 · round 5** — ações: BUY=2.
- **Jogador 6 · round 6** — ações: BUY=2.
- **Jogador 6 · round 7** — ações: BUY=2.
- **Jogador 6 · round 8** — ações: BUY_XP=2.
- **Jogador 6 · round 9** — ações: BUY=1, BUY_XP=1.
| Jogador 7 | 78 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 7 · round 1** — ações: MOVE=1.
- **Jogador 7 · round 10** — ações: BUY_XP=2.
- **Jogador 7 · round 11** — ações: BUY_XP=2.
- **Jogador 7 · round 12** — ações: BUY_XP=1, SELL=1.
- **Jogador 7 · round 13** — ações: BUY_XP=2.
- **Jogador 7 · round 14** — ações: BUY=1, BUY_XP=1.
- **Jogador 7 · round 15** — ações: BUY_XP=1, SELL=1.
- **Jogador 7 · round 16** — ações: BUY_XP=2.
- **Jogador 7 · round 17** — ações: BUY_XP=2.
- **Jogador 7 · round 18** — ações: BUY_XP=2.
- **Jogador 7 · round 19** — ações: BUY_XP=2.
- **Jogador 7 · round 2** — ações: BUY=2, MOVE=1.
- **Jogador 7 · round 20** — ações: BUY_XP=1.
- **Jogador 7 · round 21** — ações: BUY_XP=1.
- **Jogador 7 · round 22** — ações: BUY_XP=2.
- **Jogador 7 · round 23** — ações: BUY_XP=2.
- **Jogador 7 · round 24** — ações: BUY_XP=1.
- **Jogador 7 · round 25** — ações: BUY_XP=2.
- **Jogador 7 · round 26** — ações: BUY_XP=2.
- **Jogador 7 · round 27** — ações: BUY_XP=1.
- **Jogador 7 · round 28** — ações: BUY=1, BUY_XP=1, MOVE=1.
- **Jogador 7 · round 29** — ações: BUY_XP=1.
- **Jogador 7 · round 3** — ações: BUY=1, SELL=1.
- **Jogador 7 · round 30** — ações: BUY_XP=2, HOLD=1.
- **Jogador 7 · round 31** — ações: BUY_XP=2, HOLD=1.
- **Jogador 7 · round 32** — ações: BUY=1, BUY_XP=1, SELL=1.
- **Jogador 7 · round 33** — ações: BUY_XP=2.
- **Jogador 7 · round 34** — ações: BUY_XP=2, HOLD=1.
- **Jogador 7 · round 35** — ações: BUY=1, BUY_XP=2.
- **Jogador 7 · round 36** — ações: BUY_XP=2, SELL=1.
- **Jogador 7 · round 37** — ações: BUY=2, SELL=2.
- **Jogador 7 · round 4** — ações: BUY=2.
- **Jogador 7 · round 5** — ações: BUY=2.
- **Jogador 7 · round 6** — ações: BUY=1, BUY_XP=1.
- **Jogador 7 · round 7** — ações: BUY=1, BUY_XP=1.
- **Jogador 7 · round 8** — ações: BUY_XP=1, SELL=1.
- **Jogador 7 · round 9** — ações: BUY_XP=2.
- **Jogador 7 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 4 BUY, step 8 SELL, step 17 BUY. DA_18_Kobuko: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
- **Jogador 7 · BUY_SELL_REBUY (HIGH)** — hypothesis; confiança=medium; janela=step 11 BUY, step 23 SELL, step 113 BUY. DA_18_Camille: compra, venda e recompra na mesma janela; verificar mudança de plano, upgrade, financiamento e evidência nova. Custo realizado observado=indisponível.
| Jogador 8 | 67 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 8 · round 1** — ações: MOVE=1.
- **Jogador 8 · round 10** — ações: BUY_XP=2.
- **Jogador 8 · round 11** — ações: BUY_XP=2.
- **Jogador 8 · round 12** — ações: BUY_XP=2.
- **Jogador 8 · round 13** — ações: BUY_XP=2.
- **Jogador 8 · round 14** — ações: BUY_XP=2.
- **Jogador 8 · round 15** — ações: BUY_XP=2.
- **Jogador 8 · round 16** — ações: BUY_XP=2.
- **Jogador 8 · round 17** — ações: BUY_XP=2.
- **Jogador 8 · round 18** — ações: BUY_XP=2.
- **Jogador 8 · round 19** — ações: BUY_XP=2.
- **Jogador 8 · round 2** — ações: BUY=2, MOVE=1.
- **Jogador 8 · round 20** — ações: BUY_XP=3.
- **Jogador 8 · round 21** — ações: BUY_XP=1, SELL=1.
- **Jogador 8 · round 22** — ações: BUY_XP=2.
- **Jogador 8 · round 23** — ações: BUY=2.
- **Jogador 8 · round 24** — ações: BUY=1, BUY_XP=1.
- **Jogador 8 · round 25** — ações: MOVE=2.
- **Jogador 8 · round 26** — ações: MOVE=2.
- **Jogador 8 · round 27** — ações: MOVE=2.
- **Jogador 8 · round 28** — ações: HOLD=1, MOVE=2.
- **Jogador 8 · round 29** — ações: BUY_XP=1, MOVE=2.
- **Jogador 8 · round 3** — ações: BUY=2.
- **Jogador 8 · round 30** — ações: BUY_XP=3.
- **Jogador 8 · round 31** — ações: BUY_XP=2, MOVE=1.
- **Jogador 8 · round 4** — ações: MOVE=2.
- **Jogador 8 · round 5** — ações: MOVE=2.
- **Jogador 8 · round 6** — ações: BUY=2.
- **Jogador 8 · round 7** — ações: BUY=2.
- **Jogador 8 · round 8** — ações: BUY_XP=2.
- **Jogador 8 · round 9** — ações: BUY_XP=2.

Alertas de ciclo e pivot são hipóteses, não vereditos: a ausência de ganho mensurável não prova que a ação foi ruim. Cada evidência preserva referências para decisão, Evaluator, Planner/Controller, máscara e recompensas quando esses dados existem.
Máscaras, recomendações e rewards são contexto de auditoria; esta análise não altera ações, política ou recompensa PPO. Campos ausentes permanecem indisponíveis.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| LOW | Jogador 1 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-7 | 522 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 3-1 | 569 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 3-6 | 802 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 3-7 | 850 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-1 | 896 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-2 | 954 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-3 | 1000 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-4 | 1048 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-5 | 1095 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-6 | 1141 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 4-7 | 1187 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-1 | 1235 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 1 | 5-2 | 1282 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 5-2 | 1283 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-1 | 34 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-2 | 94 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 1-3 | 142 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 1-4 | 190 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-1 | 239 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-2 | 288 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-3 | 337 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-4 | 384 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-4 | 385 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-5 | 433 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-5 | 434 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-6 | 481 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-6 | 482 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 2-7 | 530 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-7 | 531 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-1 | 577 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-1 | 578 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-2 | 624 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-2 | 625 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-3 | 673 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-3 | 674 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-4 | 722 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-5 | 769 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-5 | 770 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-6 | 816 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-6 | 817 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 3-7 | 863 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-7 | 864 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-1 | 910 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-1 | 911 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-2 | 968 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-2 | 969 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-3 | 1015 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-3 | 1016 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-4 | 1062 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-4 | 1063 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-5 | 1110 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-6 | 1156 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 4-7 | 1202 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-1 | 1248 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-2 | 1294 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-3 | 1351 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-4 | 1408 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-5 | 1466 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-6 | 1523 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 5-7 | 1580 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-1 | 1639 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-2 | 1696 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 2 | 6-3 | 1756 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 6-3 | 1757 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 2-6 | 476 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 4-5 | 1096 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 4-5 | 1097 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 2-7 | 524 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-1 | 573 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-2 | 621 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-3 | 667 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-4 | 713 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-5 | 762 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-6 | 810 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-7 | 858 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-1 | 906 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-2 | 966 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-3 | 1012 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-4 | 1060 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-5 | 1106 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-6 | 1154 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-7 | 1201 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-1 | 1249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-2 | 1298 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-3 | 1358 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 5-3 | 1359 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 1-2 | 94 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 1-3 | 142 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 1-3 | 143 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 1-4 | 191 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 1-4 | 192 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-1 | 240 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-1 | 241 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-2 | 289 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-2 | 290 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-3 | 338 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-3 | 339 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-4 | 387 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-4 | 388 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-5 | 436 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-5 | 437 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-6 | 485 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-6 | 486 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 2-7 | 535 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 2-7 | 536 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-1 | 584 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-1 | 585 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-2 | 633 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-2 | 634 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-3 | 682 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-3 | 683 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-4 | 731 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-4 | 732 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-5 | 780 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-5 | 781 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-6 | 829 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-6 | 830 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 3-7 | 878 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 5 | 3-7 | 879 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 4-1 | 928 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-1 | 929 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-4 | 710 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-5 | 756 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-6 | 804 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 851 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 897 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-2 | 954 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-3 | 1000 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-4 | 1046 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-5 | 1092 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-5 | 1093 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-6 | 1139 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-6 | 1140 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 4-7 | 1186 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-7 | 1187 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-1 | 1234 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-2 | 1282 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-2 | 1283 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-3 | 1343 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-3 | 1344 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-4 | 1403 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-4 | 1404 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 5-5 | 1463 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-6 | 1520 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-7 | 1578 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-7 | 1579 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-1 | 1638 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 6-1 | 1639 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-2 | 1696 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 6-2 | 1697 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-3 | 1754 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 6-3 | 1755 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-4 | 1812 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 6-4 | 1813 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 6 | 6-5 | 1882 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 6-5 | 1883 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| MEDIUM | Jogador 7 | 1-3 | 8 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Kobuko) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 5-7 | 101 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_CrimsonRaptor18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 6-4 | 117 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Camille) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 6-5 | 120 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Morgana) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| MEDIUM | Jogador 7 | 6-5 | 122 | PURCHASE_REVERSED | Compra de baixo valor estratégico (DA_18_Lillia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada. |
| LOW | Jogador 7 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-3 | 141 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 1-4 | 190 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-1 | 238 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-2 | 286 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-3 | 333 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-4 | 380 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-5 | 426 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-6 | 472 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 2-7 | 518 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-1 | 565 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-2 | 611 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-3 | 658 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-4 | 706 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-5 | 752 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-6 | 798 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 3-7 | 844 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-1 | 890 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-2 | 951 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-3 | 999 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-4 | 1045 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-5 | 1091 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-6 | 1139 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 4-7 | 1186 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-1 | 1233 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-2 | 1282 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 4 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-3 | 1343 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-4 | 1406 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-5 | 1466 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-6 | 1526 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 5-7 | 1588 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-1 | 1650 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-2 | 1710 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-3 | 1772 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-4 | 1834 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 7 | 6-5 | 1911 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 5 tank(s) posicionados atrás. |
| LOW | Jogador 8 | 1-1 | 33 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-2 | 93 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-3 | 141 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-4 | 189 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-7 | 1180 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 5-1 | 1228 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 5-3 | 1335 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 8 | 5-6 | 1510 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-6 | 1511 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- Alertas de posicionamento dependem de role/row nos dados; em tabuleiro achatado assume-se grade 4x7 com rows 0-1 na frontline, convenção a validar no Viewer.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
