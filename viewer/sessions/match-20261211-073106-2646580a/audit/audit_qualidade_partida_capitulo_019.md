<!-- source: audit_report_geral.md; part: 1/1 -->
# Auditoria da partida TFT

- Arquivos lidos: **9**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **3392**
- Achados: **310**
- CRITICAL: 0 | HIGH: 0 | MEDIUM: 0 | LOW: 310

### Reconciliação dos avisos de posicionamento

- Avisos nos logs completos: **436**
- Avisos dentro do trecho de ações ativas auditado: **310**
- Avisos fora do limite de ações ativas: **126**

Os achados TEXT_POSITION_WARNING consideram o trecho ativo delimitado pelas ações registradas no SQLite. Avisos posteriores continuam contabilizados como evidência textual, mas não são tratados como decisões da política.

## Metadados da sessão

- Match ID: 2646580a-16c8-4a54-ad39-10136c73dcfc
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: e19bfd97ae201bfde95281a30bfe18fc5fd9d4a201dfea94a364984c2de8fc2e
- Policy: TFTPolicy | Action dims: [9, 5, 9, 28, 28, 28]
- Observation carrier: ['agent', 1] (dimensão 1; papel: neutral_scalar_carrier)
- Carrier no Engine: [8, 1] | Carrier esperado pelo checkpoint: 1 (validação: matched)
- Semantic state: tft.ppo.semantic-native-state.v8 v8 | numeric ['agent', 7958] | champion_ids ['agent', 42] | trait_ids ['agent', 42, 10]
- Semantic item blocks: {'components': ['agent', 10], 'inventory': ['agent', 9, 17], 'recipes': ['agent', 100, 17], 'inventory_target_fit': ['agent', 9, 37], 'recipe_target_fit': ['agent', 100, 37], 'anvil_state': ['agent', 3], 'anvil_options': ['agent', 9, 11]}
- Entrada do semantic encoder: 3556 | Dimensões verificadas: True | Origem da validação: checkpoint_training_run_manifest
- Sidecars estruturados descobertos: 0

