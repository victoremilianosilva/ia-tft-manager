<!-- source: audit_report_geral.md; part: 1/4 -->
# Auditoria da partida TFT

- Arquivos lidos: **9**
- Jogadores encontrados: **8** (1, 2, 3, 4, 5, 6, 7, 8)
- Registros estruturados analisados: **4880**
- Achados: **268**
- CRITICAL: 0 | HIGH: 0 | MEDIUM: 0 | LOW: 268

### Reconciliação dos avisos de posicionamento

- Avisos nos logs completos: **426**
- Avisos dentro do trecho de ações ativas auditado: **0**
- Avisos fora do limite de ações ativas: **426**

Os achados TEXT_POSITION_WARNING consideram o trecho ativo delimitado pelas ações registradas no SQLite. Avisos posteriores continuam contabilizados como evidência textual, mas não são tratados como decisões da política.

### Geometria e proteção de posicionamento

| Jogador | Snapshots | Orientação validada | Orientação inconclusiva | Revisões estruturais | Proteção de carry | Ameaçados | Sem ameaça no mapa | Ameaça inconclusiva |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 153 | 153 | 0 | 0 | 0 | 0 | 0 | 738 |
| Jogador 2 | 112 | 112 | 0 | 0 | 0 | 0 | 0 | 502 |
| Jogador 3 | 123 | 123 | 0 | 0 | 0 | 0 | 0 | 569 |
| Jogador 4 | 179 | 179 | 0 | 0 | 0 | 0 | 0 | 907 |
| Jogador 5 | 165 | 165 | 0 | 0 | 0 | 0 | 0 | 820 |
| Jogador 6 | 248 | 248 | 0 | 0 | 0 | 0 | 0 | 1438 |
| Jogador 7 | 249 | 249 | 0 | 0 | 0 | 0 | 0 | 1375 |
| Jogador 8 | 107 | 107 | 0 | 0 | 0 | 0 | 0 | 474 |

As revisões de carry usam apenas vizinhança local de unidades aliadas. Sem alcance e ameaças inimigas no snapshot, a conclusão tática permanece inconclusiva.

## Metadados da sessão

- Match ID: 89454ba4-db2e-4d0a-a61d-b5c5794c2606
- Seed: 20261016 | Engine: cpp | Política determinística: True
- Checkpoint SHA-256: d1e579413cd7055a525270aee074c42afca662b8e19c0c155d416f0eeeee1fa6
- Policy: TFTPolicy | Action dims: [9, 5, 9, 28, 28, 28]
- Observation carrier: ['agent', 1] (dimensão 1; papel: neutral_scalar_carrier)
- Carrier no Engine: [8, 1] | Carrier esperado pelo checkpoint: 1 (validação: matched)
- Semantic state: tft.ppo.semantic-native-state.v9 v9 | numeric ['agent', 7960] | champion_ids ['agent', 42] | trait_ids ['agent', 42, 10]
- Semantic item blocks: {'components': ['agent', 10], 'inventory': ['agent', 9, 17], 'recipes': ['agent', 100, 17], 'inventory_target_fit': ['agent', 9, 37], 'recipe_target_fit': ['agent', 100, 37], 'anvil_state': ['agent', 3], 'anvil_options': ['agent', 9, 11]}
- Entrada do semantic encoder: 3559 | Dimensões verificadas: True | Origem da validação: checkpoint_training_run_manifest
- Sidecars estruturados descobertos: 0

- Decisões analisadas enquanto os jogadores estavam vivos: **3419**
- Entradas posteriores à eliminação ignoradas: **1461**
- A ação que causa a eliminação permanece válida; o estado terminal não é usado como economia final.

## Revisão prioritária — jogadores 4, 6 e 7

| Jogador | Ouro final | Nível final | XP purchases | Janelas XP/stabilização | Compras com valor identificado | Vendas para revisar | Vendas compensadas | Componentes sem craft observado | Bigornas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 4 | 315 | 6 | 0 | 1 | 7 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 6 | 408 | 7 | 2 | 0 | 7 | 0 | 0 | não/inconclusivo | 0 |
| Jogador 7 | 429 | 7 | 0 | 5 | 7 | 0 | 0 | não/inconclusivo | 0 |

A tabela prioriza a inspeção desses três jogadores; as tabelas completas abaixo continuam incluindo os oito participantes.

## Reconstrução de decisões dos logs legados

Esta seção usa o que está explícito em cada linha de ação. HP, nível, máscara legal e canais separados de recompensa não são inferidos quando o log não os registra.

| Jogador | Ações | Compras | Vendas | XP | Rerolls | Passes | Movimentos | Δ recompensa média | Mudanças comp/foco | Warnings ativos/total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 123 | 8 | 0 | 0 | 0 | 12 | 94 | 0.0014 | 0 | 0/58 |
- Jogador 1 — ações por estratégia: None::BUY: 8, None::ITEM: 9, None::MOVE_BENCH: 94, None::PASS: 12
- Jogador 1 — warnings de posicionamento: ativos=0, fora da janela=38, repetidos=0, não processados pelo limite=20 (outside_active_action_window: 38).
- Jogador 1 — recompensas por ação: BUY: média 0.0063 (n=8), ITEM: média 0.0056 (n=9), MOVE_BENCH: média 0.0007 (n=94), PASS: média 0.0000 (n=12)
| Jogador 2 | 89 | 8 | 0 | 0 | 0 | 0 | 76 | 0.0008 | 0 | 0/67 |
- Jogador 2 — ações por estratégia: None::BUY: 8, None::ITEM: 5, None::MOVE_BENCH: 76
- Jogador 2 — warnings de posicionamento: ativos=0, fora da janela=27, repetidos=0, não processados pelo limite=40 (outside_active_action_window: 27).
- Jogador 2 — recompensas por ação: BUY: média 0.0037 (n=8), ITEM: média 0.0080 (n=5), MOVE_BENCH: média -0.0000 (n=76)
| Jogador 3 | 98 | 6 | 0 | 0 | 0 | 7 | 80 | 0.0012 | 0 | 0/55 |
- Jogador 3 — ações por estratégia: None::BUY: 6, None::ITEM: 5, None::MOVE_BENCH: 80, None::PASS: 7
- Jogador 3 — warnings de posicionamento: ativos=0, fora da janela=23, repetidos=0, não processados pelo limite=32 (outside_active_action_window: 23).
- Jogador 3 — recompensas por ação: BUY: média 0.0067 (n=6), ITEM: média 0.0060 (n=5), MOVE_BENCH: média 0.0006 (n=80), PASS: média 0.0000 (n=7)
| Jogador 4 | 145 | 7 | 1 | 0 | 0 | 9 | 120 | 0.0010 | 0 | 0/39 |
- Jogador 4 — ações por estratégia: None::BUY: 7, None::ITEM: 8, None::MOVE_BENCH: 120, None::PASS: 9, None::SELL: 1
- Jogador 4 — warnings de posicionamento: ativos=0, fora da janela=27, repetidos=0, não processados pelo limite=12 (outside_active_action_window: 27).
- Jogador 4 — recompensas por ação: BUY: média 0.0057 (n=7), ITEM: média 0.0025 (n=8), MOVE_BENCH: média 0.0007 (n=120), PASS: média 0.0000 (n=9), SELL: média 0.0000 (n=1)
| Jogador 5 | 133 | 6 | 0 | 0 | 0 | 11 | 108 | 0.0014 | 0 | 0/53 |
- Jogador 5 — ações por estratégia: None::BUY: 6, None::ITEM: 8, None::MOVE_BENCH: 108, None::PASS: 11
- Jogador 5 — warnings de posicionamento: ativos=0, fora da janela=37, repetidos=0, não processados pelo limite=16 (outside_active_action_window: 37).
- Jogador 5 — recompensas por ação: BUY: média 0.0050 (n=6), ITEM: média 0.0013 (n=8), MOVE_BENCH: média 0.0014 (n=108), PASS: média 0.0000 (n=11)
| Jogador 6 | 202 | 7 | 0 | 2 | 0 | 2 | 182 | 0.0008 | 0 | 0/52 |
- Jogador 6 — ações por estratégia: None::BUY: 7, None::BUY_XP: 2, None::ITEM: 7, None::MOVE_BENCH: 182, None::OTHER: 2, None::PASS: 2
- Jogador 6 — warnings de posicionamento: ativos=0, fora da janela=52, repetidos=0, não processados pelo limite=0 (outside_active_action_window: 52).
- Jogador 6 — recompensas por ação: BUY: média 0.0057 (n=7), BUY_XP: média -0.0050 (n=2), ITEM: média 0.0057 (n=7), MOVE_BENCH: média 0.0006 (n=182), OTHER: média -0.0100 (n=2), PASS: média 0.0000 (n=2)
| Jogador 7 | 197 | 7 | 0 | 0 | 0 | 4 | 177 | 0.0019 | 0 | 0/35 |
- Jogador 7 — ações por estratégia: None::BUY: 7, None::ITEM: 9, None::MOVE_BENCH: 177, None::PASS: 4
- Jogador 7 — warnings de posicionamento: ativos=0, fora da janela=35, repetidos=0, não processados pelo limite=0 (outside_active_action_window: 35).
- Jogador 7 — recompensas por ação: BUY: média 0.0057 (n=7), ITEM: média 0.0044 (n=9), MOVE_BENCH: média 0.0017 (n=177), PASS: média 0.0000 (n=4)
| Jogador 8 | 85 | 5 | 0 | 9 | 0 | 10 | 56 | -0.0005 | 0 | 0/67 |
- Jogador 8 — ações por estratégia: None::BUY: 5, None::BUY_XP: 9, None::ITEM: 5, None::MOVE_BENCH: 56, None::PASS: 10
- Jogador 8 — warnings de posicionamento: ativos=0, fora da janela=29, repetidos=0, não processados pelo limite=38 (outside_active_action_window: 29).
- Jogador 8 — recompensas por ação: BUY: média 0.0080 (n=5), BUY_XP: média 0.0000 (n=9), ITEM: média 0.0020 (n=5), MOVE_BENCH: média -0.0016 (n=56), PASS: média 0.0000 (n=10)

### Timeline por decisão

| Jogador | Round | Horário | Ação | Estratégia | Motivo | Ouro observado | Juros | Comp direction | Focus | Recompensa | Sinal para revisar |
|---|---|---|---|---|---|---:|---:|---|---|---:|---|
| Jogador 1 | ? | 11:19:00 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0200 |  |
| Jogador 1 | 1-1 | 11:19:04 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-1 | 11:19:05 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Ornn (i:2.0) | None | — | 1 | 0 | — | — | -0.0300 |  |
| Jogador 1 | 1-1 | 11:19:07 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0300 |  |
| Jogador 1 | 1-1 | 11:19:09 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-2 | 11:19:12 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Cascalho (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 11:19:15 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Ornn (i:2.0) | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 1 | 1-2 | 11:19:16 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-2 | 11:19:17 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-3 | 11:19:20 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-3 | 11:19:22 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 4 | 0 | — | — | 0.0200 |  |
| Jogador 1 | 1-3 | 11:19:24 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Cascalho (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-3 | 11:19:26 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Ornn (i:2.0) | None | — | 4 | 0 | — | — | -0.0200 |  |
| Jogador 1 | 1-4 | 11:19:29 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 8 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 1-4 | 11:19:31 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Cascalho (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 1-4 | 11:19:33 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 1 | 2-1 | 11:19:36 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Cascalho (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 11:19:38 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NegatronCloak -> Cascalho (i:2.0) | None | — | 13 | 0 | — | — | 0.0200 |  |
| Jogador 1 | 2-1 | 11:19:40 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 11 | 0 | — | — | 0.0000 |  |
| Jogador 1 | 2-1 | 11:19:42 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 11 | 0 | — | — | 0.0100 |  |
| Jogador 1 | 2-2 | 11:19:45 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 11:19:47 | MOVE Bench -> Board: Ornn (i:2.0) <-> Warwick (i:4.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 11:19:49 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-2 | 11:19:51 | PASSOU TURNO | None | — | 18 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 11:19:54 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 26 | 1 | — | — | -0.0100 |  |
| Jogador 1 | 2-3 | 11:19:56 | MOVE Bench -> Board: Ornn (i:2.0) <-> Cascalho (i:2.0) | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-3 | 11:19:58 | PASSOU TURNO | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 11:20:03 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 34 | 2 | — | — | 0.0100 |  |
| Jogador 1 | 2-4 | 11:20:04 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Warwick (i:4.0) | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 11:20:06 | MOVE Bench -> Board: Warwick (i:4.0) <-> Cascalho (i:2.0) | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-4 | 11:20:08 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 11:20:11 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Warwick (i:4.0) | None | — | 42 | 3 | — | — | -0.0100 |  |
| Jogador 1 | 2-5 | 11:20:13 | MOVE Bench -> Board: Warwick (i:4.0) <-> Ornn (i:2.0) | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-5 | 11:20:14 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 42 | 3 | — | — | 0.0100 |  |
| Jogador 1 | 2-5 | 11:20:16 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Vazio | None | — | 42 | 3 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 11:20:19 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 51 | 4 | — | — | 0.0100 |  |
| Jogador 1 | 2-6 | 11:20:21 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Ornn (i:2.0) | None | — | 51 | 4 | — | — | -0.0100 |  |
| Jogador 1 | 2-6 | 11:20:23 | MOVE Bench -> Board: Ornn (i:2.0) <-> Cascalho (i:2.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-6 | 11:20:25 | PASSOU TURNO | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 11:20:28 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Cascalho (i:2.0) | None | — | 62 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 2-7 | 11:20:29 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Ornn (i:2.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 11:20:31 | MOVE Bench -> Board: Ornn (i:2.0) <-> Cascalho (i:2.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 2-7 | 11:20:33 | PASSOU TURNO | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 11:20:37 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Warwick (i:4.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 11:20:39 | MOVE Bench -> Board: Warwick (i:4.0) <-> Ornn (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-1 | 11:20:40 | MOVE Bench -> Board: Ornn (i:2.0) <-> Cascalho (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 11:20:44 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Warwick (i:4.0) | None | — | 84 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-2 | 11:20:46 | MOVE Bench -> Board: Warwick (i:4.0) <-> Ornn (i:2.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-2 | 11:20:47 | MOVE Bench -> Board: Ornn (i:2.0) <-> Cascalho (i:2.0) | None | — | 84 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 3-2 | 11:20:49 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Cascalho (i:2.0) | None | — | 84 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-3 | 11:20:53 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Ornn (i:2.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 11:20:55 | MOVE Bench -> Board: Ornn (i:2.0) <-> Warwick (i:4.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-3 | 11:20:57 | MOVE Bench -> Board: Warwick (i:4.0) <-> Cascalho (i:2.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 11:21:01 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Ornn (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 11:21:02 | MOVE Bench -> Board: Ornn (i:2.0) <-> Warwick (i:4.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 11:21:04 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-4 | 11:21:06 | PASSOU TURNO | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 11:21:09 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 121 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 3-5 | 11:21:11 | MOVE Bench -> Board: Ornn (i:2.0) <-> Cascalho (i:2.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-5 | 11:21:13 | PASSOU TURNO | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 11:21:18 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 134 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 3-6 | 11:21:20 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 11:21:21 | MOVE Bench -> Board: Ornn (i:2.0) <-> Cascalho (i:2.0) | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-6 | 11:21:23 | PASSOU TURNO | None | — | 134 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 3-7 | 11:21:26 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Cascalho (i:2.0) | None | — | 147 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 3-7 | 11:21:28 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_SparringGloves -> Cascalho (i:2.0) | None | — | 147 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 3-7 | 11:21:30 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NeedlesslyLargeRod -> Cascalho (i:2.0) | None | — | 147 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 3-7 | 11:21:32 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Cascalho (i:2.0) | None | — | 147 | 5 | — | — | 0.0200 |  |
| Jogador 1 | 4-1 | 11:21:36 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Ornn (i:2.0) | None | — | 160 | 5 | — | — | -0.0200 |  |
| Jogador 1 | 4-1 | 11:21:38 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 160 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-1 | 11:21:39 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Cascalho (i:2.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-1 | 11:21:41 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 11:21:45 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 11:21:46 | EQUIP_FROM_INVENTORY: TFT_Item_GuinsoosRageblade -> Warwick (i:4.0) (tabuleiro slot 22) | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 11:21:48 | EQUIP_FROM_INVENTORY: TFT_Item_LastWhisper -> Warwick (i:4.0) (tabuleiro slot 22) | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-2 | 11:21:50 | MOVE Bench -> Board: Cascalho (i:4.0) <-> Vazio | None | — | 170 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 11:21:53 | COMPROU: Warwick (Custo 2 \| i:4.0) | None | — | 178 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-3 | 11:21:55 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 178 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-3 | 11:21:57 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-3 | 11:21:58 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 178 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 11:22:02 | COMPROU: Malphite (Custo 4 \| i:8.0) | None | — | 184 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 11:22:04 | MOVE Bench -> Board: Malphite (i:8.0) <-> Warwick (i:4.0) | None | — | 184 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-4 | 11:22:06 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 184 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 11:22:09 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Malphite (i:8.0) | None | — | 195 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 4-5 | 11:22:11 | MOVE Bench -> Board: Malphite (i:8.0) <-> Warwick (i:4.0) | None | — | 195 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-5 | 11:22:12 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 195 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-5 | 11:22:14 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 195 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 4-6 | 11:22:17 | MOVE Bench -> Board: Ornn (i:2.0) <-> Warwick (i:4.0) | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 11:22:19 | MOVE Bench -> Board: Warwick (i:4.0) <-> Malphite (i:8.0) | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 11:22:20 | MOVE Bench -> Board: Malphite (i:8.0) <-> Ornn (i:2.0) | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 11:22:21 | MOVE Bench -> Board: Ornn (i:2.0) <-> Warwick (i:4.0) | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-6 | 11:22:23 | MOVE Bench -> Board: Warwick (i:4.0) <-> Malphite (i:8.0) | None | — | 207 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 11:22:25 | MOVE Bench -> Board: Malphite (i:8.0) <-> Rubrivirim (i:2.0) | None | — | 218 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 4-7 | 11:22:27 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_GiantsBelt -> Warwick (i:4.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 11:22:28 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NeedlesslyLargeRod -> Malphite (i:8.0) | None | — | 218 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 4-7 | 11:22:30 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Warwick (i:4.0) | None | — | 218 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 5-1 | 11:22:33 | MOVE Bench -> Board: Warwick (i:4.0) <-> Ornn (i:2.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 11:22:35 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 230 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 5-1 | 11:22:36 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Warwick (i:4.0) | None | — | 230 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 5-1 | 11:22:37 | MOVE Bench -> Board: Warwick (i:4.0) <-> Ornn (i:2.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-1 | 11:22:39 | MOVE Bench -> Board: Ornn (i:2.0) <-> Warwick (i:4.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 11:22:41 | MOVE Bench -> Board: Warwick (i:4.0) <-> Warwick (i:4.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 11:22:43 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-2 | 11:22:44 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Warwick (i:4.0) | None | — | 241 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 5-2 | 11:22:46 | PASSOU TURNO | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 11:22:49 | MOVE Bench -> Board: Warwick (i:4.0) <-> Warwick (i:4.0) | None | — | 253 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 5-3 | 11:22:51 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 253 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 5-3 | 11:22:52 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Malphite (i:8.0) | None | — | 253 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 5-3 | 11:22:53 | MOVE Bench -> Board: Malphite (i:8.0) <-> Warwick (i:4.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-3 | 11:22:55 | MOVE Bench -> Board: Warwick (i:4.0) <-> Warwick (i:4.0) | None | — | 253 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 11:22:57 | MOVE Bench -> Board: Warwick (i:4.0) <-> Malphite (i:8.0) | None | — | 264 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 11:22:58 | MOVE Bench -> Board: Malphite (i:8.0) <-> Warwick (i:4.0) | None | — | 264 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 11:23:00 | MOVE Bench -> Board: Warwick (i:4.0) <-> Warwick (i:4.0) | None | — | 264 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-4 | 11:23:02 | MOVE Bench -> Board: Warwick (i:4.0) <-> Rubrivirim (i:2.0) | None | — | 264 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 5-4 | 11:23:03 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Warwick (i:4.0) | None | — | 264 | 5 | — | — | -0.0100 |  |
| Jogador 1 | 5-5 | 11:23:05 | MOVE Bench -> Board: Warwick (i:4.0) <-> Malphite (i:8.0) | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 11:23:07 | MOVE Bench -> Board: Malphite (i:8.0) <-> Rubrivirim (i:2.0) | None | — | 277 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 5-5 | 11:23:08 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Warwick (i:4.0) | None | — | 277 | 5 | — | — | 0.0100 |  |
| Jogador 1 | 5-5 | 11:23:09 | MOVE Bench -> Board: Warwick (i:4.0) <-> Malphite (i:8.0) | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-5 | 11:23:10 | MOVE Bench -> Board: Malphite (i:8.0) <-> Cascalho (i:4.0) | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-6 | 11:23:13 | PASSOU TURNO | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 5-7 | 11:23:20 | PASSOU TURNO | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 1 | 6-1 | 11:23:27 | PASSOU TURNO | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 2 | ? | 11:19:00 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | -0.0100 |  |
| Jogador 2 | 1-1 | 11:19:04 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-1 | 11:19:05 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 11:19:07 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-1 | 11:19:09 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 11:19:12 | MOVE Bench -> Board: Leona (i:2.0) <-> Veigar (i:2.0) | None | — | 2 | 0 | — | — | 0.0400 |  |
| Jogador 2 | 1-2 | 11:19:15 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-2 | 11:19:16 | MOVE Bench -> Board: Veigar (i:2.0) <-> Leona (i:2.0) | None | — | 2 | 0 | — | — | -0.0400 |  |
| Jogador 2 | 1-2 | 11:19:17 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-3 | 11:19:20 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-3 | 11:19:22 | MOVE Bench -> Board: Veigar (i:4.0) <-> Vazio | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 11:19:24 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 3 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-3 | 11:19:26 | MOVE Bench -> Board: Veigar (i:2.0) <-> Vazio | None | — | 3 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-4 | 11:19:29 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Veigar (i:2.0) | None | — | 7 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 1-4 | 11:19:31 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Veigar (i:2.0) | None | — | 7 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 1-4 | 11:19:33 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 5 | 0 | — | — | 0.0100 |  |
| Jogador 2 | 2-1 | 11:19:36 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 11:19:38 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:4.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 11:19:40 | MOVE Bench -> Board: Veigar (i:4.0) <-> Veigar (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-1 | 11:19:42 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 11:19:45 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 11:19:47 | MOVE Bench -> Board: Veigar (i:4.0) <-> Veigar (i:2.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 11:19:49 | MOVE Bench -> Board: Veigar (i:2.0) <-> LeBlanc (i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-2 | 11:19:51 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Veigar (i:4.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 11:19:54 | MOVE Bench -> Board: Veigar (i:4.0) <-> Veigar (i:2.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 11:19:56 | MOVE Bench -> Board: Veigar (i:2.0) <-> LeBlanc (i:4.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 11:19:58 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Veigar (i:2.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-3 | 11:19:59 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:2.0) | None | — | 23 | 1 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 11:20:03 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:4.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 11:20:04 | MOVE Bench -> Board: Veigar (i:4.0) <-> Veigar (i:2.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 11:20:06 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:2.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-4 | 11:20:08 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:4.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 11:20:11 | MOVE Bench -> Board: Veigar (i:4.0) <-> Vazio | None | — | 40 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 11:20:13 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 2 | 2-5 | 11:20:14 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-5 | 11:20:16 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:4.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 11:20:19 | MOVE Bench -> Board: Veigar (i:4.0) <-> Karma (i:2.0) | None | — | 48 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 11:20:21 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 48 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 11:20:23 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:4.0) | None | — | 48 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-6 | 11:20:25 | MOVE Bench -> Board: Veigar (i:4.0) <-> LeBlanc (i:4.0) | None | — | 48 | 3 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 11:20:28 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Veigar (i:2.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 11:20:29 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 11:20:31 | MOVE Bench -> Board: Karma (i:2.0) <-> LeBlanc (i:4.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 2-7 | 11:20:33 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Veigar (i:2.0) | None | — | 58 | 4 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 11:20:37 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 11:20:39 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-1 | 11:20:40 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:2.0) | None | — | 70 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 11:20:44 | MOVE Bench -> Board: Veigar (i:2.0) <-> LeBlanc (i:4.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 11:20:46 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Veigar (i:2.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 11:20:47 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:2.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-2 | 11:20:49 | MOVE Bench -> Board: Veigar (i:2.0) <-> LeBlanc (i:4.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 11:20:53 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Karma (i:2.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 11:20:55 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-3 | 11:20:57 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:2.0) | None | — | 96 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 11:21:01 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 11:21:02 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 11:21:04 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:2.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-4 | 11:21:06 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:4.0) | None | — | 109 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 11:21:09 | MOVE Bench -> Board: Veigar (i:4.0) <-> Veigar (i:2.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 11:21:11 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-5 | 11:21:13 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_SparringGloves -> Veigar (i:2.0) | None | — | 120 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-5 | 11:21:14 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:4.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 11:21:18 | MOVE Bench -> Board: Veigar (i:4.0) <-> Veigar (i:2.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 11:21:20 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 11:21:21 | MOVE Bench -> Board: Karma (i:2.0) <-> LeBlanc (i:4.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-6 | 11:21:23 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Veigar (i:2.0) | None | — | 130 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 11:21:26 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_ChainVest -> Veigar (i:2.0) | None | — | 140 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-7 | 11:21:28 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NegatronCloak -> Veigar (i:2.0) | None | — | 140 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 3-7 | 11:21:30 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:4.0) | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 3-7 | 11:21:32 | MOVE Bench -> Board: Veigar (i:4.0) <-> LeBlanc (i:4.0) | None | — | 140 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 11:21:36 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Veigar (i:2.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 11:21:38 | MOVE Bench -> Board: Veigar (i:2.0) <-> Veigar (i:4.0) | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-1 | 11:21:39 | MOVE Bench -> Board: Veigar (i:4.0) <-> Vazio | None | — | 151 | 5 | — | — | -0.0100 |  |
| Jogador 2 | 4-1 | 11:21:41 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 150 | 5 | — | — | 0.0100 |  |
| Jogador 2 | 4-2 | 11:21:45 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 11:21:46 | MOVE Bench -> Board: Veigar (i:2.0) <-> LeBlanc (i:4.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 11:21:48 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Karma (i:2.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-2 | 11:21:50 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:21:53 | MOVE Bench -> Board: Veigar (i:2.0) <-> LeBlanc (i:4.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:21:55 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Veigar (i:4.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:21:57 | MOVE Bench -> Board: Veigar (i:4.0) <-> Veigar (i:2.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-3 | 11:21:58 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 171 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 11:22:02 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:4.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 11:22:04 | MOVE Bench -> Board: Veigar (i:4.0) <-> Veigar (i:2.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-4 | 11:22:06 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 182 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 11:22:09 | MOVE Bench -> Board: Karma (i:2.0) <-> LeBlanc (i:4.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 11:22:11 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Veigar (i:4.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 11:22:12 | MOVE Bench -> Board: Veigar (i:4.0) <-> Veigar (i:2.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 2 | 4-5 | 11:22:14 | MOVE Bench -> Board: Veigar (i:2.0) <-> LeBlanc (i:4.0) | None | — | 193 | 5 | — | — | 0.0000 |  |
| Jogador 3 | ? | 11:19:00 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 3 | 1-1 | 11:19:04 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-1 | 11:19:05 | MOVE Bench -> Board: Ornn (i:2.0) <-> Akali (i:2.0) | None | — | 1 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 1-1 | 11:19:07 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-1 | 11:19:09 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-2 | 11:19:12 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 11:19:15 | MOVE Bench -> Board: Ornn (i:2.0) <-> Akali (i:2.0) | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 1-2 | 11:19:16 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-2 | 11:19:17 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-3 | 11:19:20 | COMPROU: Xayah (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-3 | 11:19:22 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 4 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 1-3 | 11:19:24 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-3 | 11:19:26 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 11:19:29 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 8 | 0 | — | — | 0.0100 |  |
| Jogador 3 | 1-4 | 11:19:31 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 1-4 | 11:19:33 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 11:19:36 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 11:19:38 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 11:19:40 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 3 | 2-1 | 11:19:42 | MOVE Bench -> Board: Xayah (i:2.0) <-> Leona (i:2.0) | None | — | 13 | 0 | — | — | -0.0100 |  |
| Jogador 3 | 2-2 | 11:19:45 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-2 | 11:19:47 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 19 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 2-2 | 11:19:49 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 19 | 1 | — | — | 0.0100 |  |
| Jogador 3 | 2-2 | 11:19:51 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 11:19:54 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 11:19:56 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 11:19:58 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-3 | 11:19:59 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 3 | 2-4 | 11:20:03 | MOVE Bench -> Board: Leona (i:2.0) <-> Xayah (i:2.0) | None | — | 34 | 2 | — | — | -0.0100 |  |
| Jogador 3 | 2-4 | 11:20:04 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 34 | 2 | — | — | -0.0100 |  |
| Jogador 3 | 2-4 | 11:20:06 | PASSOU TURNO | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 11:20:11 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 11:20:13 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 43 | 3 | — | — | 0.0100 |  |
| Jogador 3 | 2-5 | 11:20:14 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 2-5 | 11:20:16 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 11:20:19 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Leona (i:2.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 11:20:21 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Leona (i:2.0) | None | — | 53 | 4 | — | — | 0.0000 |  |
| Jogador 3 | 2-6 | 11:20:23 | COMPROU: LeBlanc (Custo 2 \| i:4.0) | None | — | 51 | 4 | — | — | 0.0100 |  |
| Jogador 3 | 2-6 | 11:20:25 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Ornn (i:2.0) | None | — | 51 | 4 | — | — | -0.0200 |  |
| Jogador 3 | 2-7 | 11:20:28 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 61 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 2-7 | 11:20:29 | MOVE Bench -> Board: Xayah (i:2.0) <-> LeBlanc (i:4.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 2-7 | 11:20:31 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Ornn (i:2.0) | None | — | 61 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 2-7 | 11:20:33 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 61 | 5 | — | — | 0.0200 |  |
| Jogador 3 | 3-1 | 11:20:37 | MOVE Bench -> Board: Xayah (i:2.0) <-> Leona (i:2.0) | None | — | 73 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 3-1 | 11:20:39 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-1 | 11:20:40 | MOVE Bench -> Board: Ornn (i:2.0) <-> LeBlanc (i:4.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 11:20:44 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_SparringGloves -> Xayah (i:2.0) | None | — | 85 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 3-2 | 11:20:46 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Leona (i:2.0) | None | — | 85 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 3-2 | 11:20:47 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-2 | 11:20:49 | MOVE Bench -> Board: Ornn (i:2.0) <-> LeBlanc (i:4.0) | None | — | 85 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 3-3 | 11:20:53 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Xayah (i:2.0) | None | — | 95 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-3 | 11:20:55 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 95 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 3-3 | 11:20:57 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 95 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 11:21:01 | MOVE Bench -> Board: Leona (i:2.0) <-> Xayah (i:2.0) | None | — | 105 | 5 | — | — | 0.0200 |  |
| Jogador 3 | 3-4 | 11:21:02 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 105 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 11:21:04 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 105 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-4 | 11:21:06 | PASSOU TURNO | None | — | 105 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 11:21:09 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 11:21:11 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 11:21:13 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 116 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-5 | 11:21:14 | MOVE Bench -> Board: Xayah (i:2.0) <-> Ornn (i:2.0) | None | — | 116 | 5 | — | — | -0.0200 |  |
| Jogador 3 | 3-6 | 11:21:18 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 11:21:20 | MOVE Bench -> Board: Ornn (i:2.0) <-> Xayah (i:2.0) | None | — | 127 | 5 | — | — | 0.0200 |  |
| Jogador 3 | 3-6 | 11:21:21 | MOVE Bench -> Board: Xayah (i:2.0) <-> Leona (i:2.0) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-6 | 11:21:23 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 127 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 11:21:26 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> LeBlanc (i:4.0) | None | — | 138 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 3-7 | 11:21:28 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_RecurveBow -> LeBlanc (i:4.0) | None | — | 138 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 3-7 | 11:21:30 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 138 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 3-7 | 11:21:32 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 138 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 11:21:36 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 11:21:38 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 11:21:39 | MOVE Bench -> Board: Ornn (i:2.0) <-> Vazio | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-1 | 11:21:41 | COMPROU: Rubrivirim (Custo 1 \| i:2.0) | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 11:21:45 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 160 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 4-2 | 11:21:46 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-2 | 11:21:48 | PASSOU TURNO | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:21:53 | MOVE Bench -> Board: Leona (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 173 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 4-3 | 11:21:55 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:21:57 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-3 | 11:21:58 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 173 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 11:22:02 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 11:22:04 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-4 | 11:22:06 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Ornn (i:2.0) | None | — | 186 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 4-5 | 11:22:09 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-5 | 11:22:11 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rubrivirim (i:2.0) | None | — | 199 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 4-5 | 11:22:12 | MOVE Bench -> Board: Rubrivirim (i:2.0) <-> Leona (i:2.0) | None | — | 199 | 5 | — | — | -0.0100 |  |
| Jogador 3 | 4-5 | 11:22:14 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 11:22:17 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 11:22:19 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 11:22:20 | MOVE Bench -> Board: Leona (i:2.0) <-> Ornn (i:2.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 11:22:21 | MOVE Bench -> Board: Ornn (i:2.0) <-> Ornn (i:2.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-6 | 11:22:23 | MOVE Bench -> Board: Ornn (i:2.0) <-> LeBlanc (i:4.0) | None | — | 210 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 11:22:25 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Ornn (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 11:22:27 | MOVE Bench -> Board: Ornn (i:2.0) <-> Leona (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 4-7 | 11:22:28 | MOVE Bench -> Board: Leona (i:2.0) <-> LeBlanc (i:4.0) | None | — | 220 | 5 | — | — | 0.0100 |  |
| Jogador 3 | 4-7 | 11:22:30 | MOVE Bench -> Board: LeBlanc (i:4.0) <-> Ornn (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-1 | 11:22:33 | PASSOU TURNO | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 3 | 5-2 | 11:22:41 | PASSOU TURNO | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 4 | ? | 11:19:00 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 4 | 1-1 | 11:19:04 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-1 | 11:19:05 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-1 | 11:19:07 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-1 | 11:19:09 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 11:19:12 | MOVE Bench -> Board: Camille (i:2.0) <-> Yorick (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 11:19:15 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 4 | 1-2 | 11:19:16 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-2 | 11:19:17 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 11:19:20 | COMPROU: Yorick (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 4 | 1-3 | 11:19:22 | MOVE Bench -> Board: Yorick (i:2.0) <-> Camille (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 11:19:24 | MOVE Bench -> Board: Camille (i:2.0) <-> Yorick (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-3 | 11:19:26 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 11:19:29 | MOVE Bench -> Board: Yorick (i:2.0) <-> Camille (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 11:19:31 | MOVE Bench -> Board: Camille (i:2.0) <-> Yorick (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 1-4 | 11:19:33 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 11:19:36 | COMPROU: Leona (Custo 1 \| i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 11:19:38 | MOVE Bench -> Board: Leona (i:2.0) <-> Camille (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 11:19:40 | MOVE Bench -> Board: Camille (i:2.0) <-> Yorick (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-1 | 11:19:42 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 11:19:45 | MOVE Bench -> Board: Leona (i:2.0) <-> Camille (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 11:19:47 | MOVE Bench -> Board: Camille (i:2.0) <-> Yorick (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 11:19:49 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-2 | 11:19:51 | MOVE Bench -> Board: Yorick (i:2.0) <-> Camille (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 11:19:54 | VENDEU: Camille (i:2.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 11:19:56 | COMPROU: Xayah (Custo 1 \| i:2.0) | None | — | 30 | 2 | — | — | 0.0000 |  |
| Jogador 4 | 2-3 | 11:19:58 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Yorick (i:2.0) | None | — | 30 | 2 | — | — | 0.0100 |  |
| Jogador 4 | 2-3 | 11:19:59 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NegatronCloak -> Yorick (i:2.0) | None | — | 30 | 2 | — | — | 0.0100 |  |
| Jogador 4 | 2-4 | 11:20:03 | MOVE Bench -> Board: Xayah (i:2.0) <-> Yorick (i:2.0) | None | — | 39 | 3 | — | — | -0.0100 |  |
| Jogador 4 | 2-4 | 11:20:04 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 39 | 3 | — | — | 0.0100 |  |
| Jogador 4 | 2-4 | 11:20:06 | MOVE Bench -> Board: Leona (i:2.0) <-> Xayah (i:2.0) | None | — | 39 | 3 | — | — | 0.0100 |  |
| Jogador 4 | 2-4 | 11:20:08 | MOVE Bench -> Board: Xayah (i:2.0) <-> Yorick (i:2.0) | None | — | 39 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 11:20:11 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 11:20:13 | MOVE Bench -> Board: Leona (i:2.0) <-> Vazio | None | — | 47 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-5 | 11:20:14 | COMPROU: Rakan (Custo 1 \| i:2.0) | None | — | 46 | 3 | — | — | 0.0100 |  |
| Jogador 4 | 2-5 | 11:20:16 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 11:20:19 | MOVE Bench -> Board: Yorick (i:2.0) <-> Xayah (i:2.0) | None | — | 56 | 4 | — | — | -0.0100 |  |
| Jogador 4 | 2-6 | 11:20:21 | MOVE Bench -> Board: Xayah (i:2.0) <-> Rakan (i:2.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 2-6 | 11:20:23 | PASSOU TURNO | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 11:20:28 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 2-7 | 11:20:29 | MOVE Bench -> Board: Yorick (i:2.0) <-> Xayah (i:2.0) | None | — | 66 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 2-7 | 11:20:31 | MOVE Bench -> Board: Xayah (i:2.0) <-> Leona (i:2.0) | None | — | 66 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 2-7 | 11:20:33 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 66 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 11:20:37 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 11:20:39 | MOVE Bench -> Board: Rakan (i:2.0) <-> Leona (i:2.0) | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-1 | 11:20:40 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 76 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 11:20:44 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-2 | 11:20:46 | MOVE Bench -> Board: Rakan (i:2.0) <-> Xayah (i:2.0) | None | — | 87 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 3-2 | 11:20:47 | MOVE Bench -> Board: Xayah (i:2.0) <-> Yorick (i:2.0) | None | — | 87 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 3-2 | 11:20:49 | PASSOU TURNO | None | — | 87 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 11:20:53 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 11:20:55 | MOVE Bench -> Board: Leona (i:2.0) <-> Xayah (i:2.0) | None | — | 98 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-3 | 11:20:57 | MOVE Bench -> Board: Xayah (i:2.0) <-> Yorick (i:2.0) | None | — | 98 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 3-4 | 11:21:01 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 11:21:02 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Rakan (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 11:21:04 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-4 | 11:21:06 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 11:21:09 | MOVE Bench -> Board: Yorick (i:2.0) <-> Xayah (i:2.0) | None | — | 120 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 3-5 | 11:21:11 | MOVE Bench -> Board: Xayah (i:2.0) <-> Yorick (i:2.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-5 | 11:21:13 | PASSOU TURNO | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 11:21:18 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-6 | 11:21:20 | MOVE Bench -> Board: Yorick (i:2.0) <-> Xayah (i:2.0) | None | — | 132 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 3-6 | 11:21:21 | MOVE Bench -> Board: Xayah (i:2.0) <-> Rakan (i:2.0) | None | — | 132 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 3-6 | 11:21:23 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 132 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 11:21:26 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Xayah (i:2.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 11:21:28 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Xayah (i:2.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 11:21:30 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 3-7 | 11:21:32 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 143 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 11:21:36 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 11:21:38 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-1 | 11:21:39 | MOVE Bench -> Board: Yorick (i:2.0) <-> Xayah (i:2.0) | None | — | 153 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 4-1 | 11:21:41 | MOVE Bench -> Board: Xayah (i:2.0) <-> Vazio | None | — | 153 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-2 | 11:21:45 | COMPROU: Yunara (Custo 2 \| i:4.0) | None | — | 162 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-2 | 11:21:46 | MOVE Bench -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 162 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 4-2 | 11:21:48 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 162 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-2 | 11:21:50 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yunara (i:4.0) | None | — | 162 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 4-3 | 11:21:53 | MOVE Bench -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:21:55 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:21:57 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-3 | 11:21:58 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 174 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 11:22:02 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yunara (i:4.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-4 | 11:22:04 | MOVE Bench -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 185 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 4-4 | 11:22:06 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 185 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 11:22:09 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yunara (i:4.0) | None | — | 197 | 5 | — | — | 0.0200 |  |
| Jogador 4 | 4-5 | 11:22:11 | MOVE Bench -> Board: Yunara (i:4.0) <-> Rakan (i:2.0) | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 11:22:12 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-5 | 11:22:14 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 197 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:22:17 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:22:19 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:22:20 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:22:21 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-6 | 11:22:23 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 209 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 11:22:25 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 11:22:27 | MOVE Bench -> Board: Rakan (i:2.0) <-> Leona (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 11:22:28 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 4-7 | 11:22:30 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 220 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:22:33 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yunara (i:4.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:22:35 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Xayah (i:2.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:22:36 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_SparringGloves -> Rakan (i:2.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-1 | 11:22:37 | MOVE Bench -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 230 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 5-1 | 11:22:39 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 11:22:41 | MOVE Bench -> Board: Leona (i:2.0) <-> Yunara (i:4.0) | None | — | 241 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 5-2 | 11:22:43 | MOVE Bench -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 11:22:44 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 11:22:46 | MOVE Bench -> Board: Leona (i:2.0) <-> Rakan (i:2.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-2 | 11:22:47 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 11:22:49 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yunara (i:4.0) | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 11:22:51 | MOVE Bench -> Board: Yunara (i:4.0) <-> Rakan (i:2.0) | None | — | 251 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 5-3 | 11:22:52 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-3 | 11:22:53 | PASSOU TURNO | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 11:22:57 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yunara (i:4.0) | None | — | 261 | 5 | — | — | 0.0200 |  |
| Jogador 4 | 5-4 | 11:22:58 | MOVE Bench -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 261 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 11:23:00 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 261 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 11:23:02 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 261 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-4 | 11:23:03 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 261 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 11:23:05 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 11:23:07 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 11:23:08 | MOVE Bench -> Board: Rakan (i:2.0) <-> Leona (i:2.0) | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 11:23:09 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-5 | 11:23:10 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 272 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:23:13 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 283 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:23:14 | MOVE Bench -> Board: Leona (i:2.0) <-> Yorick (i:2.0) | None | — | 283 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:23:15 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 283 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:23:16 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 283 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-6 | 11:23:18 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 283 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 11:23:20 | EQUIP_FROM_INVENTORY: TFT_Item_Quicksilver -> Yorick (i:2.0) (tabuleiro slot 24) | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 11:23:21 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 11:23:23 | MOVE Bench -> Board: Leona (i:2.0) <-> Rakan (i:2.0) | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 11:23:24 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 5-7 | 11:23:25 | MOVE Bench -> Board: Yorick (i:2.0) <-> Leona (i:2.0) | None | — | 293 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 11:23:27 | MOVE Bench -> Board: Leona (i:2.0) <-> Yunara (i:4.0) | None | — | 305 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 6-1 | 11:23:28 | MOVE Bench -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 305 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 6-1 | 11:23:29 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 305 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 6-1 | 11:23:30 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yunara (i:4.0) | None | — | 305 | 5 | — | — | 0.0100 |  |
| Jogador 4 | 6-1 | 11:23:31 | MOVE Bench -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 305 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-1 | 11:23:32 | MOVE Bench -> Board: Yorick (i:2.0) <-> Rakan (i:2.0) | None | — | 305 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:23:35 | MOVE Bench -> Board: Rakan (i:2.0) <-> Yorick (i:2.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:23:36 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:23:37 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yunara (i:4.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:23:38 | MOVE Bench -> Board: Yunara (i:4.0) <-> Yorick (i:2.0) | None | — | 315 | 5 | — | — | -0.0100 |  |
| Jogador 4 | 6-2 | 11:23:39 | MOVE Bench -> Board: Yorick (i:2.0) <-> Yorick (i:2.0) | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-2 | 11:23:40 | PASSOU TURNO | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-3 | 11:23:42 | PASSOU TURNO | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-4 | 11:23:49 | PASSOU TURNO | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 4 | 6-5 | 11:23:57 | PASSOU TURNO | None | — | 315 | 5 | — | — | 0.0000 |  |
| Jogador 5 | ? | 11:19:00 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0200 |  |
| Jogador 5 | 1-1 | 11:19:04 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 1-1 | 11:19:05 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Yorick (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-1 | 11:19:07 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 1-1 | 11:19:09 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 1-2 | 11:19:12 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 5 | 1-2 | 11:19:15 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Yorick (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 11:19:16 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-2 | 11:19:17 | MOVE Bench -> Board: Yorick (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 11:19:20 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 11:19:22 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-3 | 11:19:24 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 4 | 0 | — | — | -0.0200 |  |
| Jogador 5 | 1-3 | 11:19:26 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 11:19:29 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 8 | 0 | — | — | 0.0300 |  |
| Jogador 5 | 1-4 | 11:19:31 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 1-4 | 11:19:33 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 8 | 0 | — | — | -0.0300 |  |
| Jogador 5 | 2-1 | 11:19:36 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Rek'Sai (i:2.0) | None | — | 13 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 2-1 | 11:19:38 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_SparringGloves -> Rek'Sai (i:2.0) | None | — | 13 | 0 | — | — | 0.0100 |  |
| Jogador 5 | 2-1 | 11:19:40 | COMPROU: Rakan (Custo 1 \| i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 5 | 2-1 | 11:19:42 | MOVE Bench -> Board: Rakan (i:2.0) <-> Veigar (i:2.0) | None | — | 12 | 0 | — | — | 0.0300 |  |
| Jogador 5 | 2-2 | 11:19:45 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-2 | 11:19:47 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rakan (i:2.0) | None | — | 19 | 1 | — | — | -0.0200 |  |
| Jogador 5 | 2-2 | 11:19:49 | MOVE Bench -> Board: Rakan (i:2.0) <-> Veigar (i:2.0) | None | — | 19 | 1 | — | — | 0.0200 |  |
| Jogador 5 | 2-2 | 11:19:51 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 11:19:54 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 11:19:56 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Veigar (i:2.0) | None | — | 28 | 2 | — | — | 0.0200 |  |
| Jogador 5 | 2-3 | 11:19:58 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-3 | 11:19:59 | MOVE Bench -> Board: Rakan (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 11:20:03 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Veigar (i:2.0) | None | — | 36 | 2 | — | — | 0.0100 |  |
| Jogador 5 | 2-4 | 11:20:04 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 36 | 2 | — | — | -0.0100 |  |
| Jogador 5 | 2-4 | 11:20:06 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-4 | 11:20:08 | PASSOU TURNO | None | — | 36 | 2 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:20:11 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:20:13 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 46 | 3 | — | — | -0.0100 |  |
| Jogador 5 | 2-5 | 11:20:14 | PASSOU TURNO | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-5 | 11:20:16 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 46 | 3 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 11:20:19 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 11:20:21 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Cascalho (i:2.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 11:20:23 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-6 | 11:20:25 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 56 | 4 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 11:20:28 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Cascalho (i:2.0) | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 11:20:29 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 67 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 2-7 | 11:20:31 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 67 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 2-7 | 11:20:33 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 67 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 3-1 | 11:20:37 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Cascalho (i:2.0) | None | — | 80 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-1 | 11:20:39 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rakan (i:2.0) | None | — | 80 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-1 | 11:20:40 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 80 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-2 | 11:20:44 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Cascalho (i:2.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 11:20:46 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-2 | 11:20:47 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rakan (i:2.0) | None | — | 94 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-2 | 11:20:49 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 94 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-3 | 11:20:53 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 108 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-3 | 11:20:55 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rakan (i:2.0) | None | — | 108 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-3 | 11:20:57 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 11:21:01 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 11:21:02 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Cascalho (i:2.0) | None | — | 121 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-4 | 11:21:04 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 121 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-4 | 11:21:06 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rakan (i:2.0) | None | — | 121 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-5 | 11:21:09 | MOVE Bench -> Board: Rakan (i:2.0) <-> Veigar (i:2.0) | None | — | 131 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 3-5 | 11:21:11 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-5 | 11:21:13 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rakan (i:2.0) | None | — | 131 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 3-5 | 11:21:14 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 131 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 11:21:18 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 142 | 5 | — | — | -0.0300 |  |
| Jogador 5 | 3-6 | 11:21:20 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Veigar (i:2.0) | None | — | 142 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 3-6 | 11:21:21 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 142 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-6 | 11:21:23 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 142 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 3-7 | 11:21:26 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NegatronCloak -> Cascalho (i:2.0) | None | — | 152 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 3-7 | 11:21:28 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_SparringGloves -> Cascalho (i:2.0) | None | — | 152 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 3-7 | 11:21:30 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Veigar (i:2.0) | None | — | 152 | 5 | — | — | 0.0300 |  |
| Jogador 5 | 3-7 | 11:21:32 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 152 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 4-1 | 11:21:36 | MOVE Bench -> Board: Rakan (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-1 | 11:21:38 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 164 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 4-1 | 11:21:39 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rakan (i:2.0) | None | — | 164 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 4-1 | 11:21:41 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 164 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 11:21:45 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 175 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 4-2 | 11:21:46 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 175 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-2 | 11:21:48 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-2 | 11:21:50 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 175 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 11:21:53 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 187 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 4-3 | 11:21:55 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 187 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 4-3 | 11:21:57 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rakan (i:2.0) | None | — | 187 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-3 | 11:21:58 | PASSOU TURNO | None | — | 187 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 11:22:02 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 198 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-4 | 11:22:04 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-4 | 11:22:06 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rakan (i:2.0) | None | — | 198 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 11:22:09 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 208 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 4-5 | 11:22:11 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 208 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 4-5 | 11:22:12 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 208 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-5 | 11:22:14 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 208 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 4-6 | 11:22:17 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rakan (i:2.0) | None | — | 219 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 4-6 | 11:22:19 | MOVE Bench -> Board: Rakan (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-6 | 11:22:20 | PASSOU TURNO | None | — | 219 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 11:22:25 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_GiantsBelt -> Rek'Sai (i:2.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 4-7 | 11:22:27 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 230 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 4-7 | 11:22:28 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rakan (i:2.0) | None | — | 230 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 4-7 | 11:22:30 | MOVE Bench -> Board: Rakan (i:2.0) <-> Veigar (i:2.0) | None | — | 230 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 11:22:33 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 11:22:35 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 241 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 5-1 | 11:22:36 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Veigar (i:2.0) | None | — | 241 | 5 | — | — | 0.0300 |  |
| Jogador 5 | 5-1 | 11:22:37 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 241 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-1 | 11:22:39 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 241 | 5 | — | — | -0.0300 |  |
| Jogador 5 | 5-2 | 11:22:41 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-2 | 11:22:43 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 251 | 5 | — | — | 0.0300 |  |
| Jogador 5 | 5-2 | 11:22:44 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-2 | 11:22:46 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 251 | 5 | — | — | -0.0300 |  |
| Jogador 5 | 5-2 | 11:22:47 | PASSOU TURNO | None | — | 251 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-3 | 11:22:49 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 262 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 5-3 | 11:22:51 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 262 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-3 | 11:22:52 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 262 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-3 | 11:22:53 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 262 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 5-3 | 11:22:55 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 262 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-4 | 11:22:57 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_NeedlesslyLargeRod -> Rakan (i:2.0) | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-4 | 11:22:58 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-4 | 11:23:00 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Cascalho (i:2.0) | None | — | 273 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 5-4 | 11:23:02 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 273 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 5-4 | 11:23:03 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rakan (i:2.0) | None | — | 273 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-5 | 11:23:05 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 284 | 5 | — | — | 0.0200 |  |
| Jogador 5 | 5-5 | 11:23:07 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-5 | 11:23:08 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Rakan (i:2.0) | None | — | 284 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-5 | 11:23:09 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 284 | 5 | — | — | 0.0100 |  |
| Jogador 5 | 5-5 | 11:23:10 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 284 | 5 | — | — | -0.0200 |  |
| Jogador 5 | 5-6 | 11:23:13 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Veigar (i:2.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-6 | 11:23:14 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-6 | 11:23:15 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rakan (i:2.0) | None | — | 295 | 5 | — | — | -0.0100 |  |
| Jogador 5 | 5-6 | 11:23:16 | MOVE Bench -> Board: Rakan (i:2.0) <-> Veigar (i:2.0) | None | — | 295 | 5 | — | — | 0.0300 |  |
| Jogador 5 | 5-6 | 11:23:18 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 295 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-7 | 11:23:20 | EQUIP_FROM_INVENTORY: TFT_Item_MadredsBloodrazor -> Rek'Sai (i:2.0) (tabuleiro slot 23) | None | — | 306 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-7 | 11:23:21 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rakan (i:2.0) | None | — | 306 | 5 | — | — | -0.0300 |  |
| Jogador 5 | 5-7 | 11:23:23 | MOVE Bench -> Board: Rakan (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 306 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 5-7 | 11:23:24 | PASSOU TURNO | None | — | 306 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 6-1 | 11:23:27 | PASSOU TURNO | None | — | 306 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 6-2 | 11:23:35 | PASSOU TURNO | None | — | 306 | 5 | — | — | 0.0000 |  |
| Jogador 5 | 6-3 | 11:23:42 | PASSOU TURNO | None | — | 306 | 5 | — | — | 0.0000 |  |
| Jogador 6 | ? | 11:19:00 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | -0.0200 |  |
| Jogador 6 | 1-1 | 11:19:04 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-1 | 11:19:05 | MOVE Bench -> Board: Varus (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-1 | 11:19:07 | COMPROU: Xayah (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-1 | 11:19:09 | MOVE Bench -> Board: Xayah (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 11:19:12 | COMPROU: Xayah (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 1-2 | 11:19:15 | MOVE Bench -> Board: Xayah (i:2.0) <-> Cascalho (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 11:19:16 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-2 | 11:19:17 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 1 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 11:19:20 | MOVE Bench -> Board: Xayah (i:2.0) <-> Cascalho (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 11:19:22 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 11:19:24 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-3 | 11:19:26 | MOVE Bench -> Board: Xayah (i:2.0) <-> Cascalho (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 11:19:29 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Xayah (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 11:19:31 | MOVE Bench -> Board: Xayah (i:2.0) <-> Xayah (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 1-4 | 11:19:33 | MOVE Bench -> Board: Xayah (i:2.0) <-> Cascalho (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 11:19:36 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Cascalho (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 11:19:38 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NeedlesslyLargeRod -> Cascalho (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-1 | 11:19:40 | BUY XP | None | — | 9 | 0 | — | — | -0.0100 |  |
| Jogador 6 | 2-1 | 11:19:42 | BUY XP | None | — | 5 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:19:45 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 10 | 0 | — | — | 0.0100 |  |
| Jogador 6 | 2-2 | 11:19:47 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:19:49 | MOVE Bench -> Board: Xayah (i:2.0) <-> Xayah (i:2.0) | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-2 | 11:19:51 | MOVE Bench -> Board: Xayah (i:2.0) <-> Vazio | None | — | 10 | 0 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 11:19:54 | COMPROU: Akali (Custo 1 \| i:2.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 11:19:56 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 16 | 1 | — | — | 0.0200 |  |
| Jogador 6 | 2-3 | 11:19:58 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 16 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-3 | 11:19:59 | MOVE Bench -> Board: Xayah (i:2.0) <-> Akali (i:2.0) | None | — | 16 | 1 | — | — | -0.0200 |  |
| Jogador 6 | 2-4 | 11:20:03 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 22 | 1 | — | — | 0.0100 |  |
| Jogador 6 | 2-4 | 11:20:04 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 11:20:06 | MOVE Bench -> Board: Xayah (i:2.0) <-> Xayah (i:2.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-4 | 11:20:08 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 22 | 1 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 11:20:11 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 31 | 2 | — | — | -0.0100 |  |
| Jogador 6 | 2-5 | 11:20:13 | MOVE Bench -> Board: Akali (i:2.0) <-> Xayah (i:2.0) | None | — | 31 | 2 | — | — | 0.0200 |  |
| Jogador 6 | 2-5 | 11:20:14 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 31 | 2 | — | — | 0.0000 |  |
| Jogador 6 | 2-5 | 11:20:16 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 31 | 2 | — | — | -0.0200 |  |
| Jogador 6 | 2-6 | 11:20:19 | MOVE Bench -> Board: Akali (i:2.0) <-> Xayah (i:2.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 11:20:21 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 11:20:23 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-6 | 11:20:25 | MOVE Bench -> Board: Xayah (i:2.0) <-> Xayah (i:2.0) | None | — | 41 | 3 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 11:20:28 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 11:20:29 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 11:20:31 | MOVE Bench -> Board: Xayah (i:2.0) <-> Cascalho (i:2.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 2-7 | 11:20:33 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 11:20:37 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Xayah (i:2.0) | None | — | 63 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-1 | 11:20:39 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-1 | 11:20:40 | MOVE Bench -> Board: Xayah (i:2.0) <-> Cascalho (i:2.0) | None | — | 63 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 11:20:44 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 11:20:46 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 11:20:47 | MOVE Bench -> Board: Xayah (i:2.0) <-> Akali (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-2 | 11:20:49 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 73 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 3-3 | 11:20:53 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 84 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-3 | 11:20:55 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Akali (i:2.0) | None | — | 84 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 3-3 | 11:20:57 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 84 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-4 | 11:21:01 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 94 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 11:21:02 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 94 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-4 | 11:21:04 | COMPROU: Rammus (Custo 3 \| i:6.0) | None | — | 91 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-4 | 11:21:06 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 91 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-5 | 11:21:09 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 103 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-5 | 11:21:11 | MOVE Bench -> Board: Akali (i:2.0) <-> Rammus (i:6.0) | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-5 | 11:21:13 | PASSOU TURNO | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-6 | 11:21:18 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 115 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-6 | 11:21:20 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 115 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-6 | 11:21:21 | MOVE Bench -> Board: Akali (i:2.0) <-> Cascalho (i:2.0) | None | — | 115 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 3-6 | 11:21:23 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 115 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 11:21:26 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 126 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 3-7 | 11:21:28 | MOVE Bench -> Board: Rammus (i:6.0) <-> Cascalho (i:2.0) | None | — | 126 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 3-7 | 11:21:30 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 126 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 3-7 | 11:21:32 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 126 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 4-1 | 11:21:36 | MOVE Bench -> Board: Rammus (i:6.0) <-> Akali (i:2.0) | None | — | 138 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 11:21:38 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 138 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 4-1 | 11:21:39 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 138 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-1 | 11:21:41 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Akali (i:2.0) | None | — | 138 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 4-2 | 11:21:45 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 148 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-2 | 11:21:46 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 11:21:48 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Xayah (i:2.0) | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-2 | 11:21:50 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 11:21:53 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 159 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-3 | 11:21:55 | MOVE Bench -> Board: Akali (i:2.0) <-> Xayah (i:2.0) | None | — | 159 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 4-3 | 11:21:57 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-3 | 11:21:58 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 159 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 4-4 | 11:22:02 | MOVE Bench -> Board: Akali (i:2.0) <-> Rammus (i:6.0) | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-4 | 11:22:04 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 169 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 4-4 | 11:22:06 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 169 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 11:22:09 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Akali (i:2.0) | None | — | 181 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-5 | 11:22:11 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NeedlesslyLargeRod -> Akali (i:2.0) | None | — | 181 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-5 | 11:22:12 | MOVE Bench -> Board: Xayah (i:2.0) <-> Rammus (i:6.0) | None | — | 181 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 4-5 | 11:22:14 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 181 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-6 | 11:22:17 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-6 | 11:22:19 | MOVE Bench -> Board: Xayah (i:2.0) <-> Akali (i:2.0) | None | — | 192 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-6 | 11:22:20 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 192 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-6 | 11:22:21 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 192 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 4-6 | 11:22:23 | MOVE Bench -> Board: Rammus (i:6.0) <-> Akali (i:2.0) | None | — | 192 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 4-7 | 11:22:25 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NegatronCloak -> Xayah (i:2.0) | None | — | 203 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-7 | 11:22:27 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_NeedlesslyLargeRod -> Xayah (i:2.0) | None | — | 203 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-7 | 11:22:28 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 203 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 4-7 | 11:22:30 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 203 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-1 | 11:22:33 | MOVE Bench -> Board: Rammus (i:6.0) <-> Cascalho (i:2.0) | None | — | 215 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-1 | 11:22:35 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 215 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-1 | 11:22:36 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 215 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-1 | 11:22:37 | MOVE Bench -> Board: Akali (i:2.0) <-> Cascalho (i:2.0) | None | — | 215 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 5-1 | 11:22:39 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 215 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 11:22:41 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 227 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 5-2 | 11:22:43 | MOVE Bench -> Board: Akali (i:2.0) <-> Xayah (i:2.0) | None | — | 227 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-2 | 11:22:44 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 11:22:46 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-2 | 11:22:47 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Xayah (i:2.0) | None | — | 227 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 11:22:49 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 11:22:51 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-3 | 11:22:52 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Akali (i:2.0) | None | — | 240 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-3 | 11:22:53 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 240 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 5-3 | 11:22:55 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 240 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 11:22:57 | MOVE Bench -> Board: Xayah (i:2.0) <-> Akali (i:2.0) | None | — | 252 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 5-4 | 11:22:58 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 252 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-4 | 11:23:00 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 11:23:02 | MOVE Bench -> Board: Xayah (i:2.0) <-> Rammus (i:6.0) | None | — | 252 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-4 | 11:23:03 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 252 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 5-5 | 11:23:05 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 266 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-5 | 11:23:07 | MOVE Bench -> Board: Akali (i:2.0) <-> Rammus (i:6.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-5 | 11:23:08 | PASSOU TURNO | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:23:13 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 279 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-6 | 11:23:14 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 279 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-6 | 11:23:15 | MOVE Bench -> Board: Akali (i:2.0) <-> Cascalho (i:2.0) | None | — | 279 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 5-6 | 11:23:16 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 279 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-6 | 11:23:18 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 279 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-7 | 11:23:20 | EQUIP_FROM_INVENTORY: DA_18_EmblemSpellweaver -> Akali (i:2.0) (tabuleiro slot 1) | None | — | 292 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 5-7 | 11:23:21 | MOVE Bench -> Board: Rammus (i:6.0) <-> Cascalho (i:2.0) | None | — | 292 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 5-7 | 11:23:23 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 292 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 5-7 | 11:23:24 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 292 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 5-7 | 11:23:25 | MOVE Bench -> Board: Rammus (i:6.0) <-> Akali (i:2.0) | None | — | 292 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 11:23:27 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 302 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 6-1 | 11:23:28 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 302 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 11:23:29 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Akali (i:2.0) | None | — | 302 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 6-1 | 11:23:30 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 302 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-1 | 11:23:31 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 302 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-1 | 11:23:32 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 302 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 11:23:35 | COMPROU: Ornn (Custo 1 \| i:2.0) | None | — | 311 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 11:23:36 | MOVE Bench -> Board: Ornn (i:2.0) <-> Varus (i:2.0) | None | — | 311 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-2 | 11:23:37 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 311 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 11:23:38 | MOVE Bench -> Board: Akali (i:2.0) <-> Ornn (i:2.0) | None | — | 311 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-2 | 11:23:39 | MOVE Bench -> Board: Ornn (i:2.0) <-> Varus (i:2.0) | None | — | 311 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-2 | 11:23:40 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 311 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-3 | 11:23:42 | MOVE Bench -> Board: Akali (i:2.0) <-> Rammus (i:6.0) | None | — | 322 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-3 | 11:23:43 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 322 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-3 | 11:23:44 | MOVE Bench -> Board: Varus (i:2.0) <-> Ornn (i:2.0) | None | — | 322 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 11:23:45 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rammus (i:6.0) | None | — | 322 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 11:23:46 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 322 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-3 | 11:23:47 | MOVE Bench -> Board: Varus (i:2.0) <-> Ornn (i:2.0) | None | — | 322 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-3 | 11:23:48 | MOVE Bench -> Board: Ornn (i:2.0) <-> Akali (i:2.0) | None | — | 322 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-4 | 11:23:49 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 332 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-4 | 11:23:50 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 332 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 11:23:51 | MOVE Bench -> Board: Rammus (i:6.0) <-> Akali (i:2.0) | None | — | 332 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-4 | 11:23:52 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 332 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 11:23:53 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 332 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-4 | 11:23:54 | MOVE Bench -> Board: Rammus (i:6.0) <-> Cascalho (i:2.0) | None | — | 332 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-4 | 11:23:55 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 332 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 11:23:57 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 344 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-5 | 11:23:58 | MOVE Bench -> Board: Akali (i:2.0) <-> Cascalho (i:2.0) | None | — | 344 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 6-5 | 11:23:59 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 344 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-5 | 11:24:00 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 344 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 6-5 | 11:24:01 | MOVE Bench -> Board: Akali (i:2.0) <-> Ornn (i:2.0) | None | — | 344 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-5 | 11:24:02 | MOVE Bench -> Board: Ornn (i:2.0) <-> Varus (i:2.0) | None | — | 344 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 6-5 | 11:24:03 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 344 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-6 | 11:24:05 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Ornn (i:2.0) | None | — | 356 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 6-6 | 11:24:06 | MOVE Bench -> Board: Ornn (i:2.0) <-> Varus (i:2.0) | None | — | 356 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-6 | 11:24:07 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 356 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-6 | 11:24:07 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Akali (i:2.0) | None | — | 356 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-6 | 11:24:08 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 356 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-6 | 11:24:09 | MOVE Bench -> Board: Varus (i:2.0) <-> Ornn (i:2.0) | None | — | 356 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-6 | 11:24:10 | MOVE Bench -> Board: Ornn (i:2.0) <-> Akali (i:2.0) | None | — | 356 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-7 | 11:24:12 | EQUIP_FROM_INVENTORY: DA_18_EmblemRapidfire -> Cascalho (i:2.0) (tabuleiro slot 1) | None | — | 367 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-7 | 11:24:13 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 367 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-7 | 11:24:14 | MOVE Bench -> Board: Varus (i:2.0) <-> Ornn (i:2.0) | None | — | 367 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 6-7 | 11:24:15 | MOVE Bench -> Board: Ornn (i:2.0) <-> Rammus (i:6.0) | None | — | 367 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-7 | 11:24:16 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 367 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 6-7 | 11:24:17 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 367 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 6-7 | 11:24:18 | MOVE Bench -> Board: Akali (i:2.0) <-> Rammus (i:6.0) | None | — | 367 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-1 | 11:24:20 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 377 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 7-1 | 11:24:21 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 377 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 7-1 | 11:24:22 | MOVE Bench -> Board: Akali (i:2.0) <-> Cascalho (i:2.0) | None | — | 377 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 7-1 | 11:24:23 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 377 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-1 | 11:24:24 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 377 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 7-1 | 11:24:24 | MOVE Bench -> Board: Rammus (i:6.0) <-> Cascalho (i:2.0) | None | — | 377 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 7-1 | 11:24:25 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Varus (i:2.0) | None | — | 377 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-2 | 11:24:27 | MOVE Bench -> Board: Varus (i:2.0) <-> Rammus (i:6.0) | None | — | 388 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 7-2 | 11:24:28 | MOVE Bench -> Board: Rammus (i:6.0) <-> Akali (i:2.0) | None | — | 388 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 7-2 | 11:24:29 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 388 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 7-2 | 11:24:30 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 388 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-2 | 11:24:30 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Akali (i:2.0) | None | — | 388 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 7-2 | 11:24:32 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 388 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 7-3 | 11:24:34 | MOVE Bench -> Board: Varus (i:2.0) <-> Cascalho (i:2.0) | None | — | 398 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-3 | 11:24:35 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Xayah (i:2.0) | None | — | 398 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-3 | 11:24:37 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 398 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-3 | 11:24:38 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 398 | 5 | — | — | -0.0100 |  |
| Jogador 6 | 7-3 | 11:24:39 | MOVE Bench -> Board: Akali (i:2.0) <-> Xayah (i:2.0) | None | — | 398 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 7-3 | 11:24:40 | MOVE Bench -> Board: Xayah (i:2.0) <-> Varus (i:2.0) | None | — | 398 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-4 | 11:24:42 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 408 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 7-4 | 11:24:43 | MOVE Bench -> Board: Akali (i:2.0) <-> Rammus (i:6.0) | None | — | 408 | 5 | — | — | 0.0100 |  |
| Jogador 6 | 7-4 | 11:24:44 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 408 | 5 | — | — | 0.0200 |  |
| Jogador 6 | 7-4 | 11:24:46 | MOVE Bench -> Board: Varus (i:2.0) <-> Xayah (i:2.0) | None | — | 408 | 5 | — | — | 0.0000 |  |
| Jogador 6 | 7-4 | 11:24:47 | MOVE Bench -> Board: Xayah (i:2.0) <-> Rammus (i:6.0) | None | — | 408 | 5 | — | — | -0.0200 |  |
| Jogador 6 | 7-4 | 11:24:48 | MOVE Bench -> Board: Rammus (i:6.0) <-> Varus (i:2.0) | None | — | 408 | 5 | — | — | 0.0100 |  |
| Jogador 7 | ? | 11:19:00 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 7 | 1-1 | 11:19:04 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-1 | 11:19:05 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 1 | 0 | — | — | -0.0400 |  |
| Jogador 7 | 1-1 | 11:19:07 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0300 |  |
| Jogador 7 | 1-1 | 11:19:09 | COMPROU: Rek'Sai (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 11:19:12 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Varus (i:2.0) | None | — | 2 | 0 | — | — | 0.0200 |  |
| Jogador 7 | 1-2 | 11:19:15 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 2 | 0 | — | — | -0.0100 |  |
| Jogador 7 | 1-2 | 11:19:16 | MOVE Bench -> Board: Akali (i:2.0) <-> Rek'Sai (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-2 | 11:19:17 | MOVE Bench -> Board: Rek'Sai (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-3 | 11:19:20 | COMPROU: Varus (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 1-3 | 11:19:22 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 4 | 0 | — | — | -0.0300 |  |
| Jogador 7 | 1-3 | 11:19:24 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 4 | 0 | — | — | 0.0200 |  |
| Jogador 7 | 1-3 | 11:19:26 | MOVE Bench -> Board: Varus (i:2.0) <-> Varus (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 1-4 | 11:19:29 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 8 | 0 | — | — | -0.0200 |  |
| Jogador 7 | 1-4 | 11:19:31 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 8 | 0 | — | — | 0.0300 |  |
| Jogador 7 | 1-4 | 11:19:33 | MOVE Bench -> Board: Varus (i:2.0) <-> Vazio | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 11:19:36 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_GiantsBelt -> Varus (i:2.0) | None | — | 14 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 11:19:38 | COMPROU: Akali (Custo 1 \| i:2.0) | None | — | 13 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-1 | 11:19:40 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 13 | 0 | — | — | 0.0000 |  |
| Jogador 7 | 2-1 | 11:19:42 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 13 | 0 | — | — | 0.0100 |  |
| Jogador 7 | 2-2 | 11:19:45 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 21 | 1 | — | — | -0.0100 |  |
| Jogador 7 | 2-2 | 11:19:47 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-2 | 11:19:49 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 21 | 1 | — | — | 0.0200 |  |
| Jogador 7 | 2-2 | 11:19:51 | MOVE Bench -> Board: Varus (i:2.0) <-> Varus (i:2.0) | None | — | 21 | 1 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 11:19:54 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 28 | 2 | — | — | -0.0100 |  |
| Jogador 7 | 2-3 | 11:19:56 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-3 | 11:19:58 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 28 | 2 | — | — | 0.0200 |  |
| Jogador 7 | 2-3 | 11:19:59 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 28 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 11:20:03 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 11:20:04 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 35 | 2 | — | — | 0.0000 |  |
| Jogador 7 | 2-4 | 11:20:06 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 35 | 2 | — | — | -0.0200 |  |
| Jogador 7 | 2-4 | 11:20:08 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 35 | 2 | — | — | 0.0100 |  |
| Jogador 7 | 2-5 | 11:20:11 | MOVE Bench -> Board: Varus (i:2.0) <-> Varus (i:2.0) | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-5 | 11:20:13 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 44 | 3 | — | — | -0.0100 |  |
| Jogador 7 | 2-5 | 11:20:14 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 44 | 3 | — | — | 0.0300 |  |
| Jogador 7 | 2-5 | 11:20:16 | MOVE Bench -> Board: Varus (i:2.0) <-> Vazio | None | — | 44 | 3 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 11:20:19 | CRAFT_AND_EQUIP: TFT_Item_SparringGloves + TFT_Item_NegatronCloak -> Varus (i:2.0) | None | — | 53 | 4 | — | — | 0.0100 |  |
| Jogador 7 | 2-6 | 11:20:21 | COMPROU: Kobuko (Custo 1 \| i:2.0) | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 11:20:23 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 52 | 4 | — | — | 0.0000 |  |
| Jogador 7 | 2-6 | 11:20:25 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 52 | 4 | — | — | 0.0100 |  |
| Jogador 7 | 2-7 | 11:20:28 | MOVE Bench -> Board: Varus (i:2.0) <-> Kobuko (i:2.0) | None | — | 62 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 2-7 | 11:20:29 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 2-7 | 11:20:31 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 62 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 2-7 | 11:20:33 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 62 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 11:20:37 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 11:20:39 | MOVE Bench -> Board: Akali (i:2.0) <-> Kobuko (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-1 | 11:20:40 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 73 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:20:44 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:20:46 | MOVE Bench -> Board: Akali (i:2.0) <-> Kobuko (i:2.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:20:47 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Varus (i:2.0) | None | — | 85 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-2 | 11:20:49 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 85 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 3-3 | 11:20:53 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-3 | 11:20:55 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 97 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 3-3 | 11:20:57 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 97 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 11:21:01 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 11:21:02 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 108 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-4 | 11:21:04 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 108 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 3-4 | 11:21:06 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 108 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-5 | 11:21:09 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_NeedlesslyLargeRod -> Akali (i:2.0) | None | — | 120 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-5 | 11:21:11 | MOVE Bench -> Board: Varus (i:2.0) <-> Varus (i:2.0) | None | — | 120 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-5 | 11:21:13 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 120 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 3-5 | 11:21:14 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 120 | 5 | — | — | 0.0300 |  |
| Jogador 7 | 3-6 | 11:21:18 | MOVE Bench -> Board: Varus (i:2.0) <-> Kobuko (i:2.0) | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 11:21:20 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 133 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-6 | 11:21:21 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 133 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-6 | 11:21:23 | MOVE Bench -> Board: Varus (i:2.0) <-> Kobuko (i:2.0) | None | — | 133 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 3-7 | 11:21:26 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_GiantsBelt -> Akali (i:2.0) | None | — | 145 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-7 | 11:21:28 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NegatronCloak -> Akali (i:2.0) | None | — | 145 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 3-7 | 11:21:30 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 145 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 3-7 | 11:21:32 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 145 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 4-1 | 11:21:36 | MOVE Bench -> Board: Varus (i:2.0) <-> Varus (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 11:21:38 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 159 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 4-1 | 11:21:39 | MOVE Bench -> Board: Akali (i:2.0) <-> Kobuko (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-1 | 11:21:41 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Vazio | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 11:21:45 | COMPROU: Camille (Custo 1 \| i:2.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 11:21:46 | MOVE Bench -> Board: Camille (i:2.0) <-> Varus (i:2.0) | None | — | 172 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 4-2 | 11:21:48 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-2 | 11:21:50 | MOVE Bench -> Board: Akali (i:2.0) <-> Camille (i:2.0) | None | — | 172 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 11:21:53 | MOVE Bench -> Board: Camille (i:2.0) <-> Varus (i:2.0) | None | — | 186 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-3 | 11:21:55 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 186 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 4-3 | 11:21:57 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-3 | 11:21:58 | MOVE Bench -> Board: Varus (i:2.0) <-> Varus (i:2.0) | None | — | 186 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-4 | 11:22:02 | MOVE Bench -> Board: Varus (i:2.0) <-> Camille (i:2.0) | None | — | 199 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 4-4 | 11:22:04 | MOVE Bench -> Board: Camille (i:2.0) <-> Varus (i:2.0) | None | — | 199 | 5 | — | — | 0.0300 |  |
| Jogador 7 | 4-4 | 11:22:06 | MOVE Bench -> Board: Varus (i:2.0) <-> Varus (i:2.0) | None | — | 199 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 11:22:09 | MOVE Bench -> Board: Varus (i:2.0) <-> Camille (i:2.0) | None | — | 213 | 5 | — | — | -0.0300 |  |
| Jogador 7 | 4-5 | 11:22:11 | MOVE Bench -> Board: Camille (i:2.0) <-> Akali (i:2.0) | None | — | 213 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-5 | 11:22:12 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 213 | 5 | — | — | 0.0300 |  |
| Jogador 7 | 4-5 | 11:22:14 | MOVE Bench -> Board: Varus (i:2.0) <-> Varus (i:2.0) | None | — | 213 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 11:22:17 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 223 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 4-6 | 11:22:19 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 223 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 4-6 | 11:22:20 | MOVE Bench -> Board: Varus (i:2.0) <-> Varus (i:2.0) | None | — | 223 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-6 | 11:22:21 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 223 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-6 | 11:22:23 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 223 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 4-7 | 11:22:25 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 233 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 11:22:27 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 233 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 4-7 | 11:22:28 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 233 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 4-7 | 11:22:30 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 233 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 5-1 | 11:22:33 | MOVE Bench -> Board: Akali (i:2.0) <-> Camille (i:2.0) | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 11:22:35 | MOVE Bench -> Board: Camille (i:2.0) <-> Varus (i:2.0) | None | — | 244 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 5-1 | 11:22:36 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 11:22:37 | MOVE Bench -> Board: Akali (i:2.0) <-> Camille (i:2.0) | None | — | 244 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-1 | 11:22:39 | MOVE Bench -> Board: Camille (i:2.0) <-> Varus (i:2.0) | None | — | 244 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-2 | 11:22:41 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 255 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 5-2 | 11:22:43 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-2 | 11:22:44 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 255 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 5-2 | 11:22:46 | MOVE Bench -> Board: Varus (i:2.0) <-> Camille (i:2.0) | None | — | 255 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 5-2 | 11:22:47 | MOVE Bench -> Board: Camille (i:2.0) <-> Akali (i:2.0) | None | — | 255 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 11:22:49 | CRAFT_AND_EQUIP: TFT_Item_ChainVest + TFT_Item_GiantsBelt -> Varus (i:2.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 11:22:51 | CRAFT_AND_EQUIP: TFT_Item_RecurveBow + TFT_Item_NeedlesslyLargeRod -> Camille (i:2.0) | None | — | 266 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-3 | 11:22:52 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 266 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-3 | 11:22:53 | MOVE Bench -> Board: Varus (i:2.0) <-> Camille (i:2.0) | None | — | 266 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 5-3 | 11:22:55 | MOVE Bench -> Board: Camille (i:2.0) <-> Kobuko (i:2.0) | None | — | 266 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-4 | 11:22:57 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Varus (i:2.0) | None | — | 277 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 5-4 | 11:22:58 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 11:23:00 | MOVE Bench -> Board: Akali (i:2.0) <-> Kobuko (i:2.0) | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-4 | 11:23:02 | PASSOU TURNO | None | — | 277 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 11:23:05 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Varus (i:2.0) | None | — | 288 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-5 | 11:23:07 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 288 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 5-5 | 11:23:08 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 288 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-5 | 11:23:09 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 288 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 5-5 | 11:23:10 | MOVE Bench -> Board: Varus (i:2.0) <-> Kobuko (i:2.0) | None | — | 288 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 5-6 | 11:23:13 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 299 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 11:23:14 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 299 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-6 | 11:23:15 | MOVE Bench -> Board: Varus (i:2.0) <-> Kobuko (i:2.0) | None | — | 299 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 5-6 | 11:23:16 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 299 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-6 | 11:23:18 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 299 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 5-7 | 11:23:20 | EQUIP_FROM_INVENTORY: TFT_Item_StatikkShiv -> Kobuko (i:2.0) (tabuleiro slot 24) | None | — | 309 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 11:23:21 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 309 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 11:23:23 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 309 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 5-7 | 11:23:24 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 309 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 5-7 | 11:23:25 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 309 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 6-1 | 11:23:27 | MOVE Bench -> Board: Akali (i:2.0) <-> Camille (i:2.0) | None | — | 321 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 11:23:28 | MOVE Bench -> Board: Camille (i:2.0) <-> Varus (i:2.0) | None | — | 321 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 6-1 | 11:23:29 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 321 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 11:23:30 | MOVE Bench -> Board: Akali (i:2.0) <-> Camille (i:2.0) | None | — | 321 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-1 | 11:23:31 | PASSOU TURNO | None | — | 321 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 11:23:35 | MOVE Bench -> Board: Camille (i:2.0) <-> Varus (i:2.0) | None | — | 333 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-2 | 11:23:36 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 333 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 6-2 | 11:23:37 | MOVE Bench -> Board: Akali (i:2.0) <-> Kobuko (i:2.0) | None | — | 333 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-2 | 11:23:38 | PASSOU TURNO | None | — | 333 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 11:23:42 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Varus (i:2.0) | None | — | 344 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 6-3 | 11:23:43 | MOVE Bench -> Board: Varus (i:2.0) <-> Camille (i:2.0) | None | — | 344 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 6-3 | 11:23:44 | MOVE Bench -> Board: Camille (i:2.0) <-> Kobuko (i:2.0) | None | — | 344 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-3 | 11:23:45 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Varus (i:2.0) | None | — | 344 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-3 | 11:23:46 | MOVE Bench -> Board: Varus (i:2.0) <-> Camille (i:2.0) | None | — | 344 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 6-3 | 11:23:47 | MOVE Bench -> Board: Camille (i:2.0) <-> Akali (i:2.0) | None | — | 344 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-3 | 11:23:48 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 344 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 6-4 | 11:23:49 | MOVE Bench -> Board: Varus (i:2.0) <-> Kobuko (i:2.0) | None | — | 355 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 6-4 | 11:23:50 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 355 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-4 | 11:23:51 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 355 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-4 | 11:23:52 | MOVE Bench -> Board: Varus (i:2.0) <-> Kobuko (i:2.0) | None | — | 355 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 6-4 | 11:23:53 | MOVE Bench -> Board: Kobuko (i:2.0) <-> Akali (i:2.0) | None | — | 355 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-4 | 11:23:54 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 355 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 6-4 | 11:23:55 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 355 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 11:23:57 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 365 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 11:23:58 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 365 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-5 | 11:23:59 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 365 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 6-5 | 11:24:00 | MOVE Bench -> Board: Akali (i:2.0) <-> Vazio | None | — | 365 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-5 | 11:24:01 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 364 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 6-5 | 11:24:02 | MOVE Bench -> Board: Karma (i:2.0) <-> Varus (i:2.0) | None | — | 364 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-5 | 11:24:03 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 364 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 6-6 | 11:24:05 | MOVE Bench -> Board: Akali (i:2.0) <-> Karma (i:2.0) | None | — | 375 | 5 | — | — | 0.0300 |  |
| Jogador 7 | 6-6 | 11:24:06 | MOVE Bench -> Board: Karma (i:2.0) <-> Varus (i:2.0) | None | — | 375 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 11:24:07 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 375 | 5 | — | — | -0.0300 |  |
| Jogador 7 | 6-6 | 11:24:07 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 375 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 11:24:08 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 375 | 5 | — | — | 0.0300 |  |
| Jogador 7 | 6-6 | 11:24:09 | MOVE Bench -> Board: Varus (i:2.0) <-> Karma (i:2.0) | None | — | 375 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-6 | 11:24:10 | MOVE Bench -> Board: Karma (i:2.0) <-> Akali (i:2.0) | None | — | 375 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 6-7 | 11:24:12 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 386 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 6-7 | 11:24:13 | MOVE Bench -> Board: Varus (i:2.0) <-> Karma (i:2.0) | None | — | 386 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 11:24:14 | MOVE Bench -> Board: Karma (i:2.0) <-> Akali (i:2.0) | None | — | 386 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 6-7 | 11:24:15 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 386 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 6-7 | 11:24:16 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 386 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 11:24:17 | MOVE Bench -> Board: Akali (i:2.0) <-> Akali (i:2.0) | None | — | 386 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 6-7 | 11:24:18 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 386 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 7-1 | 11:24:20 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 397 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 7-1 | 11:24:21 | MOVE Bench -> Board: Akali (i:2.0) <-> Camille (i:2.0) | None | — | 397 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-1 | 11:24:22 | PASSOU TURNO | None | — | 397 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-2 | 11:24:27 | MOVE Bench -> Board: Camille (i:2.0) <-> Varus (i:2.0) | None | — | 407 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 7-2 | 11:24:28 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 407 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 7-2 | 11:24:29 | MOVE Bench -> Board: Akali (i:2.0) <-> Camille (i:2.0) | None | — | 407 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-2 | 11:24:30 | MOVE Bench -> Board: Camille (i:2.0) <-> Varus (i:2.0) | None | — | 407 | 5 | — | — | 0.0100 |  |
| Jogador 7 | 7-2 | 11:24:30 | MOVE Bench -> Board: Varus (i:2.0) <-> Akali (i:2.0) | None | — | 407 | 5 | — | — | -0.0200 |  |
| Jogador 7 | 7-2 | 11:24:32 | MOVE Bench -> Board: Akali (i:2.0) <-> Karma (i:2.0) | None | — | 407 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 7-3 | 11:24:34 | MOVE Bench -> Board: Karma (i:2.0) <-> Varus (i:2.0) | None | — | 418 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-3 | 11:24:35 | MOVE Bench -> Board: Varus (i:2.0) <-> Camille (i:2.0) | None | — | 418 | 5 | — | — | -0.0100 |  |
| Jogador 7 | 7-3 | 11:24:37 | MOVE Bench -> Board: Camille (i:2.0) <-> Karma (i:2.0) | None | — | 418 | 5 | — | — | 0.0300 |  |
| Jogador 7 | 7-3 | 11:24:38 | MOVE Bench -> Board: Karma (i:2.0) <-> Varus (i:2.0) | None | — | 418 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-3 | 11:24:39 | EQUIP_FROM_INVENTORY: TFT_Item_ArchangelsStaff -> Akali (i:2.0) (tabuleiro slot 24) | None | — | 418 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-3 | 11:24:40 | MOVE Bench -> Board: Varus (i:2.0) <-> Camille (i:2.0) | None | — | 418 | 5 | — | — | -0.0300 |  |
| Jogador 7 | 7-4 | 11:24:42 | MOVE Bench -> Board: Camille (i:2.0) <-> Akali (i:2.0) | None | — | 428 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-4 | 11:24:43 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 428 | 5 | — | — | 0.0300 |  |
| Jogador 7 | 7-4 | 11:24:44 | MOVE Bench -> Board: Varus (i:2.0) <-> Karma (i:2.0) | None | — | 428 | 5 | — | — | 0.0000 |  |
| Jogador 7 | 7-4 | 11:24:46 | MOVE Bench -> Board: Karma (i:2.0) <-> Akali (i:2.0) | None | — | 428 | 5 | — | — | -0.0300 |  |
| Jogador 7 | 7-4 | 11:24:47 | MOVE Bench -> Board: Akali (i:2.0) <-> Varus (i:2.0) | None | — | 428 | 5 | — | — | 0.0200 |  |
| Jogador 7 | 7-4 | 11:24:48 | MOVE Bench -> Board: Varus (i:2.0) <-> Karma (i:2.0) | None | — | 428 | 5 | — | — | 0.0000 |  |
| Jogador 8 | ? | 11:19:00 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 0 | 0 | — | — | 0.0300 |  |
| Jogador 8 | 1-1 | 11:19:04 | COMPROU: Veigar (Custo 1 \| i:2.0) | None | — | 1 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-1 | 11:19:05 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 1 | 0 | — | — | -0.0400 |  |
| Jogador 8 | 1-1 | 11:19:07 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 1 | 0 | — | — | 0.0300 |  |
| Jogador 8 | 1-1 | 11:19:09 | COMPROU: Karma (Custo 1 \| i:2.0) | None | — | 0 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-2 | 11:19:12 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 11:19:15 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 2 | 0 | — | — | -0.0200 |  |
| Jogador 8 | 1-2 | 11:19:16 | PASSOU TURNO | None | — | 2 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-2 | 11:19:17 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 2 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 1-3 | 11:19:20 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 11:19:22 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Karma (i:2.0) | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-3 | 11:19:24 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 4 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 1-3 | 11:19:26 | PASSOU TURNO | None | — | 4 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 11:19:29 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 11:19:31 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Karma (i:2.0) | None | — | 8 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 1-4 | 11:19:33 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 8 | 0 | — | — | -0.0100 |  |
| Jogador 8 | 2-1 | 11:19:36 | CRAFT_AND_EQUIP: TFT_Item_TearOfTheGoddess + TFT_Item_GiantsBelt -> Veigar (i:2.0) | None | — | 13 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 2-1 | 11:19:38 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_NegatronCloak -> Veigar (i:2.0) | None | — | 13 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 2-1 | 11:19:40 | COMPROU: Cascalho (Custo 1 \| i:2.0) | None | — | 12 | 0 | — | — | 0.0100 |  |
| Jogador 8 | 2-1 | 11:19:42 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Karma (i:2.0) | None | — | 12 | 0 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 11:19:45 | MOVE Bench -> Board: Karma (i:2.0) <-> Cascalho (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 11:19:47 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Cascalho (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 11:19:49 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Karma (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-2 | 11:19:51 | MOVE Bench -> Board: Karma (i:2.0) <-> Cascalho (i:2.0) | None | — | 19 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 11:19:54 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-3 | 11:19:56 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 26 | 1 | — | — | -0.0100 |  |
| Jogador 8 | 2-3 | 11:19:58 | PASSOU TURNO | None | — | 26 | 1 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 11:20:03 | MOVE Bench -> Board: Karma (i:2.0) <-> Cascalho (i:2.0) | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 11:20:04 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-4 | 11:20:06 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 34 | 2 | — | — | -0.0100 |  |
| Jogador 8 | 2-4 | 11:20:08 | PASSOU TURNO | None | — | 34 | 2 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 11:20:11 | MOVE Bench -> Board: Karma (i:2.0) <-> Cascalho (i:2.0) | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 11:20:13 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Vazio | None | — | 43 | 3 | — | — | 0.0000 |  |
| Jogador 8 | 2-5 | 11:20:14 | COMPROU: Rakan (Custo 1 \| i:2.0) | None | — | 42 | 3 | — | — | 0.0100 |  |
| Jogador 8 | 2-5 | 11:20:16 | MOVE Bench -> Board: Rakan (i:2.0) <-> Karma (i:2.0) | None | — | 42 | 3 | — | — | 0.0200 |  |
| Jogador 8 | 2-6 | 11:20:19 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 51 | 4 | — | — | -0.0100 |  |
| Jogador 8 | 2-6 | 11:20:21 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 51 | 4 | — | — | -0.0200 |  |
| Jogador 8 | 2-6 | 11:20:23 | PASSOU TURNO | None | — | 51 | 4 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 11:20:28 | MOVE Bench -> Board: Rakan (i:2.0) <-> Karma (i:2.0) | None | — | 61 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 2-7 | 11:20:29 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 61 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 2-7 | 11:20:31 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 2-7 | 11:20:33 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Karma (i:2.0) | None | — | 61 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-1 | 11:20:37 | MOVE Bench -> Board: Karma (i:2.0) <-> Rakan (i:2.0) | None | — | 72 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 3-1 | 11:20:39 | MOVE Bench -> Board: Rakan (i:2.0) <-> Cascalho (i:2.0) | None | — | 72 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 3-1 | 11:20:40 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Karma (i:2.0) | None | — | 72 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-2 | 11:20:44 | MOVE Bench -> Board: Karma (i:2.0) <-> Rakan (i:2.0) | None | — | 83 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 3-2 | 11:20:46 | MOVE Bench -> Board: Rakan (i:2.0) <-> Veigar (i:2.0) | None | — | 83 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 3-2 | 11:20:47 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 83 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 3-2 | 11:20:49 | MOVE Bench -> Board: Karma (i:2.0) <-> Cascalho (i:2.0) | None | — | 83 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 11:20:53 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-3 | 11:20:55 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 93 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 3-3 | 11:20:57 | PASSOU TURNO | None | — | 93 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 11:21:01 | MOVE Bench -> Board: Karma (i:2.0) <-> Cascalho (i:2.0) | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 11:21:02 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Cascalho (i:2.0) | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 11:21:04 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Karma (i:2.0) | None | — | 103 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-4 | 11:21:06 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 103 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 3-5 | 11:21:09 | MOVE Bench -> Board: Veigar (i:2.0) <-> Cascalho (i:2.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 11:21:11 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Karma (i:2.0) | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-5 | 11:21:13 | MOVE Bench -> Board: Karma (i:2.0) <-> Veigar (i:2.0) | None | — | 114 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 3-5 | 11:21:14 | PASSOU TURNO | None | — | 114 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 11:21:18 | MOVE Bench -> Board: Veigar (i:2.0) <-> Rakan (i:2.0) | None | — | 125 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 3-6 | 11:21:20 | MOVE Bench -> Board: Rakan (i:2.0) <-> Karma (i:2.0) | None | — | 125 | 5 | — | — | 0.0200 |  |
| Jogador 8 | 3-6 | 11:21:21 | MOVE Bench -> Board: Karma (i:2.0) <-> Cascalho (i:2.0) | None | — | 125 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-6 | 11:21:23 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Rakan (i:2.0) | None | — | 125 | 5 | — | — | -0.0200 |  |
| Jogador 8 | 3-7 | 11:21:26 | MOVE Bench -> Board: Rakan (i:2.0) <-> Karma (i:2.0) | None | — | 136 | 5 | — | — | 0.0100 |  |
| Jogador 8 | 3-7 | 11:21:28 | MOVE Bench -> Board: Karma (i:2.0) <-> Cascalho (i:2.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 11:21:30 | MOVE Bench -> Board: Cascalho (i:2.0) <-> Veigar (i:2.0) | None | — | 136 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 3-7 | 11:21:32 | CRAFT_AND_EQUIP: TFT_Item_BFSword + TFT_Item_GiantsBelt -> Cascalho (i:2.0) | None | — | 136 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 4-1 | 11:21:36 | MOVE Bench -> Board: Veigar (i:2.0) <-> Karma (i:2.0) | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 11:21:38 | MOVE Bench -> Board: Karma (i:2.0) <-> Rakan (i:2.0) | None | — | 147 | 5 | — | — | -0.0100 |  |
| Jogador 8 | 4-1 | 11:21:39 | PASSOU TURNO | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-1 | 11:21:41 | MOVE Bench -> Board: Rakan (i:2.0) <-> Vazio | None | — | 147 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 11:21:45 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_SparringGloves -> Cascalho (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 11:21:46 | CRAFT_AND_EQUIP: TFT_Item_NeedlesslyLargeRod + TFT_Item_SparringGloves -> Cascalho (i:2.0) | None | — | 159 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 11:21:48 | BUY XP | None | — | 155 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-2 | 11:21:50 | BUY XP | None | — | 151 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:21:53 | BUY XP | None | — | 160 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:21:55 | BUY XP | None | — | 156 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:21:57 | BUY XP | None | — | 152 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-3 | 11:21:58 | BUY XP | None | — | 148 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 11:22:02 | BUY XP | None | — | 157 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 11:22:04 | BUY XP | None | — | 153 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-4 | 11:22:06 | BUY XP | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-5 | 11:22:09 | PASSOU TURNO | None | — | 149 | 5 | — | — | 0.0000 |  |
| Jogador 8 | 4-6 | 11:22:17 | PASSOU TURNO | None | — | 149 | 5 | — | — | 0.0000 |  |

As flags FAST8/SLOWROLL/STABILIZE/ECON são candidatos de revisão, não violações definitivas: logs legados não incluem a máscara legal completa nem sempre registram HP, nível e alternativas no mesmo instante.

### Evidência adicional dos logs do Viewer

| Jogador | Rounds observados | Snapshots de loja | Ofertas vistas | Snapshots de itens | Itens não vazios | Observações de ouro | Transições comp/foco | Warnings ativos/totais |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 34 | 34 | 170 | 34 | 17 | 123 | 0 | 0/58 |
| Jogador 2 | 24 | 24 | 120 | 24 | 14 | 89 | 0 | 0/67 |
| Jogador 3 | 28 | 28 | 140 | 28 | 22 | 98 | 0 | 0/55 |
| Jogador 4 | 38 | 38 | 190 | 38 | 21 | 145 | 0 | 0/39 |
| Jogador 5 | 36 | 36 | 180 | 36 | 22 | 133 | 0 | 0/53 |
| Jogador 6 | 44 | 44 | 220 | 44 | 19 | 202 | 0 | 0/52 |
| Jogador 7 | 44 | 44 | 220 | 44 | 30 | 197 | 0 | 0/35 |
| Jogador 8 | 25 | 25 | 125 | 25 | 14 | 85 | 0 | 0/67 |

Essas contagens complementam os snapshots estruturados: ofertas e avisos textuais não provam, isoladamente, que uma compra, venda ou posição era a melhor decisão.

## Auditoria decisão por decisão

| Jogador | Ações | Máscaras | Tipo permitido | Tipo bloqueado | Validação completa | Falhas | Estado completo | Recompensas completas | UUIDs observados | Adições/remoções |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 154 | 154 | 154 | 0 | 145 | 0 | 154 | 154 | 154 | 8/9 |
| Jogador 2 | 113 | 113 | 113 | 0 | 108 | 0 | 113 | 113 | 113 | 8/9 |
| Jogador 3 | 124 | 124 | 124 | 0 | 119 | 0 | 124 | 124 | 124 | 6/7 |
| Jogador 4 | 180 | 180 | 180 | 0 | 172 | 0 | 180 | 180 | 180 | 7/8 |
| Jogador 5 | 166 | 166 | 166 | 0 | 158 | 0 | 166 | 166 | 166 | 6/7 |
| Jogador 6 | 249 | 249 | 249 | 0 | 240 | 0 | 249 | 249 | 249 | 7/8 |
| Jogador 7 | 249 | 249 | 249 | 0 | 240 | 0 | 249 | 249 | 249 | 7/0 |
| Jogador 8 | 108 | 108 | 108 | 0 | 103 | 0 | 108 | 108 | 108 | 5/6 |

### Timeline

| Jogador | Round | Step | Ação | Estratégia | HP | Nível | Ouro | Juros | Força | Direção/foco | Tipos legais | Tipo permitido | Parâmetros válidos | Rew ação | Combate | Colocação | UUIDs adicionados/removidos |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---|
| Jogador 1 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.019600996747612953 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c / -— |
| Jogador 1 | 1-2 | 4 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.03495355695486069 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.027619043365120888 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-2 | 6 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb / -— |
| Jogador 1 | 1-2 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.017921287566423416 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 10 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005149933975189924 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-3 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 13 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.008391148410737514 | 0.0 | 0.0 | +6465b229-8025-4e7d-94de-1cd49fa76167 / -— |
| Jogador 1 | 1-4 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.02316240407526493 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 16 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.02316240407526493 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 1-4 | 17 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011374984867870808 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.009298909455537796 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-1 | 21 | PASS | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.579948902130127 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 22 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.003156940219923854 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 23 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.02264309860765934 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 24 | BUY | UNKNOWN | 94.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +56a8c7e1-c6a6-47e0-9a00-6416cf6f068f / -— |
| Jogador 1 | 2-2 | 25 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 11 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008609972894191742 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-2 | 26 | PASS | UNKNOWN | 94.0 | 4 | 11 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 18 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004187980201095343 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 28 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 18 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.001055605593137443 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 29 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 18 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0031337598338723183 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 30 | PASS | UNKNOWN | 94.0 | 4 | 18 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-3 | 31 | PASS | UNKNOWN | 94.0 | 4 | 18 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 32 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 26 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007599070202559233 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 33 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 26 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0017557876417413354 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 34 | PASS | UNKNOWN | 94.0 | 4 | 26 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 35 | PASS | UNKNOWN | 94.0 | 4 | 26 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-4 | 36 | PASS | UNKNOWN | 94.0 | 4 | 26 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 37 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 34 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.010690747760236263 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 38 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 34 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0031573642045259476 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 39 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.001888092141598463 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 40 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 34 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0018478456186130643 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-5 | 41 | PASS | UNKNOWN | 94.0 | 4 | 34 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.5299489498138428 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 42 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 42 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007104828488081694 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 43 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 42 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0010365844937041402 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 44 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 42 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006072716321796179 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 45 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 42 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0035896440967917442 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-6 | 46 | PASS | UNKNOWN | 88.0 | 5 | 42 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | -2.4299490451812744 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 47 | BUY | UNKNOWN | 82.0 | 5 | 52 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +acbbcd0d-6bd9-4b4b-ab3b-96ae01c553ce / -— |
| Jogador 1 | 2-7 | 48 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 51 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009639658033847809 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 49 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 51 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.002816049847751856 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 50 | PASS | UNKNOWN | 82.0 | 5 | 51 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 2-7 | 51 | PASS | UNKNOWN | 82.0 | 5 | 51 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 62 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.013397165574133396 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 62 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000275621801847592 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 54 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 62 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0016907242825254798 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 55 | PASS | UNKNOWN | 82.0 | 5 | 62 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-1 | 56 | PASS | UNKNOWN | 82.0 | 5 | 62 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.782783031463623 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 73 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0008586099138483405 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 58 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010928361443802714 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 59 | MOVE_BENCH | UNKNOWN | 72.0 | 5 | 73 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00027501542354002595 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-2 | 60 | PASS | UNKNOWN | 72.0 | 5 | 73 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.6827828884124756 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 61 | MOVE_BENCH | UNKNOWN | 62.0 | 5 | 84 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012509847991168499 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 62 | MOVE_BENCH | UNKNOWN | 62.0 | 5 | 84 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001037228968925774 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 63 | MOVE_BENCH | UNKNOWN | 62.0 | 5 | 84 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011487524956464767 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 64 | MOVE_BENCH | UNKNOWN | 62.0 | 5 | 84 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012455186806619167 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-3 | 65 | PASS | UNKNOWN | 62.0 | 5 | 84 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8751003742218018 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 66 | MOVE_BENCH | UNKNOWN | 51.0 | 5 | 96 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017693525878712535 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 67 | MOVE_BENCH | UNKNOWN | 51.0 | 5 | 96 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0010440221522003412 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 68 | MOVE_BENCH | UNKNOWN | 51.0 | 5 | 96 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000725464487913996 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-4 | 69 | PASS | UNKNOWN | 51.0 | 5 | 96 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 70 | MOVE_BENCH | UNKNOWN | 51.0 | 5 | 108 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012835031375288963 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 71 | MOVE_BENCH | UNKNOWN | 51.0 | 5 | 108 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0010440221522003412 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 72 | MOVE_BENCH | UNKNOWN | 51.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0014124724548310041 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 73 | PASS | UNKNOWN | 51.0 | 5 | 108 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-5 | 74 | PASS | UNKNOWN | 51.0 | 5 | 108 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7751004695892334 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 75 | MOVE_BENCH | UNKNOWN | 40.0 | 5 | 121 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012417925521731377 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 76 | MOVE_BENCH | UNKNOWN | 40.0 | 5 | 121 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0026776285376399755 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 77 | PASS | UNKNOWN | 40.0 | 5 | 121 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 78 | PASS | UNKNOWN | 40.0 | 5 | 121 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-6 | 79 | PASS | UNKNOWN | 40.0 | 5 | 121 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.687049627304077 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 80 | MOVE_BENCH | UNKNOWN | 31.0 | 5 | 134 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015553319826722145 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 81 | MOVE_BENCH | UNKNOWN | 31.0 | 5 | 134 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0036994379479438066 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 82 | MOVE_BENCH | UNKNOWN | 31.0 | 5 | 134 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001891121151857078 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 83 | PASS | UNKNOWN | 31.0 | 5 | 134 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 3-7 | 84 | PASS | UNKNOWN | 31.0 | 5 | 134 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 85 | CRAFT_AND_EQUIP | UNKNOWN | 31.0 | 5 | 147 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.007783530745655298 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 86 | CRAFT_AND_EQUIP | UNKNOWN | 31.0 | 5 | 147 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.007900571450591087 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 87 | CRAFT_AND_EQUIP | UNKNOWN | 31.0 | 5 | 147 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.00601595314219594 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 88 | MOVE_BENCH | UNKNOWN | 31.0 | 5 | 147 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01787361316382885 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-1 | 89 | PASS | UNKNOWN | 31.0 | 5 | 147 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.864036798477173 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 90 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 160 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.024073321372270584 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 91 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 160 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01139819249510765 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 92 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 160 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0008689832757227123 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 93 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 160 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0003370410413481295 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-2 | 94 | PASS | UNKNOWN | 19.0 | 6 | 160 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 3.0004990100860596 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 95 | BUY | UNKNOWN | 19.0 | 6 | 171 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.003763346467167139 | 0.0 | 0.0 | +ea460790-b046-451d-9174-8b613e476241 / -acbbcd0d-6bd9-4b4b-ab3b-96ae01c553ce,fa2c1f3d-6692-44d4-b94d-1e1e55bdba8c |
| Jogador 1 | 4-3 | 96 | EQUIP_FROM_INVENTORY | UNKNOWN | 19.0 | 6 | 170 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.0019379208097234368 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 97 | EQUIP_FROM_INVENTORY | UNKNOWN | 19.0 | 6 | 170 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0009096562280319631 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 98 | MOVE_BENCH | UNKNOWN | 19.0 | 6 | 170 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020761732012033463 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-3 | 99 | PASS | UNKNOWN | 19.0 | 6 | 170 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 100 | BUY | UNKNOWN | 9.0 | 6 | 180 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.005012694746255875 | 0.0 | 0.0 | +a7893c5d-2faa-4292-9240-f3cc5813151e / -— |
| Jogador 1 | 4-4 | 101 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 178 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008621771819889545 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 102 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 178 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003806180553510785 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 103 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 178 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0002940678095910698 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-4 | 104 | PASS | UNKNOWN | 9.0 | 6 | 178 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 105 | BUY | UNKNOWN | 9.0 | 6 | 188 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d175e09c-3ed6-4fb3-8c97-0c167862e29e / -— |
| Jogador 1 | 4-5 | 106 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 184 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002767374273389578 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 107 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 184 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0012733377516269684 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-5 | 108 | PASS | UNKNOWN | 9.0 | 6 | 184 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.1117231845855713 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 109 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 195 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.011428606696426868 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 110 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 195 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004075401462614536 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 111 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 195 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008936997503042221 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 112 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 195 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.013418776914477348 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-6 | 113 | PASS | UNKNOWN | 9.0 | 6 | 195 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.1117231845855713 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 114 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 207 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 115 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 207 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0022396789863705635 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 116 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 207 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002665631240233779 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 117 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 207 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 118 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 207 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.002665631240233779 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 4-7 | 119 | PASS | UNKNOWN | 9.0 | 6 | 207 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 120 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 218 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010499547235667706 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 121 | CRAFT_AND_EQUIP | UNKNOWN | 9.0 | 6 | 218 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0005285608349367976 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 122 | CRAFT_AND_EQUIP | UNKNOWN | 9.0 | 6 | 218 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.00206802343018353 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 123 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 218 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007088187150657177 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-1 | 124 | PASS | UNKNOWN | 9.0 | 6 | 218 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9617230892181396 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 125 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 230 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 126 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 230 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01108818780630827 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 127 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 230 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0053981393575668335 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 128 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 230 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 129 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 230 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0019046391826123 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-2 | 130 | PASS | UNKNOWN | 9.0 | 6 | 230 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 131 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 241 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003704126924276352 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 132 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 241 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.001402418129146099 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 133 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 241 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00877294410020113 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 134 | PASS | UNKNOWN | 9.0 | 6 | 241 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 135 | PASS | UNKNOWN | 9.0 | 6 | 241 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-3 | 136 | PASS | UNKNOWN | 9.0 | 6 | 241 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.0551483631134033 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 137 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 253 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005130169913172722 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 138 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 253 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009201866574585438 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 139 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 253 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.010435993783175945 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 140 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 253 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0027402029372751713 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 141 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 253 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0008638213621452451 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-4 | 142 | PASS | UNKNOWN | 9.0 | 6 | 253 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 143 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 264 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00116168602835387 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 144 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 264 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00229756161570549 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 145 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 264 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00042098050471395254 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 146 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 264 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009583636187016964 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 147 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 264 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.005201865918934345 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-5 | 148 | PASS | UNKNOWN | 9.0 | 6 | 264 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.1551482677459717 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 149 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 277 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00423291465267539 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 150 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 277 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.011863039806485176 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 151 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 277 | 5 | 24.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005402418319135904 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 152 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 277 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0028714793734252453 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 153 | MOVE_BENCH | UNKNOWN | 9.0 | 6 | 277 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00035328950616531074 | 0.0 | 0.0 | +— / -— |
| Jogador 1 | 5-6 | 154 | PASS | UNKNOWN | 9.0 | 6 | 277 | 5 | 22.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.7496767044067383 | -0.1428571492433548 | +— / -56a8c7e1-c6a6-47e0-9a00-6416cf6f068f,6465b229-8025-4e7d-94de-1cd49fa76167,a7893c5d-2faa-4292-9240-f3cc5813151e,ba82e61e-9068-4e02-b710-5419c194d2ff,ba9a7a46-a9ca-437f-b286-abb9eb5f9fbb,d175e09c-3ed6-4fb3-8c97-0c167862e29e,ea460790-b046-451d-9174-8b613e476241 |
| Jogador 2 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.011195768602192402 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +f0d714b2-9165-4d27-97f5-04b552d02548 / -— |
| Jogador 2 | 1-2 | 4 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002175266621634364 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-2 | 6 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +e0168c63-e704-4dde-8311-b514c6f4093b / -— |
| Jogador 2 | 1-2 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.036126747727394104 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.036126747727394104 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00661727599799633 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-3 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 13 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.011692234314978123 | 0.0 | 0.0 | +9d9dd707-484b-47f6-ac7c-aff2e7e6f48d / -f0d714b2-9165-4d27-97f5-04b552d02548,fb5a6c27-acbe-4d6d-ba91-7a6209d10cf2 |
| Jogador 2 | 1-4 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 2.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009528123773634434 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 15 | BUY | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0019868656527251005 | 0.0 | 0.0 | +43759c90-bd65-4632-8aa4-56ab63ae84fe / -— |
| Jogador 2 | 1-4 | 16 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 3 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005569353699684143 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 1-4 | 17 | PASS | UNKNOWN | 100.0 | 3 | 3 | 0 | 8.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 18 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.004537669010460377 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 19 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0075727771036326885 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-1 | 20 | BUY | UNKNOWN | 100.0 | 4 | 7 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +18082e05-51e8-4142-b541-c3d7d781b878 / -— |
| Jogador 2 | 2-1 | 21 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0002655192220117897 | 2.4799489974975586 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 22 | BUY | UNKNOWN | 100.0 | 4 | 11 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.0026127020828425884 | 0.0 | 0.0 | +56b3bab3-f85f-4065-a392-f191e3b9a8a9 / -— |
| Jogador 2 | 2-2 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014588949270546436 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 25 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-2 | 26 | PASS | UNKNOWN | 100.0 | 4 | 10 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 28 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0025411052629351616 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 29 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 16 | 1 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0013462994247674942 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 30 | MOVE_BENCH | UNKNOWN | 95.0 | 4 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0008052529883570969 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-3 | 31 | PASS | UNKNOWN | 95.0 | 4 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 32 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 23 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 33 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 23 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0013367005158215761 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 34 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 23 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013367005158215761 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 35 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 23 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-4 | 36 | PASS | UNKNOWN | 90.0 | 4 | 23 | 2 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 37 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 31 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 38 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0025411052629351616 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 39 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 31 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 40 | MOVE_BENCH | UNKNOWN | 90.0 | 4 | 31 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014588949270546436 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-5 | 41 | PASS | UNKNOWN | 90.0 | 4 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.4215128421783447 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 42 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 40 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.001013855217024684 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 43 | BUY | UNKNOWN | 85.0 | 5 | 40 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.007387297693639994 | 0.0 | 0.0 | +8ea1c095-e10b-46d0-8097-a70a211e2881 / -— |
| Jogador 2 | 2-6 | 44 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 39 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00253113592043519 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 45 | MOVE_BENCH | UNKNOWN | 85.0 | 5 | 39 | 3 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015620810445398092 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-6 | 46 | PASS | UNKNOWN | 85.0 | 5 | 39 | 3 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.3215126991271973 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 47 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 48 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0023404574021697044 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 48 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 48 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020974634680896997 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 49 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 48 | 4 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015620810445398092 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 50 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 48 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001814474118873477 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 2-7 | 51 | PASS | UNKNOWN | 80.0 | 5 | 48 | 4 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 58 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002649968722835183 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 58 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014462631661444902 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 54 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 58 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019037649035453796 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 55 | MOVE_BENCH | UNKNOWN | 80.0 | 5 | 58 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002649968722835183 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-1 | 56 | PASS | UNKNOWN | 80.0 | 5 | 58 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8751003742218018 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 70 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014462631661444902 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 58 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 70 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020971857011318207 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 59 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 70 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-2 | 60 | PASS | UNKNOWN | 69.0 | 5 | 70 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7327828407287598 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 61 | MOVE_BENCH | UNKNOWN | 59.0 | 5 | 83 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018065794138237834 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 62 | MOVE_BENCH | UNKNOWN | 59.0 | 5 | 83 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0021934206597507 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 63 | MOVE_BENCH | UNKNOWN | 59.0 | 5 | 83 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 64 | MOVE_BENCH | UNKNOWN | 59.0 | 5 | 83 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018065794138237834 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-3 | 65 | PASS | UNKNOWN | 59.0 | 5 | 83 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8751003742218018 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 66 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 96 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020962352864444256 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 67 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 96 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020971857011318207 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 68 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 96 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-4 | 69 | PASS | UNKNOWN | 48.0 | 5 | 96 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 70 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 109 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0019028144888579845 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 71 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 109 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020971857011318207 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 72 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 109 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 73 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 109 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-5 | 74 | PASS | UNKNOWN | 48.0 | 5 | 109 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9615941047668457 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 75 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 120 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0024565537460148335 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 76 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 120 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001898389426060021 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 77 | CRAFT_AND_EQUIP | UNKNOWN | 48.0 | 5 | 120 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.009685652330517769 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 78 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 120 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0016450554830953479 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-6 | 79 | PASS | UNKNOWN | 48.0 | 5 | 120 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.782783031463623 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 80 | MOVE_BENCH | UNKNOWN | 38.0 | 5 | 130 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0024565537460148335 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 81 | MOVE_BENCH | UNKNOWN | 38.0 | 5 | 130 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014462631661444902 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 82 | MOVE_BENCH | UNKNOWN | 38.0 | 5 | 130 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0019037649035453796 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 83 | MOVE_BENCH | UNKNOWN | 38.0 | 5 | 130 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002649968722835183 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 3-7 | 84 | PASS | UNKNOWN | 38.0 | 5 | 130 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 85 | CRAFT_AND_EQUIP | UNKNOWN | 38.0 | 5 | 140 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.007819325663149357 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 86 | CRAFT_AND_EQUIP | UNKNOWN | 38.0 | 5 | 140 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.008591865189373493 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 87 | MOVE_BENCH | UNKNOWN | 38.0 | 5 | 140 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015248118434101343 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 88 | MOVE_BENCH | UNKNOWN | 38.0 | 5 | 140 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0022646943107247353 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-1 | 89 | PASS | UNKNOWN | 38.0 | 5 | 140 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.7162978649139404 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 90 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 151 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002210496924817562 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 91 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 151 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015248118434101343 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 92 | MOVE_BENCH | UNKNOWN | 38.0 | 6 | 151 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.005312468856573105 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-2 | 93 | BUY | UNKNOWN | 38.0 | 6 | 151 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +c617e958-b482-40ce-ab24-acff4dc48bc0 / -— |
| Jogador 2 | 4-2 | 94 | PASS | UNKNOWN | 38.0 | 6 | 150 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.7751004695892334 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 95 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 160 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 96 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 160 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0019199458183720708 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 97 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 160 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020800544880330563 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 98 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 160 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-3 | 99 | PASS | UNKNOWN | 27.0 | 6 | 160 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.7751004695892334 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 100 | MOVE_BENCH | UNKNOWN | 16.0 | 6 | 171 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0019199458183720708 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 101 | MOVE_BENCH | UNKNOWN | 16.0 | 6 | 171 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001899763010442257 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 102 | MOVE_BENCH | UNKNOWN | 16.0 | 6 | 171 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0021802913397550583 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 103 | MOVE_BENCH | UNKNOWN | 16.0 | 6 | 171 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-4 | 104 | PASS | UNKNOWN | 16.0 | 6 | 171 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 105 | MOVE_BENCH | UNKNOWN | 16.0 | 6 | 182 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001819708850234747 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 106 | MOVE_BENCH | UNKNOWN | 16.0 | 6 | 182 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0021802913397550583 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 107 | MOVE_BENCH | UNKNOWN | 16.0 | 6 | 182 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001819708850234747 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-5 | 108 | PASS | UNKNOWN | 16.0 | 6 | 182 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.949676513671875 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 109 | MOVE_BENCH | UNKNOWN | 3.0 | 6 | 193 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0019240821711719036 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 110 | MOVE_BENCH | UNKNOWN | 3.0 | 6 | 193 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020759180188179016 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 111 | MOVE_BENCH | UNKNOWN | 3.0 | 6 | 193 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0021802913397550583 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 112 | MOVE_BENCH | UNKNOWN | 3.0 | 6 | 193 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0019199458183720708 | 0.0 | 0.0 | +— / -— |
| Jogador 2 | 4-6 | 113 | PASS | UNKNOWN | 3.0 | 6 | 193 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.949676513671875 | -0.7142857313156128 | +— / -18082e05-51e8-4142-b541-c3d7d781b878,43759c90-bd65-4632-8aa4-56ab63ae84fe,56b3bab3-f85f-4065-a392-f191e3b9a8a9,8ea1c095-e10b-46d0-8097-a70a211e2881,9d9dd707-484b-47f6-ac7c-aff2e7e6f48d,c617e958-b482-40ce-ab24-acff4dc48bc0,e0168c63-e704-4dde-8311-b514c6f4093b |
| Jogador 3 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.027135441079735756 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +a2b0aea9-c490-401d-ac4e-d2165a3edb8b / -— |
| Jogador 3 | 1-2 | 4 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007957697845995426 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01201055571436882 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-2 | 6 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +54a7d128-a897-4695-8240-9583c367fe28 / -— |
| Jogador 3 | 1-2 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009234250523149967 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 10 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005233641713857651 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-3 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 13 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 / -— |
| Jogador 3 | 1-4 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.013647162355482578 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 16 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 1-4 | 17 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014245637692511082 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0011169289937242866 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-1 | 21 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004710701294243336 | 2.4799489974975586 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 22 | BUY | UNKNOWN | 100.0 | 4 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +39cd170c-5fd5-4fa5-9466-e5595299dbe8 / -— |
| Jogador 3 | 2-2 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00025773129891604185 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002652844414114952 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 25 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01283873338252306 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-2 | 26 | PASS | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3105204105377197 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0002383932442171499 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 28 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01460419874638319 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 29 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00858217105269432 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 30 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-3 | 31 | PASS | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3105204105377197 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 32 | MOVE_BENCH | UNKNOWN | 92.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00025842804461717606 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 33 | MOVE_BENCH | UNKNOWN | 92.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00025842804461717606 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 34 | MOVE_BENCH | UNKNOWN | 92.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 35 | MOVE_BENCH | UNKNOWN | 92.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00025842804461717606 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-4 | 36 | PASS | UNKNOWN | 92.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 37 | MOVE_BENCH | UNKNOWN | 92.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0063248188234865665 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 38 | MOVE_BENCH | UNKNOWN | 92.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010604198090732098 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 39 | PASS | UNKNOWN | 92.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 40 | PASS | UNKNOWN | 92.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-5 | 41 | PASS | UNKNOWN | 92.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 42 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 43 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 43 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 43 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01460419874638319 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 44 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 43 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013471557758748531 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 45 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 43 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012652738951146603 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-6 | 46 | PASS | UNKNOWN | 87.0 | 5 | 43 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.4621171951293945 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 47 | CRAFT_AND_EQUIP | UNKNOWN | 87.0 | 5 | 53 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0023400571662932634 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 48 | CRAFT_AND_EQUIP | UNKNOWN | 87.0 | 5 | 53 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.002651010872796178 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 49 | BUY | UNKNOWN | 87.0 | 5 | 53 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +60c8a84d-7243-462c-a452-5901135c78b8 / -— |
| Jogador 3 | 2-7 | 50 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.023155776783823967 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 2-7 | 51 | PASS | UNKNOWN | 87.0 | 5 | 51 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 61 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01285500731319189 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 61 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017957738600671291 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 54 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 61 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.012654103338718414 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 55 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 61 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.02431390807032585 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-1 | 56 | PASS | UNKNOWN | 87.0 | 5 | 61 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7662978172302246 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 73 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010573762468993664 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 58 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 73 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002027862938120961 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 59 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 73 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.004482159856706858 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-2 | 60 | PASS | UNKNOWN | 87.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.8615942001342773 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 61 | CRAFT_AND_EQUIP | UNKNOWN | 87.0 | 5 | 85 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.008386299014091492 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 62 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 85 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.012074449099600315 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 63 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 85 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003264009254053235 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 64 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 85 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01442281436175108 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-3 | 65 | PASS | UNKNOWN | 87.0 | 5 | 85 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.7327828407287598 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 66 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 95 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002223241375759244 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 67 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 95 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.014641341753304005 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 68 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 95 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.003264009254053235 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-4 | 69 | PASS | UNKNOWN | 77.0 | 5 | 95 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 70 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 105 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.024290308356285095 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 71 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 105 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004704930353909731 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 72 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 105 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.002027862938120961 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 73 | PASS | UNKNOWN | 77.0 | 5 | 105 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-5 | 74 | PASS | UNKNOWN | 77.0 | 5 | 105 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.782783031463623 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 75 | MOVE_BENCH | UNKNOWN | 67.0 | 5 | 116 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00044975976925343275 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 76 | MOVE_BENCH | UNKNOWN | 67.0 | 5 | 116 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 77 | MOVE_BENCH | UNKNOWN | 67.0 | 5 | 116 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004713049158453941 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 78 | MOVE_BENCH | UNKNOWN | 67.0 | 5 | 116 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01634228229522705 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-6 | 79 | PASS | UNKNOWN | 67.0 | 5 | 116 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.8251004219055176 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 80 | MOVE_BENCH | UNKNOWN | 56.0 | 5 | 127 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 81 | MOVE_BENCH | UNKNOWN | 56.0 | 5 | 127 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01634228229522705 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 82 | MOVE_BENCH | UNKNOWN | 56.0 | 5 | 127 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0014075529761612415 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 83 | MOVE_BENCH | UNKNOWN | 56.0 | 5 | 127 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0018472295487299562 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 3-7 | 84 | PASS | UNKNOWN | 56.0 | 5 | 127 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 85 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 5 | 138 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0054114628583192825 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 86 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 5 | 138 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.01132977195084095 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 87 | MOVE_BENCH | UNKNOWN | 56.0 | 5 | 138 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 88 | MOVE_BENCH | UNKNOWN | 56.0 | 5 | 138 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.002088395645841956 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-1 | 89 | PASS | UNKNOWN | 56.0 | 5 | 138 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.5370495319366455 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 90 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 149 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015864925226196647 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 91 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 149 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 92 | MOVE_BENCH | UNKNOWN | 47.0 | 6 | 149 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00235194549895823 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-2 | 93 | BUY | UNKNOWN | 47.0 | 6 | 149 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +967ab606-d775-468a-9c11-5ad0fd0e92f8 / -— |
| Jogador 3 | 4-2 | 94 | PASS | UNKNOWN | 47.0 | 6 | 148 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.675100326538086 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 95 | MOVE_BENCH | UNKNOWN | 36.0 | 6 | 160 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00806509517133236 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 96 | MOVE_BENCH | UNKNOWN | 36.0 | 6 | 160 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0032213637605309486 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 97 | PASS | UNKNOWN | 36.0 | 6 | 160 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 98 | PASS | UNKNOWN | 36.0 | 6 | 160 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-3 | 99 | PASS | UNKNOWN | 36.0 | 6 | 160 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.725100517272949 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 100 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 173 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0136519530788064 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 101 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 173 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020085161086171865 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 102 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 173 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.001777064404450357 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 103 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 173 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015267636626958847 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-4 | 104 | PASS | UNKNOWN | 25.0 | 6 | 173 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 105 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 186 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 106 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 186 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0019926780369132757 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 107 | MOVE_BENCH | UNKNOWN | 25.0 | 6 | 186 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009870082139968872 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-5 | 108 | PASS | UNKNOWN | 25.0 | 6 | 186 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.5827829837799072 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 109 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 199 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 110 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 199 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.013870082795619965 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 111 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 199 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008296746760606766 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 112 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 199 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017590196803212166 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-6 | 113 | PASS | UNKNOWN | 15.0 | 6 | 199 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.76159405708313 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 114 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 210 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 115 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 210 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0017590196803212166 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 116 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 210 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013451703125610948 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 117 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 210 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 118 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 210 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0024275085888803005 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 4-7 | 119 | PASS | UNKNOWN | 15.0 | 6 | 210 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 120 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 220 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020552175119519234 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 121 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 220 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0013633031630888581 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 122 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 220 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0057387626729905605 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 123 | MOVE_BENCH | UNKNOWN | 15.0 | 6 | 220 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016244829166680574 | 0.0 | 0.0 | +— / -— |
| Jogador 3 | 5-1 | 124 | PASS | UNKNOWN | 15.0 | 6 | 220 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.9000000953674316 | -0.4285714328289032 | +— / -36f58657-5835-4389-95e9-a7d26464c2aa,39cd170c-5fd5-4fa5-9466-e5595299dbe8,54a7d128-a897-4695-8240-9583c367fe28,60c8a84d-7243-462c-a452-5901135c78b8,967ab606-d775-468a-9c11-5ad0fd0e92f8,a2b0aea9-c490-401d-ac4e-d2165a3edb8b,e0d7b71a-2c4b-4907-b11d-4c25d39fe3d0 |
| Jogador 4 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.027135441079735756 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +9e7d1da0-5190-4348-81b4-3a3f2129a8e5 / -— |
| Jogador 4 | 1-2 | 4 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0025833987165242434 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00707295723259449 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-2 | 6 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +95829f2e-ad17-448d-a385-fdcf81872dc8 / -— |
| Jogador 4 | 1-2 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0004065586836077273 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007059788331389427 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 10 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.002177448244765401 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-3 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 13 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.007615941576659679 | 0.0 | 0.0 | +b29f76e2-456d-4abf-b9a2-a4a80b577187 / -— |
| Jogador 4 | 1-4 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0016219778917729855 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0023780222982168198 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 16 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 1-4 | 17 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0016051770653575659 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0023948231246322393 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0003759006503969431 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-1 | 21 | PASS | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7370495796203613 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 22 | BUY | UNKNOWN | 100.0 | 4 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +1c3f698b-ddeb-4552-af2c-2d8260874474 / -— |
| Jogador 4 | 2-2 | 23 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0022952526342123747 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 25 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017047474393621087 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-2 | 26 | PASS | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.562117099761963 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 28 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0022952526342123747 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 30 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017047474393621087 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-3 | 31 | PASS | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.687049627304077 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 32 | SELL | UNKNOWN | 100.0 | 4 | 30 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -95829f2e-ad17-448d-a385-fdcf81872dc8 |
| Jogador 4 | 2-4 | 33 | BUY | UNKNOWN | 100.0 | 4 | 31 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.002291889861226082 | 0.0 | 0.0 | +8aecef4c-747d-4f03-a858-85fe309988ab / -— |
| Jogador 4 | 2-4 | 34 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 30 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0051569403149187565 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 35 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 30 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.010076625272631645 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-4 | 36 | PASS | UNKNOWN | 100.0 | 4 | 30 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 37 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 39 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.010537266731262207 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 38 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 39 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005068871192634106 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 39 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 39 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00691233342513442 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 40 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 39 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002163637662306428 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-5 | 41 | PASS | UNKNOWN | 100.0 | 4 | 39 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.2605204582214355 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 42 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 47 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0038852086290717125 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 43 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 47 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0008137481054291129 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 44 | BUY | UNKNOWN | 96.0 | 5 | 47 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +814d07bd-0296-44af-9626-26a8a224d86f / -— |
| Jogador 4 | 2-6 | 45 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 46 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000250611687079072 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-6 | 46 | PASS | UNKNOWN | 96.0 | 5 | 46 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.5870494842529297 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 47 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 56 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006233264226466417 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 48 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 56 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0023068953305482864 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 49 | PASS | UNKNOWN | 96.0 | 5 | 56 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 50 | PASS | UNKNOWN | 96.0 | 5 | 56 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 2-7 | 51 | PASS | UNKNOWN | 96.0 | 5 | 56 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 66 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0011349874548614025 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 66 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006033603567630053 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 54 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 66 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.005665780045092106 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 55 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 66 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0006144705694168806 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-1 | 56 | PASS | UNKNOWN | 96.0 | 5 | 66 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5870494842529297 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 76 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0031994658056646585 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 58 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 76 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017338781617581844 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 59 | MOVE_BENCH | UNKNOWN | 87.0 | 5 | 76 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0010666265152394772 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-2 | 60 | PASS | UNKNOWN | 87.0 | 5 | 76 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5379250049591064 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 61 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 87 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0036515905521810055 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 62 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 87 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0059310076758265495 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 63 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 87 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006033603567630053 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 64 | PASS | UNKNOWN | 79.0 | 5 | 87 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-3 | 65 | PASS | UNKNOWN | 79.0 | 5 | 87 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0504989624023438 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 66 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 98 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0048700785264372826 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 67 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 98 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0026700012385845184 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 68 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 98 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006497777532786131 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-4 | 69 | PASS | UNKNOWN | 79.0 | 5 | 98 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 70 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.003555312752723694 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 71 | CRAFT_AND_EQUIP | UNKNOWN | 79.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0010995096527040005 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 72 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002268577693030238 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 73 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00017618585843592882 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-5 | 74 | PASS | UNKNOWN | 79.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9504990577697754 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 75 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006497777532786131 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 76 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0024050241336226463 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 77 | PASS | UNKNOWN | 79.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 78 | PASS | UNKNOWN | 79.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-6 | 79 | PASS | UNKNOWN | 79.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.0504989624023438 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 80 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 132 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0011349874548614025 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 81 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 132 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006033603567630053 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 82 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 132 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0059310076758265495 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 83 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 132 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0003484095213934779 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 3-7 | 84 | PASS | UNKNOWN | 79.0 | 5 | 132 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 85 | CRAFT_AND_EQUIP | UNKNOWN | 79.0 | 5 | 143 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0027799198869615793 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 86 | CRAFT_AND_EQUIP | UNKNOWN | 79.0 | 5 | 143 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0027062930166721344 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 87 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 143 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0032484186813235283 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 88 | MOVE_BENCH | UNKNOWN | 79.0 | 5 | 143 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-1 | 89 | PASS | UNKNOWN | 79.0 | 5 | 143 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.6327829360961914 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 90 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 153 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0007515816250815988 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 91 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 153 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003718989435583353 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 92 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 153 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006172486115247011 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 93 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 153 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.007314581889659166 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-2 | 94 | PASS | UNKNOWN | 69.0 | 6 | 153 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 2.850498914718628 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 95 | BUY | UNKNOWN | 69.0 | 6 | 164 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +3bbd7105-b508-437d-ac84-11e01a499779 / -— |
| Jogador 4 | 4-3 | 96 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 162 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.011051860637962818 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 97 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 162 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004937417339533567 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 98 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 162 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.011740874499082565 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-3 | 99 | PASS | UNKNOWN | 69.0 | 6 | 162 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 100 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 174 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011710624676197767 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 101 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 174 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0035217273980379105 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 102 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 174 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 103 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 174 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00047827279195189476 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-4 | 104 | PASS | UNKNOWN | 69.0 | 6 | 174 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 105 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 185 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0028289377223700285 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 106 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 185 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007740873843431473 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 107 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 185 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0009374171495437622 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-5 | 108 | PASS | UNKNOWN | 69.0 | 6 | 185 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.76159405708313 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 109 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 197 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01505186129361391 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 110 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 197 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0006858559790998697 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 111 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 197 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000615403288975358 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 112 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 197 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0030050156638026237 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-6 | 113 | PASS | UNKNOWN | 69.0 | 6 | 197 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.900499105453491 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 114 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 209 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 115 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 209 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0009949844097718596 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 116 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 209 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003384596901014447 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 117 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 209 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017486205324530602 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 118 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 209 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000866743503138423 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 4-7 | 119 | PASS | UNKNOWN | 69.0 | 6 | 209 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 120 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 220 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0030444255098700523 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 121 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 220 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0017387624830007553 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 122 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 220 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0012167909881100059 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 123 | MOVE_BENCH | UNKNOWN | 69.0 | 6 | 220 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.003438887419179082 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-1 | 124 | PASS | UNKNOWN | 69.0 | 6 | 220 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7496767044067383 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 125 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 230 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0047911303117871284 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 126 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 6 | 230 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0019146604463458061 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 127 | CRAFT_AND_EQUIP | UNKNOWN | 56.0 | 6 | 230 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0019126872066408396 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 128 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 230 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.011557521298527718 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 129 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 230 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004793113097548485 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-2 | 130 | PASS | UNKNOWN | 56.0 | 6 | 230 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.171668529510498 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 131 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 241 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.012377225793898106 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 132 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 241 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011385567486286163 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 133 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 241 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003311039414256811 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 134 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 241 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002270410070195794 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 135 | MOVE_BENCH | UNKNOWN | 56.0 | 6 | 241 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000418607029132545 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-3 | 136 | PASS | UNKNOWN | 56.0 | 6 | 241 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.9000000953674316 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 137 | MOVE_BENCH | UNKNOWN | 41.0 | 6 | 251 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002861443441361189 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 138 | MOVE_BENCH | UNKNOWN | 41.0 | 6 | 251 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008120303973555565 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 139 | MOVE_BENCH | UNKNOWN | 41.0 | 6 | 251 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0010525397956371307 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 140 | PASS | UNKNOWN | 41.0 | 6 | 251 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 141 | PASS | UNKNOWN | 41.0 | 6 | 251 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-4 | 142 | PASS | UNKNOWN | 41.0 | 6 | 251 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 143 | MOVE_BENCH | UNKNOWN | 41.0 | 6 | 261 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01555752195417881 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 144 | MOVE_BENCH | UNKNOWN | 41.0 | 6 | 261 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004729687236249447 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 145 | MOVE_BENCH | UNKNOWN | 41.0 | 6 | 261 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000433019595220685 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 146 | MOVE_BENCH | UNKNOWN | 41.0 | 6 | 261 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003136178944259882 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 147 | MOVE_BENCH | UNKNOWN | 41.0 | 6 | 261 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-5 | 148 | PASS | UNKNOWN | 41.0 | 6 | 261 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -3.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 149 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 272 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0008638213621452451 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 150 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 272 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00356698059476912 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 151 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 272 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017387624830007553 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 152 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 272 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0006942036561667919 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 153 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 272 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003136178944259882 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-6 | 154 | PASS | UNKNOWN | 26.0 | 6 | 272 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9117231369018555 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 155 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 283 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017387624830007553 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 156 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 283 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001125033013522625 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 157 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 283 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00356698059476912 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 158 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 283 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 159 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 283 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000433019595220685 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 5-7 | 160 | PASS | UNKNOWN | 26.0 | 6 | 283 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 161 | EQUIP_FROM_INVENTORY | UNKNOWN | 26.0 | 6 | 293 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.003192248521372676 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 162 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 293 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0029079830273985863 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 163 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 293 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0022710957564413548 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 164 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 293 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0008209506049752235 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 165 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 293 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0033550658263266087 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-1 | 166 | PASS | UNKNOWN | 26.0 | 6 | 293 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.1854090690612793 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 167 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 305 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009252549149096012 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 168 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 305 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.012062476947903633 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 169 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 305 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00516765471547842 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 170 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 305 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.012499441392719746 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 171 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 305 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001106051029637456 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 172 | MOVE_BENCH | UNKNOWN | 26.0 | 6 | 305 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0036410577595233917 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-2 | 173 | PASS | UNKNOWN | 26.0 | 6 | 305 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.78214430809021 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 174 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 315 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 175 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 315 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00035894231405109167 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 176 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 315 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0028939491603523493 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 177 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 315 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008499440737068653 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 178 | MOVE_BENCH | UNKNOWN | 12.0 | 6 | 315 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0011676542926579714 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 179 | PASS | UNKNOWN | 12.0 | 6 | 315 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 4 | 6-3 | 180 | PASS | UNKNOWN | 12.0 | 6 | 315 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.799999952316284 | 0.4285714328289032 | +— / -1c3f698b-ddeb-4552-af2c-2d8260874474,3bbd7105-b508-437d-ac84-11e01a499779,814d07bd-0296-44af-9626-26a8a224d86f,8aecef4c-747d-4f03-a858-85fe309988ab,9614eae9-6f31-48db-a3be-9b4b2c5034c8,9e7d1da0-5190-4348-81b4-3a3f2129a8e5,b29f76e2-456d-4abf-b9a2-a4a80b577187 |
| Jogador 5 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.02472537010908127 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +02c39b42-90d5-4e01-9380-460b6c1cb993 / -— |
| Jogador 5 | 1-2 | 4 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006668316200375557 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-2 | 6 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +9c678a7f-3209-4d1b-addd-385f7d4b89fa / -— |
| Jogador 5 | 1-2 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01641138456761837 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 10 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0007499475032091141 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-3 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 13 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7 / -— |
| Jogador 5 | 1-4 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0001519280776847154 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.020690562203526497 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 16 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 1-4 | 17 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.02806633897125721 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00015868042828515172 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.03392009437084198 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-1 | 21 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00018753245240077376 | -2.360520362854004 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 22 | CRAFT_AND_EQUIP | UNKNOWN | 96.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.008452720940113068 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 23 | CRAFT_AND_EQUIP | UNKNOWN | 96.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.006057707592844963 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 24 | BUY | UNKNOWN | 96.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +341df1a1-a619-420a-926a-0fe048aa1456 / -— |
| Jogador 5 | 2-2 | 25 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 12 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.03014053776860237 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-2 | 26 | PASS | UNKNOWN | 96.0 | 4 | 12 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.687049627304077 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 7.969529178808443e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 28 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.024148043245077133 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 29 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.018544577062129974 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 30 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 7.969529178808443e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-3 | 31 | PASS | UNKNOWN | 96.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.4299490451812744 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 32 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0027865665033459663 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 33 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.02017219550907612 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 34 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001169024035334587 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 35 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003969046287238598 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-4 | 36 | PASS | UNKNOWN | 96.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 37 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 36 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008301001973450184 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 38 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 36 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008624392561614513 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 39 | MOVE_BENCH | UNKNOWN | 96.0 | 4 | 36 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00271670613437891 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 40 | PASS | UNKNOWN | 96.0 | 4 | 36 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-5 | 41 | PASS | UNKNOWN | 96.0 | 4 | 36 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.562117099761963 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 42 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 46 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -7.969529178808443e-06 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 43 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 46 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.013746380805969238 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 44 | PASS | UNKNOWN | 96.0 | 5 | 46 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 45 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 46 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000345829437719658 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-6 | 46 | PASS | UNKNOWN | 96.0 | 5 | 46 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 2.562117099761963 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 47 | BUY | UNKNOWN | 96.0 | 5 | 57 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.004689175169914961 | 0.0 | 0.0 | +c5593e47-f48a-4362-b230-dfa3d7d36ec9 / -— |
| Jogador 5 | 2-7 | 48 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 56 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 49 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 56 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0001592995395185426 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 50 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 56 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0001592995395185426 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 2-7 | 51 | PASS | UNKNOWN | 96.0 | 5 | 56 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 67 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 67 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00016607822908554226 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 54 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 67 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.010754228569567204 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 55 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 67 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.024536220356822014 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-1 | 56 | PASS | UNKNOWN | 96.0 | 5 | 67 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.664036750793457 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 80 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 58 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 80 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.024536220356822014 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 59 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 80 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.013214700855314732 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-2 | 60 | PASS | UNKNOWN | 96.0 | 5 | 80 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.714036703109741 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 61 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 94 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 62 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 94 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0032948178704828024 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 63 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 94 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008634411729872227 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 64 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 94 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.013861195184290409 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-3 | 65 | PASS | UNKNOWN | 96.0 | 5 | 94 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9115941524505615 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 66 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006149461958557367 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 67 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0075920321978628635 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 68 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00499939639121294 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-4 | 69 | PASS | UNKNOWN | 96.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 70 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 121 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00025187176652252674 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 71 | CRAFT_AND_EQUIP | UNKNOWN | 96.0 | 5 | 121 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0033937927801162004 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 72 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 121 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01461712270975113 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 73 | MOVE_BENCH | UNKNOWN | 96.0 | 5 | 121 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008634411729872227 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-5 | 74 | PASS | UNKNOWN | 96.0 | 5 | 121 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.7327828407287598 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 75 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 131 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019614076241850853 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 76 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 131 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.003898503491654992 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 77 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 131 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0075920321978628635 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 78 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 131 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004604918882250786 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-6 | 79 | PASS | UNKNOWN | 86.0 | 5 | 131 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.866297960281372 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 80 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 142 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.026186680421233177 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 81 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 142 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.017919274047017097 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 82 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 142 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00024377724912483245 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 83 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 142 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01615677960216999 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 3-7 | 84 | PASS | UNKNOWN | 86.0 | 5 | 142 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 85 | CRAFT_AND_EQUIP | UNKNOWN | 86.0 | 5 | 152 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.008448711596429348 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 86 | CRAFT_AND_EQUIP | UNKNOWN | 86.0 | 5 | 152 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0017275633290410042 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 87 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 152 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.02919071540236473 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 88 | MOVE_BENCH | UNKNOWN | 86.0 | 5 | 152 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00953405350446701 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-1 | 89 | PASS | UNKNOWN | 86.0 | 5 | 152 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9115941524505615 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 90 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 164 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004185120575129986 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 91 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 164 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00678086606785655 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 92 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 164 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01565866358578205 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 93 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 164 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0007446440286003053 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-2 | 94 | PASS | UNKNOWN | 86.0 | 6 | 164 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 2.9504990577697754 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 95 | BUY | UNKNOWN | 86.0 | 6 | 176 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.008674840442836285 | 0.0 | 0.0 | +333b0a0b-8868-40b2-96e9-71e468c5dd1f / -— |
| Jogador 5 | 4-3 | 96 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 175 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01704917848110199 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 97 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 175 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0042724572122097015 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 98 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 175 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.003562906291335821 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-3 | 99 | PASS | UNKNOWN | 86.0 | 6 | 175 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.900499105453491 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 100 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 187 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.007141777314245701 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 101 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 187 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0163095872849226 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 102 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 187 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -8.525441330675676e-07 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 103 | PASS | UNKNOWN | 86.0 | 6 | 187 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-4 | 104 | PASS | UNKNOWN | 86.0 | 6 | 187 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 105 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 198 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.017056148499250412 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 106 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 198 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.003146988106891513 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 107 | MOVE_BENCH | UNKNOWN | 86.0 | 6 | 198 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0002916725061368197 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-5 | 108 | PASS | UNKNOWN | 86.0 | 6 | 198 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.8251004219055176 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 109 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 208 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005437843967229128 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 110 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 208 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.014792552217841148 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 111 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 208 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017294838326051831 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 112 | MOVE_BENCH | UNKNOWN | 75.0 | 6 | 208 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.020309587940573692 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-6 | 113 | PASS | UNKNOWN | 75.0 | 6 | 208 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.5827829837799072 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 114 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 219 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.005432634614408016 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 115 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 219 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00127129175234586 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 116 | PASS | UNKNOWN | 65.0 | 6 | 219 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 117 | PASS | UNKNOWN | 65.0 | 6 | 219 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 118 | PASS | UNKNOWN | 65.0 | 6 | 219 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 4-7 | 119 | PASS | UNKNOWN | 65.0 | 6 | 219 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 120 | CRAFT_AND_EQUIP | UNKNOWN | 65.0 | 6 | 230 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0027067556511610746 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 121 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 230 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008512071333825588 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 122 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 230 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.015901371836662292 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 123 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 230 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0014934232458472252 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-1 | 124 | PASS | UNKNOWN | 65.0 | 6 | 230 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0551483631134033 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 125 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 241 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00026367735699750483 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 126 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 241 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.015044724568724632 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 127 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 241 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.02721639722585678 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 128 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 241 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00027870104531757534 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 129 | MOVE_BENCH | UNKNOWN | 65.0 | 6 | 241 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.02547425776720047 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-2 | 130 | PASS | UNKNOWN | 65.0 | 6 | 241 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -3.0 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 131 | MOVE_BENCH | UNKNOWN | 49.0 | 6 | 251 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 132 | MOVE_BENCH | UNKNOWN | 49.0 | 6 | 251 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.029474258422851562 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 133 | MOVE_BENCH | UNKNOWN | 49.0 | 6 | 251 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00027870104531757534 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 134 | MOVE_BENCH | UNKNOWN | 49.0 | 6 | 251 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.02721639722585678 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 135 | PASS | UNKNOWN | 49.0 | 6 | 251 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-3 | 136 | PASS | UNKNOWN | 49.0 | 6 | 251 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.832144260406494 | 0.0 | +— / -— |
| Jogador 5 | 5-4 | 137 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 262 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.019044725224375725 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-4 | 138 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 262 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00026367735699750483 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-4 | 139 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 262 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015799368266016245 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-4 | 140 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 262 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.018901072442531586 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-4 | 141 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 262 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004451361484825611 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-4 | 142 | PASS | UNKNOWN | 35.0 | 6 | 262 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 143 | CRAFT_AND_EQUIP | UNKNOWN | 35.0 | 6 | 273 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.0015466868644580245 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 144 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 273 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 145 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 273 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008451361209154129 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 146 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 273 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.014901071786880493 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 147 | MOVE_BENCH | UNKNOWN | 35.0 | 6 | 273 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0016926612006500363 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-5 | 148 | PASS | UNKNOWN | 35.0 | 6 | 273 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.832144260406494 | 0.0 | +— / -— |
| Jogador 5 | 5-6 | 149 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 284 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.015796737745404243 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-6 | 150 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 284 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004505868069827557 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-6 | 151 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 284 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013116475893184543 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-6 | 152 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 284 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005639638751745224 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-6 | 153 | MOVE_BENCH | UNKNOWN | 21.0 | 6 | 284 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01685803383588791 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-6 | 154 | PASS | UNKNOWN | 21.0 | 6 | 284 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.9321441650390625 | 0.0 | +— / -— |
| Jogador 5 | 5-7 | 155 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 295 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0034422180615365505 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-7 | 156 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 295 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00025760114658623934 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-7 | 157 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 295 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01423442643135786 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-7 | 158 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 295 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.03181713819503784 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-7 | 159 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 295 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00027870104531757534 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 5-7 | 160 | PASS | UNKNOWN | 7.0 | 6 | 295 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 6-1 | 161 | EQUIP_FROM_INVENTORY | UNKNOWN | 7.0 | 6 | 306 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.0023154725786298513 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 6-1 | 162 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 306 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.027013389393687248 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 6-1 | 163 | MOVE_BENCH | UNKNOWN | 7.0 | 6 | 306 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -9.061823948286474e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 6-1 | 164 | PASS | UNKNOWN | 7.0 | 6 | 306 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 6-1 | 165 | PASS | UNKNOWN | 7.0 | 6 | 306 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 5 | 6-1 | 166 | PASS | UNKNOWN | 7.0 | 6 | 306 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.950000047683716 | 0.1428571492433548 | +— / -02c39b42-90d5-4e01-9380-460b6c1cb993,333b0a0b-8868-40b2-96e9-71e468c5dd1f,341df1a1-a619-420a-926a-0fe048aa1456,9c678a7f-3209-4d1b-addd-385f7d4b89fa,c5593e47-f48a-4362-b230-dfa3d7d36ec9,d2e63b5a-f6bb-4826-8c09-b8bd24f4c7e7,f9c418e0-f8aa-4492-8b97-8855ce3af370 |
| Jogador 6 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | -0.016481764614582062 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +c733a654-69b5-4b02-979e-21ef1dd5d04b / -— |
| Jogador 6 | 1-2 | 4 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.010202761739492416 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 5 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +3f36fd3d-e557-4f66-92c9-8800b482a6d2 / -— |
| Jogador 6 | 1-2 | 6 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004530066624283791 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-2 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 6.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 8 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +3cb4d077-df9a-4fd2-9a68-7301aff1b657 / -— |
| Jogador 6 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015269210562109947 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0010597881628200412 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015327903674915433 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-3 | 12 | PASS | UNKNOWN | 100.0 | 3 | 1 | 0 | 6.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 13 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015269210562109947 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0010597881628200412 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015327903674915433 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 16 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0015269210562109947 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 1-4 | 17 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002494104439392686 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0015058957505971193 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-1 | 21 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0040602609515190125 | -2.360520362854004 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 22 | CRAFT_AND_EQUIP | UNKNOWN | 96.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | -0.0024416993837803602 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 23 | CRAFT_AND_EQUIP | UNKNOWN | 96.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.002754927147179842 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 24 | BUY_XP | UNKNOWN | 96.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | -0.009999999776482582 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 25 | BUY_XP | UNKNOWN | 96.0 | 4 | 9 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-2 | 26 | PASS | UNKNOWN | 96.0 | 5 | 5 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | -2.4215128421783447 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 27 | BUY | UNKNOWN | 91.0 | 5 | 11 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +b1ecd1fa-793c-40ad-a9e3-9d35d5030339 / -— |
| Jogador 6 | 2-3 | 28 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 29 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 30 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 10 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0031101745553314686 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-3 | 31 | PASS | UNKNOWN | 91.0 | 5 | 10 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 2.854367733001709 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 32 | BUY | UNKNOWN | 91.0 | 5 | 17 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +2c497125-ca06-46b1-a3b3-9a59d904705b / -— |
| Jogador 6 | 2-4 | 33 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.015513433143496513 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 34 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 35 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015513433143496513 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-4 | 36 | PASS | UNKNOWN | 91.0 | 5 | 16 | 1 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 37 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 22 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008157585747539997 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 38 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 22 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 39 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 22 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 40 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 22 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-5 | 41 | PASS | UNKNOWN | 91.0 | 5 | 22 | 2 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.687049627304077 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 42 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008157585747539997 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 43 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.015513433143496513 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 44 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 45 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015513433143496513 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-6 | 46 | PASS | UNKNOWN | 91.0 | 5 | 31 | 3 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 47 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 41 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0007787882350385189 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 48 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 41 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 49 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 41 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 50 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 41 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 2-7 | 51 | PASS | UNKNOWN | 91.0 | 5 | 41 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 54 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018811974441632628 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 55 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002118802862241864 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-1 | 56 | PASS | UNKNOWN | 91.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0504989624023438 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 57 | CRAFT_AND_EQUIP | UNKNOWN | 91.0 | 5 | 63 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.009568669833242893 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 58 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 63 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 59 | MOVE_BENCH | UNKNOWN | 91.0 | 5 | 63 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0018811974441632628 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-2 | 60 | PASS | UNKNOWN | 91.0 | 5 | 63 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.782783031463623 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 61 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002118802862241864 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 62 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 63 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0008119267295114696 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 64 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01616225764155388 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-3 | 65 | PASS | UNKNOWN | 81.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.0504989624023438 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 66 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 84 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0018085655756294727 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 67 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 84 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015975765883922577 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 68 | MOVE_BENCH | UNKNOWN | 81.0 | 5 | 84 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008503074757754803 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-4 | 69 | PASS | UNKNOWN | 81.0 | 5 | 84 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 70 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 94 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0018534539267420769 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 71 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 94 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007373620755970478 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 72 | BUY | UNKNOWN | 81.0 | 6 | 94 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +06db3a99-d008-406a-ac86-30884335d7c2 / -— |
| Jogador 6 | 3-5 | 73 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 91 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.014269020408391953 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-5 | 74 | PASS | UNKNOWN | 81.0 | 6 | 91 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9115941524505615 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 75 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 103 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006675682961940765 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 76 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 103 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0013675462687388062 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 77 | PASS | UNKNOWN | 81.0 | 6 | 103 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 78 | PASS | UNKNOWN | 81.0 | 6 | 103 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-6 | 79 | PASS | UNKNOWN | 81.0 | 6 | 103 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.0004990100860596 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 80 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 115 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009684559889137745 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 81 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 115 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.010541830211877823 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 82 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 115 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.011739288456737995 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 83 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 115 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002156890230253339 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 3-7 | 84 | PASS | UNKNOWN | 81.0 | 6 | 115 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 85 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 126 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.009842916391789913 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 86 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 126 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.021058380603790283 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 87 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 126 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0022018072195351124 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 88 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 126 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.017252782359719276 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-1 | 89 | PASS | UNKNOWN | 81.0 | 6 | 126 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0336546897888184 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 90 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 138 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001116927363909781 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 91 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 138 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.017073750495910645 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 92 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 138 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018059649737551808 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 93 | MOVE_BENCH | UNKNOWN | 81.0 | 6 | 138 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.016885308548808098 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-2 | 94 | PASS | UNKNOWN | 81.0 | 6 | 138 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.5370495319366455 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 95 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 148 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00918578915297985 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 96 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 148 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0018532628891989589 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 97 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 148 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002146737417206168 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 98 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 148 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-3 | 99 | PASS | UNKNOWN | 72.0 | 6 | 148 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9504990577697754 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 100 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 159 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00918578915297985 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 101 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 159 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.017073750495910645 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 102 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 159 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 103 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 159 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.017073750495910645 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-4 | 104 | PASS | UNKNOWN | 72.0 | 6 | 159 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 105 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 169 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.001116927363909781 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 106 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 169 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.02125278301537037 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 107 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 169 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-5 | 108 | PASS | UNKNOWN | 72.0 | 6 | 169 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.900499105453491 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 109 | CRAFT_AND_EQUIP | UNKNOWN | 72.0 | 6 | 181 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.004715688526630402 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 110 | CRAFT_AND_EQUIP | UNKNOWN | 72.0 | 6 | 181 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.007001047022640705 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 111 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 181 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.017252782359719276 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 112 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 181 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.013842917047441006 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-6 | 113 | PASS | UNKNOWN | 72.0 | 6 | 181 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 114 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 192 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 115 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 192 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.012374582700431347 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 116 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 192 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.010968716815114021 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 117 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 192 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0059969015419483185 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 118 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 192 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001423357054591179 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 4-7 | 119 | PASS | UNKNOWN | 72.0 | 6 | 192 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 120 | CRAFT_AND_EQUIP | UNKNOWN | 72.0 | 6 | 203 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.010013244114816189 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 121 | CRAFT_AND_EQUIP | UNKNOWN | 72.0 | 6 | 203 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.005547326523810625 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 122 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 203 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.007218813057988882 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 123 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 203 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.011259234510362148 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-1 | 124 | PASS | UNKNOWN | 72.0 | 6 | 203 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9117231369018555 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 125 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 215 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005963115021586418 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 126 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 215 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0021434733644127846 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 127 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 215 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009287485852837563 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 128 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 215 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.017284801229834557 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 129 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 215 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002192058600485325 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-2 | 130 | PASS | UNKNOWN | 72.0 | 6 | 215 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.8336546421051025 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 131 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 227 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.017471060156822205 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 132 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 227 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01166151836514473 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 133 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 227 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 134 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 227 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0018540247110649943 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 135 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 227 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0021459755953401327 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-3 | 136 | PASS | UNKNOWN | 72.0 | 6 | 227 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9853515625 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 137 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 240 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 138 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 240 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0018540247110649943 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 139 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 240 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.011517503298819065 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 140 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 240 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.017471060156822205 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 141 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 240 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-4 | 142 | PASS | UNKNOWN | 72.0 | 6 | 240 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 143 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 252 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.017471060156822205 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 144 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 252 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009287485852837563 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 145 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 252 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 146 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 252 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0021063548047095537 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 147 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 252 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01525923516601324 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-5 | 148 | PASS | UNKNOWN | 72.0 | 6 | 252 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9853515625 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 149 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 266 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007218813057988882 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 150 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 266 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0014791670255362988 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 151 | PASS | UNKNOWN | 72.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 152 | PASS | UNKNOWN | 72.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 153 | PASS | UNKNOWN | 72.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-6 | 154 | PASS | UNKNOWN | 72.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 155 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 279 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.010309088043868542 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 156 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 279 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.011395199224352837 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 157 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 279 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.012687668204307556 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 158 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 279 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0021696975454688072 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 159 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 279 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.010302732698619366 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 5-7 | 160 | PASS | UNKNOWN | 72.0 | 6 | 279 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 161 | EQUIP_FROM_INVENTORY | UNKNOWN | 72.0 | 6 | 292 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.007079021073877811 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 162 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 292 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.022512389346957207 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 163 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 292 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0022117409389466047 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 164 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 292 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.018715132027864456 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 165 | MOVE_BENCH | UNKNOWN | 72.0 | 6 | 292 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0011951966444030404 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-1 | 166 | PASS | UNKNOWN | 72.0 | 6 | 292 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -3.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 167 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 302 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.018386902287602425 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 168 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 302 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017966406885534525 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 169 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 302 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01819034293293953 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 170 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 302 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009905093349516392 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 171 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 302 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0018476482946425676 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 172 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 302 | 5 | 16.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00017838622443377972 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-2 | 173 | PASS | UNKNOWN | 55.0 | 7 | 302 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 174 | BUY | UNKNOWN | 55.0 | 7 | 312 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +e7c18780-1d70-4a15-ad72-2eaa0f81df8d / -— |
| Jogador 6 | 6-3 | 175 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 311 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008126738481223583 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 176 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 311 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0012853805674239993 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 177 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 311 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006012757774442434 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 178 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 311 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0012726247077807784 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 179 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 311 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00813941191881895 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-3 | 180 | PASS | UNKNOWN | 55.0 | 7 | 311 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9716684818267822 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 181 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 322 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0052695139311254025 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 182 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 322 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.009902001358568668 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 183 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 322 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0013284365413710475 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 184 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 322 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0005350220017135143 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 185 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 322 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002485723700374365 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 186 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 322 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.007584653794765472 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 187 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 322 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005987242329865694 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-4 | 188 | PASS | UNKNOWN | 55.0 | 7 | 322 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 189 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 332 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.007597337942570448 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 190 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 332 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.002485723700374365 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 191 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 332 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0074522229842841625 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 192 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 332 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0013411921681836247 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 193 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 332 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009902001358568668 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 194 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 332 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004893823526799679 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 195 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 332 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0021893512457609177 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-5 | 196 | PASS | UNKNOWN | 55.0 | 7 | 332 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.8853516578674316 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 197 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 344 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.009764470160007477 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 198 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 344 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019367335364222527 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 199 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 344 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0022381797898560762 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 200 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 344 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01959647610783577 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 201 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 344 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006012757774442434 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 202 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 344 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.019584206864237785 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 203 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 344 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017618202837184072 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-6 | 204 | PASS | UNKNOWN | 55.0 | 7 | 344 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.955148220062256 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 205 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 356 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.019355054944753647 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 206 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 356 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00975183304399252 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 207 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 356 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0018106488278135657 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 208 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 356 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.011574014090001583 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 209 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 356 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.011326588690280914 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 210 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 356 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004537072032690048 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 211 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 356 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005987242329865694 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 6-7 | 212 | PASS | UNKNOWN | 55.0 | 7 | 356 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 213 | EQUIP_FROM_INVENTORY | UNKNOWN | 55.0 | 7 | 367 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | -0.007257923483848572 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 214 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 367 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004705543164163828 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 215 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 367 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.011720583774149418 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 216 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 367 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000778195564635098 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 217 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 367 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.012671312317252159 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 218 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 367 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0044441488571465015 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 219 | MOVE_BENCH | UNKNOWN | 55.0 | 7 | 367 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.004358477890491486 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-1 | 220 | PASS | UNKNOWN | 55.0 | 7 | 367 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -3.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 221 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 377 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005712226964533329 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 222 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 377 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.010332132689654827 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 223 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 377 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.011949853971600533 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 224 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 377 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002196413930505514 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 225 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 377 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.012064141221344471 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 226 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 377 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.020552465692162514 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 227 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 377 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002238128101453185 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-2 | 228 | PASS | UNKNOWN | 33.0 | 7 | 377 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.0640275478363037 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 229 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 388 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.020780423656105995 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 230 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 388 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006988862995058298 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 231 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 388 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.018468547612428665 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 232 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 388 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017699523596093059 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 233 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 388 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.018246252089738846 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 234 | MOVE_BENCH | UNKNOWN | 33.0 | 7 | 388 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008994722738862038 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-3 | 235 | PASS | UNKNOWN | 33.0 | 7 | 388 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.75 | 0.0 | +— / -— |
| Jogador 6 | 7-4 | 236 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 398 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001822624122723937 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-4 | 237 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 398 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002177376067265868 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-4 | 238 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 398 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-4 | 239 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 398 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008994722738862038 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-4 | 240 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 398 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.018468547612428665 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-4 | 241 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 398 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-4 | 242 | PASS | UNKNOWN | 14.0 | 7 | 398 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-5 | 243 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 408 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.018468547612428665 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-5 | 244 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 408 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00501113710924983 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-5 | 245 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 408 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.020780423656105995 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-5 | 246 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 408 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-5 | 247 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 408 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.020780423656105995 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-5 | 248 | MOVE_BENCH | UNKNOWN | 14.0 | 7 | 408 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.012064141221344471 | 0.0 | 0.0 | +— / -— |
| Jogador 6 | 7-5 | 249 | PASS | UNKNOWN | 14.0 | 7 | 408 | 5 | 18.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.799999952316284 | 0.7142857313156128 | +— / -06db3a99-d008-406a-ac86-30884335d7c2,2c497125-ca06-46b1-a3b3-9a59d904705b,3cb4d077-df9a-4fd2-9a68-7301aff1b657,3f36fd3d-e557-4f66-92c9-8800b482a6d2,698cc451-66f5-4a58-901b-20de596311c9,b1ecd1fa-793c-40ad-a9e3-9d35d5030339,c733a654-69b5-4b02-979e-21ef1dd5d04b,e7c18780-1d70-4a15-ad72-2eaa0f81df8d |
| Jogador 7 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.027135441079735756 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +47ec6577-cbf2-4275-b185-c19256223441 / -— |
| Jogador 7 | 1-2 | 4 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.03720103204250336 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.026376528665423393 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-2 | 6 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +b21d3fc8-71ce-4669-b0ba-931c6e11cb69 / -— |
| Jogador 7 | 1-2 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01641138456761837 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.008505995385348797 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 10 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0004065586836077273 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.001396944047883153 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-3 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 13 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.010831069201231003 | 0.0 | 0.0 | +d4c65b41-a22a-4d60-8a70-547d539e4903 / -— |
| Jogador 7 | 1-4 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.02748996764421463 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.015428048558533192 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 16 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 1-4 | 17 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.016102077439427376 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.028645185753703117 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.002451564883813262 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-1 | 21 | PASS | UNKNOWN | 100.0 | 4 | 8 | 0 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.7370495796203613 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 22 | CRAFT_AND_EQUIP | UNKNOWN | 100.0 | 4 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0036647969391196966 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 23 | BUY | UNKNOWN | 100.0 | 4 | 14 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.007615941576659679 | 0.0 | 0.0 | +0d8b39fc-eb5c-4679-b615-50cdfdcf3eee / -— |
| Jogador 7 | 2-2 | 24 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 25 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.006697368808090687 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-2 | 26 | PASS | UNKNOWN | 100.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.4299490451812744 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.013501077890396118 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 28 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 29 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01750107854604721 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 30 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-3 | 31 | PASS | UNKNOWN | 100.0 | 4 | 21 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.685502052307129 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 32 | MOVE_BENCH | UNKNOWN | 93.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.013501077890396118 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 33 | MOVE_BENCH | UNKNOWN | 93.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 34 | MOVE_BENCH | UNKNOWN | 93.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.01750107854604721 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 35 | MOVE_BENCH | UNKNOWN | 93.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0026973688509315252 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-4 | 36 | PASS | UNKNOWN | 93.0 | 4 | 28 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 37 | MOVE_BENCH | UNKNOWN | 93.0 | 4 | 35 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 38 | MOVE_BENCH | UNKNOWN | 93.0 | 4 | 35 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0024947377387434244 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 39 | MOVE_BENCH | UNKNOWN | 93.0 | 4 | 35 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.022019296884536743 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 40 | MOVE_BENCH | UNKNOWN | 93.0 | 4 | 35 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014453498646616936 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-5 | 41 | PASS | UNKNOWN | 93.0 | 4 | 35 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.379948854446411 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 42 | MOVE_BENCH | UNKNOWN | 93.0 | 5 | 44 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 43 | MOVE_BENCH | UNKNOWN | 93.0 | 5 | 44 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.010453497990965843 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 44 | MOVE_BENCH | UNKNOWN | 93.0 | 5 | 44 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.026019297540187836 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 45 | MOVE_BENCH | UNKNOWN | 93.0 | 5 | 44 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0022007450461387634 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-6 | 46 | PASS | UNKNOWN | 93.0 | 5 | 44 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4215128421783447 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 47 | CRAFT_AND_EQUIP | UNKNOWN | 88.0 | 5 | 53 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.009572776965796947 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 48 | BUY | UNKNOWN | 88.0 | 5 | 53 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +27d39010-0eed-4f1d-9d04-2f542a31415f / -— |
| Jogador 7 | 2-7 | 49 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 52 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0002539269917178899 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 50 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 52 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006762918084859848 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 2-7 | 51 | PASS | UNKNOWN | 88.0 | 5 | 52 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 62 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.016473688185214996 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 62 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00023664426407776773 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 54 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 62 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.018243376165628433 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 55 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 62 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0001268419437110424 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-1 | 56 | PASS | UNKNOWN | 88.0 | 5 | 62 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9615941047668457 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 58 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00025988329434767365 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 59 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00025988329434767365 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-2 | 60 | PASS | UNKNOWN | 88.0 | 5 | 73 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9615941047668457 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 61 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 85 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 62 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 85 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00025988329434767365 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 63 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 85 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002386593259871006 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 64 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 85 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01424337550997734 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-3 | 65 | PASS | UNKNOWN | 88.0 | 5 | 85 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 3.0504989624023438 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 66 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 97 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 67 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 97 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.018243376165628433 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 68 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 97 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.002965268911793828 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-4 | 69 | PASS | UNKNOWN | 88.0 | 5 | 97 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 70 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 71 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0005598572315648198 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 72 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.022402247413992882 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 73 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.014970464631915092 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-5 | 74 | PASS | UNKNOWN | 88.0 | 5 | 108 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9615941047668457 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 75 | CRAFT_AND_EQUIP | UNKNOWN | 88.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.009093745611608028 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 76 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 77 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.010970463976264 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 78 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.026402248069643974 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-6 | 79 | PASS | UNKNOWN | 88.0 | 5 | 120 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9615941047668457 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 80 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 133 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0019179618684574962 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 81 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 133 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0002560547145549208 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 82 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 133 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006850088015198708 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 83 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 133 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01584247313439846 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 3-7 | 84 | PASS | UNKNOWN | 88.0 | 5 | 133 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 85 | CRAFT_AND_EQUIP | UNKNOWN | 88.0 | 5 | 145 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.00833850633352995 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 86 | CRAFT_AND_EQUIP | UNKNOWN | 88.0 | 5 | 145 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | 0.008698644116520882 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 87 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 145 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00022929937404114753 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 88 | MOVE_BENCH | UNKNOWN | 88.0 | 5 | 145 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01824999414384365 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-1 | 89 | PASS | UNKNOWN | 88.0 | 5 | 145 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.811594247817993 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 90 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 159 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 91 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 159 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.014249993488192558 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 92 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 159 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00022929937404114753 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 93 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 159 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002511568833142519 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-2 | 94 | PASS | UNKNOWN | 88.0 | 6 | 159 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 2.7162978649139404 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 95 | BUY | UNKNOWN | 88.0 | 6 | 173 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +17d5d3f2-999d-4788-852b-bda84adb4350 / -— |
| Jogador 7 | 4-3 | 96 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 172 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.016687536612153053 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 97 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 172 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0031233609188348055 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 98 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 172 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00026113001513294876 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-3 | 99 | PASS | UNKNOWN | 88.0 | 6 | 172 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.9504990577697754 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 100 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 186 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005383770912885666 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 101 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 186 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.014461440965533257 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 102 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 186 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0003221319057047367 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 103 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 186 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-4 | 104 | PASS | UNKNOWN | 88.0 | 6 | 186 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 105 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 199 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.013678647577762604 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 106 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 199 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.025118330493569374 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 107 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 199 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-5 | 108 | PASS | UNKNOWN | 88.0 | 6 | 199 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.0004990100860596 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 109 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 213 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.025118330493569374 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 110 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 213 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000169674662174657 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 111 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 213 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.026959292590618134 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 112 | MOVE_BENCH | UNKNOWN | 88.0 | 6 | 213 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-6 | 113 | PASS | UNKNOWN | 88.0 | 6 | 213 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.725100517272949 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 114 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 223 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.02295929193496704 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 115 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 223 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.015512109734117985 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 116 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 223 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 117 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 223 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006055127829313278 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 118 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 223 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.020328177139163017 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 4-7 | 119 | PASS | UNKNOWN | 77.0 | 6 | 223 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 120 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 233 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00334452954120934 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 121 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 233 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00036739325150847435 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 122 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 233 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.008525160141289234 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 123 | MOVE_BENCH | UNKNOWN | 77.0 | 6 | 233 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.013642136007547379 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-1 | 124 | PASS | UNKNOWN | 77.0 | 6 | 233 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7996766567230225 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 125 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 244 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00026037031784653664 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 126 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 244 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.015896033495664597 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 127 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 244 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.004525160416960716 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 128 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 244 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0013572738971561193 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 129 | MOVE_BENCH | UNKNOWN | 64.0 | 6 | 244 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00561909656971693 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-2 | 130 | PASS | UNKNOWN | 64.0 | 6 | 244 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.664036750793457 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 131 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 255 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.01702977530658245 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 132 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 255 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0022822110913693905 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 133 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 255 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.019449232146143913 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 134 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 255 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.005624378100037575 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 135 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 255 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00027539400616660714 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-3 | 136 | PASS | UNKNOWN | 52.0 | 6 | 255 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 137 | CRAFT_AND_EQUIP | UNKNOWN | 52.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.004311496391892433 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 138 | CRAFT_AND_EQUIP | UNKNOWN | 52.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.0003415823448449373 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 139 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.007349813356995583 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 140 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.017695672810077667 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 141 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006000000052154064 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-4 | 142 | PASS | UNKNOWN | 52.0 | 6 | 266 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 143 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 277 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.017695672810077667 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 144 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 277 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0033498129341751337 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 145 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 277 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00027539400616660714 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 146 | PASS | UNKNOWN | 52.0 | 6 | 277 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 147 | PASS | UNKNOWN | 52.0 | 6 | 277 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-5 | 148 | PASS | UNKNOWN | 52.0 | 6 | 277 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 149 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 288 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.005624378100037575 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 150 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 288 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01544923149049282 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 151 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 288 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017177890986204147 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 152 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 288 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.021029775962233543 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 153 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 288 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00561909656971693 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-6 | 154 | PASS | UNKNOWN | 52.0 | 6 | 288 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.0853517055511475 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 155 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 299 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0013572738971561193 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 156 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 299 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008525160141289234 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 157 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 299 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015896033495664597 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 158 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 299 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00026037031784653664 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 159 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 299 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.01764213666319847 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 5-7 | 160 | PASS | UNKNOWN | 52.0 | 6 | 299 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 161 | EQUIP_FROM_INVENTORY | UNKNOWN | 52.0 | 6 | 309 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0021944218315184116 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 162 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 309 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004770653322339058 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 163 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 309 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0036942032165825367 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 164 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 309 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.007545803673565388 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 165 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 309 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.017729435116052628 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-1 | 166 | PASS | UNKNOWN | 52.0 | 6 | 309 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.121668577194214 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 167 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 321 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -6.855760148027912e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 168 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 321 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.018351487815380096 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 169 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 321 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00355163193307817 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 170 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 321 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00028578616911545396 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 171 | PASS | UNKNOWN | 52.0 | 6 | 321 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 172 | PASS | UNKNOWN | 52.0 | 6 | 321 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-2 | 173 | PASS | UNKNOWN | 52.0 | 6 | 321 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.935351610183716 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 174 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 333 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00583649193868041 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 175 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 333 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.016096360981464386 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 176 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 333 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00026389004779048264 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 177 | PASS | UNKNOWN | 52.0 | 6 | 333 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 178 | PASS | UNKNOWN | 52.0 | 6 | 333 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 179 | PASS | UNKNOWN | 52.0 | 6 | 333 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-3 | 180 | PASS | UNKNOWN | 52.0 | 6 | 333 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 181 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 344 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.018351487815380096 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 182 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 344 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00583649193868041 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 183 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 344 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.006000000052154064 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 184 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 344 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00583649193868041 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 185 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 344 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.018351487815380096 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 186 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 344 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00026389004779048264 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 187 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 344 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.02009636163711548 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-4 | 188 | PASS | UNKNOWN | 52.0 | 6 | 344 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 189 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 355 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00583649193868041 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 190 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 355 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00028578616911545396 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 191 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 355 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.007551631890237331 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 192 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 355 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.018351487815380096 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 193 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 355 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 6.855760148027912e-05 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 194 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 355 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.02172943577170372 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 195 | MOVE_BENCH | UNKNOWN | 52.0 | 6 | 355 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.003545803250744939 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-5 | 196 | PASS | UNKNOWN | 52.0 | 6 | 355 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.7321441173553467 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 197 | MOVE_BENCH | UNKNOWN | 38.0 | 7 | 365 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.00030579708982259035 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 198 | MOVE_BENCH | UNKNOWN | 38.0 | 7 | 365 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.008770653046667576 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 199 | MOVE_BENCH | UNKNOWN | 38.0 | 7 | 365 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.01422218419611454 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 200 | MOVE_BENCH | UNKNOWN | 38.0 | 7 | 365 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0050028422847390175 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 201 | BUY | UNKNOWN | 38.0 | 7 | 365 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +07080859-42b2-498e-9c11-257fea02f14b / -— |
| Jogador 7 | 6-6 | 202 | MOVE_BENCH | UNKNOWN | 38.0 | 7 | 364 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0022696892265230417 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 203 | MOVE_BENCH | UNKNOWN | 38.0 | 7 | 364 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.015565669164061546 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-6 | 204 | PASS | UNKNOWN | 38.0 | 7 | 364 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.799999952316284 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 205 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 375 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.02965966798365116 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 206 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 375 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0022806222550570965 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 207 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 375 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.025918619707226753 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 208 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 375 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.002394417766481638 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 209 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 375 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.02799477055668831 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 210 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 375 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017199391731992364 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 211 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 375 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.023733442649245262 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 6-7 | 212 | PASS | UNKNOWN | 23.0 | 7 | 375 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 213 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 386 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.016672363504767418 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 214 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 386 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0017316807061433792 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 215 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 386 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.015226233750581741 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 216 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 386 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.020416172221302986 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 217 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 386 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.004545237869024277 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 218 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 386 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.00047236529644578695 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 219 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 386 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.009647092781960964 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-1 | 220 | PASS | UNKNOWN | 23.0 | 7 | 386 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 3.225743055343628 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 221 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 397 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.013508460484445095 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 222 | MOVE_BENCH | UNKNOWN | 23.0 | 7 | 397 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.00020438175124581903 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 223 | PASS | UNKNOWN | 23.0 | 7 | 397 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 224 | PASS | UNKNOWN | 23.0 | 7 | 397 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 225 | PASS | UNKNOWN | 23.0 | 7 | 397 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 226 | PASS | UNKNOWN | 23.0 | 7 | 397 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 227 | PASS | UNKNOWN | 23.0 | 7 | 397 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-2 | 228 | PASS | UNKNOWN | 23.0 | 7 | 397 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | -2.8499999046325684 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 229 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 407 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.015707863494753838 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 230 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 407 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.005647093057632446 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 231 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 407 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0012821764685213566 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 232 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 407 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.006789653096348047 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 233 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 407 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.016416171565651894 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 234 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 407 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.019226234406232834 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-3 | 235 | PASS | UNKNOWN | 3.0 | 7 | 407 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0 | 2.956237554550171 | 0.0 | +— / -— |
| Jogador 7 | 7-4 | 236 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 418 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.002268319483846426 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-4 | 237 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 418 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | -0.014856481924653053 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-4 | 238 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 418 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.026799898594617844 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-4 | 239 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 418 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | True | 0.0022902449127286673 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-4 | 240 | EQUIP_FROM_INVENTORY | UNKNOWN | 3.0 | 7 | 418 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, EQUIP_FROM_INVENTORY | True | — | 0.0019082200014963746 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-4 | 241 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 418 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.027069086208939552 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-4 | 242 | PASS | UNKNOWN | 3.0 | 7 | 418 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-5 | 243 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 428 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00022053955763112754 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-5 | 244 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 428 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.030877411365509033 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-5 | 245 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 428 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.001709173433482647 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-5 | 246 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 428 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.026610611006617546 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-5 | 247 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 428 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.020190482959151268 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-5 | 248 | MOVE_BENCH | UNKNOWN | 3.0 | 7 | 428 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0017205041367560625 | 0.0 | 0.0 | +— / -— |
| Jogador 7 | 7-5 | 249 | PASS | UNKNOWN | 3.0 | 7 | 428 | 5 | 14.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 3.0140275955200195 | 1.0 | +— / -— |
| Jogador 8 | 1-1 | 1 | MOVE_BENCH | UNKNOWN | 100.0 | 2 | 0 | 0 | 0.0 | —/— | MOVE_BENCH, SELL, PASS | True | True | 0.027135441079735756 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-1 | 2 | PASS | UNKNOWN | 100.0 | 2 | 0 | 0 | 2.0 | —/— | MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 3 | BUY | UNKNOWN | 100.0 | 3 | 2 | 0 | 2.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +64afe66e-d5a9-466c-a4ff-9d32c9f153ce / -— |
| Jogador 8 | 1-2 | 4 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.03720103204250336 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 5 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 1 | 0 | 2.0 | —/— | BUY, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.026376528665423393 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-2 | 6 | BUY | UNKNOWN | 100.0 | 3 | 1 | 0 | 4.0 | —/— | BUY, MOVE_BOARD, PASS | True | True | 0.0058278292417526245 | 0.0 | 0.0 | +88a02960-5ebe-4b20-b667-1a8ce2728578 / -— |
| Jogador 8 | 1-2 | 7 | PASS | UNKNOWN | 100.0 | 3 | 0 | 0 | 4.0 | —/— | MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 8 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.0004065586836077273 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 9 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.021423637866973877 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 10 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 11 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 2 | 0 | 4.0 | —/— | BUY, REROLL, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.007706776261329651 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-3 | 12 | PASS | UNKNOWN | 100.0 | 3 | 2 | 0 | 6.0 | —/— | BUY, REROLL, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 13 | BUY | UNKNOWN | 100.0 | 3 | 5 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002291889861226082 | 0.0 | 0.0 | +230d2dc1-4fa9-45ab-91f3-4db50a151f6e / -— |
| Jogador 8 | 1-4 | 14 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 15 | MOVE_BENCH | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006151928100734949 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 16 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 1-4 | 17 | PASS | UNKNOWN | 100.0 | 3 | 4 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 18 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00015868042828515172 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 19 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 20 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006158680655062199 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-1 | 21 | MOVE_BENCH | UNKNOWN | 100.0 | 4 | 8 | 0 | 6.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.001711573451757431 | -2.579948902130127 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 22 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0051569403149187565 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 23 | CRAFT_AND_EQUIP | UNKNOWN | 94.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.009345436468720436 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 24 | BUY | UNKNOWN | 94.0 | 4 | 13 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.00799340195953846 | 0.0 | 0.0 | +3c6ac558-6b59-4a97-814e-bff0ff895232 / -— |
| Jogador 8 | 2-2 | 25 | MOVE_BENCH | UNKNOWN | 94.0 | 4 | 12 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.000174158820300363 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-2 | 26 | PASS | UNKNOWN | 94.0 | 4 | 12 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.5299489498138428 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 27 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000174158820300363 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 28 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 29 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.000174158820300363 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 30 | MOVE_BENCH | UNKNOWN | 88.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000174158820300363 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-3 | 31 | PASS | UNKNOWN | 88.0 | 4 | 19 | 1 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.5299489498138428 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 32 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00033283833181485534 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 33 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00584131944924593 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 34 | PASS | UNKNOWN | 82.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 35 | PASS | UNKNOWN | 82.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-4 | 36 | PASS | UNKNOWN | 82.0 | 4 | 26 | 2 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 37 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000174158820300363 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 38 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00033283833181485534 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 39 | MOVE_BENCH | UNKNOWN | 82.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.00584131944924593 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 40 | PASS | UNKNOWN | 82.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-5 | 41 | PASS | UNKNOWN | 82.0 | 4 | 34 | 3 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 2.5121171474456787 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 42 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 43 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.000174158820300363 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 43 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 43 | 4 | 8.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.004014240577816963 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 44 | BUY | UNKNOWN | 82.0 | 5 | 43 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.008455133996903896 | 0.0 | 0.0 | +c737e99a-613e-4f1a-a50e-7a865169f90c / -— |
| Jogador 8 | 2-6 | 45 | MOVE_BENCH | UNKNOWN | 82.0 | 5 | 42 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.017398346215486526 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-6 | 46 | PASS | UNKNOWN | 82.0 | 5 | 42 | 4 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | -2.3715126514434814 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 47 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.006158680655062199 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 48 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | -0.017244426533579826 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 49 | PASS | UNKNOWN | 77.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 50 | PASS | UNKNOWN | 77.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 2-7 | 51 | PASS | UNKNOWN | 77.0 | 5 | 51 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 52 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 61 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.009005861356854439 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 53 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 61 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006165432743728161 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 54 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 61 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00037914174026809633 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 55 | MOVE_BENCH | UNKNOWN | 77.0 | 5 | 61 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002137103001587093 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-1 | 56 | PASS | UNKNOWN | 77.0 | 5 | 61 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.4879250526428223 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 57 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 72 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.009005861356854439 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 58 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 72 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.020373044535517693 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 59 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 72 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.00025895319413393736 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-2 | 60 | PASS | UNKNOWN | 69.0 | 5 | 72 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 2.9115941524505615 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 61 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 83 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.018122714012861252 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 62 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 83 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.011585270054638386 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 63 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 83 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0058345673605799675 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 64 | MOVE_BENCH | UNKNOWN | 69.0 | 5 | 83 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0002161930315196514 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-3 | 65 | PASS | UNKNOWN | 69.0 | 5 | 83 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8751003742218018 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 66 | MOVE_BENCH | UNKNOWN | 58.0 | 5 | 93 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.000381624442525208 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 67 | MOVE_BENCH | UNKNOWN | 58.0 | 5 | 93 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0058345673605799675 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 68 | PASS | UNKNOWN | 58.0 | 5 | 93 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-4 | 69 | PASS | UNKNOWN | 58.0 | 5 | 93 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 70 | MOVE_BENCH | UNKNOWN | 58.0 | 5 | 103 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0002161930315196514 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 71 | MOVE_BENCH | UNKNOWN | 58.0 | 5 | 103 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0020000000949949026 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 72 | MOVE_BENCH | UNKNOWN | 58.0 | 5 | 103 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002161930315196514 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 73 | MOVE_BENCH | UNKNOWN | 58.0 | 5 | 103 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006165432743728161 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-5 | 74 | PASS | UNKNOWN | 58.0 | 5 | 103 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.782783031463623 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 75 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 114 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.000381624442525208 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 76 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 114 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0002161930315196514 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 77 | MOVE_BENCH | UNKNOWN | 48.0 | 5 | 114 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.006165432743728161 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 78 | PASS | UNKNOWN | 48.0 | 5 | 114 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-6 | 79 | PASS | UNKNOWN | 48.0 | 5 | 114 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8751003742218018 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 80 | MOVE_BENCH | UNKNOWN | 37.0 | 5 | 125 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.011585270054638386 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 81 | MOVE_BENCH | UNKNOWN | 37.0 | 5 | 125 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.018122714012861252 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 82 | MOVE_BENCH | UNKNOWN | 37.0 | 5 | 125 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.00025895319413393736 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 83 | MOVE_BENCH | UNKNOWN | 37.0 | 5 | 125 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0163730438798666 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 3-7 | 84 | PASS | UNKNOWN | 37.0 | 5 | 125 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 85 | MOVE_BENCH | UNKNOWN | 37.0 | 5 | 136 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.009371333755552769 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 86 | MOVE_BENCH | UNKNOWN | 37.0 | 5 | 136 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.000222433140152134 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 87 | MOVE_BENCH | UNKNOWN | 37.0 | 5 | 136 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.0003946167416870594 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 88 | CRAFT_AND_EQUIP | UNKNOWN | 37.0 | 5 | 136 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | — | -0.00929984450340271 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-1 | 89 | PASS | UNKNOWN | 37.0 | 5 | 136 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.7327828407287598 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 90 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 147 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.003827814944088459 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 91 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 147 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | -0.009371333755552769 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 92 | PASS | UNKNOWN | 27.0 | 6 | 147 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 93 | MOVE_BENCH | UNKNOWN | 27.0 | 6 | 147 | 5 | 10.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BENCH, MOVE_BOARD, SELL, PASS, CRAFT_AND_EQUIP | True | True | 0.002614568918943405 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-2 | 94 | PASS | UNKNOWN | 27.0 | 6 | 147 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | True | 0.0 | -2.8251004219055176 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 95 | CRAFT_AND_EQUIP | UNKNOWN | 16.0 | 6 | 159 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0030384818091988564 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 96 | CRAFT_AND_EQUIP | UNKNOWN | 16.0 | 6 | 159 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS, CRAFT_AND_EQUIP | True | — | 0.0030384818091988564 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 97 | BUY_XP | UNKNOWN | 16.0 | 6 | 159 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002525715623050928 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 98 | BUY_XP | UNKNOWN | 16.0 | 6 | 155 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002525715623050928 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-3 | 99 | PASS | UNKNOWN | 16.0 | 6 | 151 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | -2.7751004695892334 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 100 | BUY_XP | UNKNOWN | 5.0 | 6 | 164 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 101 | BUY_XP | UNKNOWN | 5.0 | 6 | 160 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 102 | BUY_XP | UNKNOWN | 5.0 | 6 | 156 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 103 | BUY_XP | UNKNOWN | 5.0 | 6 | 152 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-4 | 104 | PASS | UNKNOWN | 5.0 | 6 | 148 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 105 | BUY_XP | UNKNOWN | 5.0 | 6 | 161 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002525715623050928 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 106 | BUY_XP | UNKNOWN | 5.0 | 6 | 157 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.002081132959574461 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 107 | BUY_XP | UNKNOWN | 5.0 | 7 | 153 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | 0.0 | 0.0 | +— / -— |
| Jogador 8 | 4-5 | 108 | PASS | UNKNOWN | 5.0 | 7 | 149 | 5 | 12.0 | —/— | BUY, REROLL, BUY_XP, MOVE_BOARD, PASS | True | True | 0.0 | -2.725100517272949 | -1.0 | +— / -0832c739-e0cc-4b9d-9f18-a4dbfa570a02,230d2dc1-4fa9-45ab-91f3-4db50a151f6e,3c6ac558-6b59-4a97-814e-bff0ff895232,64afe66e-d5a9-466c-a4ff-9d32c9f153ce,88a02960-5ebe-4b20-b667-1a8ce2728578,c737e99a-613e-4f1a-a50e-7a865169f90c |

Os dados estruturados de origem preservam máscaras, diagnósticos da política, estados antes/depois, componentes de recompensa e mudanças por UUID. Campo ausente não significa zero.

## Auditoria econômica por ação

| Jogador | Ações | Ouro gasto | Ouro recuperado | Juros potenciais perdidos | XP sem level-up | Level-up sem unidade implantada | Rerolls sem ganho imediato | Reroll → PASS | Ouro final | Força final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 123 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 277 | 22.0 |
- Jogador 1 — gasto por ação: BUY: 13g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g
- Jogador 1 — gasto por estágio: stage 1: 3g, stage 2: 3g, stage 3: 0g, stage 4: 7g, stage 5: 0g
| Jogador 2 | 89 | 9 | 0 | 1 | 0 | 0 | 0 | 0 | 193 | 14.0 |
- Jogador 2 — gasto por ação: BUY: 9g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g
- Jogador 2 — gasto por estágio: stage 1: 4g, stage 2: 4g, stage 3: 0g, stage 4: 1g
| Jogador 3 | 98 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 220 | 14.0 |
- Jogador 3 — gasto por ação: BUY: 7g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, PASS: 0g
- Jogador 3 — gasto por estágio: stage 1: 3g, stage 2: 3g, stage 3: 0g, stage 4: 1g, stage 5: 0g
| Jogador 4 | 145 | 8 | 1 | 0 | 0 | 0 | 0 | 0 | 315 | 14.0 |
- Jogador 4 — gasto por ação: BUY: 8g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g, SELL: 0g
- Jogador 4 — gasto por estágio: stage 1: 3g, stage 2: 3g, stage 3: 0g, stage 4: 2g, stage 5: 0g, stage 6: 0g
| Jogador 5 | 133 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 306 | 12.0 |
- Jogador 5 — gasto por ação: BUY: 6g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g
- Jogador 5 — gasto por estágio: stage 1: 3g, stage 2: 2g, stage 3: 0g, stage 4: 1g, stage 5: 0g, stage 6: 0g
| Jogador 6 | 205 | 17 | 0 | 1 | 1 | 1 | 0 | 0 | 408 | 18.0 |
- Jogador 6 — gasto por ação: BUY: 9g, BUY_XP: 8g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g
- Jogador 6 — gasto por estágio: stage 1: 3g, stage 2: 10g, stage 3: 3g, stage 4: 0g, stage 5: 0g, stage 6: 1g, stage 7: 0g
| Jogador 7 | 205 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 428 | 14.0 |
- Jogador 7 — gasto por ação: BUY: 7g, CRAFT_AND_EQUIP: 0g, EQUIP_FROM_INVENTORY: 0g, MOVE_BENCH: 0g, PASS: 0g
- Jogador 7 — gasto por estágio: stage 1: 3g, stage 2: 2g, stage 3: 0g, stage 4: 1g, stage 5: 0g, stage 6: 1g, stage 7: 0g
| Jogador 8 | 85 | 41 | 0 | 0 | 8 | 1 | 0 | 0 | 149 | 12.0 |
- Jogador 8 — gasto por ação: BUY: 5g, BUY_XP: 36g, CRAFT_AND_EQUIP: 0g, MOVE_BENCH: 0g, PASS: 0g
- Jogador 8 — gasto por estágio: stage 1: 3g, stage 2: 2g, stage 3: 0g, stage 4: 36g

Os motivos ficam em economic_diagnostics.reason_code. 'Sem ganho imediato' não significa automaticamente uma decisão ruim; o relatório não modifica a recompensa PPO.

### Janelas de XP e estabilização para revisão

| Jogador | Compras de XP | Janelas de revisão |
|---|---:|---:|
| Jogador 1 | 0 | 5 |
- Jogador 1 · 3-6 · step 77: PASS com 121g, HP 40, nível 5/8 (UNKNOWN).
- Jogador 1 · 3-6 · step 78: PASS com 121g, HP 40, nível 5/8 (UNKNOWN).
- Jogador 1 · 3-7 · step 83: PASS com 134g, HP 31, nível 5/8 (UNKNOWN).
- Jogador 1 · 5-3 · step 134: PASS com 241g, HP 9, nível 6/8 (UNKNOWN).
- Jogador 1 · 5-3 · step 135: PASS com 241g, HP 9, nível 6/8 (UNKNOWN).
| Jogador 2 | 0 | 0 |
| Jogador 3 | 0 | 2 |
- Jogador 3 · 4-3 · step 97: PASS com 160g, HP 36, nível 6/8 (UNKNOWN).
- Jogador 3 · 4-3 · step 98: PASS com 160g, HP 36, nível 6/8 (UNKNOWN).
| Jogador 4 | 0 | 1 |
- Jogador 4 · 6-3 · step 179: PASS com 315g, HP 12, nível 6/8 (UNKNOWN).
| Jogador 5 | 0 | 2 |
- Jogador 5 · 6-1 · step 164: PASS com 306g, HP 7, nível 6/8 (UNKNOWN).
- Jogador 5 · 6-1 · step 165: PASS com 306g, HP 7, nível 6/8 (UNKNOWN).
| Jogador 6 | 2 | 0 |
| Jogador 7 | 0 | 5 |
- Jogador 7 · 7-2 · step 223: PASS com 397g, HP 23, nível 7/8 (UNKNOWN).
- Jogador 7 · 7-2 · step 224: PASS com 397g, HP 23, nível 7/8 (UNKNOWN).
- Jogador 7 · 7-2 · step 225: PASS com 397g, HP 23, nível 7/8 (UNKNOWN).
- Jogador 7 · 7-2 · step 226: PASS com 397g, HP 23, nível 7/8 (UNKNOWN).
- Jogador 7 · 7-2 · step 227: PASS com 397g, HP 23, nível 7/8 (UNKNOWN).
| Jogador 8 | 9 | 1 |
- Jogador 8 · 4-2 · step 92: PASS com 147g, HP 27, nível 6/8 (UNKNOWN).

Janelas candidatas não são penalidades nem provam que XP era a melhor ação. Compare loja, pares, upgrades, HP, nível-alvo, reserva de juros e estratégia; SLOWROLL é excluído.

## Qualidade estrutural e posicionamento do tabuleiro

| Jogador | Ações com métrica | Ganhos | Pioras | Neutras | Δ score combinado | Estrutural médio | Δ estrutural médio | Posicional médio | Δ posicional médio | Δ score c/ combate + | Δ score c/ combate - |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 123 | 49 | 48 | 26 | 0.0007 | -0.0899 | -0.0006 | 0.2350 | 0.0014 | 0.0000 | 0.0000 |
- Jogador 1 — ganho médio por ação: BUY: Δ -0.0471 (8 ações), CRAFT_AND_EQUIP: Δ 0.1286 (7 ações), EQUIP_FROM_INVENTORY: Δ -0.0569 (2 ações), MOVE_BENCH: Δ -0.0034 (94 ações), PASS: Δ 0.0000 (12 ações)
| Jogador 2 | 89 | 31 | 35 | 23 | -0.0142 | -1.1445 | -0.0161 | 0.3023 | 0.0019 | 0.0000 | 0.0000 |
- Jogador 2 — ganho médio por ação: BUY: Δ 0.0749 (8 ações), CRAFT_AND_EQUIP: Δ 0.0000 (5 ações), MOVE_BENCH: Δ -0.0245 (76 ações)
| Jogador 3 | 98 | 38 | 31 | 29 | 0.0036 | 0.0395 | -0.0010 | 0.2821 | 0.0046 | 0.0000 | 0.0000 |
- Jogador 3 — ganho médio por ação: BUY: Δ -0.0100 (6 ações), CRAFT_AND_EQUIP: Δ 0.0152 (5 ações), MOVE_BENCH: Δ 0.0042 (80 ações), PASS: Δ 0.0000 (7 ações)
| Jogador 4 | 145 | 57 | 57 | 31 | -0.0005 | 0.1242 | -0.0022 | 0.3281 | 0.0018 | 0.0000 | 0.0000 |
- Jogador 4 — ganho médio por ação: BUY: Δ -0.0086 (7 ações), CRAFT_AND_EQUIP: Δ 0.0089 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ -0.0006 (120 ações), PASS: Δ 0.0000 (9 ações), SELL: Δ 0.0000 (1 ações)
| Jogador 5 | 133 | 57 | 50 | 26 | -0.0042 | -0.1513 | -0.0050 | 0.2363 | 0.0009 | 0.0000 | 0.0000 |
- Jogador 5 — ganho médio por ação: BUY: Δ -0.0097 (6 ações), CRAFT_AND_EQUIP: Δ -0.0074 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (1 ações), MOVE_BENCH: Δ -0.0041 (108 ações), PASS: Δ 0.0000 (11 ações)
| Jogador 6 | 205 | 88 | 92 | 25 | 0.0001 | -0.8183 | -0.0016 | 0.4472 | 0.0017 | 0.0000 | 0.0000 |
- Jogador 6 — ganho médio por ação: BUY: Δ -0.0084 (7 ações), BUY_XP: Δ 0.0095 (2 ações), CRAFT_AND_EQUIP: Δ 0.0000 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0060 (2 ações), MOVE_BENCH: Δ 0.0003 (182 ações), PASS: Δ 0.0000 (5 ações)
| Jogador 7 | 205 | 82 | 80 | 43 | 0.0000 | -0.1021 | -0.0012 | 0.2558 | 0.0013 | 0.0000 | 0.0000 |
- Jogador 7 — ganho médio por ação: BUY: Δ -0.0086 (7 ações), CRAFT_AND_EQUIP: Δ 0.0004 (7 ações), EQUIP_FROM_INVENTORY: Δ 0.0000 (2 ações), MOVE_BENCH: Δ 0.0004 (177 ações), PASS: Δ 0.0000 (12 ações)
| Jogador 8 | 85 | 28 | 28 | 29 | -0.0101 | -0.8657 | -0.0107 | 0.2223 | 0.0006 | 0.0000 | 0.0000 |
- Jogador 8 — ganho médio por ação: BUY: Δ -0.0120 (5 ações), BUY_XP: Δ -0.0013 (9 ações), CRAFT_AND_EQUIP: Δ 0.0000 (5 ações), MOVE_BENCH: Δ -0.0141 (56 ações), PASS: Δ 0.0000 (10 ações)
- Jogador 1 — rounds avaliados: 31; correlação estrutural/combate: 0.240; posicional/combate: -0.074.
- Jogador 1 — combate positive: score estrutural prévio 0.099
  score posicional prévio 0.241
- Jogador 1 — combate negative: score estrutural prévio -0.165
  score posicional prévio 0.255
- Jogador 2 — rounds avaliados: 24; correlação estrutural/combate: 0.319; posicional/combate: -0.264.
- Jogador 2 — combate positive: score estrutural prévio -1.114
  score posicional prévio 0.306
- Jogador 2 — combate negative: score estrutural prévio -1.252
  score posicional prévio 0.334
- Jogador 3 — rounds avaliados: 26; correlação estrutural/combate: 0.170; posicional/combate: -0.034.
- Jogador 3 — combate positive: score estrutural prévio 0.162
  score posicional prévio 0.256
- Jogador 3 — combate negative: score estrutural prévio -0.016
  score posicional prévio 0.273
- Jogador 4 — rounds avaliados: 35; correlação estrutural/combate: 0.143; posicional/combate: -0.317.
- Jogador 4 — combate positive: score estrutural prévio 0.150
  score posicional prévio 0.299
- Jogador 4 — combate negative: score estrutural prévio 0.094
  score posicional prévio 0.362
- Jogador 5 — rounds avaliados: 33; correlação estrutural/combate: 0.264; posicional/combate: 0.121.
- Jogador 5 — combate positive: score estrutural prévio -0.064
  score posicional prévio 0.241
- Jogador 5 — combate negative: score estrutural prévio -0.286
  score posicional prévio 0.207
- Jogador 6 — rounds avaliados: 44; correlação estrutural/combate: 0.220; posicional/combate: 0.202.
- Jogador 6 — combate positive: score estrutural prévio -0.751
  score posicional prévio 0.468
- Jogador 6 — combate negative: score estrutural prévio -0.979
  score posicional prévio 0.422
- Jogador 7 — rounds avaliados: 44; correlação estrutural/combate: -0.024; posicional/combate: 0.027.
- Jogador 7 — combate positive: score estrutural prévio -0.069
  score posicional prévio 0.270
- Jogador 7 — combate negative: score estrutural prévio -0.029
  score posicional prévio 0.268
- Jogador 8 — rounds avaliados: 23; correlação estrutural/combate: -0.156; posicional/combate: 0.052.
- Jogador 8 — combate positive: score estrutural prévio -0.907
  score posicional prévio 0.266
- Jogador 8 — combate negative: score estrutural prévio -0.766
  score posicional prévio 0.228

A pontuação é uma heurística para auditoria. A correlação usa o estado pré-combate e a recompensa real do round; amostras pequenas são descritivas e correlação não prova causalidade.

## Auditoria de itens e componentes

| Jogador | Snapshots | Com evidência | Itens equipados no tabuleiro | Itens no banco | Itens na bolsa | Componentes | Pico de itens equipados | Pico bolsa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 153 | OK (153) | 4 | 3 | 0 | 0 | 7 | 2 |
- Jogador 1 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_GuinsoosRageblade, TFT_Item_HextechGunblade, TFT_Item_IonicSpark, TFT_Item_LastWhisper, TFT_Item_RedBuff, TFT_Item_Redemption; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 1 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 2 | 112 | OK (112) | 5 | 0 | 0 | 1 | 5 | 0 |
- Jogador 2 — IDs equipados observados: TFT_Item_FrozenHeart, TFT_Item_LastWhisper, TFT_Item_Quicksilver, TFT_Item_RunaansHurricane, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 2 — bigornas: 0 escolhas; craft/equip: 5 (conversões observadas: 2); componentes persistentes entre rounds: TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
| Jogador 3 | 123 | OK (123) | 5 | 0 | 0 | 4 | 5 | 0 |
- Jogador 3 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_Redemption, TFT_Item_TitansResolve, TFT_Item_UnstableConcoction; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 3 — bigornas: 0 escolhas; craft/equip: 5 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 4 | 179 | OK (179) | 6 | 2 | 0 | 0 | 8 | 1 |
- Jogador 4 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_Bloodthirster, TFT_Item_Quicksilver, TFT_Item_Redemption, TFT_Item_RunaansHurricane, TFT_Item_SteraksGage, TFT_Item_ThiefsGloves; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 4 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 5 | 165 | OK (165) | 6 | 2 | 0 | 0 | 8 | 1 |
- Jogador 5 — IDs equipados observados: TFT_Item_GargoyleStoneplate, TFT_Item_JeweledGauntlet, TFT_Item_LastWhisper, TFT_Item_Leviathan, TFT_Item_MadredsBloodrazor, TFT_Item_RabadonsDeathcap, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 5 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves.
| Jogador 6 | 248 | OK (248) | 9 | 0 | 0 | 0 | 9 | 1 |
- Jogador 6 — IDs equipados observados: DA_18_EmblemRapidfire, DA_18_EmblemSpellweaver, TFT_Item_AdaptiveHelm, TFT_Item_Bloodthirster, TFT_Item_Crownguard, TFT_Item_HextechGunblade, TFT_Item_JeweledGauntlet, TFT_Item_Redemption, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 6 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 4); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 7 | 249 | OK (249) | 9 | 0 | 0 | 0 | 9 | 1 |
- Jogador 7 — IDs equipados observados: TFT_Item_ArchangelsStaff, TFT_Item_GuinsoosRageblade, TFT_Item_Quicksilver, TFT_Item_RedBuff, TFT_Item_RunaansHurricane, TFT_Item_StatikkShiv; eventos: COMPONENT_LOOT_GRANTED: 30.
- Jogador 7 — bigornas: 0 escolhas; craft/equip: 7 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_ChainVest, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.
| Jogador 8 | 107 | OK (107) | 5 | 0 | 0 | 1 | 5 | 0 |
- Jogador 8 — IDs equipados observados: TFT_Item_Bloodthirster, TFT_Item_JeweledGauntlet, TFT_Item_Redemption, TFT_Item_SteraksGage; eventos: COMPONENT_LOOT_GRANTED: 24.
- Jogador 8 — bigornas: 0 escolhas; craft/equip: 5 (conversões observadas: 3); componentes persistentes entre rounds: TFT_Item_BFSword, TFT_Item_GiantsBelt, TFT_Item_NeedlesslyLargeRod, TFT_Item_NegatronCloak, TFT_Item_RecurveBow, TFT_Item_SparringGloves, TFT_Item_TearOfTheGoddess.

Os totais finais vêm do último snapshot disponível; picos e IDs distintos são métricas de observação, não inventário atual.

## Evolução estratégica por jogador e estágio

| Jogador | Estágio | Ações | Força tabuleiro Δ | Potencial banco Δ | 2★+ no tabuleiro | Pares totais | Ocupação | Ouro início → fim | Gasto | Nível início → fim | Δ posicionamento médio | Recompensa combate média |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|
| Jogador 1 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.176 | 0.000 |
| Jogador 1 | 1-2 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.137 | 0.000 |
| Jogador 1 | 1-3 | 5 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 5 | 0 | 3 → 3 | -0.097 | 0.000 |
| Jogador 1 | 1-4 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 1 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | 0.008 | 0.000 |
| Jogador 1 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 11% → 14% | 8 → 13 | 0 | 4 → 4 | 0.021 | -0.645 |
| Jogador 1 | 2-2 | 5 | 2.000 | 2.000 | 0 → 0 | 1 → 1 | 14% → 14% | 13 → 18 | 2 | 4 → 4 | 0.215 | 0.502 |
| Jogador 1 | 2-3 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 18 → 26 | 0 | 4 → 4 | 0.000 | 0.502 |
| Jogador 1 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 26 → 34 | 0 | 4 → 4 | -0.076 | 0.000 |
| Jogador 1 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 34 → 42 | 0 | 4 → 5 | 0.081 | -0.506 |
| Jogador 1 | 2-6 | 5 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 14% → 18% | 42 → 52 | 0 | 5 → 5 | 0.041 | -0.486 |
| Jogador 1 | 2-7 | 5 | 0.000 | 2.000 | 0 → 0 | 1 → 2 | 18% → 18% | 52 → 62 | 1 | 5 → 5 | -0.163 | 0.000 |
| Jogador 1 | 3-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 62 → 73 | 0 | 5 → 5 | 0.122 | -0.557 |
| Jogador 1 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 73 → 84 | 0 | 5 → 5 | 0.045 | -0.671 |
| Jogador 1 | 3-3 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 84 → 96 | 0 | 5 → 5 | -0.162 | -0.575 |
| Jogador 1 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 96 → 108 | 0 | 5 → 5 | 0.000 | 0.000 |
| Jogador 1 | 3-5 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 108 → 121 | 0 | 5 → 5 | -0.012 | -0.555 |
| Jogador 1 | 3-6 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 121 → 134 | 0 | 5 → 5 | -0.084 | -0.537 |
| Jogador 1 | 3-7 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 134 → 147 | 0 | 5 → 5 | 0.062 | 0.000 |
| Jogador 1 | 4-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 147 → 160 | 0 | 5 → 6 | 0.193 | -0.573 |
| Jogador 1 | 4-2 | 5 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 18% → 21% | 160 → 171 | 0 | 6 → 6 | -0.097 | 0.600 |
| Jogador 1 | 4-3 | 5 | 0.000 | 0.000 | 0 → 1 | 2 → 1 | 21% → 18% | 171 → 180 | 1 | 6 → 6 | -0.007 | -0.527 |
| Jogador 1 | 4-4 | 5 | 4.000 | 0.000 | 1 → 1 | 1 → 2 | 18% → 21% | 180 → 188 | 2 | 6 → 6 | 0.084 | 0.000 |
| Jogador 1 | 4-5 | 4 | 6.000 | 2.000 | 1 → 1 | 2 → 2 | 21% → 21% | 188 → 195 | 4 | 6 → 6 | -0.017 | 0.778 |
| Jogador 1 | 4-6 | 5 | 0.000 | 0.000 | 1 → 1 | 2 → 2 | 21% → 21% | 195 → 207 | 0 | 6 → 6 | 0.079 | 0.622 |
| Jogador 1 | 4-7 | 6 | -6.000 | 6.000 | 1 → 1 | 2 → 2 | 21% → 21% | 207 → 218 | 0 | 6 → 6 | -0.020 | 0.000 |
| Jogador 1 | 5-1 | 5 | 4.000 | -4.000 | 1 → 1 | 2 → 2 | 21% → 21% | 218 → 230 | 0 | 6 → 6 | -0.105 | 0.592 |
| Jogador 1 | 5-2 | 6 | 0.000 | 0.000 | 1 → 1 | 2 → 2 | 21% → 21% | 230 → 241 | 0 | 6 → 6 | 0.069 | 0.000 |
| Jogador 1 | 5-3 | 6 | 0.000 | 0.000 | 1 → 1 | 2 → 2 | 21% → 21% | 241 → 253 | 0 | 6 → 6 | -0.050 | 0.509 |
| Jogador 1 | 5-4 | 6 | 0.000 | 0.000 | 1 → 1 | 2 → 2 | 21% → 21% | 253 → 264 | 0 | 6 → 6 | 0.091 | 0.000 |
| Jogador 1 | 5-5 | 6 | 0.000 | 0.000 | 1 → 1 | 2 → 2 | 21% → 21% | 264 → 277 | 0 | 6 → 6 | -0.097 | 0.526 |
| Jogador 1 | 5-6 | 6 | -22.000 | -4.000 | 1 → 0 | 2 → 0 | 21% → 0% | 277 → 277 | 0 | 6 → 6 | -0.039 | -0.458 |
- Jogador 1 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 4, IMMEDIATE_UPGRADE: 1, PAIR_POTENTIAL: 3; mudanças de composição: 0; posicionamento melhorou em 53 ações e piorou em 49.
- Jogador 1 — estado final: ouro 277, nível 6, vida 9.0, colocação 5.
| Jogador 2 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.528 | 0.000 |
| Jogador 2 | 1-2 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 1 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.005 | 0.000 |
| Jogador 2 | 1-3 | 5 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 7% → 11% | 2 → 5 | 0 | 3 → 3 | 0.038 | 0.000 |
| Jogador 2 | 1-4 | 5 | 2.000 | 0.000 | 0 → 1 | 1 → 0 | 11% → 11% | 5 → 7 | 2 | 3 → 4 | 0.050 | 0.000 |
| Jogador 2 | 2-1 | 4 | 4.000 | 0.000 | 1 → 1 | 0 → 0 | 11% → 14% | 7 → 11 | 2 | 4 → 4 | 0.004 | 0.620 |
| Jogador 2 | 2-2 | 5 | 0.000 | 2.000 | 1 → 1 | 0 → 1 | 14% → 14% | 11 → 16 | 1 | 4 → 4 | -0.006 | -0.474 |
| Jogador 2 | 2-3 | 5 | -2.000 | 2.000 | 1 → 0 | 1 → 1 | 14% → 14% | 16 → 23 | 0 | 4 → 4 | 0.015 | -0.474 |
| Jogador 2 | 2-4 | 5 | 2.000 | -2.000 | 0 → 1 | 1 → 1 | 14% → 14% | 23 → 31 | 0 | 4 → 4 | -0.015 | 0.000 |
| Jogador 2 | 2-5 | 5 | -2.000 | 2.000 | 1 → 0 | 1 → 1 | 14% → 14% | 31 → 40 | 0 | 4 → 5 | -0.004 | -0.484 |
| Jogador 2 | 2-6 | 5 | 2.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 18% | 40 → 48 | 1 | 5 → 5 | -0.051 | -0.464 |
| Jogador 2 | 2-7 | 5 | 0.000 | 0.000 | 0 → 1 | 1 → 1 | 18% → 18% | 48 → 58 | 0 | 5 → 5 | 0.028 | 0.000 |
| Jogador 2 | 3-1 | 5 | 2.000 | -2.000 | 1 → 1 | 1 → 1 | 18% → 18% | 58 → 70 | 0 | 5 → 5 | 0.034 | -0.575 |
| Jogador 2 | 3-2 | 4 | 0.000 | 0.000 | 1 → 1 | 1 → 1 | 18% → 18% | 70 → 83 | 0 | 5 → 5 | -0.023 | -0.683 |
| Jogador 2 | 3-3 | 5 | -2.000 | 2.000 | 1 → 1 | 1 → 1 | 18% → 18% | 83 → 96 | 0 | 5 → 5 | -0.035 | -0.575 |
| Jogador 2 | 3-4 | 4 | 2.000 | -2.000 | 1 → 1 | 1 → 1 | 18% → 18% | 96 → 109 | 0 | 5 → 5 | 0.044 | 0.000 |
| Jogador 2 | 3-5 | 5 | -2.000 | 2.000 | 1 → 0 | 1 → 1 | 18% → 18% | 109 → 120 | 0 | 5 → 5 | -0.012 | 0.592 |
| Jogador 2 | 3-6 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 120 → 130 | 0 | 5 → 5 | -0.032 | -0.557 |
| Jogador 2 | 3-7 | 5 | 2.000 | -2.000 | 0 → 1 | 1 → 1 | 18% → 18% | 130 → 140 | 0 | 5 → 5 | 0.050 | 0.000 |
| Jogador 2 | 4-1 | 5 | -2.000 | 2.000 | 1 → 1 | 1 → 1 | 18% → 18% | 140 → 151 | 0 | 5 → 6 | -0.030 | 0.543 |
| Jogador 2 | 4-2 | 5 | 4.000 | -2.000 | 1 → 1 | 1 → 2 | 18% → 21% | 151 → 160 | 1 | 6 → 6 | -0.067 | -0.555 |
| Jogador 2 | 4-3 | 5 | 0.000 | 0.000 | 1 → 1 | 2 → 2 | 21% → 21% | 160 → 171 | 0 | 6 → 6 | 0.000 | -0.555 |
| Jogador 2 | 4-4 | 5 | 0.000 | 0.000 | 1 → 1 | 2 → 2 | 21% → 21% | 171 → 182 | 0 | 6 → 6 | -0.036 | 0.000 |
| Jogador 2 | 4-5 | 4 | 0.000 | 0.000 | 1 → 1 | 2 → 2 | 21% → 21% | 182 → 193 | 0 | 6 → 6 | 0.038 | -0.737 |
| Jogador 2 | 4-6 | 5 | -16.000 | -2.000 | 1 → 0 | 2 → 0 | 21% → 0% | 193 → 193 | 0 | 6 → 6 | 0.238 | -0.590 |
- Jogador 2 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 4, IMMEDIATE_UPGRADE: 1, PAIR_POTENTIAL: 3; mudanças de composição: 0; posicionamento melhorou em 39 ações e piorou em 39.
- Jogador 2 — estado final: ouro 193, nível 6, vida 3.0, colocação 7.
| Jogador 3 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.180 | 0.000 |
| Jogador 3 | 1-2 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 1 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.031 | 0.000 |
| Jogador 3 | 1-3 | 5 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 7% → 11% | 2 → 5 | 0 | 3 → 3 | -0.025 | 0.000 |
| Jogador 3 | 1-4 | 5 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | -0.129 | 0.000 |
| Jogador 3 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 11% → 14% | 8 → 14 | 0 | 4 → 4 | 0.133 | 0.620 |
| Jogador 3 | 2-2 | 5 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 14% → 14% | 14 → 19 | 1 | 4 → 4 | -0.126 | -0.462 |
| Jogador 3 | 2-3 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 19 → 26 | 0 | 4 → 4 | 0.161 | -0.462 |
| Jogador 3 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 26 → 34 | 0 | 4 → 4 | -0.010 | 0.000 |
| Jogador 3 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 34 → 43 | 0 | 4 → 5 | -0.133 | -0.474 |
| Jogador 3 | 2-6 | 5 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 14% → 18% | 43 → 53 | 0 | 5 → 5 | 0.122 | 0.492 |
| Jogador 3 | 2-7 | 5 | 2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 53 → 61 | 2 | 5 → 5 | -0.183 | 0.000 |
| Jogador 3 | 3-1 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 61 → 73 | 0 | 5 → 5 | 0.193 | 0.553 |
| Jogador 3 | 3-2 | 4 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 73 → 85 | 0 | 5 → 5 | 0.044 | 0.715 |
| Jogador 3 | 3-3 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 85 → 95 | 0 | 5 → 5 | -0.003 | -0.547 |
| Jogador 3 | 3-4 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 18% | 95 → 105 | 0 | 5 → 5 | -0.172 | 0.000 |
| Jogador 3 | 3-5 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 105 → 116 | 0 | 5 → 5 | 0.122 | -0.557 |
| Jogador 3 | 3-6 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 116 → 127 | 0 | 5 → 5 | -0.099 | -0.565 |
| Jogador 3 | 3-7 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 127 → 138 | 0 | 5 → 5 | 0.121 | 0.000 |
| Jogador 3 | 4-1 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 138 → 149 | 0 | 5 → 6 | 0.005 | -0.507 |
| Jogador 3 | 4-2 | 5 | 2.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 21% | 149 → 160 | 1 | 6 → 6 | 0.019 | -0.535 |
| Jogador 3 | 4-3 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 160 → 173 | 0 | 6 → 6 | -0.112 | -0.545 |
| Jogador 3 | 4-4 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 173 → 186 | 0 | 6 → 6 | 0.075 | 0.000 |
| Jogador 3 | 4-5 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 186 → 199 | 0 | 6 → 6 | -0.075 | -0.646 |
| Jogador 3 | 4-6 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 21% → 21% | 199 → 210 | 0 | 6 → 6 | 0.028 | 0.552 |
| Jogador 3 | 4-7 | 6 | -2.000 | 2.000 | 0 → 0 | 1 → 1 | 21% → 21% | 210 → 220 | 0 | 6 → 6 | -0.018 | 0.000 |
| Jogador 3 | 5-1 | 5 | -12.000 | -4.000 | 0 → 0 | 1 → 0 | 21% → 0% | 220 → 220 | 0 | 6 → 6 | -0.052 | -0.580 |
- Jogador 3 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 5, PAIR_POTENTIAL: 1; mudanças de composição: 0; posicionamento melhorou em 41 ações e piorou em 33.
- Jogador 3 — estado final: ouro 220, nível 6, vida 15.0, colocação 6.
| Jogador 4 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.216 | 0.000 |
| Jogador 4 | 1-2 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.039 | 0.000 |
| Jogador 4 | 1-3 | 5 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 5 | 0 | 3 → 3 | -0.021 | 0.000 |
| Jogador 4 | 1-4 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 1 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | 0.006 | 0.000 |
| Jogador 4 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 11% → 14% | 8 → 14 | 0 | 4 → 4 | 0.002 | 0.684 |
| Jogador 4 | 2-2 | 5 | 0.000 | 2.000 | 0 → 0 | 1 → 1 | 14% → 14% | 14 → 21 | 1 | 4 → 4 | 0.000 | 0.512 |
| Jogador 4 | 2-3 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 21 → 30 | 0 | 4 → 4 | 0.000 | 0.537 |
| Jogador 4 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 30 → 39 | 1 | 4 → 4 | 0.000 | 0.000 |
| Jogador 4 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 39 → 47 | 0 | 4 → 5 | 0.009 | -0.452 |
| Jogador 4 | 2-6 | 5 | 2.000 | 0.000 | 0 → 0 | 1 → 2 | 14% → 18% | 47 → 56 | 1 | 5 → 5 | -0.006 | 0.517 |
| Jogador 4 | 2-7 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 56 → 66 | 0 | 5 → 5 | -0.056 | 0.000 |
| Jogador 4 | 3-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 66 → 76 | 0 | 5 → 5 | 0.028 | -0.517 |
| Jogador 4 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 76 → 87 | 0 | 5 → 5 | 0.000 | -0.634 |
| Jogador 4 | 3-3 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 87 → 98 | 0 | 5 → 5 | -0.056 | 0.610 |
| Jogador 4 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 98 → 108 | 0 | 5 → 5 | 0.078 | 0.000 |
| Jogador 4 | 3-5 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 108 → 120 | 0 | 5 → 5 | 0.000 | 0.590 |
| Jogador 4 | 3-6 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 120 → 132 | 0 | 5 → 5 | -0.034 | 0.610 |
| Jogador 4 | 3-7 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 132 → 143 | 0 | 5 → 5 | 0.028 | 0.000 |
| Jogador 4 | 4-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 143 → 153 | 0 | 5 → 6 | 0.022 | -0.527 |
| Jogador 4 | 4-2 | 5 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 18% → 21% | 153 → 164 | 0 | 6 → 6 | 0.006 | 0.570 |
| Jogador 4 | 4-3 | 5 | 0.000 | 4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 164 → 174 | 2 | 6 → 6 | -0.002 | 0.562 |
| Jogador 4 | 4-4 | 5 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 174 → 185 | 0 | 6 → 6 | 0.008 | 0.000 |
| Jogador 4 | 4-5 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 185 → 197 | 0 | 6 → 6 | -0.075 | 0.690 |
| Jogador 4 | 4-6 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 197 → 209 | 0 | 6 → 6 | 0.067 | 0.580 |
| Jogador 4 | 4-7 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 209 → 220 | 0 | 6 → 6 | -0.015 | 0.000 |
| Jogador 4 | 5-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 220 → 230 | 0 | 6 → 6 | 0.020 | -0.550 |
| Jogador 4 | 5-2 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 230 → 241 | 0 | 6 → 6 | -0.038 | 0.529 |
| Jogador 4 | 5-3 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 241 → 251 | 0 | 6 → 6 | 0.030 | -0.483 |
| Jogador 4 | 5-4 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 251 → 261 | 0 | 6 → 6 | -0.050 | 0.000 |
| Jogador 4 | 5-5 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 261 → 272 | 0 | 6 → 6 | 0.000 | -0.500 |
| Jogador 4 | 5-6 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 272 → 283 | 0 | 6 → 6 | 0.000 | 0.485 |
| Jogador 4 | 5-7 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 283 → 293 | 0 | 6 → 6 | -0.015 | 0.000 |
| Jogador 4 | 6-1 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 293 → 305 | 0 | 6 → 6 | 0.014 | 0.531 |
| Jogador 4 | 6-2 | 7 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 305 → 315 | 0 | 6 → 6 | 0.026 | -0.397 |
| Jogador 4 | 6-3 | 7 | -14.000 | -2.000 | 0 → 0 | 2 → 0 | 21% → 0% | 315 → 315 | 0 | 6 → 6 | -0.069 | -0.400 |
- Jogador 4 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 5, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 61 ações e piorou em 58.
- Jogador 4 — estado final: ouro 315, nível 6, vida 12.0, colocação 3.
| Jogador 5 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.179 | 0.000 |
| Jogador 5 | 1-2 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | 0.020 | 0.000 |
| Jogador 5 | 1-3 | 5 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 5 | 0 | 3 → 3 | -0.143 | 0.000 |
| Jogador 5 | 1-4 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | -0.118 | 0.000 |
| Jogador 5 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 13 | 0 | 4 → 4 | 0.030 | -0.590 |
| Jogador 5 | 2-2 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 14% → 14% | 13 → 19 | 1 | 4 → 4 | 0.205 | 0.537 |
| Jogador 5 | 2-3 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 19 → 28 | 0 | 4 → 4 | -0.112 | 0.486 |
| Jogador 5 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 28 → 36 | 0 | 4 → 4 | 0.105 | 0.000 |
| Jogador 5 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 0 → 0 | 14% → 14% | 36 → 46 | 0 | 4 → 5 | -0.079 | 0.512 |
| Jogador 5 | 2-6 | 5 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 14% → 18% | 46 → 57 | 0 | 5 → 5 | -0.099 | 0.512 |
| Jogador 5 | 2-7 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 1 | 18% → 18% | 57 → 67 | 1 | 5 → 5 | 0.000 | 0.000 |
| Jogador 5 | 3-1 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 67 → 80 | 0 | 5 → 5 | 0.216 | 0.533 |
| Jogador 5 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 80 → 94 | 0 | 5 → 5 | -0.078 | 0.679 |
| Jogador 5 | 3-3 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 94 → 108 | 0 | 5 → 5 | 0.075 | 0.582 |
| Jogador 5 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 108 → 121 | 0 | 5 → 5 | 0.003 | 0.000 |
| Jogador 5 | 3-5 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 121 → 131 | 0 | 5 → 5 | -0.135 | -0.547 |
| Jogador 5 | 3-6 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 131 → 142 | 0 | 5 → 5 | 0.135 | 0.573 |
| Jogador 5 | 3-7 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 142 → 152 | 0 | 5 → 5 | -0.178 | 0.000 |
| Jogador 5 | 4-1 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 18% → 18% | 152 → 164 | 0 | 5 → 6 | 0.165 | 0.582 |
| Jogador 5 | 4-2 | 5 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 18% → 21% | 164 → 176 | 0 | 6 → 6 | -0.042 | 0.590 |
| Jogador 5 | 4-3 | 5 | 0.000 | 2.000 | 0 → 0 | 1 → 2 | 21% → 21% | 176 → 187 | 1 | 6 → 6 | 0.053 | 0.580 |
| Jogador 5 | 4-4 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 187 → 198 | 0 | 6 → 6 | -0.079 | 0.000 |
| Jogador 5 | 4-5 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 198 → 208 | 0 | 6 → 6 | 0.075 | -0.706 |
| Jogador 5 | 4-6 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 208 → 219 | 0 | 6 → 6 | 0.044 | -0.517 |
| Jogador 5 | 4-7 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 219 → 230 | 0 | 6 → 6 | -0.028 | 0.000 |
| Jogador 5 | 5-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 230 → 241 | 0 | 6 → 6 | -0.075 | 0.611 |
| Jogador 5 | 5-2 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 241 → 251 | 0 | 6 → 6 | -0.075 | -0.500 |
| Jogador 5 | 5-3 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 251 → 262 | 0 | 6 → 6 | 0.000 | -0.472 |
| Jogador 5 | 5-4 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 262 → 273 | 0 | 6 → 6 | 0.132 | 0.000 |
| Jogador 5 | 5-5 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 273 → 284 | 0 | 6 → 6 | -0.045 | -0.472 |
| Jogador 5 | 5-6 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 284 → 295 | 0 | 6 → 6 | -0.003 | -0.489 |
| Jogador 5 | 5-7 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 295 → 306 | 0 | 6 → 6 | 0.038 | 0.000 |
| Jogador 5 | 6-1 | 6 | -12.000 | -2.000 | 0 → 0 | 2 → 0 | 21% → 0% | 306 → 306 | 0 | 6 → 6 | -0.062 | -0.492 |
- Jogador 5 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 4, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 62 ações e piorou em 50.
- Jogador 5 — estado final: ouro 306, nível 6, vida 7.0, colocação 4.
| Jogador 6 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | -0.384 | 0.000 |
| Jogador 6 | 1-2 | 5 | 4.000 | 0.000 | 0 → 0 | 0 → 0 | 4% → 11% | 2 → 2 | 2 | 3 → 3 | -0.041 | 0.000 |
| Jogador 6 | 1-3 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 1 | 11% → 11% | 2 → 4 | 1 | 3 → 3 | 0.000 | 0.000 |
| Jogador 6 | 1-4 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 11% → 11% | 4 → 8 | 0 | 3 → 4 | 0.044 | 0.000 |
| Jogador 6 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 11% → 14% | 8 → 13 | 0 | 4 → 4 | -0.010 | -0.590 |
| Jogador 6 | 2-2 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 13 → 11 | 8 | 4 → 5 | 0.004 | -0.484 |
| Jogador 6 | 2-3 | 5 | 2.000 | 0.000 | 0 → 0 | 1 → 2 | 14% → 18% | 11 → 17 | 1 | 5 → 5 | -0.060 | 0.571 |
| Jogador 6 | 2-4 | 5 | 0.000 | 2.000 | 0 → 0 | 2 → 2 | 18% → 18% | 17 → 22 | 1 | 5 → 5 | 0.000 | 0.000 |
| Jogador 6 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 22 → 31 | 0 | 5 → 5 | 0.173 | 0.537 |
| Jogador 6 | 2-6 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 31 → 41 | 0 | 5 → 5 | -0.173 | 0.502 |
| Jogador 6 | 2-7 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 41 → 51 | 0 | 5 → 5 | 0.066 | 0.000 |
| Jogador 6 | 3-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 51 → 63 | 0 | 5 → 5 | 0.044 | 0.610 |
| Jogador 6 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 63 → 73 | 0 | 5 → 5 | -0.059 | -0.696 |
| Jogador 6 | 3-3 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 73 → 84 | 0 | 5 → 5 | 0.172 | 0.610 |
| Jogador 6 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 84 → 94 | 0 | 5 → 6 | -0.068 | 0.000 |
| Jogador 6 | 3-5 | 5 | 6.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 21% | 94 → 103 | 3 | 6 → 6 | 0.029 | 0.582 |
| Jogador 6 | 3-6 | 5 | -4.000 | 4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 103 → 115 | 0 | 6 → 6 | -0.076 | 0.600 |
| Jogador 6 | 3-7 | 5 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 115 → 126 | 0 | 6 → 6 | 0.086 | 0.000 |
| Jogador 6 | 4-1 | 5 | -4.000 | 4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 126 → 138 | 0 | 6 → 6 | -0.192 | 0.607 |
| Jogador 6 | 4-2 | 5 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 138 → 148 | 0 | 6 → 6 | 0.007 | -0.507 |
| Jogador 6 | 4-3 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 148 → 159 | 0 | 6 → 6 | 0.171 | 0.590 |
| Jogador 6 | 4-4 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 159 → 169 | 0 | 6 → 6 | -0.171 | 0.000 |
| Jogador 6 | 4-5 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 169 → 181 | 0 | 6 → 6 | 0.338 | 0.725 |
| Jogador 6 | 4-6 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 181 → 192 | 0 | 6 → 6 | -0.085 | 0.000 |
| Jogador 6 | 4-7 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 192 → 203 | 0 | 6 → 6 | -0.046 | 0.000 |
| Jogador 6 | 5-1 | 5 | -4.000 | 4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 203 → 215 | 0 | 6 → 6 | -0.151 | 0.582 |
| Jogador 6 | 5-2 | 6 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 215 → 227 | 0 | 6 → 6 | 0.167 | 0.472 |
| Jogador 6 | 5-3 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 227 → 240 | 0 | 6 → 6 | -0.075 | 0.498 |
| Jogador 6 | 5-4 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 240 → 252 | 0 | 6 → 6 | 0.089 | 0.000 |
| Jogador 6 | 5-5 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 252 → 266 | 0 | 6 → 6 | -0.016 | 0.498 |
| Jogador 6 | 5-6 | 6 | -4.000 | 4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 266 → 279 | 0 | 6 → 6 | -0.063 | 0.000 |
| Jogador 6 | 5-7 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 279 → 292 | 0 | 6 → 6 | -0.074 | 0.000 |
| Jogador 6 | 6-1 | 6 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 21% → 21% | 292 → 302 | 0 | 6 → 7 | 0.001 | -0.500 |
| Jogador 6 | 6-2 | 7 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 21% → 25% | 302 → 312 | 0 | 7 → 7 | 0.075 | 0.000 |
| Jogador 6 | 6-3 | 7 | 0.000 | 2.000 | 0 → 0 | 2 → 2 | 25% → 25% | 312 → 322 | 1 | 7 → 7 | -0.002 | 0.425 |
| Jogador 6 | 6-4 | 8 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 322 → 332 | 0 | 7 → 7 | 0.009 | 0.000 |
| Jogador 6 | 6-5 | 8 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 332 → 344 | 0 | 7 → 7 | 0.026 | 0.361 |
| Jogador 6 | 6-6 | 8 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 344 → 356 | 0 | 7 → 7 | 0.034 | 0.369 |
| Jogador 6 | 6-7 | 8 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 356 → 367 | 0 | 7 → 7 | -0.063 | 0.000 |
| Jogador 6 | 7-1 | 8 | -4.000 | 4.000 | 0 → 0 | 2 → 2 | 25% → 25% | 367 → 377 | 0 | 7 → 7 | -0.013 | -0.375 |
| Jogador 6 | 7-2 | 8 | 4.000 | -4.000 | 0 → 0 | 2 → 2 | 25% → 25% | 377 → 388 | 0 | 7 → 7 | 0.076 | 0.383 |
| Jogador 6 | 7-3 | 7 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 388 → 398 | 0 | 7 → 7 | -0.047 | -0.393 |
| Jogador 6 | 7-4 | 7 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 398 → 408 | 0 | 7 → 7 | 0.042 | 0.000 |
| Jogador 6 | 7-5 | 7 | -18.000 | -2.000 | 0 → 0 | 2 → 0 | 25% → 0% | 408 → 408 | 0 | 7 → 7 | -0.029 | -0.400 |
- Jogador 6 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 5, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 91 ações e piorou em 95.
- Jogador 6 — estado final: ouro 408, nível 7, vida 14.0, colocação 2.
| Jogador 7 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.216 | 0.000 |
| Jogador 7 | 1-2 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.130 | 0.000 |
| Jogador 7 | 1-3 | 5 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 5 | 0 | 3 → 3 | 0.124 | 0.000 |
| Jogador 7 | 1-4 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 1 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | -0.124 | 0.000 |
| Jogador 7 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 1 → 1 | 11% → 14% | 8 → 14 | 0 | 4 → 4 | 0.137 | 0.684 |
| Jogador 7 | 2-2 | 5 | 0.000 | 2.000 | 0 → 0 | 1 → 2 | 14% → 14% | 14 → 21 | 1 | 4 → 4 | 0.010 | 0.486 |
| Jogador 7 | 2-3 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 14% → 14% | 21 → 28 | 0 | 4 → 4 | 0.000 | -0.537 |
| Jogador 7 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 14% → 14% | 28 → 35 | 0 | 4 → 4 | -0.010 | 0.000 |
| Jogador 7 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 14% → 14% | 35 → 44 | 0 | 4 → 5 | -0.118 | 0.476 |
| Jogador 7 | 2-6 | 5 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 14% → 18% | 44 → 53 | 0 | 5 → 5 | 0.128 | -0.484 |
| Jogador 7 | 2-7 | 5 | 0.000 | 2.000 | 0 → 0 | 2 → 2 | 18% → 18% | 53 → 62 | 1 | 5 → 5 | 0.018 | 0.000 |
| Jogador 7 | 3-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 62 → 73 | 0 | 5 → 5 | -0.008 | 0.592 |
| Jogador 7 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 73 → 85 | 0 | 5 → 5 | 0.000 | 0.740 |
| Jogador 7 | 3-3 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 85 → 97 | 0 | 5 → 5 | -0.124 | 0.610 |
| Jogador 7 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 97 → 108 | 0 | 5 → 5 | 0.153 | 0.000 |
| Jogador 7 | 3-5 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 108 → 120 | 0 | 5 → 5 | -0.131 | 0.592 |
| Jogador 7 | 3-6 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 120 → 133 | 0 | 5 → 5 | 0.122 | 0.592 |
| Jogador 7 | 3-7 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 133 → 145 | 0 | 5 → 5 | -0.138 | 0.000 |
| Jogador 7 | 4-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 145 → 159 | 0 | 5 → 6 | 0.148 | 0.562 |
| Jogador 7 | 4-2 | 5 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 18% → 21% | 159 → 173 | 0 | 6 → 6 | -0.118 | 0.543 |
| Jogador 7 | 4-3 | 5 | 0.000 | 2.000 | 0 → 0 | 2 → 2 | 21% → 21% | 173 → 186 | 1 | 6 → 6 | 0.120 | 0.590 |
| Jogador 7 | 4-4 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 186 → 199 | 0 | 6 → 6 | -0.117 | 0.000 |
| Jogador 7 | 4-5 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 199 → 213 | 0 | 6 → 6 | 0.150 | 0.750 |
| Jogador 7 | 4-6 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 213 → 223 | 0 | 6 → 6 | -0.000 | -0.545 |
| Jogador 7 | 4-7 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 223 → 233 | 0 | 6 → 6 | 0.032 | 0.000 |
| Jogador 7 | 5-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 233 → 244 | 0 | 6 → 6 | -0.104 | -0.560 |
| Jogador 7 | 5-2 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 244 → 255 | 0 | 6 → 6 | 0.067 | -0.444 |
| Jogador 7 | 5-3 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 255 → 266 | 0 | 6 → 6 | -0.027 | 0.000 |
| Jogador 7 | 5-4 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 266 → 277 | 0 | 6 → 6 | -0.058 | 0.000 |
| Jogador 7 | 5-5 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 277 → 288 | 0 | 6 → 6 | 0.050 | 0.000 |
| Jogador 7 | 5-6 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 288 → 299 | 0 | 6 → 6 | 0.006 | 0.514 |
| Jogador 7 | 5-7 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 299 → 309 | 0 | 6 → 6 | 0.027 | 0.000 |
| Jogador 7 | 6-1 | 6 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 309 → 321 | 0 | 6 → 6 | -0.086 | 0.520 |
| Jogador 7 | 6-2 | 7 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 321 → 333 | 0 | 6 → 6 | 0.047 | 0.419 |
| Jogador 7 | 6-3 | 7 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 333 → 344 | 0 | 6 → 6 | -0.044 | 0.000 |
| Jogador 7 | 6-4 | 8 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 344 → 355 | 0 | 6 → 6 | 0.060 | 0.000 |
| Jogador 7 | 6-5 | 8 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 355 → 365 | 0 | 6 → 7 | -0.011 | -0.342 |
| Jogador 7 | 6-6 | 8 | 2.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 25% | 365 → 375 | 1 | 7 → 7 | -0.074 | -0.350 |
| Jogador 7 | 6-7 | 8 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 375 → 386 | 0 | 7 → 7 | 0.007 | 0.000 |
| Jogador 7 | 7-1 | 8 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 386 → 397 | 0 | 7 → 7 | 0.052 | 0.403 |
| Jogador 7 | 7-2 | 8 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 397 → 407 | 0 | 7 → 7 | -0.055 | -0.356 |
| Jogador 7 | 7-3 | 7 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 407 → 418 | 0 | 7 → 7 | 0.041 | 0.422 |
| Jogador 7 | 7-4 | 7 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 418 → 428 | 0 | 7 → 7 | -0.043 | 0.000 |
| Jogador 7 | 7-5 | 7 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 25% → 25% | 428 → 429 | 0 | 7 → 7 | 0.053 | 0.431 |
- Jogador 7 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 5, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 86 ações e piorou em 80.
- Jogador 7 — estado final: ouro 429, nível 7, vida 3.0, colocação 1.
| Jogador 8 | 1-1 | 2 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 0% → 4% | 0 → 2 | 0 | 2 → 3 | 0.180 | 0.000 |
| Jogador 8 | 1-2 | 5 | 2.000 | 2.000 | 0 → 0 | 0 → 0 | 4% → 7% | 2 → 2 | 2 | 3 → 3 | -0.136 | 0.000 |
| Jogador 8 | 1-3 | 5 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 7% → 11% | 2 → 5 | 0 | 3 → 3 | -0.091 | 0.000 |
| Jogador 8 | 1-4 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 0 | 11% → 11% | 5 → 8 | 1 | 3 → 4 | 0.054 | 0.000 |
| Jogador 8 | 2-1 | 4 | 2.000 | -2.000 | 0 → 0 | 0 → 0 | 11% → 14% | 8 → 13 | 0 | 4 → 4 | -0.009 | -0.645 |
| Jogador 8 | 2-2 | 5 | 0.000 | 2.000 | 0 → 0 | 0 → 1 | 14% → 14% | 13 → 19 | 1 | 4 → 4 | -0.026 | -0.506 |
| Jogador 8 | 2-3 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 19 → 26 | 0 | 4 → 4 | 0.026 | -0.506 |
| Jogador 8 | 2-4 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 26 → 34 | 0 | 4 → 4 | -0.070 | 0.000 |
| Jogador 8 | 2-5 | 5 | 0.000 | 0.000 | 0 → 0 | 1 → 1 | 14% → 14% | 34 → 43 | 0 | 4 → 5 | 0.005 | 0.502 |
| Jogador 8 | 2-6 | 5 | 2.000 | 0.000 | 0 → 0 | 1 → 2 | 14% → 18% | 43 → 51 | 1 | 5 → 5 | 0.153 | -0.474 |
| Jogador 8 | 2-7 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 51 → 61 | 0 | 5 → 5 | -0.198 | 0.000 |
| Jogador 8 | 3-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 61 → 72 | 0 | 5 → 5 | 0.076 | -0.498 |
| Jogador 8 | 3-2 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 72 → 83 | 0 | 5 → 5 | 0.078 | 0.728 |
| Jogador 8 | 3-3 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 83 → 93 | 0 | 5 → 5 | -0.017 | -0.575 |
| Jogador 8 | 3-4 | 4 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 93 → 103 | 0 | 5 → 5 | -0.036 | 0.000 |
| Jogador 8 | 3-5 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 103 → 114 | 0 | 5 → 5 | 0.068 | -0.557 |
| Jogador 8 | 3-6 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 114 → 125 | 0 | 5 → 5 | 0.000 | -0.575 |
| Jogador 8 | 3-7 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 125 → 136 | 0 | 5 → 5 | -0.160 | 0.000 |
| Jogador 8 | 4-1 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 18% → 18% | 136 → 147 | 0 | 5 → 6 | 0.147 | -0.547 |
| Jogador 8 | 4-2 | 5 | 2.000 | -2.000 | 0 → 0 | 2 → 2 | 18% → 21% | 147 → 159 | 0 | 6 → 6 | -0.095 | -0.565 |
| Jogador 8 | 4-3 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 159 → 164 | 8 | 6 → 6 | 0.000 | -0.555 |
| Jogador 8 | 4-4 | 5 | 0.000 | 0.000 | 0 → 0 | 2 → 2 | 21% → 21% | 164 → 161 | 16 | 6 → 6 | 0.000 | 0.000 |
| Jogador 8 | 4-5 | 4 | -12.000 | 0.000 | 0 → 0 | 2 → 0 | 21% → 0% | 161 → 149 | 12 | 6 → 7 | 0.208 | -0.681 |
- Jogador 8 — valor marginal das compras: BENCH_POTENTIAL_ONLY: 3, PAIR_POTENTIAL: 2; mudanças de composição: 0; posicionamento melhorou em 32 ações e piorou em 29.
- Jogador 8 — estado final: ouro 149, nível 7, vida 5.0, colocação 8.

Força do banco e pares representam potencial futuro, não força atual de combate. Classificações marginais são diagnósticas e não alteram a recompensa PPO; valide-as contra resultados de combate.

## Auditoria de compras e vendas

| Jogador | Compras | Vendas | Impulsivas ≤1 ação | ≤2 ações | ≤4 ações | Par/upgrade | Experimentais | Mudança comp. | Banco cheio | Necessidade econômica | Revisão | Ouro perdido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jogador 1 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 2 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 3 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 4 | 7 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 5 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 6 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jogador 8 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Vendas de core/pares ignoradas antes da decisão da composição: **0**.
Round da decisão por jogador: Jogador 1: sem decisão observada, Jogador 2: sem decisão observada, Jogador 3: sem decisão observada, Jogador 4: sem decisão observada, Jogador 5: sem decisão observada, Jogador 6: sem decisão observada, Jogador 7: sem decisão observada, Jogador 8: sem decisão observada.
As classificações detalhadas e sequências correlacionadas permanecem nos dados estruturados de origem.
Compra/venda impulsiva exige baixo fit e baixo valor estratégico, sem par/upgrade, alternativa melhor ainda possuída, transição de composição, implantação, banco cheio ou venda que financie uma ação necessária.
Compras de alto fit sem justificativa observável ficam em UNJUSTIFIED_REVIEW, não são tratadas como impulsivas. Uma venda sem compra correspondente na janela é UNKNOWN; identidades ambíguas nunca são penalizadas automaticamente.