- Decisões analisadas enquanto os jogadores estavam vivos: **2694**
- Entradas posteriores à eliminação ignoradas: **698**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 416 | 7 | 2 | 0 | 12 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 251 | 6 | 0 | 0 | 0 | 0 | 0 | sim | 0 |
| Jogador 7 | 251 | 7 | 4 | 0 | 0 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings ativos/total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 49 | 0 | 0 | 0 | 0 | 0 | 46 | 0.0006 | 0 | 31/51 |
- Jogador 1 — ações por estratégia: None::ITEM: 3, None::MOVE_BOARD: 46
- Jogador 1 — recompensas por ação: ITEM: média 0.0000 (n=3), MOVE_BOARD: média 0.0006 (n=46)
| Jogador 2 | 37 | 0 | 0 | 0 | 0 | 0 | 37 | 0.0011 | 0 | 36/68 |
- Jogador 2 — ações por estratégia: None::MOVE_BOARD: 37
- Jogador 2 — recompensas por ação: MOVE_BOARD: média 0.0011 (n=37)
| Jogador 3 | 72 | 12 | 0 | 2 | 0 | 6 | 48 | 0.0019 | 0 | 40/40 |
- Jogador 3 — ações por estratégia: None::BUY: 12, None::BUY_XP: 2, None::ITEM: 4, None::MOVE_BENCH: 45, None::MOVE_BOARD: 3, None::PASS: 6
- Jogador 3 — recompensas por ação: BUY: média -0.0017 (n=12), BUY_XP: média 0.0000 (n=2), ITEM: média 0.0025 (n=4), MOVE_BENCH: média 0.0031 (n=45), MOVE_BOARD: média 0.0033 (n=3), PASS: média 0.0000 (n=6)
| Jogador 4 | 51 | 12 | 0 | 2 | 0 | 22 | 12 | 0.0002 | 0 | 65/65 |
- Jogador 4 — ações por estratégia: None::BUY: 12, None::BUY_XP: 2, None::ITEM: 3, None::MOVE_BENCH: 5, None::MOVE_BOARD: 7, None::PASS: 22
- Jogador 4 — recompensas por ação: BUY: média 0.0000 (n=12), BUY_XP: média 0.0000 (n=2), ITEM: média 0.0000 (n=3), MOVE_BENCH: média 0.0000 (n=5), MOVE_BOARD: média 0.0014 (n=7), PASS: média 0.0000 (n=22)
| Jogador 5 | 41 | 0 | 0 | 0 | 0 | 0 | 41 | -0.0010 | 0 | 27/55 |
- Jogador 5 — ações por estratégia: None::MOVE_BOARD: 41
- Jogador 5 — recompensas por ação: MOVE_BOARD: média -0.0010 (n=41)
| Jogador 6 | 45 | 0 | 0 | 0 | 0 | 0 | 45 | 0.0004 | 0 | 40/64 |
- Jogador 6 — ações por estratégia: None::MOVE_BOARD: 45
- Jogador 6 — recompensas por ação: MOVE_BOARD: média 0.0004 (n=45)
| Jogador 7 | 51 | 0 | 0 | 4 | 0 | 0 | 44 | 0.0006 | 0 | 32/50 |
- Jogador 7 — ações por estratégia: None::BUY_XP: 4, None::ITEM: 3, None::MOVE_BOARD: 44
- Jogador 7 — recompensas por ação: BUY_XP: média 0.0000 (n=4), ITEM: média 0.0000 (n=3), MOVE_BOARD: média 0.0007 (n=44)
| Jogador 8 | 69 | 0 | 0 | 4 | 0 | 0 | 62 | -0.0001 | 0 | 39/43 |
- Jogador 8 — ações por estratégia: None::BUY_XP: 4, None::ITEM: 3, None::MOVE_BOARD: 62
- Jogador 8 — recompensas por ação: BUY_XP: média 0.0000 (n=4), ITEM: média 0.0000 (n=3), MOVE_BOARD: média -0.0002 (n=62)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | 1-1 | 07:31:43 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 1 | 1-1 | 07:31:46 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 1 | 1-2 | 07:31:54 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 07:31:58 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-3 | 07:32:07 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 07:32:11 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 07:32:20 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 07:32:30 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 07:32:34 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | -0.0200 |  |
| Jogador 1 | 2-2 | 07:32:41 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0200 |  |
| Jogador 1 | 2-2 | 07:32:45 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 07:32:53 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 07:32:57 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 33 | 2 | — | — | -0.0200 |  |
| Jogador 1 | 2-4 | 07:33:07 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 07:33:16 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 07:33:25 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 2-7 | 07:33:35 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Ornn (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 07:33:44 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_TearOfTheGoddess -> Ornn (i:2.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 07:33:49 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_NeedlesslyLargeRod -> Ornn (i:2.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 07:33:58 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 95 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 3-3 | 07:34:09 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 106 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 3-4 | 07:34:17 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 116 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 3-4 | 07:34:22 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 116 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 3-5 | 07:34:31 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 07:34:35 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 07:34:44 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 137 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 07:34:48 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 137 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 3-7 | 07:34:56 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 147 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 4-1 | 07:35:04 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 159 | 5 | — | — | -0.0300 |  |
| Jogador 1 | 4-1 | 07:35:08 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 159 | 5 | — | — | 0.0300 |  |
| Jogador 1 | 4-2 | 07:35:16 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 169 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-2 | 07:35:20 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 169 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 4-3 | 07:35:29 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 180 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 4-4 | 07:35:36 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 191 | 5 | — | — | 0.0300 |  |
| Jogador 1 | 4-4 | 07:35:40 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 191 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 4-5 | 07:35:49 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 202 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 07:35:52 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 202 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-6 | 07:35:59 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 214 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 4-6 | 07:36:03 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 214 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 4-7 | 07:36:11 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 225 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 4-7 | 07:36:15 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 225 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 07:36:22 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 07:36:25 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 235 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 07:36:33 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 246 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 5-2 | 07:36:36 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 246 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 5-3 | 07:36:42 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 257 | 5 | — | — | 0.0300 |  |
| Jogador 1 | 5-3 | 07:36:45 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 257 | 5 | — | — | -0.0300 |  |
| Jogador 1 | 5-4 | 07:36:53 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 268 | 5 | — | — | 0.0300 |  |
| Jogador 1 | 5-4 | 07:36:56 | MOVE Board -> Board: Ornn (i:2.0) <-> Vazio | None | — | 268 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 1-1 | 07:31:43 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 2 | 1-1 | 07:31:46 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 2 | 1-2 | 07:31:54 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 1-2 | 07:31:58 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 07:32:07 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 1-3 | 07:32:11 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 07:32:20 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 2-1 | 07:32:30 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 07:32:34 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 07:32:41 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 07:32:45 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 07:32:53 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0100 |  |
| Jogador 2 | 2-3 | 07:32:57 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 07:33:07 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0100 |  |
| Jogador 2 | 2-5 | 07:33:16 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 07:33:25 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | -0.0200 |  |
| Jogador 2 | 2-7 | 07:33:35 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 75 | 5 | — | — | 0.0300 |  |
| Jogador 2 | 3-1 | 07:33:44 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 88 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-1 | 07:33:49 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 88 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 07:33:58 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 101 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-3 | 07:34:09 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 114 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-4 | 07:34:17 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 07:34:22 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 127 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-5 | 07:34:31 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 3-5 | 07:34:35 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 07:34:44 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 153 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-6 | 07:34:48 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 153 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 3-7 | 07:34:56 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 166 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-1 | 07:35:04 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 179 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 07:35:08 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 179 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-2 | 07:35:16 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 192 | 5 | — | — | -0.0300 |  |
| Jogador 2 | 4-2 | 07:35:20 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 192 | 5 | — | — | 0.0200 |  |
| Jogador 2 | 4-3 | 07:35:29 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 205 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-4 | 07:35:36 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-4 | 07:35:40 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 07:35:49 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 231 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-5 | 07:35:52 | MOVE Board -> Board: Veigar (i:2.0) <-> Vazio | None | — | 231 | 5 | — | — | 0.0200 |  |
| Jogador 3 | 1-1 | 07:31:43 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 3 | 1-1 | 07:31:46 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 3 | 1-2 | 07:31:54 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 07:31:58 | MOVE Bench -> Board: Lobo Trevoguari (i:4.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 07:32:07 | BUY XP | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 07:32:11 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 07:32:20 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 07:32:30 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Cascalho (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 07:32:34 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Lobo Trevoguari (i:4.0) | None | — | 10 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 2-2 | 07:32:41 | BUY XP | None | — | 14 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 07:32:45 | MOVE Board -> Board: Lobo Trevoguari (i:4.0) <-> Vazio | None | — | 14 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 2-3 | 07:32:53 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 19 | 1 | — | — | -0.0100 |  |
| Jogador 3 | 2-3 | 07:32:57 | MOVE Bench -> Board: Rengar (i:6.0) <-> Vazio | None | — | 19 | 1 | — | — | -0.0100 |  |
| Jogador 3 | 2-4 | 07:33:07 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 07:33:16 | COMPROU: Aronguejo (Custo 2 \| i:4.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 07:33:25 | COMPROU: Diana (Custo 3 \| i:6.0) | None | — | 38 | 3 | — | — | -0.0100 |  |
| Jogador 3 | 2-7 | 07:33:35 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 07:33:44 | PASSOU TURNO | None | — | 54 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 07:33:58 | COMPROU: Sivir (Custo 4 \| i:8.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 07:34:09 | PASSOU TURNO | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 07:34:17 | COMPROU: Nidalee (Custo 4 \| i:8.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 07:34:22 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Vazio | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 07:34:31 | COMPROU: Kog'Maw (Custo 3 \| i:6.0) | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 07:34:35 | PASSOU TURNO | None | — | 89 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 07:34:44 | PASSOU TURNO | None | — | 101 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 07:34:56 | PASSOU TURNO | None | — | 112 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 07:35:04 | COMPROU: Tristana (Custo 3 \| i:6.0) | None | — | 122 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 07:35:08 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 07:35:16 | MOVE Bench -> Board: Diana (i:6.0) <-> Rengar (i:6.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 07:35:20 | MOVE Bench -> Board: Rengar (i:6.0) <-> Akali (i:2.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 07:35:29 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Cascalho (i:2.0) | None | — | 141 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 4-4 | 07:35:36 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Aronguejo (i:4.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 07:35:40 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Rengar (i:6.0) | None | — | 151 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 4-5 | 07:35:49 | MOVE Bench -> Board: Rengar (i:6.0) <-> Cascalho (i:2.0) | None | — | 161 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 07:35:52 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Aronguejo (i:4.0) | None | — | 161 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 07:35:59 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Rengar (i:6.0) | None | — | 172 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 4-6 | 07:36:03 | MOVE Bench -> Board: Rengar (i:6.0) <-> Kog'Maw (i:6.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 07:36:11 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Aronguejo (i:4.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 07:36:15 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Cascalho (i:2.0) | None | — | 182 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-1 | 07:36:22 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Kog'Maw (i:6.0) | None | — | 194 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-1 | 07:36:25 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Aronguejo (i:4.0) | None | — | 194 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 07:36:33 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Cascalho (i:2.0) | None | — | 204 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-2 | 07:36:36 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rengar (i:6.0) | None | — | 204 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-3 | 07:36:42 | MOVE Bench -> Board: Rengar (i:6.0) <-> Aronguejo (i:4.0) | None | — | 215 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-3 | 07:36:45 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Kog'Maw (i:6.0) | None | — | 215 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-4 | 07:36:53 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Rengar (i:6.0) | None | — | 225 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-4 | 07:36:56 | MOVE Bench -> Board: Rengar (i:6.0) <-> Aronguejo (i:4.0) | None | — | 225 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-5 | 07:37:02 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Kog'Maw (i:6.0) | None | — | 237 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-5 | 07:37:05 | MOVE Bench -> Board: Kog'Maw (i:6.0) <-> Diana (i:6.0) | None | — | 237 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-6 | 07:37:13 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 249 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-6 | 07:37:16 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Rengar (i:6.0) | None | — | 249 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 5-7 | 07:37:21 | EQUIP_FROM_INVENTORY: TFT_Item_GuinsoosRageblade -> Vi (i:6.0) (banco slot 2) | None | — | 260 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-7 | 07:37:24 | MOVE Bench -> Board: Rengar (i:6.0) <-> Diana (i:6.0) | None | — | 260 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 6-1 | 07:37:29 | MOVE Bench -> Board: Diana (i:6.0) <-> Vazio | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 07:37:32 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rengar (i:6.0) | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-1 | 07:37:34 | PASSOU TURNO | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 07:37:41 | MOVE Bench -> Board: Rengar (i:6.0) <-> Diana (i:6.0) | None | — | 282 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 07:37:43 | MOVE Bench -> Board: Diana (i:6.0) <-> Warwick (i:4.0) | None | — | 282 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-2 | 07:37:45 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rengar (i:6.0) | None | — | 282 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-3 | 07:37:51 | MOVE Bench -> Board: Rengar (i:6.0) <-> Diana (i:6.0) | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-3 | 07:37:54 | MOVE Bench -> Board: Diana (i:6.0) <-> Aronguejo (i:4.0) | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-3 | 07:37:56 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Rengar (i:6.0) | None | — | 293 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 6-4 | 07:38:01 | MOVE Bench -> Board: Rengar (i:6.0) <-> Warwick (i:4.0) | None | — | 303 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-4 | 07:38:05 | MOVE Bench -> Board: Warwick (i:4.0) <-> Aronguejo (i:4.0) | None | — | 303 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-5 | 07:38:11 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Rengar (i:6.0) | None | — | 313 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 6-5 | 07:38:14 | MOVE Bench -> Board: Rengar (i:6.0) <-> Warwick (i:4.0) | None | — | 313 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-5 | 07:38:16 | MOVE Bench -> Board: Warwick (i:4.0) <-> Diana (i:6.0) | None | — | 313 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-6 | 07:38:21 | MOVE Bench -> Board: Diana (i:6.0) <-> Rengar (i:6.0) | None | — | 323 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-6 | 07:38:23 | MOVE Bench -> Board: Rengar (i:6.0) <-> Aronguejo (i:4.0) | None | — | 323 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 6-6 | 07:38:25 | MOVE Bench -> Board: Aronguejo (i:4.0) <-> Diana (i:6.0) | None | — | 323 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-7 | 07:38:30 | EQUIP_FROM_INVENTORY: TFT_Item_Deathblade -> Vi (i:6.0) (banco slot 2) | None | — | 333 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 6-7 | 07:38:32 | MOVE Bench -> Board: Diana (i:6.0) <-> Rengar (i:6.0) | None | — | 333 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 07:31:43 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 4 | 1-1 | 07:31:46 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 4 | 1-2 | 07:31:54 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 07:31:58 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-3 | 07:32:07 | BUY XP | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 07:32:11 | COMPROU: Teemo (Custo 2 \| i:4.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 07:32:20 | MOVE Bench -> Board: Teemo (i:4.0) <-> Vazio | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 07:32:30 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 07:32:34 | MOVE Board -> Board: Teemo (i:4.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 07:32:41 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Rakan (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 07:32:45 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_RecurveBow -> Rakan (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 07:32:53 | COMPROU: Aphelios (Custo 4 \| i:8.0) | None | — | 24 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 07:32:57 | MOVE Bench -> Board: Aphelios (i:8.0) <-> Vazio | None | — | 24 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-4 | 07:33:07 | BUY XP | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 07:33:16 | MOVE Board -> Board: Aphelios (i:8.0) <-> Rakan (i:2.0) | None | — | 37 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 07:33:25 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 45 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 07:33:35 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_BFSword -> Aphelios (i:8.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 07:33:44 | COMPROU: Fiddlesticks (Custo 3 \| i:6.0) | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 07:33:49 | MOVE Bench -> Board: Fiddlesticks (i:6.0) <-> Vazio | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 07:33:58 | COMPROU: Vi (Custo 3 \| i:6.0) | None | — | 78 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 07:34:09 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 90 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 07:34:17 | COMPROU: Rengar (Custo 3 \| i:6.0) | None | — | 100 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 07:34:22 | MOVE Bench -> Board: Vi (i:6.0) <-> Vazio | None | — | 100 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 07:34:31 | PASSOU TURNO | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 07:34:44 | COMPROU: Master Yi (Custo 3 \| i:6.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 07:34:48 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 123 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 07:34:56 | PASSOU TURNO | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 07:35:04 | PASSOU TURNO | None | — | 150 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 07:35:16 | PASSOU TURNO | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 07:35:29 | PASSOU TURNO | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 07:35:36 | PASSOU TURNO | None | — | 191 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 07:35:49 | PASSOU TURNO | None | — | 205 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 07:35:59 | PASSOU TURNO | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 07:36:11 | PASSOU TURNO | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 07:36:22 | PASSOU TURNO | None | — | 246 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 07:36:33 | PASSOU TURNO | None | — | 260 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 07:36:42 | PASSOU TURNO | None | — | 274 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 07:36:53 | PASSOU TURNO | None | — | 287 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 07:37:02 | PASSOU TURNO | None | — | 301 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 07:37:13 | PASSOU TURNO | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 07:37:21 | COMPROU: Lobo Trevoguari (Custo 2 \| i:4.0) | None | — | 326 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 07:37:24 | COMPROU: Elise (Custo 2 \| i:4.0) | None | — | 324 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 07:37:29 | PASSOU TURNO | None | — | 337 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 07:37:34 | MOVE Bench -> Board: Master Yi (i:6.0) <-> Vazio | None | — | 337 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 07:37:41 | PASSOU TURNO | None | — | 351 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 07:37:51 | PASSOU TURNO | None | — | 364 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 07:38:01 | COMPROU: Krugue (Custo 3 \| i:6.0) | None | — | 374 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 07:38:05 | PASSOU TURNO | None | — | 374 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 07:38:11 | PASSOU TURNO | None | — | 388 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-6 | 07:38:21 | PASSOU TURNO | None | — | 402 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-7 | 07:38:30 | PASSOU TURNO | None | — | 415 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 07:31:43 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 5 | 1-1 | 07:31:46 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 5 | 1-2 | 07:31:54 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 07:31:58 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 1-3 | 07:32:07 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 07:32:11 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 07:32:20 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 07:32:30 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 07:32:34 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 18 | 1 | — | — | -0.0200 |  |
| Jogador 5 | 2-2 | 07:32:41 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 26 | 1 | — | — | 0.0200 |  |
| Jogador 5 | 2-2 | 07:32:45 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 07:32:53 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 33 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 07:32:57 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 33 | 2 | — | — | -0.0200 |  |
| Jogador 5 | 2-4 | 07:33:07 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 07:33:16 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | -0.0100 |  |
| Jogador 5 | 2-6 | 07:33:25 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 61 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 2-7 | 07:33:35 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 71 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-1 | 07:33:44 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 82 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 07:33:49 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 82 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 3-2 | 07:33:58 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-3 | 07:34:09 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 104 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 07:34:17 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 07:34:22 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 07:34:31 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-5 | 07:34:35 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 126 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 3-6 | 07:34:44 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 136 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-6 | 07:34:48 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 136 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-7 | 07:34:56 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 146 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 07:35:04 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 157 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 4-1 | 07:35:08 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 157 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 07:35:16 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 168 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-2 | 07:35:20 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 168 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 4-3 | 07:35:29 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 07:35:36 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 188 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 07:35:40 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 188 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-5 | 07:35:49 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 07:35:52 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 199 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 4-6 | 07:35:59 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 210 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 4-6 | 07:36:03 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 07:36:11 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 07:36:15 | MOVE Board -> Board: Yorick (i:2.0) <-> Vazio | None | — | 221 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 1-1 | 07:31:43 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 6 | 1-1 | 07:31:46 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 6 | 1-2 | 07:31:54 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 1-2 | 07:31:58 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 07:32:07 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 1-3 | 07:32:11 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-4 | 07:32:20 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 07:32:30 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | -0.0100 |  |
| Jogador 6 | 2-1 | 07:32:34 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0100 |  |
| Jogador 6 | 2-2 | 07:32:41 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 07:32:45 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 07:32:53 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0100 |  |
| Jogador 6 | 2-3 | 07:32:57 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 07:33:07 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 41 | 3 | — | — | 0.0100 |  |
| Jogador 6 | 2-5 | 07:33:16 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 07:33:25 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 63 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 2-7 | 07:33:35 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 75 | 5 | — | — | 0.0300 |  |
| Jogador 6 | 3-1 | 07:33:44 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 86 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-1 | 07:33:49 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 86 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 07:33:58 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 96 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-3 | 07:34:09 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 107 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 07:34:17 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 118 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-4 | 07:34:22 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 118 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-5 | 07:34:31 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 129 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 07:34:35 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 129 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-6 | 07:34:44 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 3-6 | 07:34:48 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 140 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-7 | 07:34:56 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 151 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-1 | 07:35:04 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 07:35:08 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 163 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 07:35:16 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 176 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 4-2 | 07:35:20 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 176 | 5 | — | — | 0.0300 |  |
| Jogador 6 | 4-3 | 07:35:29 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 187 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 07:35:36 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 197 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-4 | 07:35:40 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 07:35:49 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 207 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-5 | 07:35:52 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 207 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-6 | 07:35:59 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 4-6 | 07:36:03 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-7 | 07:36:11 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 229 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-7 | 07:36:15 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 229 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 07:36:22 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 240 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-1 | 07:36:25 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 240 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 5-2 | 07:36:33 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 251 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-2 | 07:36:36 | MOVE Board -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 251 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 1-1 | 07:31:43 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 7 | 1-1 | 07:31:46 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 7 | 1-2 | 07:31:54 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 07:31:58 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-3 | 07:32:07 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 07:32:11 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 07:32:20 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Akali (i:2.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 07:32:30 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 07:32:34 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 07:32:41 | CRAFT_AND_EQUIP: TFT_Item_GiantsBelt + TFT_Item_ChainVest -> Akali (i:2.0) | None | — | 24 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 07:32:45 | BUY XP | None | — | 20 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 07:32:53 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 07:32:57 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 28 | 2 | — | — | -0.0200 |  |
| Jogador 7 | 2-4 | 07:33:07 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 35 | 2 | — | — | 0.0200 |  |
| Jogador 7 | 2-5 | 07:33:16 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 07:33:25 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 07:33:35 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Akali (i:2.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 07:33:44 | BUY XP | None | — | 71 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 07:33:49 | BUY XP | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 07:33:58 | BUY XP | None | — | 75 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 07:34:09 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 85 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 3-4 | 07:34:17 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 95 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-4 | 07:34:22 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 95 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 3-5 | 07:34:31 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 106 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 07:34:35 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 106 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 07:34:44 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 117 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 07:34:48 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 117 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 07:34:56 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 127 | 5 | — | — | -0.0300 |  |
| Jogador 7 | 4-1 | 07:35:04 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 137 | 5 | — | — | 0.0300 |  |
| Jogador 7 | 4-1 | 07:35:08 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 137 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 4-2 | 07:35:16 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 148 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 4-2 | 07:35:20 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 148 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-3 | 07:35:29 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 158 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 4-4 | 07:35:36 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 168 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 07:35:40 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 168 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 4-5 | 07:35:49 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 179 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 4-5 | 07:35:52 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 179 | 5 | — | — | -0.0300 |  |
| Jogador 7 | 4-6 | 07:35:59 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 189 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 07:36:03 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 189 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-7 | 07:36:11 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 199 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 4-7 | 07:36:15 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 07:36:22 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 07:36:25 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 07:36:33 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 221 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 07:36:36 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 221 | 5 | — | — | -0.0300 |  |
| Jogador 7 | 5-3 | 07:36:42 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 231 | 5 | — | — | 0.0300 |  |
| Jogador 7 | 5-3 | 07:36:45 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 231 | 5 | — | — | -0.0300 |  |
| Jogador 7 | 5-4 | 07:36:53 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 241 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-4 | 07:36:56 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 241 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 5-5 | 07:37:02 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 251 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-5 | 07:37:05 | MOVE Board -> Board: Akali (i:2.0) <-> Vazio | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 1-1 | 07:31:43 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 8 | 1-1 | 07:31:46 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 8 | 1-2 | 07:31:54 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 07:31:58 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-3 | 07:32:07 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 07:32:11 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 07:32:20 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 07:32:30 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-1 | 07:32:34 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 17 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 07:32:41 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | -0.0200 |  |
| Jogador 8 | 2-2 | 07:32:45 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 24 | 1 | — | — | 0.0100 |  |
| Jogador 8 | 2-3 | 07:32:53 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 07:32:57 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Rakan (i:2.0) | None | — | 32 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 07:33:07 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Rakan (i:2.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 07:33:16 | BUY XP | None | — | 47 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-6 | 07:33:25 | BUY XP | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 07:33:35 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_RecurveBow -> Rakan (i:2.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 07:33:44 | BUY XP | None | — | 71 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 07:33:49 | BUY XP | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 07:33:58 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 79 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 07:34:09 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 91 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 3-4 | 07:34:17 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 102 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 3-4 | 07:34:22 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 102 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 3-5 | 07:34:31 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 07:34:35 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 07:34:44 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 07:34:48 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 07:34:56 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 135 | 5 | — | — | -0.0300 |  |
| Jogador 8 | 4-1 | 07:35:04 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 146 | 5 | — | — | 0.0300 |  |
| Jogador 8 | 4-1 | 07:35:08 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 146 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 4-2 | 07:35:16 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 158 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 4-2 | 07:35:20 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 158 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 4-3 | 07:35:29 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 07:35:36 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 181 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 4-4 | 07:35:40 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 181 | 5 | — | — | -0.0300 |  |
| Jogador 8 | 4-5 | 07:35:49 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 193 | 5 | — | — | 0.0300 |  |
| Jogador 8 | 4-5 | 07:35:52 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 193 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 4-6 | 07:35:59 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 206 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 07:36:03 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 206 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 4-7 | 07:36:11 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 4-7 | 07:36:15 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 07:36:22 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-1 | 07:36:25 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 232 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 07:36:33 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 246 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-2 | 07:36:36 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 246 | 5 | — | — | -0.0300 |  |
| Jogador 8 | 5-3 | 07:36:42 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 260 | 5 | — | — | 0.0300 |  |
| Jogador 8 | 5-3 | 07:36:45 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 260 | 5 | — | — | -0.0300 |  |
| Jogador 8 | 5-4 | 07:36:53 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 273 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 5-4 | 07:36:56 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 273 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 5-5 | 07:37:02 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 283 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 5-5 | 07:37:05 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 283 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 5-6 | 07:37:13 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 294 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 5-6 | 07:37:16 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 294 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 5-7 | 07:37:21 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 305 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 5-7 | 07:37:24 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 305 | 5 | — | — | -0.0300 |  |
| Jogador 8 | 6-1 | 07:37:29 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 316 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-1 | 07:37:32 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 316 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-1 | 07:37:34 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 316 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 6-2 | 07:37:41 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 327 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 6-2 | 07:37:43 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 327 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 6-2 | 07:37:45 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 327 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 6-3 | 07:37:51 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 338 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-3 | 07:37:54 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 338 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-3 | 07:37:56 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 338 | 5 | — | — | -0.0300 |  |
| Jogador 8 | 6-4 | 07:38:01 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 349 | 5 | — | — | 0.0300 |  |
| Jogador 8 | 6-4 | 07:38:05 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 349 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-5 | 07:38:11 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 360 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 6-5 | 07:38:14 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 360 | 5 | — | — | -0.0300 |  |
| Jogador 8 | 6-5 | 07:38:16 | MOVE Board -> Board: Rakan (i:2.0) <-> Vazio | None | — | 360 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings ativos/totais |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 30 | 30 | 150 | 30 | 26 | 49 | 0 | 31/51 |
| Jogador 2 | 24 | 24 | 120 | 24 | 20 | 37 | 0 | 36/68 |
| Jogador 3 | 40 | 40 | 200 | 40 | 33 | 72 | 0 | 40/40 |
| Jogador 4 | 40 | 40 | 200 | 40 | 42 | 51 | 0 | 65/65 |
| Jogador 5 | 26 | 26 | 130 | 26 | 22 | 41 | 0 | 27/55 |
| Jogador 6 | 28 | 28 | 140 | 28 | 24 | 45 | 0 | 40/64 |
| Jogador 7 | 31 | 31 | 155 | 31 | 23 | 51 | 0 | 32/50 |
| Jogador 8 | 38 | 38 | 190 | 38 | 38 | 69 | 0 | 39/43 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 49 | 49 | 49 | 0 | 46 | 0 | 49 | 49 | 49 | 0/0 |
| Jogador 2 | 37 | 37 | 37 | 0 | 37 | 0 | 37 | 37 | 37 | 0/0 |
| Jogador 3 | 72 | 72 | 72 | 0 | 68 | 0 | 72 | 72 | 72 | 12/0 |
| Jogador 4 | 51 | 51 | 51 | 0 | 48 | 0 | 51 | 51 | 51 | 12/0 |
| Jogador 5 | 41 | 41 | 41 | 0 | 41 | 0 | 41 | 41 | 41 | 0/0 |
| Jogador 6 | 45 | 45 | 45 | 0 | 45 | 0 | 45 | 45 | 45 | 0/0 |
| Jogador 7 | 51 | 51 | 51 | 0 | 48 | 0 | 51 | 51 | 51 | 0/0 |
| Jogador 8 | 69 | 69 | 69 | 0 | 66 | 0 | 69 | 69 | 69 | 0/0 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.019875317811965942 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0034358473494648933 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.014754509553313255 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0012980162864550948 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.001202064799144864 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.00149838300421834 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 13 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 14 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.015525887720286846 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 16 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.016887400299310684 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 17 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0028322231955826283 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 19 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 33 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004189048893749714 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 20 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 33 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021682685241103172 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 22 | MOVE_BOARD | UNKNOWN | 96.0 | 4 | 42 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.003621554933488369 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 24 | MOVE_BOARD | UNKNOWN | 96.0 | 5 | 53 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0030308503191918135 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 26 | MOVE_BOARD | UNKNOWN | 91.0 | 5 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.012748253531754017 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 28 | CRAFT_AND_EQUIP | UNKNOWN | 91.0 | 5 | 73 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0008978114346973598 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 30 | CRAFT_AND_EQUIP | UNKNOWN | 84.0 | 5 | 84 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0014269000384956598 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 31 | CRAFT_AND_EQUIP | UNKNOWN | 84.0 | 5 | 84 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.004429472144693136 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 33 | MOVE_BOARD | UNKNOWN | 73.0 | 5 | 95 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02301780693233013 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 35 | MOVE_BOARD | UNKNOWN | 73.0 | 5 | 106 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.02454892173409462 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 37 | MOVE_BOARD | UNKNOWN | 73.0 | 5 | 116 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.018563464283943176 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 38 | MOVE_BOARD | UNKNOWN | 73.0 | 5 | 116 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.01834002137184143 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 40 | MOVE_BOARD | UNKNOWN | 61.0 | 5 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0014367487747222185 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 41 | MOVE_BOARD | UNKNOWN | 61.0 | 5 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0027354664634913206 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 43 | MOVE_BOARD | UNKNOWN | 61.0 | 5 | 137 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0027354664634913206 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 44 | MOVE_BOARD | UNKNOWN | 61.0 | 5 | 137 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.018928706645965576 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 46 | MOVE_BOARD | UNKNOWN | 61.0 | 5 | 147 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.021344734355807304 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 48 | MOVE_BOARD | UNKNOWN | 61.0 | 6 | 159 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02967788279056549 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 49 | MOVE_BOARD | UNKNOWN | 61.0 | 6 | 159 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.026394536718726158 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 51 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 169 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.005200857296586037 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 52 | MOVE_BOARD | UNKNOWN | 53.0 | 6 | 169 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.022905975580215454 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 54 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 180 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.006646161898970604 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 56 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 191 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.026031682267785072 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 57 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 191 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.023921746760606766 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 59 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 202 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 60 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 202 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.008581789210438728 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 62 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 214 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.017304737120866776 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 63 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 214 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.01930256187915802 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 65 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 225 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.01979920081794262 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 66 | MOVE_BOARD | UNKNOWN | 40.0 | 6 | 225 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0015540162567049265 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 68 | MOVE_BOARD | UNKNOWN | 24.0 | 6 | 235 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002958644414320588 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 69 | MOVE_BOARD | UNKNOWN | 24.0 | 6 | 235 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.002958644414320588 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 71 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 246 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.020432155579328537 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 72 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 246 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.00690598227083683 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 74 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 257 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.028622690588235855 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 75 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 257 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.030768197029829025 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 77 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 268 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.027378061786293983 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 78 | MOVE_BOARD | UNKNOWN | 2.0 | 6 | 268 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.005404422525316477 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.021430937573313713 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.024574046954512596 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.007014074828475714 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.003375543048605323 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009610015898942947 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.00295112282037735 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.010281931608915329 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 13 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 14 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004543558228760958 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 16 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.001713540288619697 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 17 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.004891757853329182 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 19 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0075556994415819645 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 20 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009607239626348019 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 22 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.00912560150027275 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 24 | MOVE_BOARD | UNKNOWN | 88.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0049019865691661835 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 26 | MOVE_BOARD | UNKNOWN | 81.0 | 5 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.020980296656489372 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 28 | MOVE_BOARD | UNKNOWN | 81.0 | 5 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02665761299431324 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 30 | MOVE_BOARD | UNKNOWN | 74.0 | 5 | 88 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.011278902180492878 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 31 | MOVE_BOARD | UNKNOWN | 74.0 | 5 | 88 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.003675332060083747 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 33 | MOVE_BOARD | UNKNOWN | 67.0 | 5 | 101 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.014079464599490166 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 35 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 114 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007528824731707573 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 37 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 127 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 38 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 127 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.010716171935200691 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 40 | MOVE_BOARD | UNKNOWN | 49.0 | 5 | 140 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.015374749898910522 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 41 | MOVE_BOARD | UNKNOWN | 49.0 | 5 | 140 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0017864416586235166 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 43 | MOVE_BOARD | UNKNOWN | 42.0 | 5 | 153 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007697751745581627 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 44 | MOVE_BOARD | UNKNOWN | 42.0 | 5 | 153 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.012747276574373245 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 46 | MOVE_BOARD | UNKNOWN | 42.0 | 5 | 166 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.008195966482162476 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 48 | MOVE_BOARD | UNKNOWN | 29.0 | 6 | 179 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0010424819774925709 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 49 | MOVE_BOARD | UNKNOWN | 29.0 | 6 | 179 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.009897365234792233 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 51 | MOVE_BOARD | UNKNOWN | 21.0 | 6 | 192 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.027690263465046883 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 52 | MOVE_BOARD | UNKNOWN | 21.0 | 6 | 192 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.022706234827637672 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 54 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 205 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.005318420473486185 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 56 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.01173511054366827 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 57 | MOVE_BOARD | UNKNOWN | 13.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0038252021186053753 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 59 | MOVE_BOARD | UNKNOWN | 5.0 | 6 | 231 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.014646044000983238 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 60 | MOVE_BOARD | UNKNOWN | 5.0 | 6 | 231 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01872917078435421 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.019875317811965942 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 5 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +405de1b8-45c1-4b7f-b044-f12b819507c3 / -— |
| Jogador 3 | 1-3 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -5.152736321178963e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 8 | BUY_XP | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 9 | BUY | UNKNOWN | 100.0 | 4 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +1ae45649-74e3-49be-bdb6-0d9f38e396ab / -— |
| Jogador 3 | 2-1 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0036335689947009087 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 13 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0036285407841205597 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 14 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0051569403149187565 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 16 | BUY_XP | UNKNOWN | 100.0 | 4 | 18 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 17 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.011736538261175156 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 19 | BUY | UNKNOWN | 100.0 | 5 | 22 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +4c8a9a18-68d8-4672-a96d-bb09816257dc / -— |
| Jogador 3 | 2-4 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.005658900830894709 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 22 | BUY | UNKNOWN | 100.0 | 5 | 26 | 2 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +cdb48eea-209d-4833-9a68-79df61990332 / -— |
| Jogador 3 | 2-6 | 24 | BUY | UNKNOWN | 100.0 | 5 | 32 | 3 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +07ecc7d0-150a-4bf9-8c9d-dc15bdd854b0 / -— |
| Jogador 3 | 2-7 | 26 | BUY | UNKNOWN | 100.0 | 5 | 41 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.013215127401053905 | 0.0 | 0.0 | +79786887-d318-4836-b2f0-c0f03e86cbe5 / -— |
| Jogador 3 | 3-1 | 28 | BUY | UNKNOWN | 100.0 | 5 | 48 | 4 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +c3f8419e-a450-4247-bb65-8de8dba1c8ee / -— |
| Jogador 3 | 3-2 | 30 | PASS | UNKNOWN | 91.0 | 5 | 54 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 33 | BUY | UNKNOWN | 91.0 | 5 | 65 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +527f78df-1e51-4731-9175-1c4812aa82ad / -— |
| Jogador 3 | 3-4 | 35 | PASS | UNKNOWN | 91.0 | 5 | 73 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 37 | BUY | UNKNOWN | 91.0 | 6 | 84 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +ccdd8153-af58-4fe7-994c-d49f0a7a17f8 / -— |
| Jogador 3 | 3-5 | 38 | MOVE_BENCH | UNKNOWN | 91.0 | 6 | 80 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00089638790814206 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 40 | BUY | UNKNOWN | 91.0 | 6 | 92 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +b75c9bc5-9bc7-465a-a97c-59156e5c482d / -— |
| Jogador 3 | 3-6 | 41 | PASS | UNKNOWN | 91.0 | 6 | 89 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 43 | PASS | UNKNOWN | 91.0 | 6 | 101 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 46 | PASS | UNKNOWN | 91.0 | 6 | 112 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 48 | BUY | UNKNOWN | 91.0 | 6 | 125 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0032151273917406797 | 0.0 | 0.0 | +0534477f-2ff8-47a7-b71b-1a1d5430589e / -— |
| Jogador 3 | 4-2 | 49 | BUY | UNKNOWN | 91.0 | 6 | 122 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +974a1c04-fd6f-4b0c-9c56-6507bb8bbfa0 / -— |
| Jogador 3 | 4-3 | 51 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 130 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 52 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 130 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006364599103108048 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 54 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 141 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0064745619893074036 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 56 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 151 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0009459318243898451 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 57 | MOVE_BENCH | UNKNOWN | 80.0 | 6 | 151 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0057735382579267025 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 59 | MOVE_BENCH | UNKNOWN | 68.0 | 6 | 161 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0007194855716079473 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 60 | MOVE_BENCH | UNKNOWN | 68.0 | 6 | 161 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006095620337873697 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 62 | MOVE_BENCH | UNKNOWN | 68.0 | 6 | 172 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005774345714598894 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 63 | MOVE_BENCH | UNKNOWN | 68.0 | 6 | 172 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004706260748207569 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 65 | MOVE_BENCH | UNKNOWN | 68.0 | 6 | 182 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0023555010557174683 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 66 | MOVE_BENCH | UNKNOWN | 68.0 | 6 | 182 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.009256361052393913 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 68 | MOVE_BENCH | UNKNOWN | 68.0 | 6 | 194 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005476101767271757 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-2 | 69 | MOVE_BENCH | UNKNOWN | 68.0 | 6 | 194 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0027366988360881805 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 71 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 204 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008874750696122646 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-3 | 72 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 204 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.000587725080549717 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-4 | 74 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 215 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0062345038168132305 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-4 | 75 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 215 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001126602292060852 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 77 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 225 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0072408257983624935 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-5 | 78 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 225 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006235342472791672 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 80 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 237 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0014761249767616391 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-6 | 81 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 237 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016640285030007362 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 83 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 249 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006208423059433699 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-7 | 84 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 249 | 5 | 30.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00579163758084178 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 86 | EQUIP_FROM_INVENTORY | UNKNOWN | 53.0 | 6 | 260 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0014907496515661478 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-1 | 87 | MOVE_BENCH | UNKNOWN | 53.0 | 6 | 260 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005999937187880278 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-2 | 89 | MOVE_BENCH | UNKNOWN | 53.0 | 7 | 272 | 5 | 28.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -5.331186548573896e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-2 | 90 | MOVE_BENCH | UNKNOWN | 53.0 | 7 | 272 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00043431262020021677 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-2 | 91 | PASS | UNKNOWN | 53.0 | 7 | 272 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 93 | MOVE_BENCH | UNKNOWN | 36.0 | 7 | 282 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 94 | MOVE_BENCH | UNKNOWN | 36.0 | 7 | 282 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002434312831610441 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-3 | 95 | MOVE_BENCH | UNKNOWN | 36.0 | 7 | 282 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0007959157810546458 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-4 | 97 | MOVE_BENCH | UNKNOWN | 36.0 | 7 | 293 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-4 | 98 | MOVE_BENCH | UNKNOWN | 36.0 | 7 | 293 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00021876863320358098 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-4 | 99 | MOVE_BENCH | UNKNOWN | 36.0 | 7 | 293 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005781231448054314 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 101 | MOVE_BENCH | UNKNOWN | 36.0 | 7 | 303 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0007959157810546458 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-5 | 102 | MOVE_BENCH | UNKNOWN | 36.0 | 7 | 303 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00021554602426476777 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-6 | 104 | MOVE_BENCH | UNKNOWN | 19.0 | 7 | 313 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005781231448054314 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-6 | 105 | MOVE_BENCH | UNKNOWN | 19.0 | 7 | 313 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00043431262020021677 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-6 | 106 | MOVE_BENCH | UNKNOWN | 19.0 | 7 | 313 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 6.98816729709506e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 108 | MOVE_BENCH | UNKNOWN | 19.0 | 7 | 323 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 109 | MOVE_BENCH | UNKNOWN | 19.0 | 7 | 323 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006209316663444042 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 6-7 | 110 | MOVE_BENCH | UNKNOWN | 19.0 | 7 | 323 | 5 | 34.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00020931648032274097 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-1 | 112 | EQUIP_FROM_INVENTORY | UNKNOWN | 19.0 | 7 | 333 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | — | 0.0014491294277831912 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 7-1 | 113 | MOVE_BENCH | UNKNOWN | 19.0 | 7 | 333 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.019875317811965942 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0034358473494648933 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.014754509553313255 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 8 | BUY_XP | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 9 | BUY | UNKNOWN | 100.0 | 4 | 3 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +df71e10d-846b-4b12-8eb4-53633834303f / -— |
| Jogador 4 | 2-1 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019661053083837032 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0021535505075007677 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 14 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0011097476817667484 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 16 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 19 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0026395628228783607 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 17 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 19 | 1 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0021573405247181654 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 19 | BUY | UNKNOWN | 100.0 | 5 | 28 | 2 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +0b62545c-1de0-47d8-bb4c-119f7e1526b3 / -— |
| Jogador 4 | 2-4 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 24 | 2 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0049087852239608765 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 22 | BUY_XP | UNKNOWN | 100.0 | 5 | 32 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 24 | MOVE_BOARD | UNKNOWN | 100.0 | 5 | 37 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 26 | BUY | UNKNOWN | 100.0 | 5 | 48 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +5e247068-fe03-467e-9e7d-ab85ade7fdae / -— |
| Jogador 4 | 3-1 | 28 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 5 | 56 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.004081384278833866 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 30 | BUY | UNKNOWN | 100.0 | 5 | 70 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +421bcbcb-ecb2-4af8-88d4-7be6cd284d27 / -— |
| Jogador 4 | 3-2 | 31 | MOVE_BENCH | UNKNOWN | 100.0 | 5 | 67 | 5 | 20.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0007396013825200498 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 33 | BUY | UNKNOWN | 100.0 | 5 | 81 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +58c38a13-23c5-4ac1-8601-f0636aeb33ab / -— |
| Jogador 4 | 3-4 | 35 | BUY | UNKNOWN | 100.0 | 5 | 92 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +7fd03119-ac82-49e1-b3bb-3a0caa31011f / -— |
| Jogador 4 | 3-5 | 37 | BUY | UNKNOWN | 100.0 | 6 | 103 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +805375b9-df52-4342-b581-4b92fcd12033 / -— |
| Jogador 4 | 3-5 | 38 | MOVE_BENCH | UNKNOWN | 100.0 | 6 | 100 | 5 | 26.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0005551436333917081 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 40 | PASS | UNKNOWN | 100.0 | 6 | 114 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 43 | BUY | UNKNOWN | 100.0 | 6 | 128 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +05be69ba-41c7-4dee-9799-dabbd60f0dc9 / -— |
| Jogador 4 | 3-7 | 44 | BUY | UNKNOWN | 100.0 | 6 | 125 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +eab06dbd-05d4-43b6-88f0-e6abb0e83d34 / -— |
| Jogador 4 | 4-1 | 46 | PASS | UNKNOWN | 100.0 | 6 | 136 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 48 | PASS | UNKNOWN | 100.0 | 6 | 150 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 51 | PASS | UNKNOWN | 100.0 | 6 | 164 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 54 | PASS | UNKNOWN | 100.0 | 6 | 178 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 56 | PASS | UNKNOWN | 100.0 | 6 | 191 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 59 | PASS | UNKNOWN | 100.0 | 6 | 205 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 62 | PASS | UNKNOWN | 100.0 | 6 | 219 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 65 | PASS | UNKNOWN | 100.0 | 6 | 232 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 68 | PASS | UNKNOWN | 100.0 | 6 | 246 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 71 | PASS | UNKNOWN | 100.0 | 6 | 260 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 74 | PASS | UNKNOWN | 100.0 | 6 | 274 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 77 | PASS | UNKNOWN | 100.0 | 6 | 287 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 80 | PASS | UNKNOWN | 100.0 | 6 | 301 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 83 | PASS | UNKNOWN | 100.0 | 6 | 315 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 86 | BUY | UNKNOWN | 100.0 | 6 | 328 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +7d8564c6-8151-4e04-b028-2121cb064215 / -— |
| Jogador 4 | 6-1 | 87 | BUY | UNKNOWN | 100.0 | 6 | 326 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +1ad1f705-7e6b-4c1f-811c-2863dbf2db9e / -— |
| Jogador 4 | 6-2 | 89 | PASS | UNKNOWN | 100.0 | 7 | 337 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 91 | MOVE_BENCH | UNKNOWN | 100.0 | 7 | 337 | 5 | 32.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0006227277917787433 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 93 | PASS | UNKNOWN | 100.0 | 7 | 351 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-4 | 97 | PASS | UNKNOWN | 100.0 | 7 | 364 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-5 | 101 | BUY | UNKNOWN | 100.0 | 7 | 377 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | -0.0032151273917406797 | 0.0 | 0.0 | +e1be174a-f112-4e1b-8bf6-738af52f27e8 / -— |
| Jogador 4 | 6-5 | 102 | PASS | UNKNOWN | 100.0 | 7 | 374 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-6 | 104 | PASS | UNKNOWN | 100.0 | 7 | 388 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-7 | 108 | PASS | UNKNOWN | 100.0 | 7 | 402 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 7-1 | 112 | PASS | UNKNOWN | 100.0 | 7 | 415 | 5 | 38.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.019875317811965942 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0034358473494648933 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.014848373830318451 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -9.596646850695834e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0012980162864550948 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0027533494867384434 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 14 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.015525887720286846 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 16 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.016887400299310684 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 17 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 26 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0028322231955826283 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 19 | MOVE_BOARD | UNKNOWN | 95.0 | 4 | 33 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004189048893749714 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 20 | MOVE_BOARD | UNKNOWN | 95.0 | 4 | 33 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.01820407621562481 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 22 | MOVE_BOARD | UNKNOWN | 95.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0030308503191918135 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 24 | MOVE_BOARD | UNKNOWN | 95.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.005090175662189722 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 26 | MOVE_BOARD | UNKNOWN | 92.0 | 5 | 61 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01772342063486576 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 28 | MOVE_BOARD | UNKNOWN | 92.0 | 5 | 71 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.018460704013705254 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 30 | MOVE_BOARD | UNKNOWN | 85.0 | 5 | 82 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0037409826181828976 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 31 | MOVE_BOARD | UNKNOWN | 85.0 | 5 | 82 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.016044314950704575 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 33 | MOVE_BOARD | UNKNOWN | 74.0 | 5 | 93 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0014133808435872197 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 35 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 104 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.002870450261980295 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 37 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 115 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0015621337806805968 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 38 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 115 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0015621337806805968 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 40 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021392637863755226 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 41 | MOVE_BOARD | UNKNOWN | 63.0 | 5 | 126 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02277926541864872 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 43 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 136 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.01759139820933342 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 44 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 136 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.014715155586600304 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 46 | MOVE_BOARD | UNKNOWN | 56.0 | 5 | 146 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004545091651380062 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 48 | MOVE_BOARD | UNKNOWN | 48.0 | 6 | 157 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.019714470952749252 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 49 | MOVE_BOARD | UNKNOWN | 48.0 | 6 | 157 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.003929467406123877 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 51 | MOVE_BOARD | UNKNOWN | 48.0 | 6 | 168 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02082122303545475 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 52 | MOVE_BOARD | UNKNOWN | 48.0 | 6 | 168 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0191959161311388 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 54 | MOVE_BOARD | UNKNOWN | 35.0 | 6 | 178 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 56 | MOVE_BOARD | UNKNOWN | 35.0 | 6 | 188 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.003893524408340454 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 57 | MOVE_BOARD | UNKNOWN | 35.0 | 6 | 188 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.016687197610735893 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 59 | MOVE_BOARD | UNKNOWN | 27.0 | 6 | 199 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0014710617251694202 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 60 | MOVE_BOARD | UNKNOWN | 27.0 | 6 | 199 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.016530154272913933 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 62 | MOVE_BOARD | UNKNOWN | 14.0 | 6 | 210 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.013609821908175945 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 63 | MOVE_BOARD | UNKNOWN | 14.0 | 6 | 210 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0016258832765743136 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 65 | MOVE_BOARD | UNKNOWN | 14.0 | 6 | 221 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0016896314918994904 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 66 | MOVE_BOARD | UNKNOWN | 14.0 | 6 | 221 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.023078622296452522 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.021430937573313713 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.024574046954512596 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.007014074828475714 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.003375543048605323 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.012525615282356739 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.009847299195826054 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 13 | MOVE_BOARD | UNKNOWN | 95.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.007222618442028761 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 14 | MOVE_BOARD | UNKNOWN | 95.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.011727690696716309 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 16 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.001713540288619697 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 17 | MOVE_BOARD | UNKNOWN | 91.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.004891757853329182 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 19 | MOVE_BOARD | UNKNOWN | 88.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0075556994415819645 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 20 | MOVE_BOARD | UNKNOWN | 88.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0009607239626348019 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 22 | MOVE_BOARD | UNKNOWN | 88.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007169774733483791 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 24 | MOVE_BOARD | UNKNOWN | 85.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0029361124616116285 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 26 | MOVE_BOARD | UNKNOWN | 82.0 | 5 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.020980296656489372 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 28 | MOVE_BOARD | UNKNOWN | 82.0 | 5 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.02665761299431324 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 30 | MOVE_BOARD | UNKNOWN | 82.0 | 5 | 86 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.011278902180492878 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 31 | MOVE_BOARD | UNKNOWN | 82.0 | 5 | 86 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.003675332060083747 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 33 | MOVE_BOARD | UNKNOWN | 75.0 | 5 | 96 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.006620822008699179 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 35 | MOVE_BOARD | UNKNOWN | 68.0 | 5 | 107 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 37 | MOVE_BOARD | UNKNOWN | 68.0 | 5 | 118 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.007528824731707573 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 38 | MOVE_BOARD | UNKNOWN | 68.0 | 5 | 118 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.012221857905387878 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 40 | MOVE_BOARD | UNKNOWN | 61.0 | 5 | 129 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0017864416586235166 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 41 | MOVE_BOARD | UNKNOWN | 61.0 | 5 | 129 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007697751745581627 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 43 | MOVE_BOARD | UNKNOWN | 49.0 | 5 | 140 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.021102149039506912 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 44 | MOVE_BOARD | UNKNOWN | 49.0 | 5 | 140 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.008585827425122261 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 46 | MOVE_BOARD | UNKNOWN | 49.0 | 5 | 151 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.008195966482162476 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 48 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 163 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0010424819774925709 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 49 | MOVE_BOARD | UNKNOWN | 41.0 | 6 | 163 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004603174980729818 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 51 | MOVE_BOARD | UNKNOWN | 33.0 | 6 | 176 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.022706234827637672 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 52 | MOVE_BOARD | UNKNOWN | 33.0 | 6 | 176 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.027690263465046883 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 54 | MOVE_BOARD | UNKNOWN | 33.0 | 6 | 187 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 56 | MOVE_BOARD | UNKNOWN | 33.0 | 6 | 197 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.01173511054366827 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 57 | MOVE_BOARD | UNKNOWN | 33.0 | 6 | 197 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0038252021186053753 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 59 | MOVE_BOARD | UNKNOWN | 25.0 | 6 | 207 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0068902201019227505 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 60 | MOVE_BOARD | UNKNOWN | 25.0 | 6 | 207 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.012658708728849888 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 62 | MOVE_BOARD | UNKNOWN | 17.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.020292339846491814 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 63 | MOVE_BOARD | UNKNOWN | 17.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007834888994693756 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 65 | MOVE_BOARD | UNKNOWN | 17.0 | 6 | 229 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.005122629459947348 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 66 | MOVE_BOARD | UNKNOWN | 17.0 | 6 | 229 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.001932238694280386 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 68 | MOVE_BOARD | UNKNOWN | 17.0 | 6 | 240 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.014722499996423721 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 69 | MOVE_BOARD | UNKNOWN | 17.0 | 6 | 240 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.022766856476664543 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 71 | MOVE_BOARD | UNKNOWN | 6.0 | 6 | 251 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.013775152154266834 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 72 | MOVE_BOARD | UNKNOWN | 6.0 | 6 | 251 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.013775152154266834 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.019875317811965942 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0034358473494648933 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.014754509553313255 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0012980162864550948 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.001202064799144864 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 11 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0008612947422079742 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 13 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.00149838300421834 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 14 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 18 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 16 | CRAFT_AND_EQUIP | UNKNOWN | 95.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0043597654439508915 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 17 | BUY_XP | UNKNOWN | 95.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 19 | MOVE_BOARD | UNKNOWN | 95.0 | 5 | 28 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0015999404713511467 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 20 | MOVE_BOARD | UNKNOWN | 95.0 | 5 | 28 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.019716205075383186 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 22 | MOVE_BOARD | UNKNOWN | 95.0 | 5 | 35 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.01654006540775299 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 24 | MOVE_BOARD | UNKNOWN | 90.0 | 5 | 43 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.004793598782271147 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 26 | MOVE_BOARD | UNKNOWN | 90.0 | 5 | 53 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0030686361715197563 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 28 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 5 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.004892690107226372 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 30 | BUY_XP | UNKNOWN | 90.0 | 5 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 31 | BUY_XP | UNKNOWN | 90.0 | 5 | 71 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 33 | BUY_XP | UNKNOWN | 90.0 | 6 | 79 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 35 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 85 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02301780693233013 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 37 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 95 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006271246820688248 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 38 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 95 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.018563464283943176 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 40 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 106 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.001067943056114018 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 41 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 106 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0012992284027859569 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 43 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 117 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0014367487747222185 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 44 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 117 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 46 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 127 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02808651514351368 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 48 | MOVE_BOARD | UNKNOWN | 58.0 | 6 | 137 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.02967788279056549 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 49 | MOVE_BOARD | UNKNOWN | 58.0 | 6 | 137 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.021344734355807304 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 51 | MOVE_BOARD | UNKNOWN | 58.0 | 6 | 148 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.017918583005666733 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 52 | MOVE_BOARD | UNKNOWN | 58.0 | 6 | 148 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.005200857296586037 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 54 | MOVE_BOARD | UNKNOWN | 50.0 | 6 | 158 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.022905975580215454 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 56 | MOVE_BOARD | UNKNOWN | 50.0 | 6 | 168 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0041949450969696045 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 57 | MOVE_BOARD | UNKNOWN | 50.0 | 6 | 168 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.008581789210438728 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 59 | MOVE_BOARD | UNKNOWN | 50.0 | 6 | 179 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.023921746760606766 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 60 | MOVE_BOARD | UNKNOWN | 50.0 | 6 | 179 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.026031682267785072 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 62 | MOVE_BOARD | UNKNOWN | 37.0 | 6 | 189 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002250051824375987 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 63 | MOVE_BOARD | UNKNOWN | 37.0 | 6 | 189 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006526502780616283 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 65 | MOVE_BOARD | UNKNOWN | 37.0 | 6 | 199 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.020039474591612816 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 66 | MOVE_BOARD | UNKNOWN | 37.0 | 6 | 199 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.001155114616267383 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 68 | MOVE_BOARD | UNKNOWN | 26.0 | 6 | 210 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.001405274379067123 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 69 | MOVE_BOARD | UNKNOWN | 26.0 | 6 | 210 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0015540162567049265 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 71 | MOVE_BOARD | UNKNOWN | 26.0 | 6 | 221 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 72 | MOVE_BOARD | UNKNOWN | 26.0 | 6 | 221 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02695775218307972 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 74 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 231 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.028622690588235855 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 75 | MOVE_BOARD | UNKNOWN | 10.0 | 6 | 231 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.030768197029829025 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 77 | MOVE_BOARD | UNKNOWN | 10.0 | 7 | 241 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.00924366433173418 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 78 | MOVE_BOARD | UNKNOWN | 10.0 | 7 | 241 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.018605247139930725 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 80 | MOVE_BOARD | UNKNOWN | 10.0 | 7 | 251 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.005404422525316477 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 81 | MOVE_BOARD | UNKNOWN | 10.0 | 7 | 251 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0019559734500944614 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 2 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.019875317811965942 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 3 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | -0.01698414236307144 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 5 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0034358473494648933 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 6 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.014754509553313255 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 8 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 9.596646850695834e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 9 | MOVE_BOARD | UNKNOWN | 100.0 | 3 | 7 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.001202064799144864 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 11 | MOVE_BOARD | UNKNOWN | 100.0 | 4 | 11 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.0027533494867384434 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 13 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 14 | MOVE_BOARD | UNKNOWN | 97.0 | 4 | 17 | 1 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.001398172345943749 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 16 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | -0.016887400299310684 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 17 | MOVE_BOARD | UNKNOWN | 94.0 | 4 | 24 | 2 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.01412272546440363 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 19 | MOVE_BOARD | UNKNOWN | 90.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.004189048893749714 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 20 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 4 | 32 | 3 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0004177027440164238 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 22 | CRAFT_AND_EQUIP | UNKNOWN | 90.0 | 4 | 41 | 4 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0016639127861708403 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 24 | BUY_XP | UNKNOWN | 83.0 | 5 | 51 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 26 | BUY_XP | UNKNOWN | 83.0 | 5 | 57 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 28 | CRAFT_AND_EQUIP | UNKNOWN | 83.0 | 5 | 63 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.003912021871656179 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 30 | BUY_XP | UNKNOWN | 83.0 | 5 | 75 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 31 | BUY_XP | UNKNOWN | 83.0 | 5 | 71 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 33 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 79 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.003199129132553935 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 35 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 91 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02301780693233013 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 37 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 102 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006271246820688248 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 38 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 102 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.018563464283943176 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 40 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 115 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.001067943056114018 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 41 | MOVE_BOARD | UNKNOWN | 83.0 | 6 | 115 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0012992284027859569 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 43 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 125 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0014367487747222185 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 44 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 125 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 46 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 135 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02808651514351368 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 48 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 146 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.02967788279056549 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 49 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 146 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.021344734355807304 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 51 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 158 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.017918583005666733 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 52 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 158 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.017918583005666733 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 54 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 170 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0041949450969696045 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 56 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 181 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.018892567604780197 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 57 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 181 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.029108991846442223 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 59 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 193 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.026031682267785072 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-6 | 60 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 193 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.023921746760606766 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 62 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 206 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-7 | 63 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 206 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.006526502780616283 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 65 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.020039474591612816 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-1 | 66 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 218 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.001155114616267383 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 68 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 232 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.001405274379067123 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-2 | 69 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 232 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0015540162567049265 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 71 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 246 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-3 | 72 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 246 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02695775218307972 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 74 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 260 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.028622690588235855 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-4 | 75 | MOVE_BOARD | UNKNOWN | 71.0 | 6 | 260 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.030768197029829025 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 77 | MOVE_BOARD | UNKNOWN | 71.0 | 7 | 273 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.00924366433173418 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-5 | 78 | MOVE_BOARD | UNKNOWN | 71.0 | 7 | 273 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.018605247139930725 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 80 | MOVE_BOARD | UNKNOWN | 55.0 | 7 | 283 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.018605247139930725 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-6 | 81 | MOVE_BOARD | UNKNOWN | 55.0 | 7 | 283 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.024483058601617813 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-7 | 83 | MOVE_BOARD | UNKNOWN | 39.0 | 7 | 294 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0007564247935079038 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 5-7 | 84 | MOVE_BOARD | UNKNOWN | 39.0 | 7 | 294 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.019614659249782562 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 86 | MOVE_BOARD | UNKNOWN | 39.0 | 7 | 305 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.01686723902821541 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-1 | 87 | MOVE_BOARD | UNKNOWN | 39.0 | 7 | 305 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.027969038113951683 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-2 | 89 | MOVE_BOARD | UNKNOWN | 21.0 | 7 | 316 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.00242645968683064 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-2 | 90 | MOVE_BOARD | UNKNOWN | 21.0 | 7 | 316 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-2 | 91 | MOVE_BOARD | UNKNOWN | 21.0 | 7 | 316 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.009251163341104984 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-3 | 93 | MOVE_BOARD | UNKNOWN | 21.0 | 7 | 327 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.018631480634212494 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-3 | 94 | MOVE_BOARD | UNKNOWN | 21.0 | 7 | 327 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.020774127915501595 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-3 | 95 | MOVE_BOARD | UNKNOWN | 21.0 | 7 | 327 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.020525556057691574 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-4 | 97 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 338 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0014582962030544877 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-4 | 98 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 338 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0014582962030544877 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-4 | 99 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 338 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.03161699324846268 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-5 | 101 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 349 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.030158111825585365 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-5 | 102 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 349 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-6 | 104 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 360 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.001872211811132729 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-6 | 105 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 360 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.02963952161371708 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 6-6 | 106 | MOVE_BOARD | UNKNOWN | 2.0 | 7 | 360 | 5 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.004820506554096937 | 0.0 | 0.0 | +— / -— |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 49 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 268 | 2.0 |
- Jogador 1 — gasto por ação: CRAFT_AND_EQUIP: 0g, MOVE_BOARD: 0g
- Jogador 1 — gasto por estágio: stage 1: 0g, stage 2: 0g, stage 3: 0g, stage 4: 0g, stage 5: 0g
| Jogador 2 | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 231 | 2.0 |
- Jogador 2 — gasto por ação: MOVE_BOARD: 0g
- Jogador 2 — gasto por estágio: stage 1: 0g, stage 2: 0g, stage 3: 0g, stage 4: 0g
| Jogador 3 | 72 | 41 | 0 | 2 | 0 | 2 | 0 | 0 | 333 | 32.0 |
- Jogador 3 — gasto por ação: BUY: 33g, BUY_XP: 8g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 3 — gasto por estágio: stage 1: 7g, stage 2: 15g, stage 3: 14g, stage 4: 5g, stage 5: 0g, stage 6: 0g, stage 7: 0g
| Jogador 4 | 51 | 40 | 0 | 1 | 1 | 1 | 0 | 0 | 415 | 38.0 |
- Jogador 4 — gasto por ação: BUY: 32g, BUY_XP: 8g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, MOVE_BOARD: 0g, PASS: 0g
- Jogador 4 — gasto por estágio: stage 1: 6g, stage 2: 11g, stage 3: 16g, stage 4: 0g, stage 5: 0g, stage 6: 7g, stage 7: 0g
| Jogador 5 | 41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 221 | 2.0 |
- Jogador 5 — gasto por ação: MOVE_BOARD: 0g
- Jogador 5 — gasto por estágio: stage 1: 0g, stage 2: 0g, stage 3: 0g, stage 4: 0g, stage 5: 0g
| Jogador 6 | 45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 251 | 2.0 |
- Jogador 6 — gasto por ação: MOVE_BOARD: 0g
- Jogador 6 — gasto por estágio: stage 1: 0g, stage 2: 0g, stage 3: 0g, stage 4: 0g, stage 5: 0g
| Jogador 7 | 51 | 16 | 0 | 0 | 4 | 0 | 0 | 0 | 251 | 2.0 |
- Jogador 7 — gasto por ação: BUY_XP: 16g, CRAFT_AND_EQUIP: 0g, MOVE_BOARD: 0g
- Jogador 7 — gasto por estágio: stage 1: 0g, stage 2: 4g, stage 3: 12g, stage 4: 0g, stage 5: 0g
| Jogador 8 | 69 | 16 | 0 | 1 | 3 | 1 | 0 | 0 | 360 | 2.0 |
- Jogador 8 — gasto por ação: BUY_XP: 16g, CRAFT_AND_EQUIP: 0g, MOVE_BOARD: 0g
- Jogador 8 — gasto por estágio: stage 1: 0g, stage 2: 8g, stage 3: 8g, stage 4: 0g, stage 5: 0g, stage 6: 0g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 0 | 0 |
| Jogador 2 | 0 | 0 |
| Jogador 3 | 2 | 0 |
| Jogador 4 | 2 | 0 |
| Jogador 5 | 0 | 0 |
| Jogador 6 | 0 | 0 |
| Jogador 7 | 4 | 0 |
| Jogador 8 | 4 | 0 |

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 49 | 24 | 21 | 4 | 0.0176 | -0.1051 | 0.0051 | 0.3702 | 0.0125 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: CRAFT_AND_EQUIP: Δ 0.0700 (3 ações), MOVE_BOARD: Δ 0.0142 (46 ações)
| Jogador 2 | 37 | 16 | 19 | 2 | 0.0000 | -0.6963 | 0.0000 | 0.3821 | 0.0000 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: MOVE_BOARD: Δ 0.0000 (37 ações)
| Jogador 3 | 72 | 24 | 23 | 25 | 0.0056 | -0.1930 | 0.0003 | 0.3882 | 0.0053 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ 0.0009 (12 ações), BUY_XP: Δ 0.0303 (2 ações), CRAFT_AND_EQUIP: Δ 0.0000 (2 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ -0.0023 (45 ações), MOVE_BOARD: Δ 0.1452 (3 ações), PASS: Δ 0.0000 (6 ações)
| Jogador 4 | 51 | 8 | 6 | 37 | 0.0147 | 0.0751 | 0.0076 | 0.3469 | 0.0071 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ 0.0035 (12 ações), BUY_XP: Δ 0.0000 (2 ações), CRAFT_AND_EQUIP: Δ 0.0283 (3 ações), MOVE_BENCH: Δ 0.0215 (5 ações), MOVE_BOARD: Δ 0.0739 (7 ações), PASS: Δ 0.0000 (22 ações)
| Jogador 5 | 41 | 21 | 18 | 2 | -0.0000 | -0.0989 | 0.0000 | 0.2734 | -0.0000 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: MOVE_BOARD: Δ -0.0000 (41 ações)
| Jogador 6 | 45 | 19 | 23 | 3 | 0.0000 | -0.7044 | 0.0000 | 0.3769 | 0.0000 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: MOVE_BOARD: Δ 0.0000 (45 ações)
| Jogador 7 | 51 | 24 | 18 | 9 | 0.0167 | -0.0863 | 0.0025 | 0.4311 | 0.0142 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY_XP: Δ 0.0000 (4 ações), CRAFT_AND_EQUIP: Δ 0.0602 (3 ações), MOVE_BOARD: Δ 0.0153 (44 ações)
| Jogador 8 | 69 | 33 | 24 | 12 | 0.0024 | -0.0925 | 0.0000 | 0.4066 | 0.0024 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY_XP: Δ 0.0000 (4 ações), CRAFT_AND_EQUIP: Δ 0.0694 (3 ações), MOVE_BOARD: Δ -0.0007 (62 ações)
- Jogador 1 — rounds avaliados: 30; correlação estrutural/combate: -0.270; posicional/combate: -0.256.
- Jogador 1 — combate positive: score estrutural prévio -0.155
  score posicional prévio 0.306
- Jogador 1 — combate negative: score estrutural prévio -0.081
  score posicional prévio 0.426
- Jogador 2 — rounds avaliados: 24; correlação estrutural/combate: 0.252; posicional/combate: -0.274.
- Jogador 2 — combate positive: sem amostra estrutural prévia
- Jogador 2 — combate negative: score estrutural prévio -0.689
  score posicional prévio 0.459
- Jogador 3 — rounds avaliados: 40; correlação estrutural/combate: 0.241; posicional/combate: 0.019.
- Jogador 3 — combate positive: score estrutural prévio -0.140
  score posicional prévio 0.396
- Jogador 3 — combate negative: score estrutural prévio -0.241
  score posicional prévio 0.439
- Jogador 4 — rounds avaliados: 40; correlação estrutural/combate: 0.149; posicional/combate: 0.159.
- Jogador 4 — combate positive: score estrutural prévio 0.105
  score posicional prévio 0.350
- Jogador 4 — combate negative: sem amostra estrutural prévia
- Jogador 5 — rounds avaliados: 26; correlação estrutural/combate: -0.049; posicional/combate: -0.059.
- Jogador 5 — combate positive: score estrutural prévio -0.128
  score posicional prévio 0.208
- Jogador 5 — combate negative: score estrutural prévio -0.099
  score posicional prévio 0.249
- Jogador 6 — rounds avaliados: 28; correlação estrutural/combate: 0.113; posicional/combate: 0.001.
- Jogador 6 — combate positive: score estrutural prévio -0.684
  score posicional prévio 0.750
- Jogador 6 — combate negative: score estrutural prévio -0.675
  score posicional prévio 0.484
- Jogador 7 — rounds avaliados: 31; correlação estrutural/combate: 0.028; posicional/combate: 0.112.
- Jogador 7 — combate positive: score estrutural prévio -0.080
  score posicional prévio 0.495
- Jogador 7 — combate negative: score estrutural prévio -0.087
  score posicional prévio 0.421
- Jogador 8 — rounds avaliados: 38; correlação estrutural/combate: -0.136; posicional/combate: -0.102.
- Jogador 8 — combate positive: score estrutural prévio -0.110
  score posicional prévio 0.385
- Jogador 8 — combate negative: score estrutural prévio -0.062
  score posicional prévio 0.451

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 78 | OK (78) | 3 | 0 | 0 | 8 | 3 | 0 |
- Jogador 1 — IDs equipados observados: TFT_Item_Morellonomicon, TFT_Item_Quicksilver, TFT_Item_SpearOfShojin; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 60 | OK (60) | 0 | 0 | 0 | 11 | 0 | 0 |
- Jogador 2 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 2 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 3 | 111 | OK (111) | 2 | 2 | 0 | 10 | 4 | 1 |
- Jogador 3 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_Deathblade, TFT_Item_GuinsoosRageblade, TFT_Item_Redemption; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 2 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 91 | OK (91) | 3 | 0 | 2 | 8 | 3 | 2 |
- Jogador 4 — IDs equipados observados: TFT_Item_AdaptiveHelm, TFT_Item_InfinityEdge, TFT_Item_Leviathan; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 66 | OK (66) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 5 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
- Jogador 5 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 6 | 72 | OK (72) | 0 | 0 | 0 | 14 | 0 | 0 |
- Jogador 6 — IDs equipados observados: nenhum observado; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 0 (conversões observadas: 0); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
- Jogador 6 — revisão de conversão: componentes foram observados, mas nenhuma ação de craft/equip foi registrada; isso não prova receita viável.
| Jogador 7 | 81 | OK (81) | 3 | 0 | 0 | 8 | 3 | 0 |
- Jogador 7 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_Quicksilver, TFT_Item_RedBuff; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow.
| Jogador 8 | 106 | OK (106) | 3 | 0 | 1 | 8 | 3 | 1 |
- Jogador 8 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_LastWhisper, TFT_Item_Redemption; eventos: COMPONENT_LOOT_GRANTED: 31.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 3 (conversões observadas: 1); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.234 | 0.000 |
| Jogador 1 | 1-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.028 | 0.000 |
| Jogador 1 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | 0.176 | 0.000 |
| Jogador 1 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | 0.006 | 0.000 |
| Jogador 1 | 2-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 17 | 0 | 4 → 4 | -0.029 | -1.180 |
| Jogador 1 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 24 | 0 | 4 → 4 | -0.144 | 0.780 |
| Jogador 1 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 33 | 0 | 4 → 4 | 0.130 | 0.780 |
| Jogador 1 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 33 → 42 | 0 | 4 → 4 | -0.162 | 0.000 |
| Jogador 1 | 2-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 42 → 53 | 0 | 4 → 5 | 0.049 | 1.171 |
| Jogador 1 | 2-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 53 → 63 | 0 | 5 → 5 | 0.042 | -1.236 |
| Jogador 1 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 63 → 73 | 0 | 5 → 5 | 0.182 | 0.000 |
| Jogador 1 | 3-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 73 → 84 | 0 | 5 → 5 | 0.000 | -1.243 |
| Jogador 1 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 84 → 95 | 0 | 5 → 5 | 0.070 | -0.958 |
| Jogador 1 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 95 → 106 | 0 | 5 → 5 | -0.343 | 1.327 |
| Jogador 1 | 3-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 106 → 116 | 0 | 5 → 5 | 0.347 | 0.000 |
| Jogador 1 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 116 → 126 | 0 | 5 → 5 | 0.016 | -0.971 |
| Jogador 1 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 126 → 137 | 0 | 5 → 5 | 0.019 | 0.885 |
| Jogador 1 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 137 → 147 | 0 | 5 → 5 | -0.229 | 0.000 |
| Jogador 1 | 4-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 147 → 159 | 0 | 5 → 6 | 0.292 | 1.357 |
| Jogador 1 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 159 → 169 | 0 | 6 → 6 | -0.037 | -0.846 |
| Jogador 1 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 169 → 180 | 0 | 6 → 6 | -0.157 | -0.983 |
| Jogador 1 | 4-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 180 → 191 | 0 | 6 → 6 | -0.083 | 0.000 |
| Jogador 1 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 191 → 202 | 0 | 6 → 6 | 0.019 | 0.905 |
| Jogador 1 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 202 → 214 | 0 | 6 → 6 | 0.074 | 0.905 |
| Jogador 1 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 214 → 225 | 0 | 6 → 6 | -0.019 | 0.000 |
| Jogador 1 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 225 → 235 | 0 | 6 → 6 | 0.157 | -1.000 |
| Jogador 1 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 235 → 246 | 0 | 6 → 6 | 0.000 | -0.892 |
| Jogador 1 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 246 → 257 | 0 | 6 → 6 | -0.231 | -0.892 |
| Jogador 1 | 5-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 257 → 268 | 0 | 6 → 6 | -0.019 | 0.000 |
| Jogador 1 | 5-5 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 268 → 268 | 0 | 6 → 6 | 0.078 | -1.000 |
- Jogador 1 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 24 ações e piorou em 23.
- Jogador 1 — estado final: ouro 268, nível 6, vida 2.0, colocação 5.
| Jogador 2 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.019 | 0.000 |
| Jogador 2 | 1-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.047 | 0.000 |
| Jogador 2 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | -0.130 | 0.000 |
| Jogador 2 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | -0.153 | 0.000 |
| Jogador 2 | 2-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 17 | 0 | 4 → 4 | 0.177 | -1.124 |
| Jogador 2 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 24 | 0 | 4 → 4 | 0.045 | -0.749 |
| Jogador 2 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 32 | 0 | 4 → 4 | -0.065 | -0.749 |
| Jogador 2 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 32 → 41 | 0 | 4 → 4 | 0.065 | 0.000 |
| Jogador 2 | 2-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 41 → 51 | 0 | 4 → 5 | 0.158 | -1.124 |
| Jogador 2 | 2-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 51 → 63 | 0 | 5 → 5 | -0.097 | -1.343 |
| Jogador 2 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 63 → 75 | 0 | 5 → 5 | -0.345 | 0.000 |
| Jogador 2 | 3-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 75 → 88 | 0 | 5 → 5 | 0.443 | -1.243 |
| Jogador 2 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 88 → 101 | 0 | 5 → 5 | -0.093 | -0.829 |
| Jogador 2 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 101 → 114 | 0 | 5 → 5 | -0.233 | -1.438 |
| Jogador 2 | 3-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 114 → 127 | 0 | 5 → 5 | 0.136 | 0.000 |
| Jogador 2 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 127 → 140 | 0 | 5 → 5 | -0.118 | -0.829 |
| Jogador 2 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 140 → 153 | 0 | 5 → 5 | 0.146 | -0.829 |
| Jogador 2 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 153 → 166 | 0 | 5 → 5 | -0.047 | 0.000 |
| Jogador 2 | 4-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 166 → 179 | 0 | 5 → 6 | 0.102 | -1.475 |
| Jogador 2 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 179 → 192 | 0 | 6 → 6 | 0.102 | -0.846 |
| Jogador 2 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 192 → 205 | 0 | 6 → 6 | -0.065 | -0.846 |
| Jogador 2 | 4-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 205 → 218 | 0 | 6 → 6 | 0.097 | 0.000 |
| Jogador 2 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 218 → 231 | 0 | 6 → 6 | -0.093 | -0.846 |
| Jogador 2 | 4-6 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 231 → 231 | 0 | 6 → 6 | 0.072 | -0.846 |
- Jogador 2 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 17 ações e piorou em 23.
- Jogador 2 — estado final: ouro 231, nível 6, vida 5.0, colocação 8.
| Jogador 3 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.226 | 0.000 |
| Jogador 3 | 1-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.028 | 0.000 |
| Jogador 3 | 1-3 | 3 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 7% | 4 → 5 | 2 | 3 → 3 | 0.050 | 0.000 |
| Jogador 3 | 1-4 | 3 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 7% → 7% | 5 → 4 | 5 | 3 → 4 | -0.010 | 0.000 |
| Jogador 3 | 2-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 4 → 10 | 0 | 4 → 4 | 0.043 | 1.306 |
| Jogador 3 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 10 → 18 | 0 | 4 → 4 | 0.000 | 0.871 |
| Jogador 3 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 18 → 22 | 4 | 4 → 5 | 0.128 | 0.871 |
| Jogador 3 | 2-4 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 22 → 26 | 3 | 5 → 5 | -0.046 | 0.000 |
| Jogador 3 | 2-5 | 2 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 26 → 32 | 3 | 5 → 5 | 0.050 | 1.427 |
| Jogador 3 | 2-6 | 2 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 32 → 41 | 2 | 5 → 5 | 0.000 | 1.427 |
| Jogador 3 | 2-7 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 41 → 48 | 3 | 5 → 5 | 0.000 | 0.000 |
| Jogador 3 | 3-1 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 48 → 54 | 3 | 5 → 5 | 0.000 | -1.294 |
| Jogador 3 | 3-2 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 54 → 65 | 0 | 5 → 5 | 0.000 | 1.525 |
| Jogador 3 | 3-3 | 2 | 0.000 | 8.000 | 0 → 0 | 0 → 0 | 18% → 18% | 65 → 73 | 4 | 5 → 5 | -0.102 | 1.525 |
| Jogador 3 | 3-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 18% | 73 → 84 | 0 | 5 → 6 | 0.000 | 0.000 |
| Jogador 3 | 3-5 | 3 | 4.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 21% | 84 → 92 | 4 | 6 → 6 | 0.003 | 1.028 |
| Jogador 3 | 3-6 | 3 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 21% → 21% | 92 → 101 | 3 | 6 → 6 | 0.000 | 1.028 |
| Jogador 3 | 3-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 101 → 112 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 4-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 112 → 125 | 0 | 6 → 6 | 0.000 | 1.556 |
| Jogador 3 | 4-2 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 1 | 21% → 21% | 125 → 130 | 5 | 6 → 6 | 0.000 | -0.892 |
| Jogador 3 | 4-3 | 3 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 130 → 141 | 0 | 6 → 6 | 0.005 | 1.037 |
| Jogador 3 | 4-4 | 2 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 141 → 151 | 0 | 6 → 6 | 0.012 | 0.000 |
| Jogador 3 | 4-5 | 3 | -4.000 | 4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 151 → 161 | 0 | 6 → 6 | 0.013 | -0.921 |
| Jogador 3 | 4-6 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 161 → 172 | 0 | 6 → 6 | -0.001 | 1.037 |
| Jogador 3 | 4-7 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 172 → 182 | 0 | 6 → 6 | 0.028 | 0.000 |
| Jogador 3 | 5-1 | 3 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 21% | 182 → 194 | 0 | 6 → 6 | 0.011 | 1.057 |
| Jogador 3 | 5-2 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 194 → 204 | 0 | 6 → 6 | -0.074 | -0.967 |
| Jogador 3 | 5-3 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 204 → 215 | 0 | 6 → 6 | 0.032 | 1.057 |
| Jogador 3 | 5-4 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 215 → 225 | 0 | 6 → 6 | -0.018 | 0.000 |
| Jogador 3 | 5-5 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 225 → 237 | 0 | 6 → 6 | 0.023 | 1.057 |
| Jogador 3 | 5-6 | 3 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 237 → 249 | 0 | 6 → 6 | -0.055 | 1.057 |
| Jogador 3 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 249 → 260 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 3 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 260 → 272 | 0 | 6 → 7 | -0.002 | 1.066 |
| Jogador 3 | 6-2 | 4 | 4.000 | -4.000 | 0 → 0 | 1 → 1 | 21% → 25% | 272 → 282 | 0 | 7 → 7 | -0.003 | -0.712 |
| Jogador 3 | 6-3 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 282 → 293 | 0 | 7 → 7 | -0.002 | 0.802 |
| Jogador 3 | 6-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 293 → 303 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 3 | 6-5 | 3 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 303 → 313 | 0 | 7 → 7 | 0.005 | -0.950 |
| Jogador 3 | 6-6 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 25% → 25% | 313 → 323 | 0 | 7 → 7 | -0.013 | 0.000 |
| Jogador 3 | 6-7 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 323 → 333 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 3 | 7-1 | 3 | -32.000 | -36.000 | 0 → 0 | 1 → 0 | 25% → 0% | 333 → 333 | 0 | 7 → 7 | -0.023 | -0.933 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 11, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 25 ações e piorou em 27.
- Jogador 3 — estado final: ouro 333, nível 7, vida 19.0, colocação 2.
| Jogador 4 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.226 | 0.000 |
| Jogador 4 | 1-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.028 | 0.000 |
| Jogador 4 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | 0.176 | 0.000 |
| Jogador 4 | 1-4 | 3 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 5 | 6 | 3 → 4 | -0.020 | 0.000 |
| Jogador 4 | 2-1 | 2 | 4.000 | -4.000 | 0 → 0 | 0 → 0 | 4% → 7% | 5 → 11 | 0 | 4 → 4 | 0.069 | 1.240 |
| Jogador 4 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 11 → 19 | 0 | 4 → 4 | -0.031 | 0.827 |
| Jogador 4 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 7% | 19 → 28 | 0 | 4 → 5 | 0.028 | 0.827 |
| Jogador 4 | 2-4 | 3 | 8.000 | 0.000 | 0 → 0 | 0 → 0 | 7% → 11% | 28 → 32 | 4 | 5 → 5 | -0.066 | 0.000 |
| Jogador 4 | 2-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 32 → 37 | 4 | 5 → 5 | 0.000 | 1.306 |
| Jogador 4 | 2-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 11% | 37 → 48 | 0 | 5 → 5 | 0.000 | 1.306 |
| Jogador 4 | 2-7 | 2 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 11% → 14% | 48 → 56 | 3 | 5 → 5 | -0.006 | 0.000 |
| Jogador 4 | 3-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 56 → 70 | 0 | 5 → 5 | 0.000 | 1.383 |
| Jogador 4 | 3-2 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 18% | 70 → 81 | 3 | 5 → 5 | 0.021 | 1.017 |
| Jogador 4 | 3-3 | 2 | 0.000 | 6.000 | 0 → 0 | 0 → 0 | 18% → 18% | 81 → 92 | 3 | 5 → 5 | 0.051 | 1.525 |
| Jogador 4 | 3-4 | 2 | 0.000 | 4.000 | 0 → 0 | 0 → 0 | 18% → 18% | 92 → 103 | 2 | 5 → 6 | 0.008 | 0.000 |
| Jogador 4 | 3-5 | 3 | 6.000 | 0.000 | 0 → 0 | 0 → 0 | 18% → 21% | 103 → 114 | 3 | 6 → 6 | 0.047 | 1.028 |
| Jogador 4 | 3-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 21% → 21% | 114 → 128 | 0 | 6 → 6 | 0.000 | 1.542 |
| Jogador 4 | 3-7 | 3 | 0.000 | 10.000 | 0 → 0 | 0 → 1 | 21% → 21% | 128 → 136 | 5 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 4-1 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 136 → 150 | 0 | 6 → 6 | 0.000 | 1.556 |
| Jogador 4 | 4-2 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 150 → 164 | 0 | 6 → 6 | 0.000 | 1.425 |
| Jogador 4 | 4-3 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 164 → 178 | 0 | 6 → 6 | 0.000 | 1.556 |
| Jogador 4 | 4-4 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 178 → 191 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 4-5 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 191 → 205 | 0 | 6 → 6 | 0.000 | 1.467 |
| Jogador 4 | 4-6 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 205 → 219 | 0 | 6 → 6 | 0.000 | 1.556 |
| Jogador 4 | 4-7 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 219 → 232 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 5-1 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 232 → 246 | 0 | 6 → 6 | 0.000 | 1.586 |
| Jogador 4 | 5-2 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 246 → 260 | 0 | 6 → 6 | 0.000 | 1.528 |
| Jogador 4 | 5-3 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 260 → 274 | 0 | 6 → 6 | 0.000 | 1.586 |
| Jogador 4 | 5-4 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 274 → 287 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 5-5 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 287 → 301 | 0 | 6 → 6 | 0.000 | 1.586 |
| Jogador 4 | 5-6 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 301 → 315 | 0 | 6 → 6 | 0.000 | 1.586 |
| Jogador 4 | 5-7 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 315 → 328 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 4 | 6-1 | 3 | 0.000 | 8.000 | 0 → 0 | 1 → 1 | 21% → 21% | 328 → 337 | 4 | 6 → 7 | 0.008 | 0.000 |
| Jogador 4 | 6-2 | 3 | 6.000 | -6.000 | 0 → 0 | 1 → 1 | 21% → 25% | 337 → 351 | 0 | 7 → 7 | -0.011 | 1.012 |
| Jogador 4 | 6-3 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 351 → 364 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 4 | 6-4 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 364 → 377 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 4 | 6-5 | 3 | 0.000 | 6.000 | 0 → 0 | 1 → 1 | 25% → 25% | 377 → 388 | 3 | 7 → 7 | 0.000 | 1.012 |
| Jogador 4 | 6-6 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 388 → 402 | 0 | 7 → 7 | 0.000 | 1.603 |
| Jogador 4 | 6-7 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 402 → 415 | 0 | 7 → 7 | 0.000 | 0.000 |
| Jogador 4 | 7-1 | 2 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 25% → 25% | 415 → 416 | 0 | 7 → 7 | 0.000 | 1.510 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 11, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 10 ações e piorou em 8.
- Jogador 4 — estado final: ouro 416, nível 7, vida 100.0, colocação 1.
| Jogador 5 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.228 | 0.000 |
| Jogador 5 | 1-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.028 | 0.000 |
| Jogador 5 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | 0.182 | 0.000 |
| Jogador 5 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | 0.014 | 0.000 |
| Jogador 5 | 2-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 18 | 0 | 4 → 4 | -0.050 | 1.171 |
| Jogador 5 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 18 → 26 | 0 | 4 → 4 | -0.144 | 0.764 |
| Jogador 5 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 26 → 33 | 0 | 4 → 4 | 0.130 | -0.824 |
| Jogador 5 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 33 → 41 | 0 | 4 → 4 | -0.130 | 0.000 |
| Jogador 5 | 2-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 41 → 51 | 0 | 4 → 5 | 0.042 | 1.171 |
| Jogador 5 | 2-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 51 → 61 | 0 | 5 → 5 | -0.069 | -1.124 |
| Jogador 5 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 61 → 71 | 0 | 5 → 5 | 0.252 | 0.000 |
| Jogador 5 | 3-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 71 → 82 | 0 | 5 → 5 | -0.252 | -1.243 |
| Jogador 5 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 82 → 93 | 0 | 5 → 5 | 0.176 | -0.958 |
| Jogador 5 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 93 → 104 | 0 | 5 → 5 | 0.029 | -1.438 |
| Jogador 5 | 3-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 104 → 115 | 0 | 5 → 5 | -0.050 | 0.000 |
| Jogador 5 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 115 → 126 | 0 | 5 → 5 | 0.000 | 0.885 |
| Jogador 5 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 126 → 136 | 0 | 5 → 5 | 0.014 | -0.829 |
| Jogador 5 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 136 → 146 | 0 | 5 → 5 | -0.028 | 0.000 |
| Jogador 5 | 4-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 146 → 157 | 0 | 5 → 6 | 0.062 | -1.269 |
| Jogador 5 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 157 → 168 | 0 | 6 → 6 | -0.204 | 0.905 |
| Jogador 5 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 168 → 178 | 0 | 6 → 6 | 0.014 | -0.983 |
| Jogador 5 | 4-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 178 → 188 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 5 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 188 → 199 | 0 | 6 → 6 | 0.176 | -0.846 |
| Jogador 5 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 199 → 210 | 0 | 6 → 6 | -0.130 | -0.983 |
| Jogador 5 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 210 → 221 | 0 | 6 → 6 | 0.135 | 0.000 |
| Jogador 5 | 5-1 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 221 → 221 | 0 | 6 → 6 | -0.134 | -1.000 |
- Jogador 5 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 22 ações e piorou em 19.
- Jogador 5 — estado final: ouro 221, nível 6, vida 14.0, colocação 7.
| Jogador 6 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.025 | 0.000 |
| Jogador 6 | 1-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.047 | 0.000 |
| Jogador 6 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | -0.130 | 0.000 |
| Jogador 6 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | -0.034 | 0.000 |
| Jogador 6 | 2-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 17 | 0 | 4 → 4 | 0.000 | -1.236 |
| Jogador 6 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 24 | 0 | 4 → 4 | 0.045 | -0.787 |
| Jogador 6 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 32 | 0 | 4 → 4 | -0.065 | -0.749 |
| Jogador 6 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 32 → 41 | 0 | 4 → 4 | 0.065 | 0.000 |
| Jogador 6 | 2-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 41 → 51 | 0 | 4 → 5 | 0.116 | -1.124 |
| Jogador 6 | 2-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 51 → 63 | 0 | 5 → 5 | -0.056 | -1.124 |
| Jogador 6 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 63 → 75 | 0 | 5 → 5 | -0.345 | 0.000 |
| Jogador 6 | 3-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 75 → 86 | 0 | 5 → 5 | 0.443 | 1.327 |
| Jogador 6 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 86 → 96 | 0 | 5 → 5 | -0.093 | -0.829 |
| Jogador 6 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 96 → 107 | 0 | 5 → 5 | -0.097 | -1.243 |
| Jogador 6 | 3-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 107 → 118 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 6 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 118 → 129 | 0 | 5 → 5 | 0.045 | -0.829 |
| Jogador 6 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 129 → 140 | 0 | 5 → 5 | 0.065 | -0.971 |
| Jogador 6 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 140 → 151 | 0 | 5 → 5 | -0.130 | 0.000 |
| Jogador 6 | 4-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 151 → 163 | 0 | 5 → 6 | 0.102 | -1.269 |
| Jogador 6 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 163 → 176 | 0 | 6 → 6 | 0.037 | -0.846 |
| Jogador 6 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 176 → 187 | 0 | 6 → 6 | 0.065 | 0.905 |
| Jogador 6 | 4-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 187 → 197 | 0 | 6 → 6 | 0.000 | 0.000 |
| Jogador 6 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 197 → 207 | 0 | 6 → 6 | -0.093 | -0.846 |
| Jogador 6 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 207 → 218 | 0 | 6 → 6 | 0.065 | -0.846 |
| Jogador 6 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 218 → 229 | 0 | 6 → 6 | -0.130 | 0.000 |
| Jogador 6 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 229 → 240 | 0 | 6 → 6 | 0.028 | 0.000 |
| Jogador 6 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 240 → 251 | 0 | 6 → 6 | 0.082 | -0.892 |
| Jogador 6 | 5-3 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 251 → 251 | 0 | 6 → 6 | 0.028 | -1.000 |
- Jogador 6 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 20 ações e piorou em 27.
- Jogador 6 — estado final: ouro 251, nível 6, vida 6.0, colocação 6.
| Jogador 7 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.226 | 0.000 |
| Jogador 7 | 1-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.028 | 0.000 |
| Jogador 7 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | 0.176 | 0.000 |
| Jogador 7 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | 0.006 | 0.000 |
| Jogador 7 | 2-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 18 | 0 | 4 → 4 | 0.000 | 1.171 |
| Jogador 7 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 18 → 24 | 0 | 4 → 4 | -0.020 | -0.824 |
| Jogador 7 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 28 | 4 | 4 → 5 | 0.060 | 0.780 |
| Jogador 7 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 28 → 35 | 0 | 5 → 5 | -0.176 | 0.000 |
| Jogador 7 | 2-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 35 → 43 | 0 | 5 → 5 | 0.236 | -1.236 |
| Jogador 7 | 2-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 43 → 53 | 0 | 5 → 5 | 0.083 | 1.171 |
| Jogador 7 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 53 → 63 | 0 | 5 → 5 | -0.032 | 0.000 |
| Jogador 7 | 3-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 63 → 75 | 0 | 5 → 5 | 0.000 | 1.327 |
| Jogador 7 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 75 → 79 | 8 | 5 → 6 | 0.000 | 0.885 |
| Jogador 7 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 79 → 85 | 4 | 6 → 6 | 0.000 | -1.243 |
| Jogador 7 | 3-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 85 → 95 | 0 | 6 → 6 | -0.343 | 0.000 |
| Jogador 7 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 95 → 106 | 0 | 6 → 6 | 0.231 | -0.971 |
| Jogador 7 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 106 → 117 | 0 | 6 → 6 | 0.016 | 0.885 |
| Jogador 7 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 117 → 127 | 0 | 6 → 6 | -0.034 | 0.000 |
| Jogador 7 | 4-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 127 → 137 | 0 | 6 → 6 | -0.375 | -1.475 |
| Jogador 7 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 137 → 148 | 0 | 6 → 6 | 0.074 | 0.905 |
| Jogador 7 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 148 → 158 | 0 | 6 → 6 | 0.213 | -0.846 |
| Jogador 7 | 4-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 158 → 168 | 0 | 6 → 6 | -0.319 | 0.000 |
| Jogador 7 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 168 → 179 | 0 | 6 → 6 | -0.037 | 0.905 |
| Jogador 7 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 179 → 189 | 0 | 6 → 6 | -0.019 | -0.983 |
| Jogador 7 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 189 → 199 | 0 | 6 → 6 | 0.074 | 0.000 |
| Jogador 7 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 199 → 210 | 0 | 6 → 6 | 0.210 | -0.892 |
| Jogador 7 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 210 → 221 | 0 | 6 → 6 | -0.053 | 0.950 |
| Jogador 7 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 221 → 231 | 0 | 6 → 6 | -0.231 | -1.000 |
| Jogador 7 | 5-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 231 → 241 | 0 | 6 → 7 | -0.019 | 0.000 |
| Jogador 7 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 241 → 251 | 0 | 7 → 7 | 0.231 | 0.000 |
| Jogador 7 | 5-6 | 3 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 251 → 251 | 0 | 7 → 7 | -0.156 | -1.000 |
- Jogador 7 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 24 ações e piorou em 20.
- Jogador 7 — estado final: ouro 251, nível 7, vida 10.0, colocação 4.
| Jogador 8 | 1-1 | 1 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.226 | 0.000 |
| Jogador 8 | 1-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 2 → 4 | 0 | 3 → 3 | 0.028 | 0.000 |
| Jogador 8 | 1-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 4 → 7 | 0 | 3 → 3 | 0.176 | 0.000 |
| Jogador 8 | 1-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 7 → 11 | 0 | 3 → 4 | 0.020 | 0.000 |
| Jogador 8 | 2-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 11 → 17 | 0 | 4 → 4 | -0.050 | -1.124 |
| Jogador 8 | 2-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 17 → 24 | 0 | 4 → 4 | 0.014 | -0.732 |
| Jogador 8 | 2-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 24 → 32 | 0 | 4 → 4 | -0.028 | -0.787 |
| Jogador 8 | 2-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 32 → 41 | 0 | 4 → 4 | 0.042 | 0.000 |
| Jogador 8 | 2-5 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 41 → 51 | 0 | 4 → 5 | 0.104 | -1.343 |
| Jogador 8 | 2-6 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 51 → 57 | 4 | 5 → 5 | 0.000 | 1.171 |
| Jogador 8 | 2-7 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 57 → 63 | 4 | 5 → 5 | 0.000 | 0.000 |
| Jogador 8 | 3-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 63 → 75 | 0 | 5 → 5 | 0.000 | 1.327 |
| Jogador 8 | 3-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 75 → 79 | 8 | 5 → 6 | 0.000 | 0.885 |
| Jogador 8 | 3-3 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 79 → 91 | 0 | 6 → 6 | -0.032 | 1.327 |
| Jogador 8 | 3-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 91 → 102 | 0 | 6 → 6 | -0.343 | 0.000 |
| Jogador 8 | 3-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 102 → 115 | 0 | 6 → 6 | 0.231 | 0.885 |
| Jogador 8 | 3-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 115 → 125 | 0 | 6 → 6 | 0.016 | -0.971 |
| Jogador 8 | 3-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 125 → 135 | 0 | 6 → 6 | -0.034 | 0.000 |
| Jogador 8 | 4-1 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 135 → 146 | 0 | 6 → 6 | -0.375 | 1.357 |
| Jogador 8 | 4-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 146 → 158 | 0 | 6 → 6 | 0.074 | 0.905 |
| Jogador 8 | 4-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 158 → 170 | 0 | 6 → 6 | 0.000 | 0.905 |
| Jogador 8 | 4-4 | 2 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 170 → 181 | 0 | 6 → 6 | 0.056 | 0.000 |
| Jogador 8 | 4-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 181 → 193 | 0 | 6 → 6 | -0.093 | 0.905 |
| Jogador 8 | 4-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 193 → 206 | 0 | 6 → 6 | 0.019 | 0.905 |
| Jogador 8 | 4-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 206 → 218 | 0 | 6 → 6 | 0.056 | 0.000 |
| Jogador 8 | 5-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 218 → 232 | 0 | 6 → 6 | 0.210 | 0.950 |
| Jogador 8 | 5-2 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 232 → 246 | 0 | 6 → 6 | -0.053 | 0.950 |
| Jogador 8 | 5-3 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 246 → 260 | 0 | 6 → 6 | -0.231 | 0.950 |
| Jogador 8 | 5-4 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 260 → 273 | 0 | 6 → 7 | -0.019 | 0.000 |
| Jogador 8 | 5-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 273 → 283 | 0 | 7 → 7 | 0.231 | -1.000 |
| Jogador 8 | 5-6 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 283 → 294 | 0 | 7 → 7 | 0.090 | -1.000 |
| Jogador 8 | 5-7 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 294 → 305 | 0 | 7 → 7 | -0.210 | 0.000 |
| Jogador 8 | 6-1 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 305 → 316 | 0 | 7 → 7 | -0.093 | -1.000 |
| Jogador 8 | 6-2 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 316 → 327 | 0 | 7 → 7 | 0.069 | 0.000 |
| Jogador 8 | 6-3 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 327 → 338 | 0 | 7 → 7 | 0.130 | -0.750 |
| Jogador 8 | 6-4 | 4 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 338 → 349 | 0 | 7 → 7 | -0.213 | 0.000 |
| Jogador 8 | 6-5 | 3 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 4% | 349 → 360 | 0 | 7 → 7 | 0.250 | 0.000 |
| Jogador 8 | 6-6 | 4 | -2.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 0% | 360 → 360 | 0 | 7 → 7 | -0.131 | -0.750 |
- Jogador 8 — valor marginal das compras: nenhuma compra classificada; mudanças de composição: 0; posicionamento melhorou em 34 ações e piorou em 25.
- Jogador 8 — estado final: ouro 360, nível 7, vida 2.0, colocação 3.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **0**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


## Ciclo de vida de compras, unidades e custo de oportunidade

| Jogador | Compras executadas | Compras inconclusivas/falhas | Vendas executadas | Rollbacks explícitos | Transições de unidade | Anomalias |
|---|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 0 | 0 | 0 | 0 | 46 | 0 |
- Jogador 1 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (3, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (4, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (5, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (6, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (6, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (7, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (7, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (8, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (8, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (9, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (10, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (11, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (14, step 33): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (15, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (16, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (16, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (17, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (17, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (18, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (18, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (19, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (20, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (20, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (21, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (21, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (22, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (23, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (23, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (24, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (24, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (25, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (25, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (26, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (26, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (27, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (27, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (28, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (28, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (29, step 74): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (29, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (30, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 1 — MOVE_BOARD (30, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 2 | 0 | 0 | 0 | 0 | 37 | 0 |
- Jogador 2 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (3, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (4, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (5, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (6, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (6, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (7, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (7, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (8, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (9, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (10, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (11, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (12, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (13, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (13, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (14, step 33): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (15, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (16, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (16, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (17, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (17, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (18, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (18, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (19, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (20, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (20, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (21, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (21, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (22, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (23, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (23, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (24, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 2 — MOVE_BOARD (24, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 3 | 12 | 0 | 0 | 0 | 100 | 0 |
- Jogador 3 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (3, step 5): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (4, step 8): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — BUY (4, step 9): ouro gasto realizado=1.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (5, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY_XP (7, step 16): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-6.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BOARD (7, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (8, step 19): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (8, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (9, step 22): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (10, step 24): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (11, step 26): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (12, step 28): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (14, step 33): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (16, step 37): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (16, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (17, step 40): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (20, step 48): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — BUY (20, step 49): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (21, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (21, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (22, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (23, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (23, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (24, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (24, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (25, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (25, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (26, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (26, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (27, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (27, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (28, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (28, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (29, step 74): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (29, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (30, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (30, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (31, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (31, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (32, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (32, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (33, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (34, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (34, step 90): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (35, step 93): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (35, step 94): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (35, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (36, step 97): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (36, step 98): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (36, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (37, step 101): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (37, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (38, step 104): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (38, step 105): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (38, step 106): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (39, step 108): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (39, step 109): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (39, step 110): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 3 — MOVE_BENCH (40, step 113): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 4 | 12 | 0 | 0 | 0 | 25 | 0 |
- Jogador 4 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (3, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (4, step 8): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-2.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 4 — BUY (4, step 9): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (5, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (6, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (6, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (8, step 19): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (8, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY_XP (9, step 22): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BOARD (10, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (11, step 26): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (13, step 30): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (13, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (14, step 33): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (15, step 35): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (16, step 37): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (16, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (18, step 43): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (18, step 44): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (33, step 86): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (33, step 87): ouro gasto realizado=2.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — MOVE_BENCH (34, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 4 — BUY (37, step 101): ouro gasto realizado=3.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 5 | 0 | 0 | 0 | 0 | 41 | 0 |
- Jogador 5 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (3, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (4, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (5, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (6, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (6, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (7, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (7, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (8, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (8, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (9, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (10, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (11, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (12, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (13, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (13, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (14, step 33): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (15, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (16, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (16, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (17, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (17, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (18, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (18, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (19, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (20, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (20, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (21, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (21, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (22, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (23, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (23, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (24, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (24, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (25, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (25, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (26, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 5 — MOVE_BOARD (26, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 6 | 0 | 0 | 0 | 0 | 45 | 0 |
- Jogador 6 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (3, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (4, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (5, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (6, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (6, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (7, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (7, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (8, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (8, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (9, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (10, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (11, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (12, step 28): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (13, step 30): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (13, step 31): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (14, step 33): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (15, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (16, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (16, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (17, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (17, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (18, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (18, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (19, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (20, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (20, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (21, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (21, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (22, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (23, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (23, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (24, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (24, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (25, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (25, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (26, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (26, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (27, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (27, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (28, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 6 — MOVE_BOARD (28, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 7 | 0 | 0 | 0 | 0 | 44 | 0 |
- Jogador 7 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (3, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (4, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (6, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (6, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (7, step 17): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (8, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (8, step 20): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (9, step 22): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (10, step 24): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (11, step 26): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (13, step 30): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (13, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — BUY_XP (14, step 33): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (15, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (16, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (16, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (17, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (17, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (18, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (18, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (19, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (20, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (20, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (21, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (21, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (22, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (23, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (23, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (24, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (24, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (25, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (25, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (26, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (26, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (27, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (27, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (28, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (28, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (29, step 74): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (29, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (30, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (30, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (31, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 7 — MOVE_BOARD (31, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
| Jogador 8 | 0 | 0 | 0 | 0 | 62 | 0 |
- Jogador 8 — MOVE_BOARD (2, step 2): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (2, step 3): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (3, step 5): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (3, step 6): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 8): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (4, step 9): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (5, step 11): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (6, step 13): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (6, step 14): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (7, step 16): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (7, step 17): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (8, step 19): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (10, step 24): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=1.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (11, step 26): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (13, step 30): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=4.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — BUY_XP (13, step 31): ouro gasto realizado=4.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=-16.0, Δ nível=1.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (14, step 33): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (15, step 35): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (16, step 37): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (16, step 38): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (17, step 40): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (17, step 41): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (18, step 43): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (18, step 44): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (19, step 46): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (20, step 48): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (20, step 49): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (21, step 51): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (21, step 52): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (22, step 54): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (23, step 56): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (23, step 57): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (24, step 59): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (24, step 60): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (25, step 62): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (25, step 63): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (26, step 65): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (26, step 66): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (27, step 68): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (27, step 69): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (28, step 71): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (28, step 72): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (29, step 74): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (29, step 75): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (30, step 77): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (30, step 78): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (31, step 80): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (31, step 81): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (32, step 83): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (32, step 84): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (33, step 86): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (33, step 87): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (34, step 89): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (34, step 90): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (34, step 91): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (35, step 93): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (35, step 94): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (35, step 95): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (36, step 97): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (36, step 98): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (36, step 99): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (37, step 101): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (37, step 102): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (38, step 104): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (38, step 105): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.
- Jogador 8 — MOVE_BOARD (38, step 106): ouro gasto realizado=0.0, ouro recuperado=None, juros observados perdidos=0.0, Δ XP=0.0, Δ nível=0.0, custo potencial=não estimado.

Custos realizados vêm de deltas observados. Custo potencial só deve ser estimado quando alternativas e premissas estiverem registradas; ausência de evidência permanece indisponível, não zero.
Identidade UUID é a referência forte. Fallback por campeão/estrela/local/slot é explicitamente fraco e não prova continuidade entre movimentos ou compactação.
Falha e rollback só são separados quando há evento explícito de rollback; sem isso o status permanece agrupado ou inconclusivo.


## Loops, indecisão e comportamento estratégico

| Jogador | Ações analisadas | Alertas | Sem mudança | Estado recorrente | Buy/sell/rebuy | Reroll sem progresso | XP/reroll | Pivots sem ganho | Pivot sem evidência nova | Troca de unidade | Plano inviável persistente |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 1 · round 10** — ações: MOVE=1.
- **Jogador 1 · round 11** — ações: MOVE=1.
- **Jogador 1 · round 14** — ações: MOVE=1.
- **Jogador 1 · round 15** — ações: MOVE=1.
- **Jogador 1 · round 16** — ações: MOVE=2.
- **Jogador 1 · round 17** — ações: MOVE=2.
- **Jogador 1 · round 18** — ações: MOVE=2.
- **Jogador 1 · round 19** — ações: MOVE=1.
- **Jogador 1 · round 2** — ações: MOVE=2.
- **Jogador 1 · round 20** — ações: MOVE=2.
- **Jogador 1 · round 21** — ações: MOVE=2.
- **Jogador 1 · round 22** — ações: MOVE=1.
- **Jogador 1 · round 23** — ações: MOVE=2.
- **Jogador 1 · round 24** — ações: MOVE=2.
- **Jogador 1 · round 25** — ações: MOVE=2.
- **Jogador 1 · round 26** — ações: MOVE=2.
- **Jogador 1 · round 27** — ações: MOVE=2.
- **Jogador 1 · round 28** — ações: MOVE=2.
- **Jogador 1 · round 29** — ações: MOVE=2.
- **Jogador 1 · round 3** — ações: MOVE=2.
- **Jogador 1 · round 30** — ações: MOVE=2.
- **Jogador 1 · round 4** — ações: MOVE=2.
- **Jogador 1 · round 5** — ações: MOVE=1.
- **Jogador 1 · round 6** — ações: MOVE=2.
- **Jogador 1 · round 7** — ações: MOVE=2.
- **Jogador 1 · round 8** — ações: MOVE=2.
- **Jogador 1 · round 9** — ações: MOVE=1.
| Jogador 2 | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 2 · round 10** — ações: MOVE=1.
- **Jogador 2 · round 11** — ações: MOVE=1.
- **Jogador 2 · round 12** — ações: MOVE=1.
- **Jogador 2 · round 13** — ações: MOVE=2.
- **Jogador 2 · round 14** — ações: MOVE=1.
- **Jogador 2 · round 15** — ações: MOVE=1.
- **Jogador 2 · round 16** — ações: MOVE=2.
- **Jogador 2 · round 17** — ações: MOVE=2.
- **Jogador 2 · round 18** — ações: MOVE=2.
- **Jogador 2 · round 19** — ações: MOVE=1.
- **Jogador 2 · round 2** — ações: MOVE=2.
- **Jogador 2 · round 20** — ações: MOVE=2.
- **Jogador 2 · round 21** — ações: MOVE=2.
- **Jogador 2 · round 22** — ações: MOVE=1.
- **Jogador 2 · round 23** — ações: MOVE=2.
- **Jogador 2 · round 24** — ações: MOVE=2.
- **Jogador 2 · round 3** — ações: MOVE=2.
- **Jogador 2 · round 4** — ações: MOVE=2.
- **Jogador 2 · round 5** — ações: MOVE=1.
- **Jogador 2 · round 6** — ações: MOVE=2.
- **Jogador 2 · round 7** — ações: MOVE=2.
- **Jogador 2 · round 8** — ações: MOVE=2.
- **Jogador 2 · round 9** — ações: MOVE=1.
| Jogador 3 | 68 | 71 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 71 | 0 |
- **Jogador 3 · round 10** — ações: BUY=1.
- **Jogador 3 · round 11** — ações: BUY=1.
- **Jogador 3 · round 12** — ações: BUY=1.
- **Jogador 3 · round 13** — ações: HOLD=1.
- **Jogador 3 · round 14** — ações: BUY=1.
- **Jogador 3 · round 15** — ações: HOLD=1.
- **Jogador 3 · round 16** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 17** — ações: BUY=1, HOLD=1.
- **Jogador 3 · round 18** — ações: HOLD=1.
- **Jogador 3 · round 19** — ações: HOLD=1.
- **Jogador 3 · round 2** — ações: MOVE=2.
- **Jogador 3 · round 20** — ações: BUY=2.
- **Jogador 3 · round 21** — ações: MOVE=2.
- **Jogador 3 · round 22** — ações: MOVE=1.
- **Jogador 3 · round 23** — ações: MOVE=2.
- **Jogador 3 · round 24** — ações: MOVE=2.
- **Jogador 3 · round 25** — ações: MOVE=2.
- **Jogador 3 · round 26** — ações: MOVE=2.
- **Jogador 3 · round 27** — ações: MOVE=2.
- **Jogador 3 · round 28** — ações: MOVE=2.
- **Jogador 3 · round 29** — ações: MOVE=2.
- **Jogador 3 · round 3** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 30** — ações: MOVE=2.
- **Jogador 3 · round 31** — ações: MOVE=2.
- **Jogador 3 · round 32** — ações: MOVE=2.
- **Jogador 3 · round 33** — ações: MOVE=1.
- **Jogador 3 · round 34** — ações: HOLD=1, MOVE=2.
- **Jogador 3 · round 35** — ações: MOVE=3.
- **Jogador 3 · round 36** — ações: MOVE=3.
- **Jogador 3 · round 37** — ações: MOVE=2.
- **Jogador 3 · round 38** — ações: MOVE=3.
- **Jogador 3 · round 39** — ações: MOVE=3.
- **Jogador 3 · round 4** — ações: BUY=1, BUY_XP=1.
- **Jogador 3 · round 40** — ações: MOVE=1.
- **Jogador 3 · round 5** — ações: MOVE=1.
- **Jogador 3 · round 7** — ações: BUY_XP=1, MOVE=1.
- **Jogador 3 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 3 · round 9** — ações: BUY=1.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 20 MOVE, step 51 MOVE, step 52 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 11 MOVE, step 54 MOVE, step 56 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 38 MOVE, step 56 MOVE, step 57 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 51 MOVE, step 52 MOVE, step 57 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 54 MOVE, step 56 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 52 MOVE, step 57 MOVE, step 59 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 59 MOVE, step 60 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 56 MOVE, step 57 MOVE, step 60 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 60 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 57 MOVE, step 59 MOVE, step 62 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 59 MOVE, step 62 MOVE, step 63 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 54 MOVE, step 63 MOVE, step 65 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 60 MOVE, step 62 MOVE, step 65 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 59 MOVE, step 60 MOVE, step 66 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 65 MOVE, step 66 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 63 MOVE, step 65 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 60 MOVE, step 66 MOVE, step 68 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 68 MOVE, step 69 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 65 MOVE, step 66 MOVE, step 69 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 66 MOVE, step 68 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 66 MOVE, step 69 MOVE, step 71 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 68 MOVE, step 71 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 62 MOVE, step 63 MOVE, step 72 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 69 MOVE, step 71 MOVE, step 74 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 63 MOVE, step 72 MOVE, step 74 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 68 MOVE, step 69 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 71 MOVE, step 74 MOVE, step 75 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 69 MOVE, step 75 MOVE, step 77 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 72 MOVE, step 74 MOVE, step 77 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 74 MOVE, step 75 MOVE, step 78 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 74 MOVE, step 77 MOVE, step 78 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 75 MOVE, step 77 MOVE, step 80 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 75 MOVE, step 78 MOVE, step 80 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 77 MOVE, step 80 MOVE, step 81 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 51 MOVE, step 81 MOVE, step 83 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 78 MOVE, step 80 MOVE, step 83 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 80 MOVE, step 83 MOVE, step 84 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 77 MOVE, step 78 MOVE, step 84 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 81 MOVE, step 83 MOVE, step 87 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 78 MOVE, step 84 MOVE, step 87 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 83 MOVE, step 87 MOVE, step 89 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 84 MOVE, step 87 MOVE, step 90 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 87 MOVE, step 89 MOVE, step 93 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 87 MOVE, step 90 MOVE, step 93 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 89 MOVE, step 93 MOVE, step 94 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 90 MOVE, step 94 MOVE, step 95 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 90 MOVE, step 93 MOVE, step 95 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 93 MOVE, step 94 MOVE, step 97 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 93 MOVE, step 95 MOVE, step 97 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 94 MOVE, step 97 MOVE, step 98 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 83 MOVE, step 84 MOVE, step 98 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 84 MOVE, step 98 MOVE, step 99 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 95 MOVE, step 97 MOVE, step 99 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 94 MOVE, step 95 MOVE, step 101 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 97 MOVE, step 99 MOVE, step 101 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 95 MOVE, step 101 MOVE, step 102 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 98 MOVE, step 99 MOVE, step 102 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 99 MOVE, step 102 MOVE, step 104 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 99 MOVE, step 101 MOVE, step 104 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 101 MOVE, step 102 MOVE, step 105 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 101 MOVE, step 104 MOVE, step 105 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 102 MOVE, step 105 MOVE, step 106 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 97 MOVE, step 98 MOVE, step 106 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 98 MOVE, step 106 MOVE, step 108 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 104 MOVE, step 105 MOVE, step 108 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 102 MOVE, step 104 MOVE, step 109 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 105 MOVE, step 108 MOVE, step 109 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 106 MOVE, step 108 MOVE, step 110 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 104 MOVE, step 109 MOVE, step 110 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 108 MOVE, step 110 MOVE, step 113 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
- **Jogador 3 · UNIT_LOCATION_OSCILLATION (MEDIUM)** — hypothesis; confiança=medium; janela=step 108 MOVE, step 109 MOVE, step 113 MOVE. A mesma unidade alternou entre tabuleiro e banco repetidamente; validar intenção tática, espaço disponível e upgrades. Custo realizado observado=indisponível.
| Jogador 4 | 48 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 4 · round 10** — ações: MOVE=1.
- **Jogador 4 · round 11** — ações: BUY=1.
- **Jogador 4 · round 13** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 14** — ações: BUY=1.
- **Jogador 4 · round 15** — ações: BUY=1.
- **Jogador 4 · round 16** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 17** — ações: HOLD=1.
- **Jogador 4 · round 18** — ações: BUY=2.
- **Jogador 4 · round 19** — ações: HOLD=1.
- **Jogador 4 · round 2** — ações: MOVE=2.
- **Jogador 4 · round 20** — ações: HOLD=1.
- **Jogador 4 · round 21** — ações: HOLD=1.
- **Jogador 4 · round 22** — ações: HOLD=1.
- **Jogador 4 · round 23** — ações: HOLD=1.
- **Jogador 4 · round 24** — ações: HOLD=1.
- **Jogador 4 · round 25** — ações: HOLD=1.
- **Jogador 4 · round 26** — ações: HOLD=1.
- **Jogador 4 · round 27** — ações: HOLD=1.
- **Jogador 4 · round 28** — ações: HOLD=1.
- **Jogador 4 · round 29** — ações: HOLD=1.
- **Jogador 4 · round 3** — ações: MOVE=2.
- **Jogador 4 · round 30** — ações: HOLD=1.
- **Jogador 4 · round 31** — ações: HOLD=1.
- **Jogador 4 · round 32** — ações: HOLD=1.
- **Jogador 4 · round 33** — ações: BUY=2.
- **Jogador 4 · round 34** — ações: HOLD=1, MOVE=1.
- **Jogador 4 · round 35** — ações: HOLD=1.
- **Jogador 4 · round 36** — ações: HOLD=1.
- **Jogador 4 · round 37** — ações: BUY=1, HOLD=1.
- **Jogador 4 · round 38** — ações: HOLD=1.
- **Jogador 4 · round 39** — ações: HOLD=1.
- **Jogador 4 · round 4** — ações: BUY=1, BUY_XP=1.
- **Jogador 4 · round 40** — ações: HOLD=1.
- **Jogador 4 · round 5** — ações: MOVE=1.
- **Jogador 4 · round 6** — ações: MOVE=2.
- **Jogador 4 · round 8** — ações: BUY=1, MOVE=1.
- **Jogador 4 · round 9** — ações: BUY_XP=1.
| Jogador 5 | 41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 5 · round 10** — ações: MOVE=1.
- **Jogador 5 · round 11** — ações: MOVE=1.
- **Jogador 5 · round 12** — ações: MOVE=1.
- **Jogador 5 · round 13** — ações: MOVE=2.
- **Jogador 5 · round 14** — ações: MOVE=1.
- **Jogador 5 · round 15** — ações: MOVE=1.
- **Jogador 5 · round 16** — ações: MOVE=2.
- **Jogador 5 · round 17** — ações: MOVE=2.
- **Jogador 5 · round 18** — ações: MOVE=2.
- **Jogador 5 · round 19** — ações: MOVE=1.
- **Jogador 5 · round 2** — ações: MOVE=2.
- **Jogador 5 · round 20** — ações: MOVE=2.
- **Jogador 5 · round 21** — ações: MOVE=2.
- **Jogador 5 · round 22** — ações: MOVE=1.
- **Jogador 5 · round 23** — ações: MOVE=2.
- **Jogador 5 · round 24** — ações: MOVE=2.
- **Jogador 5 · round 25** — ações: MOVE=2.
- **Jogador 5 · round 26** — ações: MOVE=2.
- **Jogador 5 · round 3** — ações: MOVE=2.
- **Jogador 5 · round 4** — ações: MOVE=2.
- **Jogador 5 · round 5** — ações: MOVE=1.
- **Jogador 5 · round 6** — ações: MOVE=2.
- **Jogador 5 · round 7** — ações: MOVE=2.
- **Jogador 5 · round 8** — ações: MOVE=2.
- **Jogador 5 · round 9** — ações: MOVE=1.
| Jogador 6 | 45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 6 · round 10** — ações: MOVE=1.
- **Jogador 6 · round 11** — ações: MOVE=1.
- **Jogador 6 · round 12** — ações: MOVE=1.
- **Jogador 6 · round 13** — ações: MOVE=2.
- **Jogador 6 · round 14** — ações: MOVE=1.
- **Jogador 6 · round 15** — ações: MOVE=1.
- **Jogador 6 · round 16** — ações: MOVE=2.
- **Jogador 6 · round 17** — ações: MOVE=2.
- **Jogador 6 · round 18** — ações: MOVE=2.
- **Jogador 6 · round 19** — ações: MOVE=1.
- **Jogador 6 · round 2** — ações: MOVE=2.
- **Jogador 6 · round 20** — ações: MOVE=2.
- **Jogador 6 · round 21** — ações: MOVE=2.
- **Jogador 6 · round 22** — ações: MOVE=1.
- **Jogador 6 · round 23** — ações: MOVE=2.
- **Jogador 6 · round 24** — ações: MOVE=2.
- **Jogador 6 · round 25** — ações: MOVE=2.
- **Jogador 6 · round 26** — ações: MOVE=2.
- **Jogador 6 · round 27** — ações: MOVE=2.
- **Jogador 6 · round 28** — ações: MOVE=2.
- **Jogador 6 · round 3** — ações: MOVE=2.
- **Jogador 6 · round 4** — ações: MOVE=2.
- **Jogador 6 · round 5** — ações: MOVE=1.
- **Jogador 6 · round 6** — ações: MOVE=2.
- **Jogador 6 · round 7** — ações: MOVE=2.
- **Jogador 6 · round 8** — ações: MOVE=2.
- **Jogador 6 · round 9** — ações: MOVE=1.
| Jogador 7 | 48 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 7 · round 10** — ações: MOVE=1.
- **Jogador 7 · round 11** — ações: MOVE=1.
- **Jogador 7 · round 13** — ações: BUY_XP=2.
- **Jogador 7 · round 14** — ações: BUY_XP=1.
- **Jogador 7 · round 15** — ações: MOVE=1.
- **Jogador 7 · round 16** — ações: MOVE=2.
- **Jogador 7 · round 17** — ações: MOVE=2.
- **Jogador 7 · round 18** — ações: MOVE=2.
- **Jogador 7 · round 19** — ações: MOVE=1.
- **Jogador 7 · round 2** — ações: MOVE=2.
- **Jogador 7 · round 20** — ações: MOVE=2.
- **Jogador 7 · round 21** — ações: MOVE=2.
- **Jogador 7 · round 22** — ações: MOVE=1.
- **Jogador 7 · round 23** — ações: MOVE=2.
- **Jogador 7 · round 24** — ações: MOVE=2.
- **Jogador 7 · round 25** — ações: MOVE=2.
- **Jogador 7 · round 26** — ações: MOVE=2.
- **Jogador 7 · round 27** — ações: MOVE=2.
- **Jogador 7 · round 28** — ações: MOVE=2.
- **Jogador 7 · round 29** — ações: MOVE=2.
- **Jogador 7 · round 3** — ações: MOVE=2.
- **Jogador 7 · round 30** — ações: MOVE=2.
- **Jogador 7 · round 31** — ações: MOVE=2.
- **Jogador 7 · round 4** — ações: MOVE=2.
- **Jogador 7 · round 6** — ações: MOVE=2.
- **Jogador 7 · round 7** — ações: BUY_XP=1.
- **Jogador 7 · round 8** — ações: MOVE=2.
- **Jogador 7 · round 9** — ações: MOVE=1.
| Jogador 8 | 66 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
- **Jogador 8 · round 10** — ações: BUY_XP=1.
- **Jogador 8 · round 11** — ações: BUY_XP=1.
- **Jogador 8 · round 13** — ações: BUY_XP=2.
- **Jogador 8 · round 14** — ações: MOVE=1.
- **Jogador 8 · round 15** — ações: MOVE=1.
- **Jogador 8 · round 16** — ações: MOVE=2.
- **Jogador 8 · round 17** — ações: MOVE=2.
- **Jogador 8 · round 18** — ações: MOVE=2.
- **Jogador 8 · round 19** — ações: MOVE=1.
- **Jogador 8 · round 2** — ações: MOVE=2.
- **Jogador 8 · round 20** — ações: MOVE=2.
- **Jogador 8 · round 21** — ações: MOVE=2.
- **Jogador 8 · round 22** — ações: MOVE=1.
- **Jogador 8 · round 23** — ações: MOVE=2.
- **Jogador 8 · round 24** — ações: MOVE=2.
- **Jogador 8 · round 25** — ações: MOVE=2.
- **Jogador 8 · round 26** — ações: MOVE=2.
- **Jogador 8 · round 27** — ações: MOVE=2.
- **Jogador 8 · round 28** — ações: MOVE=2.
- **Jogador 8 · round 29** — ações: MOVE=2.
- **Jogador 8 · round 3** — ações: MOVE=2.
- **Jogador 8 · round 30** — ações: MOVE=2.
- **Jogador 8 · round 31** — ações: MOVE=2.
- **Jogador 8 · round 32** — ações: MOVE=2.
- **Jogador 8 · round 33** — ações: MOVE=2.
- **Jogador 8 · round 34** — ações: MOVE=3.
- **Jogador 8 · round 35** — ações: MOVE=3.
- **Jogador 8 · round 36** — ações: MOVE=3.
- **Jogador 8 · round 37** — ações: MOVE=2.
- **Jogador 8 · round 38** — ações: MOVE=3.
- **Jogador 8 · round 4** — ações: MOVE=2.
- **Jogador 8 · round 5** — ações: MOVE=1.
- **Jogador 8 · round 6** — ações: MOVE=2.
- **Jogador 8 · round 7** — ações: MOVE=2.
- **Jogador 8 · round 8** — ações: MOVE=1.

Alertas de ciclo e pivot são hipóteses, não vereditos: a ausência de ganho mensurável não prova que a ação foi ruim. Cada evidência preserva referências para decisão, Evaluator, Planner/Controller, máscara e recompensas quando esses dados existem.
Máscaras, recomendações e rewards são contexto de auditoria; esta análise não altera ações, política ou recompensa PPO. Campos ausentes permanecem indisponíveis.

## Achados

| Severidade | Jogador | Round | Step | Código | Descrição |
|---|---|---:|---:|---|---|
| LOW | Jogador 1 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 1-4 | 165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 2-1 | 201 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 2-2 | 249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-3 | 297 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 2-4 | 345 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-5 | 381 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-6 | 417 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 2-7 | 453 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-1 | 490 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-2 | 540 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-3 | 578 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 3-4 | 616 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-5 | 668 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-6 | 720 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 3-7 | 772 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 4-1 | 810 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 4-2 | 862 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 4-3 | 914 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 4-4 | 952 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 4-5 | 1004 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 4-6 | 1056 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 4-7 | 1108 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 5-1 | 1160 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 5-2 | 1212 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 1 | 5-3 | 1264 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 5-4 | 1316 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 5-5 | 1369 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 1 | 5-5 | 1370 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-3 | 118 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 1-4 | 166 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 1-4 | 167 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-1 | 203 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-1 | 204 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-2 | 252 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-3 | 300 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-3 | 301 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 2-4 | 349 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-5 | 385 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-6 | 421 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 2-7 | 457 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 2-7 | 458 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-1 | 494 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 3-2 | 542 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 3-3 | 578 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-3 | 579 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-4 | 615 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-4 | 616 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-5 | 664 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-5 | 665 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-6 | 713 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-6 | 714 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 3-7 | 762 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 3-7 | 763 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-1 | 799 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 2 | 4-1 | 800 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 2 | 4-2 | 848 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-3 | 896 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-4 | 932 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-5 | 980 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-6 | 1029 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 2 | 4-6 | 1030 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 3 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 1-4 | 164 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 2-1 | 200 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 2-2 | 250 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 2-4 | 349 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-5 | 386 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-6 | 424 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 2-7 | 462 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-1 | 499 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-2 | 535 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-3 | 572 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-4 | 608 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-5 | 658 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-6 | 707 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 3-7 | 743 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-1 | 779 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-2 | 829 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-3 | 878 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-4 | 917 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-5 | 968 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-6 | 1021 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 4-7 | 1070 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-1 | 1121 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-2 | 1172 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-3 | 1225 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-4 | 1274 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-5 | 1323 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-6 | 1372 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 5-7 | 1421 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-1 | 1471 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-2 | 1532 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-3 | 1594 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-4 | 1656 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-5 | 1706 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-6 | 1768 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 6-7 | 1830 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 3 | 7-1 | 1882 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 3 | 7-1 | 1883 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 4 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 1-4 | 164 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 4 | 2-6 | 419 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-7 | 455 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 2-7 | 456 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-1 | 493 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-1 | 494 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-2 | 543 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-2 | 544 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-3 | 581 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-3 | 582 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-4 | 619 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-4 | 620 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-5 | 669 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-5 | 670 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-6 | 706 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-6 | 707 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 3-7 | 757 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 3-7 | 758 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-1 | 794 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-1 | 795 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-2 | 831 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-2 | 832 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-3 | 868 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-3 | 869 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-4 | 905 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-4 | 906 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-5 | 942 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-5 | 943 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-6 | 979 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-6 | 980 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 4-7 | 1016 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 4-7 | 1017 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-1 | 1053 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-1 | 1054 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-2 | 1090 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-2 | 1091 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-3 | 1127 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-3 | 1128 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-4 | 1164 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-4 | 1165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-5 | 1201 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-5 | 1202 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-6 | 1238 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-6 | 1239 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 5-7 | 1275 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 5-7 | 1276 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-1 | 1325 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 6-1 | 1326 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-2 | 1374 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 6-2 | 1375 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-3 | 1411 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 6-3 | 1412 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-4 | 1448 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 6-4 | 1449 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-5 | 1497 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 6-5 | 1498 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-6 | 1534 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 6-6 | 1535 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 6-7 | 1571 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 6-7 | 1572 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 4 | 7-1 | 1608 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 4 | 7-1 | 1609 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás. |
| LOW | Jogador 5 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 1-4 | 165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-1 | 201 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-2 | 249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-3 | 297 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 2-4 | 345 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-5 | 381 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-6 | 417 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 2-7 | 453 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-1 | 489 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 3-2 | 537 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-3 | 573 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-4 | 609 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-5 | 657 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-6 | 705 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 3-7 | 753 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-1 | 789 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-2 | 837 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-3 | 885 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-4 | 921 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-5 | 969 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 4-6 | 1017 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 4-7 | 1065 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 5 | 5-1 | 1114 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 5 | 5-1 | 1115 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-3 | 118 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 1-4 | 166 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 1-4 | 167 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-1 | 203 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-1 | 204 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-2 | 252 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-3 | 300 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-3 | 301 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 2-4 | 349 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-5 | 385 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-6 | 421 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 2-7 | 457 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 2-7 | 458 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-1 | 494 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-2 | 542 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-3 | 578 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-3 | 579 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-4 | 615 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-4 | 616 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 3-5 | 664 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-6 | 712 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 3-7 | 760 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 3-7 | 761 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-1 | 797 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-1 | 798 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 4-2 | 846 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-3 | 894 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-4 | 930 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-5 | 978 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-6 | 1026 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 4-7 | 1074 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 4-7 | 1075 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 5-1 | 1123 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline. |
| LOW | Jogador 6 | 5-1 | 1124 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 6 | 5-2 | 1172 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 5-3 | 1221 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 6 | 5-3 | 1222 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 1-4 | 165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-1 | 202 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-2 | 254 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-3 | 302 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-4 | 354 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 2-5 | 392 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-6 | 430 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 2-7 | 468 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 3-1 | 505 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 3-2 | 551 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 3-3 | 586 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 3-4 | 624 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 3-5 | 676 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 3-6 | 728 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 3-7 | 780 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 4-1 | 818 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-2 | 870 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-3 | 922 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 4-4 | 960 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-5 | 1012 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-6 | 1064 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 4-7 | 1116 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-1 | 1168 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 5-2 | 1220 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 5-3 | 1272 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-4 | 1324 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-5 | 1376 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 7 | 5-6 | 1429 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 7 | 5-6 | 1430 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 1-1 | 21 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-2 | 69 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 1-3 | 117 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 1-4 | 165 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-1 | 201 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-2 | 249 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-3 | 297 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-4 | 346 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-5 | 383 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-6 | 418 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 2-7 | 453 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-1 | 490 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-2 | 536 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-3 | 574 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-4 | 612 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 3-5 | 664 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-6 | 716 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 3-7 | 768 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 4-1 | 806 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-2 | 858 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-3 | 910 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-4 | 948 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-5 | 1000 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-6 | 1052 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 4-7 | 1104 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-1 | 1156 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 5-2 | 1208 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 5-3 | 1260 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-4 | 1312 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 5-5 | 1364 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 5-6 | 1416 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 5-7 | 1468 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 6-1 | 1520 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 6-2 | 1586 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 6-3 | 1652 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 6-4 | 1718 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 6-5 | 1770 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |
| LOW | Jogador 8 | 6-6 | 1837 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem frontline. |
| LOW | Jogador 8 | 6-6 | 1838 | TEXT_POSITION_WARNING | Warning de posicionamento emitido pelo Viewer: sem backline. |

## Como interpretar

- Achados CRITICAL/HIGH são sinais fortes para investigar, não prova isolada da causa.
- Troca de comp direction pode ser legítima conforme loja, unidades, nível e economia.
- A checagem de fusão conta apenas unidades compradas no tabuleiro+banco, nunca as da loja.
- Os registros estruturados são a fonte primária para estado de decisão, máscaras, política e recompensas; registros textuais legados são usados apenas quando faltam dados estruturados.
- A auditoria não pode decidir se uma compra era ótima sem comparar loja, ouro, limite do banco, máscaras e avaliação de composição no mesmo estado.
- Uma fusão só pode ser confirmada com segurança se o log registrar cópias elegíveis antes/depois e o evento de merge; contar cópias é apenas um indício.
- Alertas de posicionamento dependem de role/row nos dados; em tabuleiro achatado assume-se grade 4x7 com rows 0-1 na frontline, convenção a validar no Viewer.
- Alertas de unidade core ausente exigem três snapshots consecutivos; podem indicar estratégia em transição, então revise o contexto antes de concluir que é bug.
